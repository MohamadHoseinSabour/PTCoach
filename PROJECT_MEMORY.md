# Project Memory

## Summary
PTCoach (Personal Training Coach) — local-first Personal Health Intelligence System combining evidence-based fitness/nutrition coaching, temporal JSONL event sourcing, SQLAlchemy 2.x SQLite projection, multi-layer persistent memory, and client-side encrypted backup synchronization.
User communication is in Persian (Farsi); technical artifacts are in English.

## Current status
- Phase 0 (Environment & naming): Project name confirmed as `PTCoach` in this repository folder. Local storage in `private/` authorized by user.
- Phase 1 (Skill audit & installation): Complete (9 workspace skills from 8 pinned repos verified in `config/skills.lock.json`).
- Phase 2 (Core infrastructure): Implemented and verified locally.
- Phase 3 (Consultation & private persistence): Baseline profile and Stage 1 answers recorded locally in `private/`; continuing Stage 2 consultation.

## Stack
- Python 3.12.10, SQLite 3.49.1, SQLAlchemy 2.0.54, Pydantic 2.13.3, Cryptography 47.0.0, PyYAML 6.0.3, Pytest 8.4.2.
- Encryption: Client-side AES-256-GCM + Scrypt KDF (external key file, `age`/`gpg` not installed).
- Skills: `.agents/skills/` (discovered automatically by Antigravity).

## Architecture
- Single source of truth: canonical JSONL events + versioned plans -> rebuildable SQLite projection -> derived Markdown/profile views.
- Strict separation between technical project memory (tracked in Git) and `private/` health data (gitignored).

## Known issues and blockers
- Remote `origin` (`https://github.com/MohamadHoseinSabour/PTCoach.git`) is currently **public** on GitHub. User requested Git storage without encryption; per `SECURITY.md` and `AGENTS.md`, plaintext health records cannot be pushed to a public remote and require a private repo + client-side encrypted backups (`backups/encrypted/`). Waiting for user to set the GitHub repository to Private and confirm sync policy.
- `gh`, `age`, and `gpg` CLIs are not installed in the current Windows environment; client-side encryption uses Python `cryptography` (AES-256-GCM).
