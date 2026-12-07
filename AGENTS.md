# AGENTS.md — Personal Health Intelligence System

This workspace is a long-term, local-first personal health, fitness, and nutrition intelligence system.
Never rely solely on conversation history or model memory.

## Session Startup Protocol
At the beginning of every session:
1. Read `AGENTS.md`, `PROJECT_MEMORY.md`, `DECISIONS.md`, `TODO.md`, and `CHANGELOG.md`.
2. Inspect `git status` and repository state (never expose or stage `private/`).
3. If authorized private storage exists, load `private/memory/CURRENT_CONTEXT.md`, `private/memory/INDEX.md`, and `private/profile/current-profile.json`.
4. Query `private/database/health.sqlite` (rebuildable from `private/events/*.jsonl` if missing or stale) for relevant history, active plans, unresolved hypotheses, and open questions.
5. Continue from the recorded state without restarting the interview or repeating answered questions.

## Communication & Language Rules
- All user-facing communication MUST be in natural, clear **Persian (Farsi)** using **metric units** (kg, cm, kcal).
- Source code, schemas, technical documentation, filenames, and Git commit messages MUST be in **English**.
- Commit messages must NEVER contain personal health measurements, diagnoses, medications, or sensitive identifiers.
- Whenever technical architecture, modules, skills, schemas, or project workflows change, keep `README.md` updated alongside `PROJECT_MEMORY.md` and `CHANGELOG.md` (strictly without personal health data).

## Single Source of Truth
- **Authoritative history**: Canonical JSONL event logs (`private/events/`) and versioned plan definitions (`private/nutrition/plans/`, `private/training/plans/`).
- **Relational projection**: `private/database/health.sqlite` (rebuildable from canonical records; never treat as standalone source of truth).
- **Derived views**: `private/profile/current-profile.json`, `private/memory/CURRENT_CONTEXT.md`, and Markdown reports.

## Privacy, Security & Medical Boundaries
- `private/` must stay excluded from Git (`.gitignore`).
- Only explicitly authorized, client-side encrypted backups (`backups/encrypted/`) may be synced to an explicitly authorized **private** GitHub repository.
- Never transmit personal health information to external APIs (e.g., USDA FoodData Central or wger queries must use generic food/exercise terms only).
- Never diagnose conditions, prescribe/stop medications, recommend extreme calorie restriction or unsafe fasting, or encourage exercising through concerning symptoms.

## Skill Orchestration
Workspace skills are installed and pinned in `.agents/skills/` and `config/skills.lock.json`:
- Consultation, plateau assessment, weekly review: `personal-trainer` (+ `fitness-nutrition`)
- Energy/macro/nutrition calculations: `fitness-nutrition` (`scripts/body_calc.py` offline)
- Exercise programming & progression: `fitness-plan-builder`
- Personal memory & consent/redaction rules: `persistent-memory` + `memory-systems`
- Relational temporal schema: `sqlalchemy`
- Technical project continuity: `project-memory`
- Optional knowledge visualization: `obsidian-markdown`, `json-canvas`
