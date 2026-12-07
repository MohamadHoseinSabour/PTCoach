"""Longitudinal and temporal queries over the SQLite relational projection."""

from __future__ import annotations

from datetime import timedelta
from pathlib import Path
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.database.models import (
    ExercisePerformance,
    FastingProtocol,
    Hypothesis,
    NutritionPlanVersion,
    SleepRecord,
    WeightMeasurement,
    WorkoutPlanVersion,
)
from src.database.projection import create_sqlite_engine, is_active_at
from src.validation.records import parse_iso_datetime


def query_weight_history(db_path: Path | str, days: int | None = None, as_of: str | None = None) -> list[dict[str, Any]]:
    """Return active (non-superseded) weight measurements ordered chronologically."""
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        rows = (
            session.execute(
                select(WeightMeasurement)
                .where(WeightMeasurement.is_superseded.is_(False))
                .order_by(WeightMeasurement.observed_at.asc())
            )
            .scalars()
            .all()
        )
        if days is not None and rows:
            anchor = parse_iso_datetime(as_of) if as_of else parse_iso_datetime(rows[-1].observed_at)
            cutoff = anchor - timedelta(days=days)
            rows = [r for r in rows if parse_iso_datetime(r.observed_at) >= cutoff]

        return [
            {
                "id": r.id,
                "weight_kg": r.weight_kg,
                "observed_at": r.observed_at,
                "active_nutrition_version_id": r.active_nutrition_version_id,
                "active_fasting_protocol_id": r.active_fasting_protocol_id,
                "active_workout_version_id": r.active_workout_version_id,
            }
            for r in rows
        ]


def query_rolling_weight_average(db_path: Path | str, window: int = 7) -> list[dict[str, Any]]:
    """Compute trailing rolling average over non-superseded weight measurements."""
    history = query_weight_history(db_path)
    out: list[dict[str, Any]] = []
    for i, item in enumerate(history):
        slice_items = history[max(0, i - window + 1) : i + 1]
        avg = sum(x["weight_kg"] for x in slice_items) / len(slice_items)
        out.append({"observed_at": item["observed_at"], "weight_kg": item["weight_kg"], "rolling_avg_kg": round(avg, 2)})
    return out


def query_active_protocols_on(db_path: Path | str, target_ts: str) -> dict[str, str | None]:
    """Return nutrition plan version, fasting protocol, and workout plan active at target_ts."""
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        nutrition = [
            r.id
            for r in session.execute(select(NutritionPlanVersion)).scalars().all()
            if is_active_at(r.effective_from, r.effective_until, target_ts)
        ]
        fasting = [
            r.id
            for r in session.execute(select(FastingProtocol)).scalars().all()
            if is_active_at(r.effective_from, r.effective_until, target_ts)
        ]
        workout = [
            r.id
            for r in session.execute(select(WorkoutPlanVersion)).scalars().all()
            if is_active_at(r.effective_from, r.effective_until, target_ts)
        ]
        return {
            "nutrition_version_id": nutrition[-1] if nutrition else None,
            "fasting_protocol_id": fasting[-1] if fasting else None,
            "workout_version_id": workout[-1] if workout else None,
        }


def query_sleep_during_nutrition_plan(db_path: Path | str, version_id: str) -> list[dict[str, Any]]:
    """Return sleep records observed while the specified nutrition plan version was active."""
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        plan = session.get(NutritionPlanVersion, version_id)
        if not plan:
            return []
        sleeps = session.execute(select(SleepRecord).order_by(SleepRecord.observed_at.asc())).scalars().all()
        return [
            {"id": s.id, "observed_at": s.observed_at, "duration_hours": s.duration_hours, "quality_rating": s.quality_rating}
            for s in sleeps
            if is_active_at(plan.effective_from, plan.effective_until, s.observed_at)
        ]


def query_open_hypotheses(db_path: Path | str) -> list[dict[str, Any]]:
    """Return unresolved hypotheses."""
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        rows = session.execute(select(Hypothesis).where(Hypothesis.status.in_(["open", "investigating"]))).scalars().all()
        return [
            {
                "id": h.id,
                "description": h.description,
                "confidence": h.confidence,
                "status": h.status,
                "review_criteria": h.review_criteria,
            }
            for h in rows
        ]


def query_exercise_progression(db_path: Path | str, exercise_id: str) -> list[dict[str, Any]]:
    """Return chronological exercise performance entries."""
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        rows = (
            session.execute(
                select(ExercisePerformance).where(ExercisePerformance.exercise_id == exercise_id)
            )
            .scalars()
            .all()
        )
        return [
            {
                "id": r.id,
                "session_id": r.session_id,
                "sets_completed": r.sets_completed,
                "reps_per_set": r.reps_per_set,
                "load_kg": r.load_kg,
                "rpe": r.rpe,
            }
            for r in rows
        ]
