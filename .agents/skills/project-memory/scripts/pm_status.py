#!/usr/bin/env python3
"""Print a short project-memory summary. Standard library only.

Usage:
    python3 pm_status.py /path/to/my-project
    python3 pm_status.py .
"""
import sys
from pathlib import Path


def read_lines(path: Path) -> list[str]:
    try:
        return path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return []


def section(lines: list[str], heading: str) -> list[str]:
    out: list[str] = []
    inside = False
    for line in lines:
        if line.startswith("## "):
            if inside:
                break
            inside = line.strip().lower() == f"## {heading.lower()}"
            continue
        if inside and line.strip():
            out.append(line.strip())
    return out


def first_entry_title(lines: list[str]) -> str:
    for line in lines:
        if line.startswith("## "):
            return line[3:].strip()
    return "(none yet)"


def main() -> int:
    project = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(".").resolve()
    print(f"Project: {project}")

    mem = read_lines(project / "PROJECT_MEMORY.md")
    if not mem:
        print("Missing: PROJECT_MEMORY.md")
    else:
        print("\nSummary:")
        for line in section(mem, "Summary") or mem[:10]:
            print(f"  {line}")
        blockers = section(mem, "Known issues and blockers")
        if blockers:
            print("\nBlockers:")
            for line in blockers:
                print(f"  {line}")

    todo = read_lines(project / "TODO.md")
    if not todo:
        print("\nMissing: TODO.md")
    else:
        for heading in ("In progress", "Blocked", "Todo"):
            items = section(todo, heading)
            if items:
                print(f"\n{heading}:")
                for line in items[:10]:
                    print(f"  {line}")

    for name in ("DECISIONS.md", "CHANGELOG.md"):
        lines = read_lines(project / name)
        if not lines:
            print(f"\nMissing: {name}")
        else:
            print(f"\nLatest {name}: {first_entry_title(lines)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
