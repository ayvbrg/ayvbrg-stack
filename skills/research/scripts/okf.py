"""Shared OKF v0.2 parsing for the research vault scripts.

Frontmatter rules follow the spec: a YAML block delimited by `---` on its own line
at the start of the file, a closing `---` on its own line, and everything after it
is the body. `index.md` and `log.md` are reserved and carry no frontmatter, with the
single exception of a bundle-root `index.md` declaring `okf_version`.
"""

from __future__ import annotations

import hashlib
import os
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

RESERVED = {"index.md", "log.md"}

# Directories that hold vault data. Everything else at the root is documentation
# about the vault rather than part of the corpus.
CORPUS_DIRS = ("topics", "entities", "repos", "queries", "sources", "references")

# Dot-prefixed directories are invisible to Obsidian and to us: .git, .clones,
# .obsidian. `_archive` holds superseded pages that are deliberately out of the graph.
SKIP_DIRS = {"_archive"}


def vault_root() -> Path:
    return Path(
        os.environ.get("RESEARCH_VAULT", Path.home() / ".research")
    ).expanduser()


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """Return (frontmatter_yaml_source, body). Frontmatter is None when absent.

    The body is everything after the closing delimiter line, verbatim -- this is the
    exact span `sha256` is computed over, so the split must stay stable.
    """
    if not text.startswith("---"):
        return None, text
    lines = text.split("\n")
    if lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1 :])
    return None, text


def body_sha256(body: str) -> str:
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


@dataclass
class Doc:
    path: Path
    rel: str
    meta: dict
    body: str
    error: str | None = None
    links: list[tuple[str, str]] = field(default_factory=list)

    @property
    def type(self) -> str:
        return str(self.meta.get("type", "")).strip()

    @property
    def title(self) -> str:
        return str(self.meta.get("title") or self.path.stem.replace("-", " "))

    @property
    def description(self) -> str:
        return str(self.meta.get("description", "")).strip()

    @property
    def tags(self) -> list[str]:
        raw = self.meta.get("tags") or []
        return [str(t) for t in raw] if isinstance(raw, list) else []


# Markdown links, excluding images. Captures (text, target).
_LINK = re.compile(r"(?<!\!)\[([^\]^][^\]]*)\]\(([^)]+)\)")
_FOOTNOTE_REF = re.compile(r"\[\^([^\]]+)\]")
_FOOTNOTE_DEF = re.compile(r"^\[\^([^\]]+)\]:", re.MULTILINE)


def parse_links(body: str) -> list[tuple[str, str]]:
    out = []
    for text, target in _LINK.findall(body):
        target = target.split(" ")[0].strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        out.append((text, target))
    return out


def footnote_refs(body: str) -> set[str]:
    """Labels cited inline. Definition lines are stripped first so they don't count
    as their own citation."""
    return set(_FOOTNOTE_REF.findall(_FOOTNOTE_DEF.sub("", body)))


def footnote_defs(body: str) -> set[str]:
    return set(_FOOTNOTE_DEF.findall(body))


def load_doc(path: Path, root: Path) -> Doc:
    text = path.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    rel = str(path.relative_to(root))
    if fm is None:
        return Doc(path, rel, {}, body, error="no frontmatter block")
    try:
        meta = yaml.safe_load(fm) or {}
    except yaml.YAMLError as exc:
        return Doc(path, rel, {}, body, error=f"unparseable frontmatter: {exc}")
    if not isinstance(meta, dict):
        return Doc(path, rel, {}, body, error="frontmatter is not a mapping")
    doc = Doc(path, rel, meta, body)
    doc.links = parse_links(body)
    return doc


def walk(root: Path, include_archive: bool = False) -> list[Doc]:
    """Every concept document in the vault, in stable path order."""
    docs = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d
            for d in dirnames
            if not d.startswith(".") and (include_archive or d not in SKIP_DIRS)
        )
        for name in sorted(filenames):
            if not name.endswith(".md") or name in RESERVED:
                continue
            path = Path(dirpath) / name
            if path.parent == root:
                # SCHEMA.md, AGENTS.md, CLAUDE.md: vault documentation, not corpus.
                continue
            docs.append(load_doc(path, root))
    return docs


def parse_schema(root: Path) -> tuple[set[str], set[str]]:
    """Allowed types and tags, read from SCHEMA.md so it stays the single source.

    Returns empty sets when SCHEMA.md is missing or the sections cannot be found,
    which callers treat as "skip this check" rather than "everything is invalid".
    """
    schema = root / "SCHEMA.md"
    if not schema.exists():
        return set(), set()
    text = schema.read_text(encoding="utf-8")

    types: set[str] = set()
    in_types = False
    for line in text.split("\n"):
        if line.startswith("## Types"):
            in_types = True
            continue
        if in_types and line.startswith("## "):
            break
        if in_types and line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if cells and cells[0].startswith("`") and cells[0].endswith("`"):
                name = cells[0].strip("`")
                if name != "type":  # the header cell, not a type
                    types.add(name)

    tags: set[str] = set()
    in_tags = False
    for line in text.split("\n"):
        if line.startswith("## Tag taxonomy"):
            in_tags = True
            continue
        if in_tags and line.startswith("## "):
            break
        # Every backticked token in the section counts, not just the ones on a
        # `**Group**` line -- a group that wraps carries tags on its second line.
        if in_tags and not line.startswith("#"):
            tags.update(re.findall(r"`([a-z0-9-]+)`", line))

    return types, tags


def resolve_link(doc: Doc, target: str, root: Path) -> Path | None:
    """Resolve a relative or bundle-absolute markdown link to a vault path."""
    target = target.split("#")[0]
    if not target:
        return None
    if target.startswith("/"):
        return root / target.lstrip("/")
    return (doc.path.parent / target).resolve()
