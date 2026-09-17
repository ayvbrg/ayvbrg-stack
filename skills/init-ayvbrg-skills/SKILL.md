---
name: init-ayvbrg-skills
description: "Use when setting up or repairing a project's agent context map, tracker storage, domain, triage, or cross-harness pointers."
---

# Initialize repository context

Give every coding harness the same small repository map. Keep detailed knowledge in versioned files that load only when their branch fires. Preserve repository rules and local conventions already in place.

## Owned interface

`AGENTS.md` is the canonical cross-harness map. This skill owns only the marked block below:

```markdown
<!-- ayvbrg-context:start -->
## Repository map

Use this file as a map, not a manual. Code and tests define current behavior.
`docs/` records repository vocabulary, architecture, decisions, working
agreements, and evidence. Read only the entries that match the task.

Keep this map current. When you add a source that belongs in this map, or move,
rename, or remove a mapped source, update its pointer in the same change.

- Capture, wayfinding, specs, tickets, execution, status, or session coordination. Read `docs/agents/issue-tracker.md`.
- Domain terms, ADRs, or architecture changes. Read `docs/agents/domain.md`.
- Issue triage or label changes. Read `docs/agents/triage-labels.md`.
<!-- ayvbrg-context:end -->
```

Add the triage pointer when an installed workflow uses issue labels. A plans-only tracker uses folder state, not labels; retain triage docs for any explicit external-issue workflow. Add a verification pointer only for a non-obvious local contract.

Claude Code reads a root `CLAUDE.md` containing `@AGENTS.md`. Existing Claude-specific instructions stay below that import. A symlink from `CLAUDE.md` to `AGENTS.md` already satisfies this contract.

Branch-specific facts live in:

- `docs/agents/issue-tracker.md`
- `docs/agents/domain.md`
- `docs/agents/triage-labels.md`, when the selected workflow consumes issue labels

## Process

1. **Inspect the real repository.** Read root and nested `AGENTS.md` and `CLAUDE.md` files, `docs/agents/`, domain docs, ADR directories, remotes, workspace manifests, tracker configuration, and declared build or test commands. Check whether label-consuming skills and a repository verification skill exist. Treat the directory layout, config, and command help as authoritative.

2. **Resolve observable choices.** Follow an explicit tracker choice first, then the applicable existing tracker contract, including an enclosing workspace pointer. Otherwise a GitHub remote selects GitHub Issues, a GitLab remote selects GitLab Issues, and no tracker evidence selects the local tracker. Local tracking uses `provider: plans` with `root: docs/plans`. If existing records use another layout, report the mismatch and request a scoped migration before changing its root. Preserve existing domain layout and label mappings. Choose multiple domain contexts only when the code establishes distinct contexts. Ask only when conflicting evidence leaves a real preference unresolved.

   Before choosing a default or writing files, inspect enclosing `AGENTS.md` and `CLAUDE.md` maps when the working repository lacks a tracker. Initialize an enclosing workspace's tracker at its owning root, not in the product repository. Ask for that root if ownership remains unclear. A separate repository tracker requires an explicit request.

3. **Write the map and branch docs.** Preserve user-authored maps with equivalent pointers; they need no generated duplicate block. Create `AGENTS.md` when absent. Replace the marked block in place when present. Migrate a legacy generated `## Agent skills` block when it only points at the same `docs/agents` files; preserve any user-authored material around it. Never copy the branch docs or generic engineering rules into the map.

   Create `CLAUDE.md` with `@AGENTS.md` when absent. When it is a regular file, add the import once and preserve Claude-specific content. Remove a legacy generated setup block from `CLAUDE.md` after the canonical map exists.

   Reconcile existing branch docs instead of replacing them wholesale. Start missing files from the matching seed:

   - [issue-tracker-github.md](issue-tracker-github.md)
   - [issue-tracker-gitlab.md](issue-tracker-gitlab.md)
   - [issue-tracker-local.md](issue-tracker-local.md)
   - [triage-labels.md](triage-labels.md)
   - [domain.md](domain.md)

   Substitute repository facts for seed values. Keep provider commands out of these files when `gh --help`, `glab --help`, or repository config already exposes them. Retain workflow-specific schemas, permissions, and gotchas. For another tracker, write the same small contract from the observed config or the user's description.

4. **Initialize selected storage.** For the local tracker, read [plan-spec](../plan-spec/SKILL.md) and its session-ownership reference. Resolve `ROOT` from the selected tracker. Inspect with `ls -ld "$ROOT/docs/plans"` and `rg --files --hidden --no-ignore "$ROOT/docs/plans" -g '*.md'`; absence is expected on first setup. Create missing directories with:

   ```sh
   mkdir -p "$ROOT/docs/plans"/{drafts,next,open,done,discarded,retros}
   mkdir -p "$ROOT/docs/agents"/{internal,inbox,handoffs} "$ROOT/media"
   ```

   Create a missing `docs/plans/README.md` through the file-edit tool with the layout and links to the tracker and existing project docs. Queue state comes from folders. Session notes, inbox messages, handoffs, maps, and tickets are created on demand. Reuse existing docs and media; preserve their content and assignments. Run plan-spec's after-write checks. This step creates neither a plan nor a Git repository and does not install skills, change Git tracking, or alter user-level links.

5. **Validate the graph.** Read the map as a fresh index. Confirm it has one marked block or equivalent user-authored pointers, every pointer resolves, `CLAUDE.md` imports `AGENTS.md` exactly once or symlinks to it, and each branch doc has the expected frontmatter. Apply setup again and confirm no further edit is needed.

Complete when each installed workflow can reach its branch document from the canonical map and a second run is a no-op. Report the files created or changed, the detected tracker and domain layout, and any ambiguity left for the user.
