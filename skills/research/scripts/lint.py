#!/usr/bin/env python3
"""Health-check the research vault: OKF conformance, link graph, and hygiene.

Run: uv run --no-project --with pyyaml lint.py [--quiet]

Exits non-zero when any error-severity finding exists. Warnings and notes never
fail the run -- a vault with a broken link is broken; a vault with a short page is
just a vault.
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path

import okf

ERROR, WARN, NOTE = "error", "warn", "note"
SEVERITY_ORDER = [ERROR, WARN, NOTE]

REQUIRED_BY_TYPE = {
    "Repository": ["pin"],
    "Source Capture": ["source_url", "retrieved", "sha256"],
}


class Report:
    def __init__(self) -> None:
        self.findings: list[tuple[str, str, str, str]] = []

    def add(self, severity: str, check: str, where: str, message: str) -> None:
        self.findings.append((severity, check, where, message))

    def counts(self) -> dict[str, int]:
        out = defaultdict(int)
        for severity, *_ in self.findings:
            out[severity] += 1
        return out


def check_conformance(docs: list[okf.Doc], types: set[str], report: Report) -> None:
    for doc in docs:
        if doc.error:
            report.add(ERROR, "conformance", doc.rel, doc.error)
            continue
        if not doc.type:
            report.add(ERROR, "conformance", doc.rel, "frontmatter has no `type`")
        elif types and doc.type not in types:
            report.add(
                WARN,
                "type",
                doc.rel,
                f"type {doc.type!r} is not in the SCHEMA.md table",
            )
        if not doc.meta.get("title"):
            report.add(WARN, "frontmatter", doc.rel, "no `title`")
        if not doc.description:
            report.add(
                WARN,
                "frontmatter",
                doc.rel,
                "no `description`; index entries will be bare",
            )
        generated = doc.meta.get("generated")
        if not isinstance(generated, dict) or not generated.get("by"):
            report.add(WARN, "frontmatter", doc.rel, "no `generated.by` actor")
        for field in REQUIRED_BY_TYPE.get(doc.type, []):
            if not doc.meta.get(field):
                report.add(
                    ERROR, "frontmatter", doc.rel, f"type {doc.type} requires `{field}`"
                )


def check_tags(docs: list[okf.Doc], tags: set[str], report: Report) -> None:
    if not tags:
        return
    for doc in docs:
        for tag in doc.tags:
            if tag not in tags:
                report.add(WARN, "tags", doc.rel, f"tag {tag!r} is not in the taxonomy")


def check_pins(docs: list[okf.Doc], report: Report) -> None:
    for doc in docs:
        if doc.type != "Repository":
            continue
        pin = doc.meta.get("pin")
        if not isinstance(pin, dict):
            report.add(ERROR, "pin", doc.rel, "`pin` is not a mapping")
            continue
        for field in ("remote", "ref", "sha"):
            if not pin.get(field):
                report.add(ERROR, "pin", doc.rel, f"`pin.{field}` is missing")
        sha = str(pin.get("sha", ""))
        if sha and (
            len(sha) < 7 or not all(c in "0123456789abcdef" for c in sha.lower())
        ):
            report.add(
                ERROR, "pin", doc.rel, f"`pin.sha` is not a commit hash: {sha!r}"
            )


def check_captures(docs: list[okf.Doc], report: Report) -> None:
    for doc in docs:
        if doc.type != "Source Capture":
            continue
        recorded = str(doc.meta.get("sha256", "")).strip()
        if not recorded:
            continue
        actual = okf.body_sha256(doc.body)
        if actual != recorded:
            report.add(
                ERROR,
                "capture-drift",
                doc.rel,
                f"body sha256 {actual[:12]} does not match recorded {recorded[:12]}; "
                "captures are immutable, so this was edited in place",
            )


def is_scope_descriptor(resource: str) -> bool:
    """OKF §5.1 lets a `sources[].resource` be a population or scope descriptor the
    consumer cannot follow, such as "all queries in project X". Those are not paths
    and must not be reported as broken links."""
    if resource.startswith(("./", "../", "/")):
        return False
    return " " in resource or not resource.endswith(".md")


def source_edges(doc: okf.Doc) -> list[tuple[str, str]]:
    """`sources[].resource` values that name another vault page.

    OKF §5.1: when a resource points at another concept, the derivation edge is
    already in the bundle graph. It counts as a link even though it lives in
    frontmatter rather than the body.
    """
    out = []
    for entry in doc.meta.get("sources") or []:
        if not isinstance(entry, dict):
            continue
        resource = str(entry.get("resource", ""))
        if not resource or resource.startswith(("http://", "https://")):
            continue
        if is_scope_descriptor(resource):
            continue
        out.append((str(entry.get("id") or entry.get("title") or resource), resource))
    return out


# A Repository or Source Capture page is a leaf: its value is being cited, not
# citing. Requiring outbound links from one manufactures busywork links.
LEAF_TYPES = ("Source Capture", "Reference", "Repository")


def check_links(docs: list[okf.Doc], root: Path, report: Report) -> dict[str, int]:
    by_path = {str(doc.path.resolve()): doc for doc in docs}
    inbound: dict[str, int] = {str(doc.path.resolve()): 0 for doc in docs}

    for doc in docs:
        outbound = 0
        for text, target in doc.links + source_edges(doc):
            resolved = okf.resolve_link(doc, target, root)
            if resolved is None:
                continue
            key = str(resolved)
            if key in by_path:
                inbound[key] += 1
                outbound += 1
                continue
            if resolved.exists():
                # Points at something real that is not a concept: an index, the
                # schema, a script. Legitimate, just not a graph edge.
                continue
            report.add(
                WARN, "broken-link", doc.rel, f"[{text}]({target}) resolves to nothing"
            )
        if doc.type not in LEAF_TYPES and outbound < 2:
            report.add(
                NOTE,
                "cross-reference",
                doc.rel,
                f"{outbound} outbound link(s) into the vault; the floor is 2",
            )

    for doc in docs:
        if doc.type in ("Source Capture", "Reference"):
            continue
        # A draft is explicitly not integrated yet. Reporting it as an orphan every
        # run trains the reader to ignore the check that catches real ones.
        if str(doc.meta.get("status", "")).lower() == "draft":
            continue
        if inbound[str(doc.path.resolve())] == 0:
            report.add(
                WARN, "orphan", doc.rel, "no inbound links; unreachable from the graph"
            )

    return inbound


def check_attribution(docs: list[okf.Doc], report: Report) -> None:
    for doc in docs:
        sources = doc.meta.get("sources") or []
        ids = {str(s.get("id")) for s in sources if isinstance(s, dict) and s.get("id")}
        for entry in sources:
            if isinstance(entry, dict) and not entry.get("resource"):
                report.add(
                    ERROR, "sources", doc.rel, "a `sources` entry has no `resource`"
                )

        refs = okf.footnote_refs(doc.body)
        defs = okf.footnote_defs(doc.body)
        for label in sorted(refs - defs):
            report.add(
                WARN, "footnote", doc.rel, f"[^{label}] is cited but never defined"
            )
        for label in sorted(defs - ids):
            if ids:
                report.add(
                    WARN,
                    "footnote",
                    doc.rel,
                    f"footnote [^{label}] has no matching `sources[].id`",
                )


def check_index_coverage(docs: list[okf.Doc], root: Path, report: Report) -> None:
    for doc in docs:
        index = doc.path.parent / "index.md"
        if not index.exists():
            report.add(
                WARN,
                "index",
                str(doc.path.parent.relative_to(root)),
                "directory has no index.md",
            )
            continue
        if doc.path.name not in index.read_text(encoding="utf-8"):
            report.add(
                WARN,
                "index",
                doc.rel,
                "not listed in its directory index; run reindex.py",
            )


def check_hygiene(docs: list[okf.Doc], report: Report) -> None:
    today = dt.date.today()
    for doc in docs:
        lines = doc.body.count("\n")
        if lines > 200:
            report.add(
                NOTE,
                "page-size",
                doc.rel,
                f"{lines} lines; consider splitting past 200",
            )
        if doc.meta.get("contested"):
            report.add(NOTE, "contested", doc.rel, "holds an unresolved contradiction")
        if str(doc.meta.get("confidence", "")).lower() == "low":
            report.add(
                NOTE, "confidence", doc.rel, "confidence: low; wants corroboration"
            )
        stale_after = doc.meta.get("stale_after")
        if isinstance(stale_after, dt.date) and today >= stale_after:
            report.add(
                NOTE, "stale", doc.rel, f"past stale_after {stale_after.isoformat()}"
            )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--quiet", action="store_true", help="print only errors and warnings"
    )
    args = ap.parse_args()

    root = okf.vault_root()
    if not root.exists():
        print(f"vault not found: {root}", file=sys.stderr)
        return 2

    docs = okf.walk(root)
    types, tags = okf.parse_schema(root)
    report = Report()

    check_conformance(docs, types, report)
    check_tags(docs, tags, report)
    check_pins(docs, report)
    check_captures(docs, report)
    check_links(docs, root, report)
    check_attribution(docs, report)
    check_index_coverage(docs, root, report)
    if not args.quiet:
        check_hygiene(docs, report)

    counts = report.counts()
    shown = [ERROR, WARN] if args.quiet else SEVERITY_ORDER
    for severity in shown:
        group = [f for f in report.findings if f[0] == severity]
        if not group:
            continue
        print(f"\n{severity.upper()} ({len(group)})")
        for _, check, where, message in sorted(group, key=lambda f: (f[1], f[2])):
            print(f"  [{check}] {where}: {message}")

    print(
        f"\n{len(docs)} documents | "
        f"{counts.get(ERROR, 0)} errors, {counts.get(WARN, 0)} warnings, {counts.get(NOTE, 0)} notes"
    )
    return 1 if counts.get(ERROR) else 0


if __name__ == "__main__":
    raise SystemExit(main())
