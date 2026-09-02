---
name: research
description: Investigate questions against primary sources and file durable findings in the shared Obsidian and OKF vault at ~/codes/notes. Use for outside-repo research, repository or library understanding, source ingestion, vault queries, refreshes, or staleness checks.
disable-model-invocation: true
---

# Research

The vault owns the research contract. This skill only routes work into it.

## Resolve the vault

Use `${RESEARCH_VAULT:-$HOME/codes/notes}`. If that directory is absent, stop and report that the
research vault is not available at the configured path. Do not fall back to another vault.

Before acting, read the vault's `AGENTS.md`, `README.md`, `.docs/research.md`, `.docs/security.md`,
and `research/SCHEMA.md`. Run any applicable repository-local Obsidian skill under
`.agents/skills/` before editing Markdown, Bases, or Obsidian configuration.

Those files own filing, OKF metadata, source capture, repository pins, security, and maintenance
commands. Do not duplicate their rules here.

When new source investigation is required, start a background agent with the Cheap explorer role in
`../ayvbrg-mode/references/delegates.md`. Keep working while it reads. Require primary sources and
give it the vault contract needed to return filing-ready evidence.

## Work

1. Search the vault before researching or creating a document.
2. Answer from existing vault evidence when it is sufficient.
3. Otherwise investigate primary sources. Prefer installed source, public repositories, and
   first-party documentation. Use search to discover sources, not as evidence.
4. Separate sourced facts from inference.
5. File or update the finding according to the vault's local contract.
6. Run the checks prescribed by the vault.

For a query, keep the operation read-only unless the vault says the synthesis is worth filing. For
research, ingestion, or refresh work, record the source capture or pinned revision required by the
vault.

Reply with the answer, vault paths changed, revisions or captures behind load-bearing claims, and
anything that remains unknown.

Never store sensitive or private material. Never research a private repository into the vault.
Never add human verification for agent work. Do not keep a second research copy in the working
repository.
