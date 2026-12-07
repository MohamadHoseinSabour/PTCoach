# Project Memory

## Summary
PTCoach (Personal Training Coach) — local-first Personal Health Intelligence System combining evidence-based fitness/nutrition coaching, temporal JSONL event sourcing, SQLAlchemy 2.x SQLite projection, multi-layer persistent memory, and client-side encrypted backup synchronization.
User communication is in Persian (Farsi); technical artifacts are in English.

## Current status
- Phase 0 (Environment & GitHub privacy): `MohamadHoseinSabour/PTCoach` verified **Private** on GitHub (unauthenticated API check returned HTTP 404).
- Phase 1 (Skill audit & installation): Complete (9 workspace skills from 8 pinned repos verified in `config/skills.lock.json`).
- Phase 2 (Core infrastructure): Committed locally (`f29cac2`); ready for non-sensitive push to private remote.
- Phase 3 (Consultation & private persistence): Stage 2 recorded locally in `private/`; continuing Stage 3 consultation.

## Stack
- Python 3.12.10, SQLite 3.49.1, SQLAlchemy 2.0.54, Pydantic 2.13.3, Cryptography 47.0.0, PyYAML 6.0.3, Pytest 8.4.2.
- Encryption: Client-side AES-256-GCM + Scrypt KDF (external key file, `age`/`gpg` not installed).
- Skills: `.agents/skills/` (discovered automatically by Antigravity).

## Architecture
- Single source of truth: canonical JSONL events + versioned plans -> rebuildable SQLite projection -> derived Markdown/profile views.
- Strict separation between technical project memory (tracked in Git) and `private/` health data (gitignored).

## Known issues and blockers
- Encrypted backup synchronization (`backups/encrypted/`) awaits user confirmation of external key setup (`~/.ptcoach/backup.key`) before pushing personal data backups to GitHub.
- `gh`, `age`, and `gpg` CLIs are not installed in the current Windows environment; client-side encryption uses Python `cryptography` (AES-256-GCM).
