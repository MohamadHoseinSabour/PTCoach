#!/usr/bin/env python3
"""Archive older DECISIONS.md / CHANGELOG.md entries. Standard library only.

Keeps the newest 20 entries in each log file and moves older entries,
grouped by month, to archive/YYYY-MM.md. Nothing is deleted.

Usage:
    python3 pm_archive.py /path/to/my-project
"""
import re
import sys
from pathlib import Path

KEEP = 20
DATE_RE = re.compile(r"(\d{4}-\d{2})-\d{2}")


def split_blocks(lines: list[str]) -> tuple[list[str], list[list[str]]]:
    header: list[str] = []
    blocks: list[list[str]] = []
    current: list[str] | None = None
    for line in lines:
        if line.startswith("## "):
            if current is not None:
                blocks.append(current)
            current = [line]
        elif current is None:
            header.append(line)
        else:
            current.append(line)
    if current is not None:
        blocks.append(current)
    return header, blocks


def main() -> int:
    project = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(".").resolve()
    archive_dir = project / "archive"
    archive_dir.mkdir(exist_ok=True)
    moved_total = 0

    for name in ("DECISIONS.md", "CHANGELOG.md"):
        path = project / name
        if not path.exists():
            print(f"Skipped (missing): {name}")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        header, blocks = split_blocks(lines)
        if len(blocks) <= KEEP:
            print(f"No archive needed: {name} ({len(blocks)} entries)")
            continue
        kept, moved = blocks[:KEEP], blocks[KEEP:]
        path.write_text("\n".join(header + [line for block in kept for line in block]) + "\n", encoding="utf-8")
        grouped: dict[str, list[list[str]]] = {}
        for block in moved:
            match = DATE_RE.search(block[0]) if block else None
            grouped.setdefault(match.group(1) if match else "unknown", []).append(block)
        for month, month_blocks in grouped.items():
            dest = archive_dir / f"{month}.md"
            if not dest.exists():
                dest.write_text(f"# Archive — {name}\n\n", encoding="utf-8")
            with dest.open("a", encoding="utf-8") as f:
                for block in month_blocks:
                    f.write("\n".join(block) + "\n\n")
        print(f"Archived {len(moved)} entries from {name} (kept {KEEP})")
        moved_total += len(moved)

    print(f"Total archived: {moved_total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
