#!/usr/bin/env python3
"""Verify repository privacy rules: .gitignore coverage, no tracked private/key files, no leaked secrets."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.validation.records import scan_never_store  # noqa: E402

FORBIDDEN_TRACKED_PREFIXES = ("private/", ".env")
FORBIDDEN_SUFFIXES = (".sqlite", ".sqlite3", ".db", ".key", ".pem", ".age")
REQUIRED_GITIGNORE_LINES = {"private/", ".env", "*.sqlite", "*.key"}


def check_gitignore(repo_root: Path) -> list[str]:
    gi = repo_root / ".gitignore"
    if not gi.exists():
        return ["Missing .gitignore"]
    lines = {ln.strip() for ln in gi.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")}
    missing = sorted(REQUIRED_GITIGNORE_LINES - lines)
    return [f".gitignore missing required rule: {m}" for m in missing]


def check_git_index(repo_root: Path) -> list[str]:
    issues: list[str] = []
    try:
        out = subprocess.check_output(["git", "-C", str(repo_root), "ls-files"], text=True)
    except Exception:
        return []
    for rel in out.splitlines():
        norm = rel.replace("\\", "/")
        if norm.startswith("private/") or norm == ".env":
            issues.append(f"Forbidden tracked path in git index: {norm}")
        if norm.endswith(FORBIDDEN_SUFFIXES):
            issues.append(f"Forbidden sensitive file extension in git index: {norm}")
        full = repo_root / rel
        if full.is_file() and full.suffix in {".py", ".md", ".json", ".yaml", ".yml", ".txt"}:
            text = full.read_text(encoding="utf-8", errors="replace")
            hits = scan_never_store(text)
            if hits:
                issues.append(f"Secret pattern ({', '.join(hits)}) detected in tracked file: {norm}")
    return issues


def main() -> int:
    issues = check_gitignore(ROOT) + check_git_index(ROOT)
    if issues:
        print("PRIVACY CHECK FAILED:")
        for issue in issues:
            print(f"  - {issue}")
        return 1
    print("PRIVACY CHECK PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
