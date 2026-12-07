"""Rebuildable SQLite relational projection from canonical JSONL events."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from sqlalchemy import Engine, create_engine, event, select
from sqlalchemy.orm import Session

from src.database.models import (
    Assessment,
    Base,
    BodyMeasurement,
    ConsultationSession,
    DailyActivity,
    Decision,
    EventRecord,
    Exercise,
    ExercisePerformance,
    FastingProtocol,
    FastingSession,
    FoodLog,
    Goal,
    Hypothesis,
    Intervention,
    NutritionPlan,
    NutritionPlanVersion,
    ProfileObservation,
    ProgressReview,
    ScientificReference,
    SleepRecord,
    StressRecord,
    UserProfile,
    WeightMeasurement,
    WorkoutPlan,
    WorkoutPlanVersion,
    WorkoutSession,
)
from src.validation.records import CanonicalEvent, load_canonical_events, parse_iso_datetime

DEFAULT_USER_ID = "user-primary"


def create_sqlite_engine(db_path: Path | str) -> Engine:
    """Create a SQLAlchemy 2.x SQLite engine with foreign key enforcement enabled."""
    if str(db_path) == ":memory:":
        url = "sqlite://"
    else:
        path = Path(db_path).resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        url = f"sqlite:///{path.as_posix()}"

    engine = create_engine(url, future=True)

    @event.listens_for(engine, "connect")
    def _enable_sqlite_fks(dbapi_conn: Any, _connection_record: Any) -> None:
        cursor = dbapi_conn.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    return engine


def is_active_at(effective_from: str, effective_until: str | None, target_ts: str) -> bool:
    """Return True when target_ts falls inside [effective_from, effective_until)."""
    target = parse_iso_datetime(target_ts)
    start = parse_iso_datetime(effective_from)
    if target < start:
        return False
    if effective_until is None:
        return True
    end = parse_iso_datetime(effective_until)
    return target < end


def _resolve_active_version_id(rows: list[Any], observed_at: str) -> str | None:
    """Pick the version whose validity interval covers observed_at (newest start if ties)."""
    matches = [r for r in rows if is_active_at(r.effective_from, r.effective_until, observed_at)]
    if not matches:
        return None
    matches.sort(key=lambda r: parse_iso_datetime(r.effective_from), reverse=True)
    return matches[0].id


def rebuild_sqlite_from_events(events_dir: Path, db_path: Path | str) -> dict[str, int]:
    """Drop and deterministically rebuild the SQLite projection from canonical JSONL files."""
    events = load_canonical_events(events_dir)
    engine = create_sqlite_engine(db_path)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session(engine) as session, session.begin():
        session.add(UserProfile(id=DEFAULT_USER_ID, updated_at=datetime.now(timezone.utc).isoformat()))
        session.flush()

        for ev in events:
            session.add(
                EventRecord(
                    event_id=ev.event_id,
                    schema_version=ev.schema_version,
                    event_type=ev.event_type,
                    entity_type=ev.entity_type,
                    entity_id=ev.entity_id,
                    observed_at=ev.observed_at,
                    recorded_at=ev.recorded_at,
                    source=ev.source,
                    verification_status=ev.verification_status,
                    confidence=ev.confidence,
                    supersedes_id=ev.supersedes_id,
                    payload_json=ev.payload,
                )
            )
            _apply_event_to_tables(session, ev)

        session.flush()
        _mark_superseded_records(session)
        _link_temporal_context(session)

    return {"events_loaded": len(events)}


def _apply_event_to_tables(session: Session, ev: CanonicalEvent) -> None:
    """Project a single canonical event into normalized relational tables."""
    p = ev.payload
    et = ev.event_type

    if et == "profile_updated":
        profile = session.get(UserProfile, DEFAULT_USER_ID)
        if profile:
            for field in ("timezone", "sex", "birth_year", "age_years", "height_cm"):
                if field in p and p[field] is not None:
                    setattr(profile, field, p[field])
            profile.updated_at = ev.recorded_at
    elif et == "profile_observation":
        session.add(
            ProfileObservation(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                category=p.get("category", "general"),
                attribute=p.get("attribute", "note"),
                value_json={"value": p.get("value")},
                observed_at=ev.observed_at,
                recorded_at=ev.recorded_at,
                source=ev.source,
                verification_status=ev.verification_status,
                confidence=ev.confidence,
                supersedes_id=ev.supersedes_id,
            )
        )
    elif et == "weight_recorded":
        session.add(
            WeightMeasurement(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                weight_kg=float(p["value"]),
                observed_at=ev.observed_at,
                recorded_at=ev.recorded_at,
                date_precision=ev.date_precision,
                source=ev.source,
                verification_status=ev.verification_status,
                confidence=ev.confidence,
                conditions=p.get("conditions"),
                supersedes_id=ev.supersedes_id,
                correction_reason=ev.correction_reason,
            )
        )
    elif et == "body_measurement_recorded":
        session.add(
            BodyMeasurement(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                measurement_type=p["measurement_type"],
                value_cm=float(p["value"]),
                observed_at=ev.observed_at,
                recorded_at=ev.recorded_at,
                source=ev.source,
                verification_status=ev.verification_status,
                supersedes_id=ev.supersedes_id,
            )
        )
    elif et == "nutrition_plan_version_created":
        plan_id = p["plan_id"]
        if session.get(NutritionPlan, plan_id) is None:
            session.add(NutritionPlan(id=plan_id, user_id=DEFAULT_USER_ID, name=p.get("plan_name", plan_id), created_at=ev.recorded_at))
            session.flush()
        replaces_id = p.get("replaces_version_id")
        if replaces_id:
            prev = session.get(NutritionPlanVersion, replaces_id)
            if prev and prev.effective_until is None:
                prev.effective_until = p.get("effective_from", ev.observed_at)
        session.add(
            NutritionPlanVersion(
                id=ev.entity_id,
                plan_id=plan_id,
                version_number=int(p["version_number"]),
                effective_from=p.get("effective_from", ev.observed_at),
                effective_until=p.get("effective_until"),
                daily_calories_kcal=float(p["daily_calories_kcal"]),
                protein_g=float(p["protein_g"]),
                fat_g=float(p["fat_g"]),
                carbs_g=float(p["carbs_g"]),
                fiber_g=p.get("fiber_g"),
                replaces_version_id=replaces_id,
                change_reason=p.get("change_reason"),
            )
        )
    elif et == "fasting_protocol_created":
        replaces_id = p.get("replaces_protocol_id")
        if replaces_id:
            prev = session.get(FastingProtocol, replaces_id)
            if prev and prev.effective_until is None:
                prev.effective_until = p.get("effective_from", ev.observed_at)
        session.add(
            FastingProtocol(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                version_number=int(p.get("version_number", 1)),
                protocol_name=p["protocol_name"],
                fasting_hours=float(p["fasting_hours"]),
                eating_hours=float(p["eating_hours"]),
                eating_window_start=p.get("eating_window_start"),
                eating_window_end=p.get("eating_window_end"),
                effective_from=p.get("effective_from", ev.observed_at),
                effective_until=p.get("effective_until"),
                replaces_protocol_id=replaces_id,
                change_reason=p.get("change_reason"),
            )
        )
    elif et == "fasting_session_recorded":
        session.add(
            FastingSession(
                id=ev.entity_id,
                protocol_id=p.get("protocol_id"),
                started_at=p.get("started_at", ev.observed_at),
                ended_at=p.get("ended_at"),
                duration_hours=p.get("duration_hours"),
                adherence_note=p.get("adherence_note"),
                symptoms_json=p.get("symptoms"),
            )
        )
    elif et == "workout_plan_version_created":
        plan_id = p["plan_id"]
        if session.get(WorkoutPlan, plan_id) is None:
            session.add(WorkoutPlan(id=plan_id, user_id=DEFAULT_USER_ID, name=p.get("plan_name", plan_id), created_at=ev.recorded_at))
            session.flush()
        replaces_id = p.get("replaces_version_id")
        if replaces_id:
            prev = session.get(WorkoutPlanVersion, replaces_id)
            if prev and prev.effective_until is None:
                prev.effective_until = p.get("effective_from", ev.observed_at)
        for ex in p.get("exercises", []):
            ex_id = ex["exercise_id"]
            if session.get(Exercise, ex_id) is None:
                session.add(
                    Exercise(
                        id=ex_id,
                        name=ex["name"],
                        target_muscles=ex.get("target_muscles", "general"),
                        equipment=ex.get("equipment"),
                    )
                )
        session.add(
            WorkoutPlanVersion(
                id=ev.entity_id,
                plan_id=plan_id,
                version_number=int(p["version_number"]),
                days_per_week=int(p["days_per_week"]),
                effective_from=p.get("effective_from", ev.observed_at),
                effective_until=p.get("effective_until"),
                replaces_version_id=replaces_id,
                change_reason=p.get("change_reason"),
                exercises_json=p.get("exercises", []),
            )
        )
    elif et == "workout_session_recorded":
        session.add(
            WorkoutSession(
                id=ev.entity_id,
                workout_plan_version_id=p.get("workout_plan_version_id"),
                observed_at=ev.observed_at,
                duration_minutes=p.get("duration_minutes"),
                completed=bool(p.get("completed", True)),
                session_rpe=p.get("session_rpe"),
                notes=p.get("notes"),
            )
        )
        session.flush()
        for idx, perf in enumerate(p.get("performances", []), start=1):
            ex_id = perf["exercise_id"]
            if session.get(Exercise, ex_id) is None:
                session.add(Exercise(id=ex_id, name=perf.get("name", ex_id), target_muscles="general"))
                session.flush()
            session.add(
                ExercisePerformance(
                    id=perf.get("performance_id", f"{ev.entity_id}-perf-{idx}"),
                    session_id=ev.entity_id,
                    exercise_id=ex_id,
                    sets_completed=int(perf["sets_completed"]),
                    reps_per_set=str(perf["reps_per_set"]),
                    load_kg=perf.get("load_kg"),
                    rpe=perf.get("rpe"),
                    symptoms=perf.get("symptoms"),
                )
            )
    elif et == "food_log_recorded":
        session.add(
            FoodLog(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                observed_at=ev.observed_at,
                estimated_calories_kcal=p.get("estimated_calories_kcal"),
                protein_g=p.get("protein_g"),
                fat_g=p.get("fat_g"),
                carbs_g=p.get("carbs_g"),
                fiber_g=p.get("fiber_g"),
                adherence_note=p.get("adherence_note"),
                details_json=p,
            )
        )
    elif et == "daily_activity_recorded":
        session.add(
            DailyActivity(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                observed_at=ev.observed_at,
                steps=p.get("steps"),
                sitting_hours=p.get("sitting_hours"),
                activity_note=p.get("activity_note"),
            )
        )
    elif et == "sleep_recorded":
        session.add(
            SleepRecord(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                observed_at=ev.observed_at,
                duration_hours=p.get("duration_hours"),
                quality_rating=p.get("quality_rating"),
                notes=p.get("notes"),
            )
        )
    elif et == "stress_recorded":
        session.add(
            StressRecord(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                observed_at=ev.observed_at,
                level_rating=p.get("level_rating"),
                notes=p.get("notes"),
            )
        )
    elif et == "goal_set":
        session.add(
            Goal(
                id=ev.entity_id,
                user_id=DEFAULT_USER_ID,
                goal_type=p["goal_type"],
                description=p["description"],
                target_value=p.get("target_value"),
                target_unit=p.get("target_unit"),
                status=p.get("status", "active"),
                effective_from=p.get("effective_from", ev.observed_at),
                effective_until=p.get("effective_until"),
            )
        )
    elif et == "assessment_updated":
        existing = session.get(Assessment, ev.entity_id)
        if existing:
            existing.status = p["status"]
            existing.summary = p.get("summary")
            existing.observed_at = ev.observed_at
        else:
            session.add(
                Assessment(
                    id=ev.entity_id,
                    category=p["category"],
                    status=p["status"],
                    summary=p.get("summary"),
                    observed_at=ev.observed_at,
                )
            )
    elif et == "scientific_reference_added":
        session.add(
            ScientificReference(
                id=ev.entity_id,
                citation=p["citation"],
                identifier=p.get("identifier"),
                published_year=p.get("published_year"),
                key_findings=p["key_findings"],
                limitations=p.get("limitations"),
            )
        )
    elif et == "hypothesis_recorded":
        session.add(
            Hypothesis(
                id=ev.entity_id,
                description=p["description"],
                supporting_evidence=p.get("supporting_evidence", ""),
                contradicting_evidence=p.get("contradicting_evidence", ""),
                missing_information=p.get("missing_information", ""),
                confidence=ev.confidence,
                status=p.get("status", "open"),
                review_criteria=p.get("review_criteria", ""),
                observed_at=ev.observed_at,
            )
        )
    elif et == "decision_recorded":
        session.add(
            Decision(
                id=ev.entity_id,
                assessment_id=p.get("assessment_id"),
                reference_id=p.get("reference_id"),
                summary=p["summary"],
                rationale=p["rationale"],
                rejected_alternatives=p.get("rejected_alternatives"),
                observed_at=ev.observed_at,
            )
        )
    elif et == "intervention_started":
        session.add(
            Intervention(
                id=ev.entity_id,
                hypothesis_id=p.get("hypothesis_id"),
                decision_id=p.get("decision_id"),
                description=p["description"],
                expected_outcome=p.get("expected_outcome", ""),
                evaluation_criteria=p.get("evaluation_criteria", ""),
                effective_from=p.get("effective_from", ev.observed_at),
                effective_until=p.get("effective_until"),
            )
        )
    elif et == "progress_review_recorded":
        session.add(
            ProgressReview(
                id=ev.entity_id,
                intervention_id=p.get("intervention_id"),
                observed_at=ev.observed_at,
                summary=p["summary"],
                outcome_status=p.get("outcome_status", "ongoing"),
            )
        )
    elif et == "consultation_session_started":
        session.add(
            ConsultationSession(
                id=ev.entity_id,
                started_at=ev.observed_at,
                summary=p.get("summary"),
            )
        )


def _mark_superseded_records(session: Session) -> None:
    """Flag records whose ID is referenced by another record's supersedes_id."""
    for model in (WeightMeasurement, BodyMeasurement, ProfileObservation):
        rows = session.execute(select(model)).scalars().all()
        superseded_ids = {r.supersedes_id for r in rows if r.supersedes_id}
        for r in rows:
            if r.id in superseded_ids:
                r.is_superseded = True


