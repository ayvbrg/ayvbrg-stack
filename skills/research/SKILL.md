---
name: research
description: "Use for primary-source research, a Wayfinder research ticket, or work in the shared research vault. Keep private repository material out of the vault."
---

# Research

## Choose the path

- For a routine lookup requiring new source reading, use the background investigation below and answer from its cited findings. Do not set up the vault unless the finding is reusable and worth saving.
- For a Wayfinder research ticket with a caller-supplied `.plans/<state>/<slug-id>/map/research/<NN>-<slug>.md` path, use the background investigation below and save the cited, plan-specific note at that path. Keep this branch local; do not use the shared vault. The main thread owns map and ticket status.
- For source ingestion, vault queries, refreshing saved findings, or saving reusable findings, follow the vault workflow below.

## Investigate in the background

When a research task needs new source reading, use [Delegate](../delegate/SKILL.md) with the `research` row in [the model table](../ayvbrg-mode/references/delegates.md). Start one background agent with an exclusive Markdown output path. For Wayfinder, use the caller's note path. Otherwise run `mktemp -d` and give the agent `<returned-directory>/findings.md`; for vault work, the parent files accepted evidence into the vault after reading its contract. Set `OUTPUT` to the chosen path. Give the agent the question, source boundaries, file pointers, and `test -s "$OUTPUT"` as the file completion check. Require one Markdown findings file, not separate notes for each source.

The agent investigates primary sources: official documentation, source code, specifications, and first-party APIs. It follows every load-bearing claim to the source that owns it, cites that source or a pinned revision beside the claim, and separates observed facts from inference. The file holds the question, answer, evidence, uncertainty, and source links. Keep working on independent tasks while it reads. On completion, inspect the file and its citations yourself before using it; the parent owns map or vault updates and acceptance.

If this skill is running **inside** an already-dispatched `research` worker, perform that investigation and write the assigned file directly. Do not dispatch another research agent.

## Save reusable findings to the shared vault

This section applies to the vault path, not a caller-supplied Wayfinder note. Save reusable public findings automatically when you judge them worth keeping for future work. A routine lookup's temporary findings file does not need vault filing unless the result is reusable.

Keep the full research record in the shared vault. Repository docs and ADRs may summarize relevant conclusions and link to accessible sources. Keep one canonical research record rather than a second full copy in the working repository.

Keep sensitive and private material out of the vault. Never research a private repository into the vault.

## Resolve the vault

Use `${RESEARCH_VAULT:-$HOME/codes/notes}`. If that directory is absent, stop and report that the research vault is not available at the configured path. Do not fall back to another vault.

Before vault work, read the vault's `AGENTS.md`, `README.md`, `.docs/research.md`, `.docs/security.md`, and `research/SCHEMA.md`. Run any applicable repository-local Obsidian skill under `.agents/skills/` before editing Markdown, Bases, or Obsidian configuration.

Those files own filing, OKF metadata, source capture, repository pins, security, and maintenance commands. Do not duplicate their rules here.

When the vault workflow requires new source investigation, use [Investigate in the background](#investigate-in-the-background) after reading the vault contract. Pass the contract's source-capture and pin requirements in the brief.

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
