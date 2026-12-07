"""Persistent personal memory manager (Layers 1, 3, and forget/redaction)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.database.projection import rebuild_sqlite_from_events, reconstruct_current_profile
from src.validation.records import scan_never_store


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def append_audit_log(memory_dir: Path, entry: dict[str, Any]) -> None:
    """Append an entry to private/memory/AUDIT.log without storing secret values."""
    memory_dir.mkdir(parents=True, exist_ok=True)
    audit_path = memory_dir / "AUDIT.log"
    payload = {"ts": _now_iso(), **entry}
    with audit_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(payload, ensure_ascii=False) + "\n")


def write_memory_entry(
    memory_dir: Path,
    slug: str,
    title: str,
    body: str,
    category: str = "preference",
    confidence: str = "high",
    consent_granted: bool = False,
) -> Path:
    """Write a semantic memory markdown entry and update INDEX.md (consent-gated)."""
    if not consent_granted:
        raise PermissionError("Explicit user consent is required before persisting personal memory.")

    hits = scan_never_store(f"{title}\n{body}")
    if hits:
        append_audit_log(memory_dir, {"op": "write_refused", "categories": hits})
        raise ValueError(f"Refused never-store content: {', '.join(hits)}")

    entries_dir = memory_dir / "entries"
    entries_dir.mkdir(parents=True, exist_ok=True)
    date_prefix = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    entry_path = entries_dir / f"{date_prefix}-{slug}.md"

    content = (
        f"---\n"
        f"title: {title}\n"
        f"category: {category}\n"
        f"confidence: {confidence}\n"
        f"updated_at: {_now_iso()}\n"
        f"---\n\n"
        f"{body.strip()}\n"
    )
    entry_path.write_text(content, encoding="utf-8")
    _rebuild_index(memory_dir)
    append_audit_log(memory_dir, {"op": "write", "slug": entry_path.name, "category": category})
    return entry_path


def _rebuild_index(memory_dir: Path) -> None:
    """Keep private/memory/INDEX.md concise (<= 200 lines) and aligned with entries/."""
    entries_dir = memory_dir / "entries"
    index_path = memory_dir / "INDEX.md"
    lines = ["# Personal Memory Index", "", "Curated index of semantic coaching memory entries.", ""]
    if entries_dir.exists():
        for p in sorted(entries_dir.glob("*.md")):
            first_title = p.stem
            for line in p.read_text(encoding="utf-8").splitlines():
                if line.startswith("title:"):
                    first_title = line.split(":", 1)[1].strip()
                    break
            lines.append(f"- [{first_title}](entries/{p.name})")
    index_path.write_text("\n".join(lines[:200]) + "\n", encoding="utf-8")


def update_current_context(memory_dir: Path, db_path: Path | str, pending_questions: list[str] | None = None) -> Path:
    """Regenerate Layer 1 CURRENT_CONTEXT.md from the SQLite projection."""
    memory_dir.mkdir(parents=True, exist_ok=True)
    snap = reconstruct_current_profile(db_path)
    latest_w = snap["latest_weight"]
    w_str = f"{latest_w['weight_kg']} kg ({latest_w['observed_at']})" if latest_w else "Unknown"

    lines = [
        "# Current Context",
        "",
        f"- **Updated**: {_now_iso()}",
        f"- **Timezone**: {snap['timezone']}",
        f"- **Latest Weight**: {w_str}",
        f"- **Active Fasting Protocol**: {snap['active_fasting_protocol'] or 'None'}",
        f"- **Active Nutrition Plan Version**: {snap['active_nutrition_version'] or 'None'}",
        f"- **Active Workout Plan Version**: {snap['active_workout_version'] or 'None'}",
        "",
        "## Active Goals",
    ]
    if snap["active_goals"]:
        for g in snap["active_goals"]:
            lines.append(f"- [{g['type']}] {g['description']}")
    else:
        lines.append("- None recorded yet.")

    lines.append("")
    lines.append("## Assessment Status")
    if snap["assessments"]:
        for cat, status in sorted(snap["assessments"].items()):
            lines.append(f"- `{cat}`: {status}")
    else:
        lines.append("- Not started.")

    lines.append("")
    lines.append("## Pending Questions")
    if pending_questions:
        for q in pending_questions:
            lines.append(f"- {q}")
    else:
        lines.append("- None.")

    ctx_path = memory_dir / "CURRENT_CONTEXT.md"
    ctx_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return ctx_path


def forget_entity_or_entry(
    events_dir: Path,
    memory_dir: Path,
    db_path: Path | str,
    *,
    entity_id: str | None = None,
    entry_filename: str | None = None,
    user_confirmed: bool = False,
) -> dict[str, int]:
    """Delete an entity from canonical JSONL or a memory entry file and rebuild projection."""
    if not user_confirmed:
        raise PermissionError("Explicit user confirmation is required to delete personal records.")

    removed_events = 0
    removed_entries = 0

    if entity_id and events_dir.exists():
        for jsonl in sorted(events_dir.glob("*.jsonl")):
            kept_lines: list[str] = []
            changed = False
            for raw in jsonl.read_text(encoding="utf-8").splitlines():
                if not raw.strip():
                    continue
                rec = json.loads(raw)
                if rec.get("entity_id") == entity_id or rec.get("event_id") == entity_id:
                    removed_events += 1
                    changed = True
                else:
                    kept_lines.append(json.dumps(rec, ensure_ascii=False))
            if changed:
                jsonl.write_text("\n".join(kept_lines) + ("\n" if kept_lines else ""), encoding="utf-8")
        rebuild_sqlite_from_events(events_dir, db_path)

    if entry_filename:
        target = memory_dir / "entries" / entry_filename
        if target.exists():
            target.unlink()
            removed_entries += 1
            _rebuild_index(memory_dir)

    append_audit_log(
        memory_dir,
        {
            "op": "forget",
            "removed_events": removed_events,
            "removed_entries": removed_entries,
        },
    )
    return {"removed_events": removed_events, "removed_entries": removed_entries}
