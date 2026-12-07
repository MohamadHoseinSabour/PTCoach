---
name: project-memory
description: Use when starting, continuing, or handing over a software project, when project memory files exist in the project folder, or when the user asks to remember, continue, or record a decision, task, or change. Keeps project context in markdown files inside the project folder so a new chat or a different agent can continue without relying on chat history. Use for software projects, not for personal notes, and never for secrets or credentials.
---

# Project Memory

Chat history is not memory. The markdown files in the project folder are the source of truth.

## Files

In the project root:

- `AGENTS.md` — short pointer: this project uses this skill, plus safety rules.
- `PROJECT_MEMORY.md` — current purpose, status, stack, architecture, preferences, blockers.
- `DECISIONS.md` — important decisions, newest first. Each entry: date, decision, reason, alternatives, consequences.
- `TODO.md` — current tasks, with status: todo, in progress, blocked, done.
- `CHANGELOG.md` — completed changes, newest first.
- `archive/` — old log entries moved out of `DECISIONS.md` and `CHANGELOG.md`.

If these files do not exist yet, create them from `references/templates/` (or run `scripts/pm_init.py`). Never invent missing facts. Mark uncertain items `Needs confirmation` and ask the user.

Full rules, templates, and examples are in `references/rules.md` and `references/examples.md`. Read those files when you need detail; this file is the workflow only.

## Workflow

### 1. Session start — always, before other work

1. Read, in order: `PROJECT_MEMORY.md`, `DECISIONS.md`, `TODO.md`, `CHANGELOG.md`.
   Or run: `python3 scripts/pm_status.py` from the skill folder, with the project folder as its argument, and read its output.
2. Check the project folder structure, relevant code, config, and docs.
3. Do not guess about the project before reading. After reading, confirm in your own words: purpose, current status, stack, done work, in-progress work, remaining work, important decisions, known issues and blockers.

### 2. During the session — update immediately

After an important action finishes and is verified, update the matching file right away. Do not wait until the end of the session. Do not record every chat message or small action — only what the next session needs to continue correctly.

- Purpose, scope, requirement, stack, architecture, folder structure, API, database, service, environment, or preference changes → `PROJECT_MEMORY.md`
- An important technical or product decision, or a change to an old decision → `DECISIONS.md`
- A new, started, completed, or blocked task, or a priority or scope change → `TODO.md`
- A finished feature, bug fix, behaviour change, removal, deployment, or release → `CHANGELOG.md`
- A workflow or project-wide rule change → `AGENTS.md`

Add new `DECISIONS.md` and `CHANGELOG.md` entries directly under the file header, newest first, using the template format.

### 3. Session end — review, then summarise

1. Run `scripts/pm_check.py` for the project. Fix what it reports, or tell the user what is still open.
2. If `DECISIONS.md` or `CHANGELOG.md` is over 200 lines, run `scripts/pm_archive.py` for the project. It keeps the newest entries and moves older entries to `archive/`. It never deletes.
3. Re-read the updated files and check they match the real project: completed work, changed requirements, decisions, blockers, remaining tasks, next action.
4. Give the user a short summary: Completed, Changed, Decisions, Remaining, Next step, Memory files updated.

## Safety and quality rules

- Never write secrets, passwords, API keys, tokens, or credentials in any memory file. The check script reports the file and line number only, never the value.
- Never mark a task completed until it is verified.
- Never delete existing memory without a reason. If an old record is superseded, mark it `Superseded` or `Deprecated`, do not erase it.
- If code, config, and memory disagree, tell the user.
- Keep `PROJECT_MEMORY.md` short: a summary of at most 10 lines at the top. Move old detail to `archive/`, do not let the file grow without limit.
- This skill is project memory only. It does not replace a personal memory system, and it does not store user-level preferences or secrets.

## Scripts

All scripts use Python 3 standard library only. No install, no server, no API key.

- `scripts/pm_init.py --project <dir>` — create the 5 memory files from templates. Skips files that already exist.
- `scripts/pm_status.py <project-dir>` — print a short project summary.
- `scripts/pm_check.py <project-dir>` — check files exist, sizes, and secret patterns. Exit 0 = pass, 1 = issues found.
- `scripts/pm_archive.py <project-dir>` — move older log entries to `archive/`. Never deletes.
