#!/usr/bin/env python3
"""Answer "has the ground moved" across the whole research vault.

Run: uv run --no-project --with pyyaml freshness.py [--json]

Three independent signals, because they answer different questions:

  pin.sha     Repository pages, checked with `git ls-remote` against the remote.
              Needs no clone. Answers "did upstream move since I read it".
  sha256      Source Capture pages, recomputed over the stored body. Answers
              "was this immutable capture edited". Detecting that the *live* page
              drifted needs a re-extraction to markdown, which is an agent
              operation, not a script one -- re-capture and compare hashes.
  stale_after A date. Answers "should anyone still trust this without a re-read".

A page can be past stale_after with an unmoved source, or inside it with a source
that moved last night. Both are worth knowing; neither implies the other.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import okf


def remote_head(remote: str, ref: str) -> tuple[str | None, str | None]:
    """Current SHA of `ref` on `remote`, or (None, error)."""
    try:
        proc = subprocess.run(
            ["git", "ls-remote", remote, ref],
            capture_output=True,
            text=True,
            timeout=45,
        )
    except subprocess.TimeoutExpired:
        return None, "ls-remote timed out"
    if proc.returncode != 0:
        return None, (proc.stderr.strip().split("\n")[-1] or "ls-remote failed")
    for line in proc.stdout.split("\n"):
        if line.strip():
            return line.split()[0], None
    return None, f"remote has no ref {ref!r}"


def check_repo(doc: okf.Doc) -> dict:
    pin = doc.meta.get("pin") or {}
    remote, ref, sha = pin.get("remote"), pin.get("ref", "HEAD"), str(pin.get("sha", ""))
    result = {"doc": doc.rel, "title": doc.title, "remote": remote, "ref": ref, "pinned": sha}
    if not remote or not sha:
        result["state"] = "unpinned"
        return result
    head, err = remote_head(remote, ref)
    if err:
        result["state"] = "unreachable"
        result["detail"] = err
        return result
    result["head"] = head
    result["state"] = "current" if head.startswith(sha) or sha.startswith(head) else "moved"
    return result


def check_capture(doc: okf.Doc) -> dict | None:
    recorded = str(doc.meta.get("sha256", "")).strip()
    if not recorded:
        return {"doc": doc.rel, "title": doc.title, "state": "unhashed"}
    actual = okf.body_sha256(doc.body)
    if actual == recorded:
        return None
    return {
        "doc": doc.rel,
        "title": doc.title,
        "state": "edited",
        "recorded": recorded[:12],
        "actual": actual[:12],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    root = okf.vault_root()
    if not root.exists():
        print(f"vault not found: {root}", file=sys.stderr)
        return 2

    docs = okf.walk(root)
    repos = [d for d in docs if d.type == "Repository"]
    captures = [d for d in docs if d.type == "Source Capture"]

    with ThreadPoolExecutor(max_workers=8) as pool:
        repo_results = list(pool.map(check_repo, repos))

    capture_results = [r for r in (check_capture(d) for d in captures) if r]

    today = dt.date.today()
    stale = []
    for doc in docs:
        after = doc.meta.get("stale_after")
        if isinstance(after, dt.date) and today >= after:
            stale.append(
                {"doc": doc.rel, "title": doc.title, "stale_after": after.isoformat(),
                 "days": (today - after).days}
            )

    if args.json:
        print(json.dumps(
            {"repos": repo_results, "captures": capture_results, "stale": stale},
            indent=2,
        ))
        return 0

    moved = [r for r in repo_results if r["state"] == "moved"]
    problem = [r for r in repo_results if r["state"] in ("unreachable", "unpinned")]
    current = [r for r in repo_results if r["state"] == "current"]

    if moved:
        print(f"\nMOVED ({len(moved)}) -- upstream advanced past the pin")
        for r in moved:
            print(f"  {r['title']}: {r['pinned'][:12]} -> {r['head'][:12]} ({r['ref']})")
            print(f"    {r['doc']}")
    if problem:
        print(f"\nUNCHECKABLE ({len(problem)})")
        for r in problem:
            print(f"  {r['title']}: {r['state']} {r.get('detail', '')}".rstrip())
            print(f"    {r['doc']}")
    if capture_results:
        print(f"\nCAPTURE DRIFT ({len(capture_results)}) -- immutable sources edited in place")
        for r in capture_results:
            detail = (
                f"{r['recorded']} -> {r['actual']}" if r["state"] == "edited" else r["state"]
            )
            print(f"  {r['title']}: {detail}")
            print(f"    {r['doc']}")
    if stale:
        print(f"\nPAST stale_after ({len(stale)})")
        for r in sorted(stale, key=lambda x: -x["days"]):
            print(f"  {r['title']}: {r['days']}d past {r['stale_after']}")
            print(f"    {r['doc']}")

    print(
        f"\n{len(current)}/{len(repo_results)} pins current | "
        f"{len(captures) - len(capture_results)}/{len(captures)} captures intact | "
        f"{len(stale)} page(s) past stale_after"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
