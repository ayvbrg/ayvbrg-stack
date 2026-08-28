---
name: init-ayvbrg-skills
description: Initialize or repair a repository's agent context map when its issue-tracker, triage-label, domain, or cross-harness pointers are missing or stale.
---

# Initialize repository context

Give every coding harness the same small repository map. Keep detailed knowledge
in versioned files that load only when their branch fires. Preserve repository
rules and local conventions already in place.

## Owned interface

`AGENTS.md` is the canonical cross-harness map. This skill owns only the marked
block below:

```markdown
<!-- ayvbrg-context:start -->
## Repository map

Use this file as a map, not a manual. Code and tests define current behavior.
`docs/` records repository vocabulary, architecture, decisions, working
agreements, and evidence. Read only the entries that match the task.

Keep this map current. When you add a source that belongs in this map, or move,
rename, or remove a mapped source, update its pointer in the same change.

- Ticket reads or writes, specs, or issue references. Read `docs/agents/issue-tracker.md`.
- Domain terms, ADRs, or architecture changes. Read `docs/agents/domain.md`.
- Issue triage or label changes. Read `docs/agents/triage-labels.md`.
<!-- ayvbrg-context:end -->
```

Omit the triage pointer only when none of `triage`, `to-spec`, or `to-tickets`
is available. Add one pointer to an existing verification guide or repository
verification skill only when it contains a non-obvious local contract. Commands
already visible in project configuration do not need a pointer or a copied
manual.

Claude Code reads a root `CLAUDE.md` containing `@AGENTS.md`. Existing
Claude-specific instructions stay below that import. A symlink from `CLAUDE.md`
to `AGENTS.md` already satisfies this contract.

Branch-specific facts live in:

- `docs/agents/issue-tracker.md`
- `docs/agents/domain.md`
- `docs/agents/triage-labels.md`, when `triage`, `to-spec`, or `to-tickets` is installed

## Process

1. **Inspect the real repository.** Read root and nested `AGENTS.md` and
   `CLAUDE.md` files, `docs/agents/`, domain docs, ADR directories, remotes,
   workspace manifests, tracker configuration, and declared build or test
   commands. Check whether label-consuming skills and a repository verification
   skill exist. Treat the directory layout, config, and command help as
   authoritative.

2. **Resolve observable choices.** A GitHub remote selects GitHub Issues. A
   GitLab remote selects GitLab Issues. An existing tracker config wins over
   inference. With no tracker evidence, use local markdown under `.scratch/`.
   Use the canonical triage labels unless the live tracker or existing config
   already maps them. Preserve an existing domain layout. Otherwise choose
   multi-context only when the repository contains distinct domain contexts,
   not merely because a workspace manifest exists. Ask one focused question
   only when conflicting evidence leaves a real preference unresolved.

3. **Write the map and branch docs.** Create `AGENTS.md` when absent. Replace
   the marked block in place when present. Migrate a legacy generated
   `## Agent skills` block when it only points at the same `docs/agents` files;
   preserve any user-authored material around it. Never copy the branch docs or
   generic engineering rules into the map.

   Create `CLAUDE.md` with `@AGENTS.md` when absent. When it is a regular file,
   add the import once and preserve Claude-specific content. Remove a legacy
   generated setup block from `CLAUDE.md` after the canonical map exists.

   Reconcile existing branch docs instead of replacing them wholesale. Start
   missing files from the matching seed:

   - [issue-tracker-github.md](issue-tracker-github.md)
   - [issue-tracker-gitlab.md](issue-tracker-gitlab.md)
   - [issue-tracker-local.md](issue-tracker-local.md)
   - [triage-labels.md](triage-labels.md)
   - [domain.md](domain.md)

   Substitute repository facts for seed values. Keep provider commands out of
   these files when `gh --help`, `glab --help`, or repository config already
   exposes them. Retain workflow-specific schemas, permissions, and gotchas.
   For another tracker, write the same small contract from the observed config
   or the user's description.

4. **Validate the graph.** Read the generated map as a fresh index. Confirm it
   has one marked block, every pointer resolves, `CLAUDE.md` imports `AGENTS.md`
   exactly once or symlinks to it, and each branch doc has the expected
   frontmatter. Apply the setup logic a second time and confirm it needs no
   further edit. Inspect the final diff to ensure it preserves surrounding
   instructions and contains no copied CLI manual or generic coding advice.

Complete when each installed workflow can reach its branch document from the
canonical map and a second run is a no-op. Report the files created or changed,
the detected tracker and domain layout, and any ambiguity left for the user.
