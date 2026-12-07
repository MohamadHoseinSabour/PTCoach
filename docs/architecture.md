# System Architecture

## Single Source of Truth
1. **Canonical Event Store** (`private/events/*.jsonl`): Append-only JSONL records with unique `event_id`, ISO 8601 `observed_at` and `recorded_at` timestamps, `schema_version`, `source`, `verification_status`, `confidence`, and `supersedes_id` for auditable corrections.
2. **Versioned Plans** (`private/nutrition/plans/`, `private/training/plans/`): Immutable plan versions (`effective_from`, `effective_until`, `replaces_version_id`, `change_reason`, `evidence_ids`).
3. **SQLite Relational Projection** (`private/database/health.sqlite`): Rebuilt deterministically from canonical records via `src/database/projection.py`. Never treated as an independent source of truth.
4. **Derived Views**: `private/profile/current-profile.json`, `private/memory/CURRENT_CONTEXT.md`, and Markdown reports.

## Temporal Integrity
Every observation or measurement (`observed_at`) resolves to the active `NutritionPlanVersion`, `FastingProtocol`, and `WorkoutPlanVersion` at `observed_at` (`effective_from <= observed_at` and `(effective_until is None or observed_at < effective_until)`), preventing retroactive misattribution to current plans.
