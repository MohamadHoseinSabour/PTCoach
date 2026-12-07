"""Synthetic-data test suite for validation, temporal SQLite projection, memory, and encryption."""

from __future__ import annotations

from pathlib import Path

import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from scripts.check_privacy import check_gitignore
from src.analytics.queries import (
    query_active_protocols_on,
    query_rolling_weight_average,
    query_sleep_during_nutrition_plan,
    query_weight_history,
)
from src.database.models import FastingProtocol, NutritionPlanVersion, WeightMeasurement, WorkoutPlanVersion
from src.database.projection import create_sqlite_engine, rebuild_sqlite_from_events, reconstruct_current_profile
from src.memory.manager import forget_entity_or_entry, update_current_context, write_memory_entry
from src.reporting.dashboard import generate_private_dashboard
from src.synchronization.crypto import decrypt_backup_to_directory, encrypt_directory_to_backup, generate_external_key
from src.validation.records import CanonicalEvent, append_canonical_event, normalize_iso_timestamp, normalize_unit


def _make_event(
    event_id: str,
    event_type: str,
    entity_type: str,
    entity_id: str,
    observed_at: str,
    payload: dict,
    *,
    supersedes_id: str | None = None,
    correction_reason: str | None = None,
) -> CanonicalEvent:
    return CanonicalEvent(
        event_id=event_id,
        event_type=event_type,
        entity_type=entity_type,
        entity_id=entity_id,
        observed_at=observed_at,
        recorded_at="2026-10-01T12:00:00+03:30",
        source="user_self_report",
        verification_status="user_confirmed",
        confidence="high",
        supersedes_id=supersedes_id,
        correction_reason=correction_reason,
        payload=payload,
    )


def test_date_and_unit_normalization() -> None:
    iso = normalize_iso_timestamp("2026-09-01")
    assert iso.startswith("2026-09-01T00:00:00+03:30")

    kg, u = normalize_unit(220.46226, "lbs")
    assert u == "kg"
    assert abs(kg - 100.0) < 0.01

    cm, lu = normalize_unit(70, "in")
    assert lu == "cm"
    assert abs(cm - 177.8) < 0.01


def test_event_deduplication_and_never_store_refusal(tmp_path: Path) -> None:
    jsonl = tmp_path / "events" / "synthetic.jsonl"
    ev = _make_event("evt-1", "weight_recorded", "weight", "w-1", "2026-09-01T08:00:00+03:30", {"value": 90.0, "unit": "kg"})
    assert append_canonical_event(jsonl, ev) is True
    assert append_canonical_event(jsonl, ev) is False  # deduplicated

    bad = _make_event(
        "evt-bad",
        "profile_observation",
        "obs",
        "obs-bad",
        "2026-09-01T08:00:00+03:30",
        {"category": "secret", "attribute": "token", "value": "ghp_" + "a1b2c3d4" * 3},
    )
    with pytest.raises(ValueError, match="never-store"):
        append_canonical_event(jsonl, bad)

    bad_kv = _make_event(
        "evt-bad-kv",
        "profile_observation",
        "obs",
        "obs-bad-kv",
        "2026-09-01T08:00:00+03:30",
        {"category": "secret", "attribute": "note", "value": "api_key=" + "supersecretvalue123"},
    )
    with pytest.raises(ValueError, match="never-store"):
        append_canonical_event(jsonl, bad_kv)


