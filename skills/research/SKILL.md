---
name: research
description: Investigate a question against primary sources and file the findings in the research vault at ~/.research. Use when the user wants a topic researched, a repository or library understood, docs or API facts gathered, the web or Exa searched for a durable finding, reading legwork delegated, or a past finding looked up, refreshed, or checked for staleness.
---

# Research

All durable research lives in one vault: `~/.research` (override with `RESEARCH_VAULT`).
It is an Obsidian vault in [OKF v0.2](references/okf.md) format, operated as an LLM
wiki — knowledge is compiled once and kept current, not rediscovered per question.

A working repo never keeps its own research notes. It links here.

## Orient first, every session

Before any other operation:

1. Read `$RESEARCH_VAULT/SCHEMA.md` — format contract, types, tag taxonomy.
2. Read `$RESEARCH_VAULT/index.md` — what already exists.
3. Read the last ~30 lines of `$RESEARCH_VAULT/log.md` — what happened recently.
4. Search the vault for the topic at hand.

Skipping this is how the vault grows a second page for something it already knows.

## Pick the operation

| The user wants                                | Do this  |
| --------------------------------------------- | -------- |
| A question answered from outside this repo    | Research |
| A specific source handed to you, absorbed     | Ingest   |
| Something the vault may already know          | Query    |
| A finding re-checked against a moved upstream | Refresh  |
| The vault health-checked                      | Lint     |

### Research

1. **Write the question as claims to confirm or refute.** Vague scope produces a
   summary nobody reads.
2. **Query the vault first.** Part of the answer is usually already here, and what
   is here tells you what is actually unknown.
3. **Route to the right source.** Installed source and first-party docs beat a hosted
   docs site, which beats a write-up about them.

   | Question | Reach for |
   | ------------------------------------------ | ------------------------------------------------ |
   | How does this repository actually behave    | Clone and pin it — [repo-research.md](references/repo-research.md) |
   | Current API of a library or framework       | `context7-docs` skill |
   | Open-web research, or full text of known URLs | `exa-web-search` skill |
   | A quick fact, or what exists at all         | `WebSearch`, then narrow with one of the above |

   `WebSearch` is for orientation — finding out what exists and which sources are
   worth reading. It is not evidence. Exa and Context7 return content you can
   actually cite, and a clone beats both when the question is about behavior rather
   than documentation.
4. **Capture every source before reading it.** A repository gets cloned and pinned
   ([references/repo-research.md](references/repo-research.md)); a page gets archived
   and hashed ([references/web-research.md](references/web-research.md)). This is not
   optional and not deferred — an unpinned claim is uncheckable the moment upstream
   moves.
5. **Fan out.** One background agent per independent source family, per
   `dispatching-parallel-agents`. Give each the claim set, the pinned path, and the
   citation requirement. Keep the bulk out of the main thread, per
   `principle-guard-the-context-window`.
6. **Separate sourced fact from inference, line by line.** An uncited claim is an
   inference; label it one.
7. **File it.** [references/vault.md](references/vault.md) covers where pages go,
   what frontmatter they carry, and how they link.

**Reply with:** the answer, the vault paths written, the commit or capture behind
each load-bearing claim, and what you could not confirm.

### Ingest

The user hands you a source rather than a question.

1. Capture it into `sources/` (or `repos/`), hashed or SHA-pinned.
2. Find every existing page it touches — search, don't guess.
3. Write and update. One source updating 5-15 pages is normal and is the point; one
   source producing a single isolated page is a smell.
4. Reindex, log, report every file touched.

Confirm with the user before an ingest that would rewrite 10+ existing pages.

### Query

Answer from what is already here. Read `index.md`, search across the vault, read the
pages, cite them by path. File the answer under `queries/` only when re-deriving it
would be painful — a novel synthesis or a comparison, not a lookup.

If the vault cannot answer it, say so and offer to run Research.

### Refresh

```bash
uv run --no-project --with pyyaml ~/.agents/skills/research/scripts/freshness.py
```

Reports which `pin.sha` values upstream has moved past, which captures were edited,
and which pages are past `stale_after`. For each one that moved: re-clone at the new
head, diff against the pinned commit, and update only the claims that actually
changed. Bump `generated.at` and `stale_after`; leave `verified` alone unless the
human re-confirmed it.

A moved pin does not mean a wrong page. Check before rewriting.

### Lint

```bash
uv run --no-project --with pyyaml ~/.agents/skills/research/scripts/lint.py
uv run --no-project --with pyyaml ~/.agents/skills/research/scripts/reindex.py
```

Lint covers conformance, broken links, orphans, attribution, index coverage, and
hygiene. Fix errors before warnings, warnings before notes. Reindex regenerates
every `index.md`; never hand-edit one.

## Always

- **Reading a repository produces a `repos/` page with `pin.sha`.** No exceptions.
- **Capture before citing.** Never cite a live URL as evidence — cite the capture.
- **Every tag comes from the taxonomy.** Add it to `SCHEMA.md` first.
- **Two outbound links minimum.** An isolated page is invisible.
- **`human:` actors are the human.** Sign your own work `<model>/research`.
- **Reindex and log** anything that changed the vault.

## Reference

- [references/okf.md](references/okf.md) — the frontmatter contract
- [references/vault.md](references/vault.md) — layout, naming, page decisions
- [references/repo-research.md](references/repo-research.md) — clone, pin, cite
- [references/web-research.md](references/web-research.md) — capture, hash, cite
- `$RESEARCH_VAULT/SCHEMA.md` — the vault's own authoritative schema
