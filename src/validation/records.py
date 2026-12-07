"""Canonical event validation, normalization, deduplication, and privacy checks."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal
from zoneinfo import ZoneInfo

from pydantic import BaseModel, Field, field_validator

DEFAULT_TZ = "Asia/Tehran"

NEVER_STORE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("credit_card", re.compile(r"\b(?:\d{4}[ -]?){4}\b")),
    ("us_ssn", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("private_key", re.compile(r"-----BEGIN (?:RSA|EC|OPENSSH|DSA) PRIVATE KEY-----")),
    ("jwt", re.compile(r"\b[A-Za-z0-9_]{20,}\.[A-Za-z0-9_]{20,}\.[A-Za-z0-9_-]{20,}\b")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("sk_token", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("credential_kv", re.compile(r"(?i)\b(?:api[_-]?key|secret|password|passwd|access[_-]?token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}['\"]?(?:\s|$|[,}\]])")),
]

WEIGHT_FACTORS_TO_KG = {"kg": 1.0, "kilogram": 1.0, "kilograms": 1.0, "lb": 0.45359237, "lbs": 0.45359237}
LENGTH_FACTORS_TO_CM = {"cm": 1.0, "m": 100.0, "in": 2.54, "inch": 2.54, "inches": 2.54}


def normalize_iso_timestamp(value: str, tz_name: str = DEFAULT_TZ) -> str:
    """Normalize an ISO 8601 date or datetime string to timezone-aware ISO 8601."""
    raw = value.strip()
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    if len(raw) == 10:
        dt = datetime.fromisoformat(raw).replace(tzinfo=ZoneInfo(tz_name))
        return dt.isoformat()
    dt = datetime.fromisoformat(raw)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo(tz_name))
    return dt.isoformat()


def parse_iso_datetime(value: str) -> datetime:
    """Parse an ISO 8601 string into a UTC-aware datetime for reliable comparison."""
    normalized = normalize_iso_timestamp(value)
    return datetime.fromisoformat(normalized).astimezone(timezone.utc)


def normalize_unit(value: float, unit: str) -> tuple[float, str]:
    """Convert weight or length measurements into canonical metric units (kg or cm)."""
    u = unit.strip().lower()
    if u in WEIGHT_FACTORS_TO_KG:
        return round(value * WEIGHT_FACTORS_TO_KG[u], 4), "kg"
    if u in LENGTH_FACTORS_TO_CM:
        return round(value * LENGTH_FACTORS_TO_CM[u], 4), "cm"
    if u in {"pct", "%", "percent"}:
        return round(value, 4), "pct"
    if u in {"kcal", "cal"}:
        return round(value, 2), "kcal"
    if u in {"g", "gram", "grams"}:
        return round(value, 2), "g"
    raise ValueError(f"Unsupported measurement unit: {unit}")


def scan_never_store(text: str) -> list[str]:
    """Return matching never-store categories found in text (never returning secret values)."""
    hits: list[str] = []
    for category, pattern in NEVER_STORE_PATTERNS:
        if pattern.search(text):
            hits.append(category)
    return hits


class CanonicalEvent(BaseModel):
    """Schema-validated canonical health event."""

    event_id: str = Field(min_length=1)
    schema_version: str = Field(pattern=r"^\d+\.\d+\.\d+$", default="1.0.0")
    event_type: str = Field(min_length=1)
    entity_type: str = Field(min_length=1)
    entity_id: str = Field(min_length=1)
    observed_at: str
    recorded_at: str
    date_precision: Literal["exact", "day", "week", "month", "approximate", "unknown"] = "exact"
    timezone: str = DEFAULT_TZ
    source: Literal[
        "user_self_report",
        "measured_device",
        "lab_report",
        "coach_calculation",
        "coach_assessment",
        "system",
    ]
    verification_status: Literal[
        "unverified",
        "user_confirmed",
        "measured",
        "clinician_verified",
        "retracted",
    ]
    confidence: Literal["high", "medium", "low", "unknown"]
    consultation_session_id: str | None = None
    supersedes_id: str | None = None
    correction_reason: str | None = None
    payload: dict[str, Any]

    @field_validator("observed_at", "recorded_at")
    @classmethod
    def _validate_iso(cls, v: str) -> str:
        return normalize_iso_timestamp(v)

    def normalize_payload_units(self) -> "CanonicalEvent":
        """Normalize numeric value/unit pairs inside payload if present."""
        payload = dict(self.payload)
        if "value" in payload and "unit" in payload and isinstance(payload["value"], (int, float)):
            norm_val, norm_unit = normalize_unit(float(payload["value"]), str(payload["unit"]))
            if norm_unit != str(payload["unit"]).strip().lower():
                payload.setdefault("original_value", payload["value"])
                payload.setdefault("original_unit", payload["unit"])
            payload["value"] = norm_val
            payload["unit"] = norm_unit
        return self.model_copy(update={"payload": payload})


def validate_no_secrets(obj: Any) -> None:
    """Raise ValueError if serialized record matches any never-store secret pattern."""
    serialized = json.dumps(obj, ensure_ascii=False)
    hits = scan_never_store(serialized)
    if hits:
        raise ValueError(f"Refused never-store content matching categories: {', '.join(hits)}")


def append_canonical_event(jsonl_path: Path, event: CanonicalEvent) -> bool:
    """Validate and append event to JSONL store if event_id is not already present.

    Returns True if appended, False if deduplicated (already exists).
    """
    normalized = event.normalize_payload_units()
    validate_no_secrets(normalized.model_dump())

    jsonl_path.parent.mkdir(parents=True, exist_ok=True)
    existing_ids: set[str] = set()
    if jsonl_path.exists():
        with jsonl_path.open("r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                existing_ids.add(rec["event_id"])

    if normalized.event_id in existing_ids:
        return False

    with jsonl_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(normalized.model_dump(), ensure_ascii=False) + "\n")
    return True


def load_canonical_events(events_dir: Path) -> list[CanonicalEvent]:
    """Load, validate, and deduplicate all canonical JSONL events ordered by observed_at."""
    if not events_dir.exists():
        return []
    seen: dict[str, CanonicalEvent] = {}
    for file_path in sorted(events_dir.glob("*.jsonl")):
        with file_path.open("r", encoding="utf-8") as fh:
            for line in fh:
                raw = line.strip()
                if not raw:
                    continue
                ev = CanonicalEvent.model_validate(json.loads(raw)).normalize_payload_units()
                if ev.event_id not in seen:
                    seen[ev.event_id] = ev
    return sorted(seen.values(), key=lambda e: (parse_iso_datetime(e.observed_at), parse_iso_datetime(e.recorded_at)))
