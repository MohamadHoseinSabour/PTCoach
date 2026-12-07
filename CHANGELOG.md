# Changelog

## 2026-12-07 — Redesign site/ to minimal Obsidian-Dark + Ember-Orange UI
- Redesigned `site/` (`index.html`, `styles.css`, `app.js`) with a minimal `#08080a` dark-mode aesthetic, `#f97316` ember-orange radial fasting ring & subtle ambient glow, glass bottom dock, and segmented timer hub.
- Removed all inline exercise images from `site/assets/exercises/` and linked every exercise directly to its verified `WeightTraining.Guide` tutorial page and YouTube form search.
- Updated `tests/test_core.py`, `PROJECT_MEMORY.md`, and `README.md`.

## 2026-12-07 — Add mobile-first web companion and audit design-taste-frontend skill
- Audited and installed `design-taste-frontend` (`leonxlnx/taste-skill`) into `.agents/skills/design-taste-frontend/` and pinned its commit in `config/skills.lock.json`.
- Built mobile-first RTL web companion under `site/` (`index.html`, `styles.css`, `app.js`) with section shortcuts, scroll-to-top, rest & 16:8 fasting timers, browser `localStorage` persistence, and 12 locally bundled Wikimedia Commons exercise illustrations + YouTube tutorial links (strictly zero PHI).
- Added `.github/workflows/pages.yml`, updated `README.md`, `PROJECT_MEMORY.md`, `DECISIONS.md`, and added asset verification test in `tests/test_core.py`.

## 2026-12-07 — Adapt nutrition plan to accessible everyday staples (np-v4)
- Updated local nutrition plan to `np-v4` (preserving `np-v1`..`np-v3`) using accessible household staples and stricter weekly calorie-leak controls, and regenerated `private/reports/` (gitignored).

## 2026-12-07 — Adapt fasting and nutrition plans to structured 16:8 (fp-v3, np-v3)
- Updated local fasting protocol to `fp-v3` and nutrition plan to `np-v3` (preserving `fp-v1`/`fp-v2` and `np-v1`/`np-v2` history) and regenerated local reports in `private/reports/` (gitignored).

## 2026-12-07 — Audit plans and upgrade workout plan to solo-safe v2
- Audited nutrition, workout, and tracking workflow; preserved `wp-v1` and upgraded local workout plan to `wp-v2` (solo-safe machines/dumbbells/cables without barbell bench press or deadlifts).
- Added local Persian quick-reference sheet under `private/reports/current-plan-fa.md` (gitignored).

## 2026-12-07 — Revise nutrition plan to v2 preserving v1 history
- Refined plateau hypothesis and versioned the local nutrition plan to v2 (`private/nutrition/plans/np-v2.json`, preserving v1) without modifying non-sensitive repository boundaries.

## 2026-12-07 — Add local reporting dashboard and complete Phase 5 v1 planning
- Added `src/reporting/dashboard.py` to generate local Markdown dashboards and SVG trend charts strictly from observed records.
- Added synthetic test coverage for local dashboard and SVG chart generation (`tests/test_core.py`).
- Completed consultation intake and generated Version 1 nutrition, fasting, and 3-day training plans locally in `private/`.

## 2026-12-07 — Complete Stage 3 consultation intake and assessment tracking
- Persisted Stage 3 intake records, goal entry, and completed assessment checklist statuses locally in `private/` (gitignored).
- Pushed non-sensitive infrastructure commits to verified private GitHub remote (`origin/main`).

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
