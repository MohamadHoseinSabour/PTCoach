# Changelog

## 2026-12-07 — Verify private GitHub remote and persist Stage 2 consultation
- Verified `MohamadHoseinSabour/PTCoach` visibility is now Private (HTTP 404 unauthenticated check).
- Persisted Stage 2 consultation observations, assessment updates, and safety/nutrition hypotheses to `private/` (gitignored).

## 2026-12-07 — Confirm PTCoach identity and initialize local private store
- Standardized project identity as `PTCoach` (Personal Training Coach) across configuration and technical documentation.
- Initialized local `private/` canonical event store, SQLite projection, profile snapshot, and multi-layer personal memory after user consent (excluded from Git).

## 2026-12-07 — Initial infrastructure and skill verification
- Audited 8 skill repositories and installed 9 verified workspace skills in `.agents/skills/` with pinned commit hashes in `config/skills.lock.json`.
- Added repository governance files (`AGENTS.md`, `SECURITY.md`, `PRIVACY.md`, `.gitignore`, `.env.example`, `config/settings.example.yaml`).
- Added project continuity files (`PROJECT_MEMORY.md`, `DECISIONS.md`, `TODO.md`, `CHANGELOG.md`).
- Defined JSON schemas (`schemas/`), SQLAlchemy 2.x temporal data model (`src/database/`), event validation & deduplication (`src/validation/`), persistent memory manager (`src/memory/`), longitudinal analytics (`src/analytics/`), and AES-256-GCM backup/restore (`src/synchronization/`).
- Added synthetic-data pytest suite (`tests/`), privacy leak checker (`scripts/check_privacy.py`), and deterministic GitHub Actions workflow (`.github/workflows/ci.yml`).
