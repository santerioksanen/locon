#!/usr/bin/env python3
"""trace.py — create new safety traceability entries from templates.

Usage:
    trace.py new stakeholder TITLE

To add a new entity kind: drop its template into safety/stpa/_templates/
and add one line to TYPES below (kind -> template, id prefix, output dir).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

STPA_DIR = Path(__file__).resolve().parent.parent / "safety" / "stpa"

# kind -> (template file in _templates/, id prefix, output dir under stpa/)
TYPES: dict[str, tuple[str, str, str]] = {
    "stakeholder": ("stakeholder.md", "S", "stakeholders"),
}


def next_id(out_dir: Path, prefix: str) -> str:
    """Return the first free 1-indexed id (PREFIX-01, PREFIX-02, ...) for out_dir."""
    pattern = re.compile(rf"{re.escape(prefix)}-(\d+)\.md")
    used = {
        int(match.group(1))
        for match in map(pattern.fullmatch, (p.name for p in out_dir.glob(f"{prefix}-*.md")))
        if match
    }
    n = 1
    while n in used:
        n += 1
    return f"{prefix}-{n:02d}"


def new(kind: str, title: str) -> Path:
    """Create a new entry of the given kind from its template and return its path."""
    if kind not in TYPES:
        sys.exit(f"unknown kind {kind!r}; known kinds: {', '.join(sorted(TYPES))}")
    template_file, prefix, out_dir_name = TYPES[kind]

    out_dir = STPA_DIR / out_dir_name
    out_dir.mkdir(parents=True, exist_ok=True)

    template = (STPA_DIR / "_templates" / template_file).read_text(encoding="utf-8")
    entry_id = next_id(out_dir, prefix)
    content = template.replace("{{id}}", entry_id).replace("{{title}}", title)

    path = out_dir / f"{entry_id}.md"
    path.write_text(content, encoding="utf-8")
    print(path)
    return path


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    new_parser = subparsers.add_parser("new", help="create a new entry from a template")
    new_parser.add_argument("kind", choices=sorted(TYPES), help="entity kind")
    new_parser.add_argument("title", help="entry title")

    args = parser.parse_args(argv)
    if args.command == "new":
        new(args.kind, args.title)


if __name__ == "__main__":
    main()