def test_temporal_relationships_plan_versioning_and_corrections(tmp_path: Path) -> None:
    events_dir = tmp_path / "events"
    jsonl = events_dir / "main.jsonl"
    db_path = tmp_path / "db" / "health.sqlite"

    # Synthetic historical timeline:
    # Month 1 (Aug): Nutrition v1 (2100 kcal), Fasting 16:8, Workout v1
    # Month 2 (Sep): Nutrition v2 (1900 kcal), Fasting 14:10, Workout v2
    events = [
        _make_event("e1", "profile_updated", "user", "user-primary", "2026-08-01T08:00:00+03:30", {"sex": "M", "age_years": 30, "height_cm": 178}),
        _make_event(
            "e2",
            "nutrition_plan_version_created",
            "nutrition_plan_version",
            "np-v1",
            "2026-08-01T08:00:00+03:30",
            {
                "plan_id": "np-main",
                "version_number": 1,
                "effective_from": "2026-08-01T00:00:00+03:30",
                "daily_calories_kcal": 2100,
                "protein_g": 160,
                "fat_g": 65,
                "carbs_g": 218,
            },
        ),
        _make_event(
            "e3",
            "fasting_protocol_created",
            "fasting_protocol",
            "fp-v1",
            "2026-08-01T08:00:00+03:30",
            {
                "version_number": 1,
                "protocol_name": "16:8",
                "fasting_hours": 16,
                "eating_hours": 8,
                "effective_from": "2026-08-01T00:00:00+03:30",
            },
        ),
        _make_event(
            "e4",
            "workout_plan_version_created",
            "workout_plan_version",
            "wp-v1",
            "2026-08-01T08:00:00+03:30",
            {
                "plan_id": "wp-main",
                "version_number": 1,
                "days_per_week": 3,
                "effective_from": "2026-08-01T00:00:00+03:30",
                "exercises": [{"exercise_id": "ex-sq", "name": "Goblet Squat", "sets": 3, "reps_or_duration": "10"}],
            },
        ),
        # Historical weight in August (with typo corrected later)
        _make_event("e5", "weight_recorded", "weight", "w-aug-raw", "2026-08-15T07:30:00+03:30", {"value": 99.0, "unit": "kg"}),
        _make_event(
            "e6",
            "weight_recorded",
            "weight",
            "w-aug-fix",
            "2026-08-15T07:30:00+03:30",
            {"value": 89.0, "unit": "kg"},
            supersedes_id="w-aug-raw",
            correction_reason="Typo in tens digit",
        ),
        # September plan updates (must preserve v1!)
        _make_event(
            "e7",
            "nutrition_plan_version_created",
            "nutrition_plan_version",
            "np-v2",
            "2026-09-01T08:00:00+03:30",
            {
                "plan_id": "np-main",
                "version_number": 2,
                "effective_from": "2026-09-01T00:00:00+03:30",
                "replaces_version_id": "np-v1",
                "change_reason": "Synthetic test adjustment",
                "daily_calories_kcal": 1900,
                "protein_g": 165,
                "fat_g": 60,
                "carbs_g": 175,
            },
        ),
        _make_event(
            "e8",
            "fasting_protocol_created",
            "fasting_protocol",
            "fp-v2",
            "2026-09-01T08:00:00+03:30",
            {
                "version_number": 2,
                "protocol_name": "14:10",
                "fasting_hours": 14,
                "eating_hours": 10,
                "effective_from": "2026-09-01T00:00:00+03:30",
                "replaces_protocol_id": "fp-v1",
                "change_reason": "Synthetic test shift",
            },
        ),
        _make_event("e9", "weight_recorded", "weight", "w-sep", "2026-09-10T07:30:00+03:30", {"value": 87.5, "unit": "kg"}),
        _make_event("e10", "sleep_recorded", "sleep", "sl-1", "2026-08-20T07:00:00+03:30", {"duration_hours": 7.5, "quality_rating": 4}),
    ]
    for ev in events:
        append_canonical_event(jsonl, ev)

    res = rebuild_sqlite_from_events(events_dir, db_path)
    assert res["events_loaded"] == 10

    # Verify both old and new versions exist and historical weight links to np-v1/fp-v1/wp-v1
    engine = create_sqlite_engine(db_path)
    with Session(engine) as session:
        assert len(session.execute(select(NutritionPlanVersion)).scalars().all()) == 2
        assert len(session.execute(select(FastingProtocol)).scalars().all()) == 2
        assert len(session.execute(select(WorkoutPlanVersion)).scalars().all()) == 1

        w_raw = session.get(WeightMeasurement, "w-aug-raw")
        w_aug = session.get(WeightMeasurement, "w-aug-fix")
        w_sep = session.get(WeightMeasurement, "w-sep")
        assert w_raw is not None and w_raw.is_superseded is True
        assert w_aug is not None and w_aug.is_superseded is False
        assert w_aug.active_nutrition_version_id == "np-v1"
        assert w_aug.active_fasting_protocol_id == "fp-v1"
        assert w_aug.active_workout_version_id == "wp-v1"

        assert w_sep is not None
        assert w_sep.active_nutrition_version_id == "np-v2"
        assert w_sep.active_fasting_protocol_id == "fp-v2"

        # Foreign key constraint check
        session.add(WeightMeasurement(id="bad-fk", user_id="nonexistent", weight_kg=80.0, observed_at="2026-09-01T00:00:00+03:30", recorded_at="2026-09-01T00:00:00+03:30", source="system", verification_status="unverified", confidence="low"))
        with pytest.raises(IntegrityError):
            session.flush()
        session.rollback()

    history = query_weight_history(db_path)
    assert [h["id"] for h in history] == ["w-aug-fix", "w-sep"]
    rolling = query_rolling_weight_average(db_path, window=2)
    assert rolling[-1]["rolling_avg_kg"] == 88.25

    active_aug = query_active_protocols_on(db_path, "2026-08-10T10:00:00+03:30")
    assert active_aug["nutrition_version_id"] == "np-v1"
    assert active_aug["fasting_protocol_id"] == "fp-v1"

    sleeps_v1 = query_sleep_during_nutrition_plan(db_path, "np-v1")
    assert len(sleeps_v1) == 1

    profile = reconstruct_current_profile(db_path)
    assert profile["latest_weight"]["weight_kg"] == 87.5
    assert profile["active_fasting_protocol"] == "14:10"


