#!/usr/bin/env python3
"""Regenerate every index.md in the research vault from document frontmatter.

Run: uv run --no-project --with pyyaml reindex.py [--check]

Index files are generated, never hand-maintained: "every page appears in the index"
should be a command, not a discipline problem. --check exits non-zero when an index
is out of date without writing, for use as a gate.
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
from collections import defaultdict
from pathlib import Path

import okf

# Section ordering within a directory index; unknown types sort after these.
TYPE_ORDER = [
    "Concept",
    "Comparison",
    "Entity",
    "Repository",
    "Query",
    "Reference",
    "Source Capture",
]

DIR_BLURB = {
    "topics": "Concepts, mechanisms, and comparisons. The synthesis layer.",
    "entities": "Organizations, people, products, and models.",
    "repos": "Repositories under study, each pinned to a commit.",
    "queries": "Filed answers worth not re-deriving.",
    "sources": "Archived external material, content-hashed at capture.",
    "sources/web": "Captured web pages.",
    "sources/papers": "Captured papers.",
    "sources/transcripts": "Captured talks, interviews, and meetings.",
    "references": "External reference material mirrored in whole (OKF §6.3).",
}


def section_key(type_name: str) -> tuple[int, str]:
    if type_name in TYPE_ORDER:
        return TYPE_ORDER.index(type_name), type_name
    return len(TYPE_ORDER), type_name


def entry_line(doc: okf.Doc, base: Path) -> str:
    href = os.path.relpath(doc.path, base)
    desc = doc.description
    return f"* [{doc.title}]({href})" + (f" - {desc}" if desc else "")


def render_dir_index(
    rel_dir: str, docs: list[okf.Doc], subdirs: list[str], base: Path
) -> str:
    heading = rel_dir.split("/")[-1].replace("-", " ").title() if rel_dir else "Index"
    out = [f"# {heading}", ""]
    blurb = DIR_BLURB.get(rel_dir)
    if blurb:
        out += [f"> {blurb}", ""]

    if subdirs:
        out += ["# Subdirectories", ""]
        for sub in sorted(subdirs):
            sub_blurb = DIR_BLURB.get(f"{rel_dir}/{sub}" if rel_dir else sub, "")
            line = f"* [{sub}]({sub}/)"
            out.append(line + (f" - {sub_blurb}" if sub_blurb else ""))
        out.append("")

    by_type: dict[str, list[okf.Doc]] = defaultdict(list)
    for doc in docs:
        by_type[doc.type or "Untyped"].append(doc)

    for type_name in sorted(by_type, key=section_key):
        out += [f"# {type_name}", ""]
        for doc in sorted(by_type[type_name], key=lambda d: d.title.lower()):
            out.append(entry_line(doc, base))
        out.append("")

    if not docs and not subdirs:
        out += ["*Empty.*", ""]

    return "\n".join(out).rstrip() + "\n"


def render_root_index(root: Path, all_docs: list[okf.Doc], top_dirs: list[str]) -> str:
    today = dt.date.today().isoformat()
    counts: dict[str, int] = defaultdict(int)
    for doc in all_docs:
        counts[doc.rel.split(os.sep)[0]] += 1

    out = [
        "---",
        'okf_version: "0.2"',
        "---",
        "",
        "# Research Vault",
        "",
        "> The single home for durable research: repositories read under a pinned SHA,",
        "> captured web pages, papers, and the synthesis built on them.",
        "> Format is OKF v0.2. Read [SCHEMA.md](SCHEMA.md) and [AGENTS.md](AGENTS.md) first.",
        f"> Last generated: {today} | Documents: {len(all_docs)}",
        "",
        "# Sections",
        "",
    ]
    for name in top_dirs:
        blurb = DIR_BLURB.get(name, "")
        n = counts.get(name, 0)
        line = f"* [{name}]({name}/) - {blurb}" if blurb else f"* [{name}]({name}/)"
        out.append(f"{line} ({n})")
    out += [
        "",
        "# Recent",
        "",
        "See [log.md](log.md) for the chronological history.",
        "",
    ]
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--check", action="store_true", help="exit non-zero if stale, write nothing"
    )
    args = ap.parse_args()

    root = okf.vault_root()
    if not root.exists():
        print(f"vault not found: {root}", file=sys.stderr)
        return 2

    all_docs = okf.walk(root)
    by_dir: dict[str, list[okf.Doc]] = defaultdict(list)
    for doc in all_docs:
        by_dir[str(doc.path.parent.relative_to(root))].append(doc)

    # Every directory that exists in the corpus gets an index, even an empty one.
    dirs: set[str] = set()
    for name in okf.CORPUS_DIRS:
        if (root / name).is_dir():
            dirs.add(name)
    for dirpath, dirnames, _ in os.walk(root):
        dirnames[:] = [
            d for d in dirnames if not d.startswith(".") and d not in okf.SKIP_DIRS
        ]
        rel = str(Path(dirpath).relative_to(root))
        if rel != "." and rel.split(os.sep)[0] in okf.CORPUS_DIRS:
            dirs.add(rel)

    stale: list[str] = []

    def emit(path: Path, content: str) -> None:
        existing = path.read_text(encoding="utf-8") if path.exists() else None
        if existing == content:
            return
        stale.append(str(path.relative_to(root)))
        if not args.check:
            path.write_text(content, encoding="utf-8")

    for rel in sorted(dirs):
        d = root / rel
        subdirs = [
            p.name
            for p in d.iterdir()
            if p.is_dir() and not p.name.startswith(".") and p.name not in okf.SKIP_DIRS
        ]
        emit(d / "index.md", render_dir_index(rel, by_dir.get(rel, []), subdirs, d))

    top_dirs = sorted(name for name in okf.CORPUS_DIRS if (root / name).is_dir())
    emit(root / "index.md", render_root_index(root, all_docs, top_dirs))

    if args.check:
        if stale:
            print(f"{len(stale)} index file(s) out of date:")
            for s in stale:
                print(f"  {s}")
            return 1
        print("indexes up to date")
        return 0

    print(f"{len(all_docs)} documents indexed; {len(stale)} index file(s) rewritten")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
