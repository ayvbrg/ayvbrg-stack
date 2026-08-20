# OKF v0.2, the parts this vault uses

The vault's on-disk format is the [Open Knowledge Format
v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md).
This is the working subset. The spec is the authority; read it directly for the
attested-computation family (§10), which the vault does not currently use.

## Conformance is three rules (§11)

1. Every `.md` that is not `index.md` or `log.md` has a parseable YAML frontmatter
   block.
2. Every frontmatter block has a non-empty `type`.
3. `index.md` and `log.md` follow §8 and §9.

That is all that is required. Everything below is optional in the spec and expected
by this vault.

The permissiveness runs the other way too, and it matters: a consumer **must not**
reject a document for a missing optional field, an unknown `type`, an unrecognized
extra key, a broken cross-link, or a missing index. Absence carries meaning — an
unverified page is distinguishable from a verified one — but it is never an error.

## Frontmatter families

### Identity

```yaml
type: Concept                  # REQUIRED. Routes everything.
title: Context compaction      # display name
description: One sentence.     # used by index entries and search previews
resource: https://…            # canonical URI of the thing described, if any
tags: [compaction, context-window]
```

`type` values are not registered anywhere. Pick descriptive ones; this vault's list
lives in `SCHEMA.md`.

### Provenance — `sources` (§5.1)

```yaml
sources:
  - id: hermes-agent                                  # join key for footnotes
    resource: ../repos/nousresearch-hermes-agent.md   # REQUIRED within an entry
    title: Hermes Agent at c9c9bb3
    author: team:nous-research                        # credibility signal
    last_modified: 2026-08-14                         # credibility signal
    usage_count: 5000                                 # credibility signal
usage_window: { from: 2026-06-01, to: 2026-06-30 }    # frames every usage_count
```

`resource` is either something a reader can follow (URL, vault-relative path) or a
scope descriptor it cannot (`all queries in project X`).

OKF stores credibility *signals*, not a credibility *score* — a score is subjective,
does not port between readers, and goes stale. Trust is inferred at read time.

Lineage needs no dedicated field. When `resource` points at another vault page, the
derivation edge is already in the graph, and a reader can recurse into that page's
own `sources`.

Per-claim attribution is a footnote keyed to `sources[].id`:

```markdown
The compressor archives the previous projection.[^hermes-agent]

[^hermes-agent]: Hermes Agent at c9c9bb3
```

Keyed rather than positional, because agents rewrite these documents and `sources[0]`
misattributes silently the moment the list is reordered.

### Trust — `generated` and `verified` (§5.2)

```yaml
generated: { by: claude-opus-5/research, at: 2026-08-20T14:30:00Z }
verified:
  - { by: human:ayushman, at: 2026-08-21T09:00:00Z }
  - { by: process:freshness-sweep, at: 2026-08-22T02:00:00Z }
```

`generated.by` is required within `generated`. `generated.at` marks the last
*meaningful content change* — not a touch.

They are deliberately separate: who wrote a page need not be who confirmed it.
Content can change without re-confirmation, and facts can be re-confirmed without
regeneration.

A single verifier may be a bare mapping; consumers must read it as a one-element
list.

### Trust tiers (§5.3)

Derived, never stored:

| `verified`                        | Tier              |
|-----------------------------------|-------------------|
| absent                            | unverified        |
| present, no `human:` actor        | machine-confirmed |
| any `human:` actor                | human-reviewed    |

This is why the `human:` prefix is reserved for the human. Signing your own work
with it is the one frontmatter lie that corrupts the whole trust model.

### Actors (§7)

- `human:<id>` — a person
- `<producer>/<version>` — an agent or tool, e.g. `claude-opus-5/research`
- `process:<id>` — automation, e.g. `process:freshness-sweep`

### Lifecycle (§5.4, §5.5)

```yaml
status: stable         # draft | stable | deprecated. Absent means stable.
stale_after: 2026-11-20
```

`stale_after` is an absolute date, not a relative TTL, so staleness is a plain date
comparison with no reference to when the page was read.

### Extensions (§4.1)

Any additional key is permitted, and consumers must preserve unknown keys when
round-tripping. This vault adds `created`, `confidence`, `contested`, `contradicts`,
and `pin`. See `SCHEMA.md`.

## Body (§4.2)

Standard markdown. Favor structure — headings, lists, tables, fenced code — over
freeform prose; it helps both human reading and agent retrieval.

No section is required. `# Schema` and `# Examples` carry conventional meaning.

## Links (§6.1)

Standard markdown links, in either the bundle-absolute form (`/topics/x.md`) or the
relative form (`../topics/x.md`). **This vault uses the relative form**, because it
is the one both OKF consumers and Obsidian resolve identically.

A link asserts a relationship; its kind lives in the surrounding prose, not in the
link. Graph consumers treat every link as a directed untyped edge.

A broken link is not malformed — it may be knowledge not written yet.

## index.md (§8)

No frontmatter, except a bundle-root `index.md`, which may carry `okf_version`.
Sections group entries; each entry is a link plus the target's own `description`:

```markdown
# Concepts

* [Title](topics/slug.md) - the description from that page's frontmatter
```

Generated by `reindex.py`.

## log.md (§9)

Date-grouped, newest first, ISO dates. The leading bold word is convention:

```markdown
# Vault Log

## 2026-08-20
* **Update**: Re-pinned [hermes-agent](repos/nousresearch-hermes-agent.md) to c9c9bb3.
* **Creation**: Established [context compaction](topics/context-compaction.md).
```

## What v0.2 changed from v0.1 (§13)

Two breaking changes worth knowing when reading older bundles:

- `timestamp` is superseded by `generated.at`.
- A body `# Citations` list is superseded by frontmatter `sources`.

A v0.1 document is still consumable; fall back to `timestamp` when `generated` is
absent.
