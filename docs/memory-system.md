# Multi-Layer Persistent Memory System

1. **Layer 1 — Current Context** (`private/memory/CURRENT_CONTEXT.md`): Compact session-startup summary (profile, goals, latest weight, active fasting/nutrition/training versions, plateau status, pending questions).
2. **Layer 2 — Structured Historical Memory** (`private/events/*.jsonl` + `private/database/health.sqlite`): Queryable temporal records and relationships.
3. **Layer 3 — Semantic Knowledge** (`private/memory/INDEX.md` + `private/memory/entries/*.md` + `AUDIT.log`): Preferences, constraints, adherence patterns, coaching lessons (≤ 200-line `INDEX.md`, consent-gated).
4. **Layer 4 — Decision Memory**: Hypotheses, supporting/contradicting evidence, rejected alternatives, decisions, and review criteria stored in SQLite/JSONL.
5. **Layer 5 — Project Memory** (`PROJECT_MEMORY.md`, `DECISIONS.md`, `TODO.md`, `CHANGELOG.md`): Non-sensitive technical state in repository root.
6. **Layer 6 — Scientific Knowledge** (`references/scientific-evidence/` + `ScientificReference` table): Verified PMIDs/DOIs/citations linked to decisions and interventions.
