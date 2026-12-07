# PTCoach — Personal Training Coach & Personal Health Intelligence System

A local-first, evidence-based personal health, fitness, and nutrition coaching workspace with temporal data modeling, persistent multi-layer memory, SQLite projection, client-side encrypted backups, and pinned agent skills.

## Architecture Overview
- **Canonical Event Store** (`private/events/*.jsonl`): Append-only ISO 8601 timestamped events and versioned plan records (excluded from Git).
- **Relational Projection** (`private/database/health.sqlite`): Rebuildable SQLAlchemy 2.x SQLite database modeling temporal validity intervals and cross-entity relationships.
- **Multi-Layer Memory** (`private/memory/`): Compact session context (`CURRENT_CONTEXT.md`), curated memory index (`INDEX.md`), decision memory, and scientific evidence links.
- **Technical Project Memory**: `PROJECT_MEMORY.md`, `DECISIONS.md`, `TODO.md`, `CHANGELOG.md` (kept strictly separate from personal health data).
- **Encrypted Synchronization** (`backups/encrypted/`): Client-side AES-256-GCM encryption with keys stored outside the repository.

## Development & Verification
```bash
python -m pytest
python .agents/skills/project-memory/scripts/pm_check.py .
python scripts/check_privacy.py
```

All automated tests use synthetic data only. See `SECURITY.md` and `PRIVACY.md` for data governance rules.
