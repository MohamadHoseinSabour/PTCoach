# Project Agent Instructions

This project uses the `project-memory` skill. The markdown memory files in this folder are the source of truth. Chat history is not memory.

At session start, read `PROJECT_MEMORY.md`, `DECISIONS.md`, `TODO.md`, and `CHANGELOG.md` before other work, or run the skill's `pm_status.py` script and read its output.

After an important verified action, update the matching memory file at once. At session end, run the skill's `pm_check.py`, archive if needed, and give a short summary: Completed, Changed, Decisions, Remaining, Next step, Memory files updated.

Safety rules: never write secrets, passwords, API keys, tokens, or credentials in memory files. Never mark a task completed until verified. Never delete existing memory without a reason; mark superseded records `Superseded`. If code, config, and memory disagree, tell the user.
