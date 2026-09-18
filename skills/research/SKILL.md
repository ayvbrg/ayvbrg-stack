---
name: research
description: "Use when investigating outside-repo questions, understanding a public repository or library from primary sources, ingesting sources, querying the research vault, or refreshing findings and checking staleness. Keep private repository material out of the vault."
---

# Research

## Choose the path

- For a routine lookup that needs neither saved evidence nor a saved note, investigate primary sources directly. Answer with source links and distinguish sourced facts from inference. Vault setup, vault search, and delegation are not required. If the lookup produces a reusable finding worth saving, use the vault workflow below to preserve it.
- For source ingestion, vault queries, refreshing saved findings, or saving reusable findings, follow the vault workflow below.

## Save reusable findings

Save findings automatically when you judge them worth keeping for future work. Routine lookups need no saved note unless they produce a reusable finding.

Keep the full research record in the shared vault. Repository docs and ADRs may summarize relevant conclusions and link to accessible sources. Keep one canonical research record rather than a second full copy in the working repository.

Keep sensitive and private material out of the vault. Never research a private repository into the vault.

## Resolve the vault

Use `${RESEARCH_VAULT:-$HOME/codes/notes}`. If that directory is absent, stop and report that the research vault is not available at the configured path. Do not fall back to another vault.

Before vault work, read the vault's `AGENTS.md`, `README.md`, `.docs/research.md`, `.docs/security.md`, and `research/SCHEMA.md`. Run any applicable repository-local Obsidian skill under `.agents/skills/` before editing Markdown, Bases, or Obsidian configuration.

Those files own filing, OKF metadata, source capture, repository pins, security, and maintenance commands. Do not duplicate their rules here.

When the vault workflow requires new source investigation, start a background agent with the Research investigator role in `../ayvbrg-mode/references/delegates.md`. Keep working while it reads. Require primary sources and give it the vault contract needed to return filing-ready evidence.

## Vault work

1. Search the vault before researching or creating a document.
2. Answer from existing vault evidence when it is sufficient.
3. Otherwise investigate primary sources. Prefer installed source, public repositories, and first-party documentation. Use search to discover sources, not as evidence.
4. Separate sourced facts from inference.
5. File or update the selected findings according to the vault's local contract.
6. Run the checks prescribed by the vault.

For saved findings, record the source capture or pinned revision required by the vault.

Reply with the answer, vault paths changed, revisions or captures behind load-bearing claims, and anything that remains unknown.

Never add human verification for agent work.
