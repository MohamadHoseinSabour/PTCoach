#!/usr/bin/env python3
"""Check project memory files. Standard library only.

Checks: files exist, size limits, secret-looking patterns.
Secret values are never printed — only file, line number, and pattern name.

Usage:
    python3 pm_check.py /path/to/my-project
Exit: 0 = pass, 1 = issues found.
"""
import re
import sys
from pathlib import Path

FILES = ["AGENTS.md", "PROJECT_MEMORY.md", "DECISIONS.md", "TODO.md", "CHANGELOG.md"]
LIMITS = {"PROJECT_MEMORY.md": 150, "DECISIONS.md": 200, "CHANGELOG.md": 200}
PATTERNS = [
    ("key-value secret", re.compile(r"(?i)\b(password|passwd|api[_-]?key|secret|access[_-]?token)\s*[:=]\s*\S+")),
    ("sk- token", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("AWS key id", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("GitHub token", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("Bearer token", re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{10,}")),
]


def main() -> int:
    project = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(".").resolve()
    issues: list[str] = []

    for name in FILES:
        path = project / name
        if not path.exists():
            issues.append(f"Missing file: {name}")
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        limit = LIMITS.get(name)
        if limit and len(lines) > limit:
            issues.append(f"Too long: {name} has {len(lines)} lines (limit {limit}) — run pm_archive.py or summarise")
        for i, line in enumerate(lines, start=1):
            for label, pattern in PATTERNS:
                if pattern.search(line):
                    issues.append(f"Possible secret: {name}:{i} ({label}) — remove the value, keep only where it is stored")
                    break

    if issues:
        print("CHECK: issues found")
        for issue in issues:
            print(f"  - {issue}")
        return 1
    print("CHECK: pass")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