def test_memory_consent_forget_and_encrypted_backup_restore(tmp_path: Path) -> None:
    private_dir = tmp_path / "private"
    events_dir = private_dir / "events"
    memory_dir = private_dir / "memory"
    db_path = private_dir / "database" / "health.sqlite"

    ev = _make_event("e1", "weight_recorded", "weight", "w-1", "2026-09-05T08:00:00+03:30", {"value": 85.0, "unit": "kg"})
    append_canonical_event(events_dir / "main.jsonl", ev)
    rebuild_sqlite_from_events(events_dir, db_path)

    with pytest.raises(PermissionError):
        write_memory_entry(memory_dir, "pref", "Meal timing", "Synthetic preference", consent_granted=False)

    entry = write_memory_entry(memory_dir, "pref", "Meal timing", "Synthetic preference", consent_granted=True)
    assert entry.exists()
    ctx = update_current_context(memory_dir, db_path, pending_questions=["Synthetic Q1"])
    assert "85.0 kg" in ctx.read_text(encoding="utf-8")

    # Encrypt private_dir using key stored OUTSIDE private_dir and repo
    key_path = generate_external_key(tmp_path / "external_keys" / "backup.key")
    backup_file = tmp_path / "backups" / "encrypted" / "snap.ptcoach.enc"
    meta = encrypt_directory_to_backup(private_dir, backup_file, key_path, exclude_sqlite=True)
    assert int(meta["files_archived"]) >= 3
    assert b"85.0" not in backup_file.read_bytes()

    # Restore into fresh environment and rebuild SQLite
    restored_private = tmp_path / "restored_private"
    restored_count = decrypt_backup_to_directory(backup_file, restored_private, key_path)
    assert restored_count >= 3
    restored_db = restored_private / "database" / "health.sqlite"
    assert not restored_db.exists()  # live sqlite not included in backup
    rebuild_sqlite_from_events(restored_private / "events", restored_db)
    assert reconstruct_current_profile(restored_db)["latest_weight"]["weight_kg"] == 85.0

    # Test forget / deletion
    removed = forget_entity_or_entry(events_dir, memory_dir, db_path, entity_id="w-1", entry_filename=entry.name, user_confirmed=True)
    assert removed == {"removed_events": 1, "removed_entries": 1}
    assert reconstruct_current_profile(db_path)["latest_weight"] is None


def test_gitignore_rules_present() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    assert check_gitignore(repo_root) == []


def test_dashboard_generation_uses_observed_data(tmp_path: Path) -> None:
    events_dir = tmp_path / "events"
    db_path = tmp_path / "db" / "health.sqlite"
    reports_dir = tmp_path / "reports"
    append_canonical_event(events_dir / "m.jsonl", _make_event("e1", "weight_recorded", "weight", "w1", "2026-08-01T08:00:00+03:30", {"value": 92.0, "unit": "kg"}))
    append_canonical_event(events_dir / "m.jsonl", _make_event("e2", "weight_recorded", "weight", "w2", "2026-09-01T08:00:00+03:30", {"value": 85.0, "unit": "kg"}))
    rebuild_sqlite_from_events(events_dir, db_path)
    dash = generate_private_dashboard(db_path, reports_dir)
    assert dash.exists()
    assert (reports_dir / "weight-trend.svg").exists()
    assert (reports_dir / "dashboard.html").exists()
    assert "85.0 kg" in dash.read_text(encoding="utf-8")
    assert "scrollIntoView" in (reports_dir / "dashboard.html").read_text(encoding="utf-8")


def test_site_exercise_links_and_zero_inline_images() -> None:
    import re
    repo_root = Path(__file__).resolve().parent.parent
    site_dir = repo_root / "site"
    html = (site_dir / "index.html").read_text(encoding="utf-8")
    assert (site_dir / "styles.css").is_file()
    app_js = (site_dir / "app.js").read_text(encoding="utf-8")
    assert "<img" not in html and "<img" not in app_js
    assert not (site_dir / "assets" / "exercises").exists()
    guides = re.findall(r'guideUrl:\s*"(https://weighttraining\.guide/exercises/[^"]+)"', app_js)
    assert len(guides) == 12
    assert not (site_dir / "private").exists()
