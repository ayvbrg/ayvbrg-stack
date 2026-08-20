#!/usr/bin/env python3
"""Archive an external source into the vault as a conformant Source Capture.

Run: ... | uv run --no-project --with pyyaml capture.py --url URL --title TITLE

Reads the extracted markdown on stdin and writes
`$RESEARCH_VAULT/sources/<kind>/<slug>.md` with `sha256` computed over exactly the
span the vault's other scripts hash. Doing this by hand is where captures go wrong:
the hash silently covers the frontmatter, or a stray trailing newline, and every
later drift check is then meaningless.

Re-capturing the same URL compares hashes and reports the outcome:

  unchanged  the source has not moved; nothing is rewritten
  drifted    the source changed under claims that cite it; the capture is updated,
             `first_captured` is preserved, and the exit code is 3
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

import okf

KINDS = ("web", "papers", "transcripts")


def slugify(value: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return re.sub(r"-{2,}", "-", value)[:80] or "capture"


class _Dumper(yaml.SafeDumper):
    """Repeated values are written out, not aliased. Two identical dates are common
    here, and `&id001`/`*id001` in frontmatter is legal YAML that no human reader and
    no Obsidian properties pane expects."""

    def ignore_aliases(self, data) -> bool:
        return True


def build(meta: dict, body: str) -> str:
    front = yaml.dump(
        meta, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100
    ).rstrip()
    return f"---\n{front}\n---\n{body}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True, help="canonical source URL")
    ap.add_argument("--title", required=True)
    ap.add_argument("--kind", default="web", choices=KINDS)
    ap.add_argument("--slug", help="defaults to a slug of the title")
    ap.add_argument("--description", default="")
    ap.add_argument("--tags", default="", help="comma-separated, must exist in SCHEMA.md")
    ap.add_argument("--author", default="", help="credibility signal (OKF §5.1)")
    ap.add_argument("--actor", default="agent/research", help="generated.by")
    args = ap.parse_args()

    body = sys.stdin.read()
    if not body.strip():
        print("refusing to capture an empty body", file=sys.stderr)
        return 2
    # One leading newline separates frontmatter from content; normalize so the hash
    # does not depend on how the extractor happened to terminate its output.
    body = "\n" + body.strip("\n") + "\n"

    root = okf.vault_root()
    dest = root / "sources" / args.kind / f"{slugify(args.slug or args.title)}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)

    digest = okf.body_sha256(body)
    today = dt.date.today()
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    first_captured = today
    state = "captured"
    if dest.exists():
        prior = okf.load_doc(dest, root)
        first_captured = prior.meta.get("first_captured") or prior.meta.get("retrieved") or today
        if str(prior.meta.get("sha256", "")) == digest:
            print(f"unchanged  {dest.relative_to(root)}  {digest[:12]}")
            return 0
        state = "drifted"
        print(
            f"DRIFTED    {dest.relative_to(root)}  "
            f"{str(prior.meta.get('sha256', ''))[:12]} -> {digest[:12]}",
            file=sys.stderr,
        )

    meta = {
        "type": "Source Capture",
        "title": args.title,
        "source_url": args.url,
        "retrieved": today,
        "first_captured": first_captured,
        "sha256": digest,
        "generated": {"by": args.actor, "at": now},
    }
    if args.description:
        meta["description"] = args.description
    if args.tags:
        meta["tags"] = [t.strip() for t in args.tags.split(",") if t.strip()]
    if args.author:
        meta["author"] = args.author

    dest.write_text(build(meta, body), encoding="utf-8")
    if state == "captured":
        print(f"captured   {dest.relative_to(root)}  {digest[:12]}")
        return 0
    print(
        "the source changed under any claim citing it -- re-read the pages that "
        f"cite {dest.relative_to(root)}",
        file=sys.stderr,
    )
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
