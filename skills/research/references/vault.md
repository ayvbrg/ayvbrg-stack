# Filing into the vault

Where a page goes, what it carries, and when to write one at all. The vault's own
`SCHEMA.md` is authoritative; this is the operating guidance behind it.

## Where it goes

| Content                                          | Directory   | `type`           |
|--------------------------------------------------|-------------|------------------|
| A mechanism, pattern, or idea explained          | `topics/`   | `Concept`        |
| Two or more things set side by side with a verdict | `topics/` | `Comparison`     |
| An org, person, product, or model                | `entities/` | `Entity`         |
| A repository read under a pinned commit          | `repos/`    | `Repository`     |
| An expensive answer worth not re-deriving        | `queries/`  | `Query`          |
| Archived external material                       | `sources/`  | `Source Capture` |

Filenames are lowercase, hyphenated, no dates unless the date is the point
(`studio-chat-rebilling-incident-2026-08-18.md` earns its date; `compaction-notes-2026-08.md`
does not — that one wants a `stale_after`).

`repos/` filenames are `<owner>-<repo>.md`, lowercased. Two repos with the same name
from different owners is common and the owner prefix is what keeps them apart.

## Whether to write one at all

- **Create** when something appears in two or more sources, or is central to one.
- **Edit** an existing page when a source touches something already covered. A new
  page that should have been an edit is a permanent fork of the truth.
- **Do not create** for a passing mention, or a detail with no second reader.
- **Split** past roughly 200 lines into sub-topics that link to each other.
- **Archive** when fully superseded.

Search before creating. Always. `grep -ril "<term>" "$RESEARCH_VAULT"` plus a read of
the directory index costs seconds; a duplicate page costs every future reader.

## Page shapes

**Concept** — what it is, how it works, current state of knowledge, open questions,
links to related concepts. Readable in about thirty seconds; detail belongs in a
linked deep-dive.

**Comparison** — what is being compared and why, dimensions as a table, then a
verdict. A comparison without a verdict is a table, and the reader has to redo the
work you already did.

**Entity** — what it is, key facts and dates, relationships to other entities,
sources. Not a company brochure.

**Repository** — see [repo-research.md](repo-research.md). What it is, how it is laid
out, what was read, what was not, and links to every concept derived from it.

**Query** — the question, the answer, and which pages it was synthesized from. File
one only when re-deriving would be painful. A lookup is not a query page.

## Cross-referencing

Every page links to at least two others. This is the difference between a wiki and a
directory of files — an isolated page is invisible no matter how good it is.

When you write a page, also check that the pages it links to link back where the
relationship is genuinely mutual. One-directional links are fine for
specific-to-general; a comparison and the things it compares should point at each
other.

Link with relative markdown links. Obsidian's graph, backlinks, and hover previews
all work on them, and unlike the bundle-absolute form they resolve identically for
non-Obsidian readers.

## Sourced fact versus inference

Line by line. Every load-bearing claim carries a footnote keyed to a `sources[].id`,
and anything without one is your inference — say so in the prose:

> Hermes charges a flat 1,600 tokens per image in its local estimator.[^hermes-agent]
> Nothing in the repository measures actual provider tokenization, so the real
> admission boundary after compaction is unknown — inference, not source.

That second sentence is worth more than a confident guess, and it is the sentence
that tells a future reader what to go find out.

Set `confidence: medium` or `low` when a page rests on a single source, a
fast-moving subject, or provider-internal behavior that was inferred rather than
read. `high` is for claims corroborated across sources. Lint surfaces the low ones
so weak claims do not silently harden into vault fact.

## Contradictions

New information conflicting with what is written is not resolved by overwriting:

1. Compare dates. Newer generally supersedes older.
2. If genuinely contradictory, record both positions with their dates and sources.
3. Mark it: `contested: true`, `contradicts: [other-slug]`.
4. Leave it for the human. Resolving a contradiction by preference is how a vault
   becomes confidently wrong.

## Archiving

```bash
VAULT="${RESEARCH_VAULT:-$HOME/.research}"
mkdir -p "$VAULT/_archive/topics"
git -C "$VAULT" mv topics/old-page.md _archive/topics/old-page.md
```

Keep the original relative path under `_archive/`. Then replace inbound links with
plain text marked `(archived)`, reindex, and log it. Archived pages leave the graph;
they do not leave the history.

## After any change

```bash
uv run --no-project --with pyyaml ~/.agents/skills/research/scripts/reindex.py
uv run --no-project --with pyyaml ~/.agents/skills/research/scripts/lint.py
```

Then append to `log.md` — date heading, one bold-word entry per action, linking every
page touched. Then commit; the vault is a git repository, and a research corpus with
no history cannot answer "when did we learn this".

Report to the user every file created or updated. A single ingest touching 5-15 pages
is normal and is the compounding effect working. Confirm first when it would touch
10 or more existing pages.
