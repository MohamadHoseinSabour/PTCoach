# TODO

## In progress
- Monitor Week 1 calibration of 3-day Full Body program and transition to 3-meal portion-based nutrition plan.

## Blocked
- Remote synchronization of personal health records (user declined encryption; `AGENTS.md`/`SECURITY.md` prohibit plaintext health records on GitHub, so personal data stays strictly local in `private/`).

## Todo
- Record morning fasted waist circumference when user measures it.
- Log Week 1 gym calibration weights/RPE and review weight/energy/dizziness trend in 2–3 weeks.
- Keep `README.md` synchronized with any future technical, architectural, skill, or workflow changes (zero PHI).

## Done
- Inspect workspace, verify `PTCoach` is Private on GitHub, and push non-sensitive infrastructure.
- Audit, install, and verify all required agent skills in `.agents/skills/` and `config/skills.lock.json`.
- Implement schemas, SQLAlchemy 2.x temporal models, projection rebuild, memory manager, longitudinal queries, AES-256-GCM crypto, local SVG/Markdown dashboard generator, privacy checks, and synthetic tests.
- Complete Stage 1–4 consultation, plateau/fasting analysis, and Version 1/2 plans locally in `private/`.
- Redesign GitHub `README.md` with badges, Mermaid architecture diagram, and full repo map, and add README sync rule to `AGENTS.md`.
