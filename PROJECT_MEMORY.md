# Project Memory

## Summary
PTCoach (Personal Training Coach) — local-first Personal Health Intelligence System combining evidence-based fitness/nutrition coaching, temporal JSONL event sourcing, SQLAlchemy 2.x SQLite projection, multi-layer persistent memory, and client-side encrypted backup synchronization.
User communication is in Persian (Farsi); technical artifacts are in English.

## Current status
- Phase 0–3: Complete (`MohamadHoseinSabour/PTCoach` verified Private; all 8 assessment categories sufficiently assessed in `private/`).
- Phase 4–5: Updated active protocol to structured 16:8 IF (`fp-v3`) + affordable household-staple calorie-deficit plan (`np-v4`, preserving `np-v1`..`np-v3` and `fp-v1`..`fp-v2`) alongside solo-safe `wp-v2` in `private/`; local Persian plan & HTML/Markdown dashboards updated in `private/reports/`.
- Phase 6 (Continuous improvement): Ready for Week 1 gym calibration and 2–3 week review cycle.

## Stack
- Python 3.12.10, SQLite 3.49.1, SQLAlchemy 2.0.54, Pydantic 2.13.3, Cryptography 47.0.0, PyYAML 6.0.3, Pytest 8.4.2.
- Encryption: Client-side AES-256-GCM + Scrypt KDF (available locally; remote backup sync disabled per user preference, and plaintext health data remains strictly local in `private/`).
- Skills: `.agents/skills/` (discovered automatically by Antigravity).

## Architecture
- Single source of truth: canonical JSONL events + versioned plans -> rebuildable SQLite projection -> derived Markdown/SVG/profile views.
- Strict separation between technical project memory (tracked in Git) and `private/` health data (gitignored).

## Known issues and blockers
- User requested plaintext health summaries/charts on GitHub without encryption. Per `AGENTS.md` and `SECURITY.md`, `private/` remains strictly excluded from Git and no plaintext PHI is uploaded to GitHub; visual reports and SVG charts are generated locally under `private/reports/`.
- `gh`, `age`, and `gpg` CLIs are not installed in the current Windows environment.