def _link_temporal_context(session: Session) -> None:
    """Associate each WeightMeasurement with plans active at its observed_at timestamp."""
    nutrition_versions = session.execute(select(NutritionPlanVersion)).scalars().all()
    fasting_protocols = session.execute(select(FastingProtocol)).scalars().all()
    workout_versions = session.execute(select(WorkoutPlanVersion)).scalars().all()
    weights = session.execute(select(WeightMeasurement)).scalars().all()

    for w in weights:
        w.active_nutrition_version_id = _resolve_active_version_id(nutrition_versions, w.observed_at)
        w.active_fasting_protocol_id = _resolve_active_version_id(fasting_protocols, w.observed_at)
        w.active_workout_version_id = _resolve_active_version_id(workout_versions, w.observed_at)


def reconstruct_current_profile(db_path: Path | str) -> dict[str, Any]:
    """Reconstruct derived current profile snapshot from the SQLite projection."""
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        profile = session.get(UserProfile, DEFAULT_USER_ID)
        latest_weight = (
            session.execute(
                select(WeightMeasurement)
                .where(WeightMeasurement.is_superseded.is_(False))
                .order_by(WeightMeasurement.observed_at.desc())
            )
            .scalars()
            .first()
        )
        active_goals = session.execute(select(Goal).where(Goal.status == "active")).scalars().all()
        active_fasting = [
            f
            for f in session.execute(select(FastingProtocol)).scalars().all()
            if f.effective_until is None
        ]
        active_nutrition = [
            n
            for n in session.execute(select(NutritionPlanVersion)).scalars().all()
            if n.effective_until is None
        ]
        active_workout = [
            w
            for w in session.execute(select(WorkoutPlanVersion)).scalars().all()
            if w.effective_until is None
        ]
        assessments = session.execute(select(Assessment)).scalars().all()

        return {
            "user_id": profile.id if profile else DEFAULT_USER_ID,
            "timezone": profile.timezone if profile else "Asia/Tehran",
            "sex": profile.sex if profile else None,
            "age_years": profile.age_years if profile else None,
            "height_cm": profile.height_cm if profile else None,
            "latest_weight": (
                {
                    "id": latest_weight.id,
                    "weight_kg": latest_weight.weight_kg,
                    "observed_at": latest_weight.observed_at,
                }
                if latest_weight
                else None
            ),
            "active_goals": [{"id": g.id, "type": g.goal_type, "description": g.description} for g in active_goals],
            "active_fasting_protocol": active_fasting[-1].protocol_name if active_fasting else None,
            "active_nutrition_version": active_nutrition[-1].id if active_nutrition else None,
            "active_workout_version": active_workout[-1].id if active_workout else None,
            "assessments": {a.category: a.status for a in assessments},
        }


def write_profile_snapshot(db_path: Path | str, output_path: Path) -> dict[str, Any]:
    """Write derived profile snapshot JSON cleanly."""
    snapshot = reconstruct_current_profile(db_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return snapshot
