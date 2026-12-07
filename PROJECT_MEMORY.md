# Project Memory

## Summary
PTCoach (Personal Training Coach) — local-first Personal Health Intelligence System combining evidence-based fitness/nutrition coaching, temporal JSONL event sourcing, SQLAlchemy 2.x SQLite projection, multi-layer persistent memory, and client-side encrypted backup synchronization.
User communication is in Persian (Farsi); technical artifacts are in English.

## Current status
- Phase 0–3: Complete (`MohamadHoseinSabour/PTCoach` verified Private; all 8 assessment categories sufficiently assessed in `private/`).
- Phase 4–5: Active plans `fp-v3`, `np-v4`, and `wp-v2` stored in `private/`; minimal Obsidian-Dark + Ember-Orange mobile-first companion web app (`site/`) built with zero PHI, `localStorage` persistence, quick section shortcuts, scroll-to-top, and verified `WeightTraining.Guide` + YouTube tutorial links (zero inline exercise images).
- Phase 6 (Continuous improvement): Ready for Week 1 gym calibration and 2–3 week review cycle.

## Stack
- Python 3.12.10, SQLite 3.49.1, SQLAlchemy 2.0.54, Pydantic 2.13.3, Cryptography 47.0.0, PyYAML 6.0.3, Pytest 8.4.2.
- Frontend (`site/`): Vanilla mobile-first RTL HTML/CSS/JS with `localStorage`, inspired by `design-taste-frontend` (`taste-skill`), deployable via `.github/workflows/pages.yml`.
- Skills: `.agents/skills/` (10 audited skills pinned in `config/skills.lock.json`).

## Architecture
- Single source of truth: canonical JSONL events + versioned plans -> rebuildable SQLite projection -> derived Markdown/SVG/HTML views (`private/reports/`).
- `site/` contains strictly generic non-PHI templates + browser-only `localStorage`; `private/` stays gitignored.

## Known issues and blockers
- GitHub Pages on a Private repository requires GitHub Pro/Enterprise (or user enabling `Settings -> Pages -> Source: GitHub Actions` if available on their plan), and Pages URLs are publicly reachable unless enterprise access controls apply; therefore zero personal health data is included in `site/`.
- `gh`, `age`, and `gpg` CLIs are not installed in the current Windows environment.
