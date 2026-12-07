<div align="center">

# 🏋️ PTCoach — Personal Training Coach

**Local-First, Evidence-Based Personal Health, Fitness & Nutrition Intelligence System**

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLAlchemy 2.x](https://img.shields.io/badge/SQLAlchemy-2.x-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Temporal_Projection-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Privacy First](https://img.shields.io/badge/Privacy-Local_First_%26_AES--256--GCM-16A34A?style=for-the-badge&logo=letsencrypt&logoColor=white)](./SECURITY.md)
[![CI](https://img.shields.io/badge/CI-Pytest_%2B_Privacy_Checks-2563EB?style=for-the-badge&logo=githubactions&logoColor=white)](./.github/workflows/ci.yml)

*Structured temporal memory · Reproducible nutrition & training versioning · Zero plaintext PHI in Git*

<p>
  <a href="#-what-is-ptcoach">Overview</a> ·
  <a href="#️-system-architecture">Architecture</a> ·
  <a href="#-installed-agent-skills">Skills</a> ·
  <a href="#-repository-structure">Structure</a> ·
  <a href="#-quick-start--verification">Quick Start</a> ·
  <a href="#️-safety--maintenance-policy">Safety</a>
</p>

</div>

---

## ✨ What Is PTCoach?

**PTCoach** is a long-term, agent-operable personal health, nutrition, and strength-coaching platform built so continuity never depends on a single chat window or AI model.

Instead of scattering advice across ephemeral conversations, PTCoach separates **immutable historical records**, **rebuildable relational projections**, **scientific evidence links**, and **technical project memory**—while keeping all personal health data strictly local (and optionally encrypted before remote backup).

| Pillar | How PTCoach Handles It |
| :--- | :--- |
| 🧠 **Cross-Session Continuity** | Multi-layer memory (`CURRENT_CONTEXT.md`, semantic `INDEX.md`, SQLite, and `PROJECT_MEMORY.md`) lets any agent resume from exact state. |
| ⏳ **Temporal Integrity** | Every weight or body metric resolves to the **nutrition, fasting, and workout plan versions active at that exact timestamp**—never retroactively overwritten. |
| 📊 **Evidence-Based Calculations** | Deterministic offline formulas (Mifflin-St Jeor BMR/TDEE, macro targets, US Navy body fat, 1RM) + generic USDA/wger lookups with zero PHI sent externally. |
| 🔒 **Privacy by Design** | `private/` is excluded by `.gitignore`, validated by `scripts/check_privacy.py`, and separated from technical docs and synthetic-only tests. |
| 🌐 **Bilingual Separation** | User coaching runs in natural **Persian (Farsi)** with metric units (`kg`, `cm`, `kcal`); source code, schemas, and docs stay clean **English**. |

---

## 🏗️ System Architecture

PTCoach uses an **event-oriented single source of truth** so derived views and databases can always be audited and rebuilt from scratch:

```mermaid
flowchart LR
    A["Canonical JSONL Events<br/>(private/events/*.jsonl)"] --> C["Projection Engine<br/>(src/database/projection.py)"]
    B["Versioned Plans<br/>(nutrition/ & training/plans/)"] --> C
    C --> D["SQLite Relational Store<br/>(private/database/health.sqlite)"]
    D --> E["Current Context & Profile<br/>(CURRENT_CONTEXT.md / JSON)"]
    D --> F["Local Reports & SVG Charts<br/>(private/reports/)"]
    D --> G["Longitudinal Queries<br/>(src/analytics/queries.py)"]
    A -. "Optional AES-256-GCM" .-> H["Encrypted Backups<br/>(backups/encrypted/)"]
```

### Core Guarantees
- **Append-only history**: Corrections create new records referencing `supersedes_id`; plan updates create versioned snapshots (`effective_from` / `effective_until`).
- **Right to forget**: User-confirmed deletion removes targeted entities from canonical JSONL, logs only the operation metadata, and rebuilds SQLite cleanly.
- **No silent assumptions**: Coaching assessments explicitly track status per domain (`not_started`, `in_progress`, `sufficiently_assessed`, `requires_professional`, etc.).

---

## 🧩 Installed Agent Skills

All workspace skills are audited, installed under [`.agents/skills/`](./.agents/skills/), and pinned by exact commit hash in [`config/skills.lock.json`](./config/skills.lock.json):

| Skill | Role in PTCoach |
| :--- | :--- |
| **`personal-trainer`** | Primary coaching framework, RPE-based progression, plateau investigation, and evidence grading |
| **`fitness-nutrition`** | Offline body/energy math (`body_calc.py`) and generic USDA/wger composition lookups |
| **`fitness-plan-builder`** | Adaptive multi-stage intake interview, exercise selection, and practical tracking adaptation |
| **`persistent-memory`** | Consent-gated personal memory entries, never-store secret filtering, and `forget` pipelines |
| **`memory-systems`** | Layered & temporal memory architecture design |
| **`sqlalchemy`** | SQLAlchemy 2.x typed ORM (`DeclarativeBase`, `Mapped`, foreign-key enforcement) |
| **`project-memory`** | Non-sensitive technical continuity (`PROJECT_MEMORY.md`, `DECISIONS.md`, `TODO.md`, `CHANGELOG.md`) |
| **`obsidian-markdown`** & **`json-canvas`** | Optional local report formatting and visual knowledge graphs |
| **`design-taste-frontend`** | Mobile-first UI system, clean contrast tokens, and browser verification principles for `site/` |

---

## 📁 Repository Structure

```text
PTCoach/
├── AGENTS.md                  # Cross-agent startup, privacy, medical, and README-sync rules
├── README.md                  # Project overview (strictly non-sensitive; kept in sync with changes)
├── PROJECT_MEMORY.md          # Current technical status, stack, and blockers
├── DECISIONS.md               # Architectural decision log (ADR-style)
├── TODO.md                    # Active, blocked, and completed technical tasks
├── CHANGELOG.md               # Chronological technical change history
├── SECURITY.md & PRIVACY.md   # Data governance, encryption, and leak-prevention rules
│
├── config/
│   ├── settings.example.yaml  # Non-sensitive configuration template
│   └── skills.lock.json       # Commit-pinned audit manifest for all installed skills
├── docs/                      # Architecture, temporal data model, memory & coaching protocols
├── schemas/                   # JSON Schemas (event, measurement, nutrition-plan, workout-plan)
├── src/
│   ├── validation/            # Pydantic validation, ISO 8601 & metric normalization, secret scan
│   ├── database/              # SQLAlchemy 2.x temporal models & deterministic SQLite rebuild
│   ├── memory/                # Layer 1/3 memory manager, profile snapshot, forget/redaction
│   ├── analytics/             # Longitudinal trend, rolling average, and protocol-at-date queries
│   ├── reporting/             # Local Markdown dashboard & SVG trend chart generator
│   └── synchronization/       # Client-side AES-256-GCM + Scrypt backup & restore
├── scripts/
│   └── check_privacy.py       # Guards .gitignore rules and scans tracked files for secrets
├── site/                      # Mobile-first static web companion (zero PHI; browser localStorage only)
├── tests/
│   └── test_core.py           # Synthetic-only automated test suite (pytest)
└── .github/workflows/
    ├── ci.yml                 # Automated CI: privacy check, project-memory check, and pytest
    └── pages.yml              # GitHub Pages deployment workflow for site/ (zero private data)
```

> [!IMPORTANT]
> The `private/` directory (personal measurements, event logs, SQLite database, and local reports/charts) is **excluded from Git** via `.gitignore` and never committed in plaintext.

---

## 🚀 Quick Start & Verification

### 1. Run Verification Suite Locally
```bash
# Run synthetic-data unit & integration tests
python -m pytest -v

# Verify project-memory integrity and secret-pattern hygiene
python .agents/skills/project-memory/scripts/pm_check.py .

# Verify .gitignore rules and git-tracked privacy boundaries
python scripts/check_privacy.py
```

### 2. Offline Energy & Body Calculators
```bash
python .agents/skills/fitness-nutrition/scripts/body_calc.py tdee 75 178 28 M 3
python .agents/skills/fitness-nutrition/scripts/body_calc.py macros 2300 cut
```

### 3. Generate Local Private Reports (When `private/` Exists)
```bash
python -c "from pathlib import Path; from src.reporting.dashboard import generate_private_dashboard; generate_private_dashboard(Path('private/database/health.sqlite'), Path('private/reports'))"
```

---

## 🛡️ Safety & Maintenance Policy

- **Non-clinical boundary**: PTCoach is an AI coaching & tracking system—not a physician or registered dietitian. It does not diagnose conditions, alter medications, or recommend unsafe restriction.
- **Documentation sync**: Whenever repository features, modules, schemas, skills, or workflows change, `README.md` is updated alongside `PROJECT_MEMORY.md` and `CHANGELOG.md`—always preserving strict zero-PHI separation.
