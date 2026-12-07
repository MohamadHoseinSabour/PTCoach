#!/usr/bin/env python3
"""Create project memory files from templates. Standard library only.

Usage:
    python3 pm_init.py --project /path/to/my-project
    python3 pm_init.py --project . --force

Existing files are skipped unless --force is given. Nothing is deleted.
"""
import argparse
import shutil
import sys
from pathlib import Path

FILES = ["AGENTS.md", "PROJECT_MEMORY.md", "DECISIONS.md", "TODO.md", "CHANGELOG.md"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Create project memory files from templates.")
    parser.add_argument("--project", default=".", help="Project folder (default: current folder)")
    parser.add_argument("--templates", default=None, help="Templates folder (default: ../references/templates)")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()

    project = Path(args.project).resolve()
    if args.templates:
        templates = Path(args.templates).resolve()
    else:
        templates = Path(__file__).resolve().parent.parent / "references" / "templates"
    if not templates.is_dir():
        print(f"Templates folder not found: {templates}", file=sys.stderr)
        return 2

    project.mkdir(parents=True, exist_ok=True)
    (project / "archive").mkdir(exist_ok=True)

    for name in FILES:
        src = templates / name
        dst = project / name
        if dst.exists() and not args.force:
            print(f"Skipped (exists): {name}")
            continue
        if not src.exists():
            print(f"Missing template: {name}", file=sys.stderr)
            continue
        shutil.copyfile(src, dst)
        print(f"Created: {name}")
    print(f"Project folder: {project}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
