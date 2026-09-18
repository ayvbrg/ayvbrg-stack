---
name: init-ayvbrg-skills
description: "Use when setting up or repairing a project's agent context map, tracker storage, domain, triage, or cross-harness pointers."
---

# Initialize repository context

Scaffold the per-repo configuration that the engineering skills assume:

- **Issue tracker**: where issues live (GitHub by default; local markdown is also supported out of the box)
- **Domain docs**: where `CONTEXT.md` and ADRs live, and the consumer rules for reading them
- **Triage labels**: the strings used for the five canonical triage roles

Explore first, infer routine choices from repository evidence, then write the requested setup. Report the evidence and choices with the result. Ask only when a consequential choice remains unresolved.

## Process

### 1. Inspect the real repository

Read root and nested `AGENTS.md` and `CLAUDE.md` files, `docs/agents/`, domain docs, ADR directories, remotes, workspace manifests, tracker configuration, and declared build or test commands. Check whether label-consuming skills and a repository verification skill exist. Treat the directory layout, config, and command help as authoritative. Read whatever exists; don't assume.

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config`: is this a GitHub repo? Which one?
- `AGENTS.md` and `CLAUDE.md` at the repo root: does either exist? Is there already an `## Agent skills` section in either?
- `CONTEXT.md` and `CONTEXT-MAP.md` at the repo root
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/`: does this skill's prior output already exist?
- `docs/plans/`: a sign that a local-markdown issue tracker convention is already in use
- Monorepo signals: a `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, or a populated `packages/*` with its own `src/`. These are present only in a genuinely large multi-package repo; their absence means single-context, which is almost every repo.

### 2. Resolve the configuration

Summarize what is present and missing. Resolve the sections below from the request, repository evidence, and established conventions. When multiple choices remain consequential and evidence cannot distinguish them, ask one focused question while continuing independent setup work.

**Section A: Issue tracker.**

> Explainer: The "issue tracker" is where issues live for this repo. Skills like `to-tickets`, `triage`, and `to-spec` read from and write to it. They need to know whether to call `gh issue create`, write a markdown file under `docs/plans/`, or follow some other workflow you describe. Pick the place you actually track work for this repo.

Use the tracker named in the request or established by project instructions and existing records. When none is established, use GitHub for a GitHub remote, GitLab for a GitLab remote, or local markdown when there is no issue service. Ask only when conflicting evidence leaves the actual tracker unknown. Supported choices include:

- **GitHub**: issues live in the repo's GitHub Issues (uses the `gh` CLI)
- **GitLab**: issues live in the repo's GitLab Issues (uses the [`glab`](https://gitlab.com/gitlab-org/cli) CLI)
- **Local markdown**: issues live as files under `docs/plans/` in this repo (good for solo projects or repos without a remote)
- **Other** (Jira, Linear, and similar): record the workflow from the request or ask for the missing tracker details

Record the choice in `docs/agents/issue-tracker.md`. The GitHub and GitLab templates carry a "PRs as a request surface" flag, defaulted **off**. Leave it off and don't raise it: a user who wants external PRs in the triage queue can flip the flag in the file later.

**Section B: Triage label vocabulary.**

When `triage` is installed, reuse existing label mappings. Otherwise use the five canonical roles, each label string equal to its name: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. Ask only when existing repository labels conflict with both choices.

**Section C: Domain docs.** Use **single-context** (one `CONTEXT.md` plus `docs/adr/` at the repo root) unless exploration finds genuine monorepo signals or an existing multi-context map. For a monorepo, preserve an existing layout; otherwise choose multi-context and record the package boundaries found during inspection.

### 3. Preview and edit

Prepare a draft of:

- The `## Agent skills` block to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4 for selection rules)
- The contents of `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, and `docs/agents/triage-labels.md` (the last only when `triage` is installed)

For an explicit setup or repair request, write the draft after checking it against existing custom content. A preview-only request returns the draft without writing.

### 4. Write

**Pick the file to edit:**

- If `AGENTS.md` exists, update it. Ensure `CLAUDE.md` imports `@AGENTS.md`; when `CLAUDE.md` is a regular file, add the import once and preserve its Claude-specific content.
- If only `CLAUDE.md` exists, update its existing Agent skills block and preserve all custom content. Do not create a second instruction owner during a repair.
- If neither exists, create canonical `AGENTS.md` and a `CLAUDE.md` containing `@AGENTS.md`.

Remove a legacy generated setup block only after the canonical map exists. Never overwrite custom instructions or duplicate an Agent skills block.

If an `## Agent skills` block already exists in the chosen file, update its contents in-place rather than appending a duplicate. Don't overwrite user edits to the surrounding sections.

The block:

```markdown
## Agent skills

- Issue tracker [one-line summary of where issues are tracked]. See `docs/agents/issue-tracker.md`.
- Triage labels: [one-line summary of the label vocabulary]. See `docs/agents/triage-labels.md`.
- Domain docs: [one-line summary of layout: "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

Include the `### Triage labels` sub-block, and write `docs/agents/triage-labels.md`, only when `triage` is installed and Section B ran. When it isn't, both are omitted.

Then write the docs files using the seed templates in this skill folder as a starting point:

- [issue-tracker-github.md](./issue-tracker-github.md): GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md): GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md): local-markdown issue tracker
- [triage-labels.md](./triage-labels.md): label mapping (only if `triage` is installed)
- [domain.md](./domain.md): domain doc consumer rules + layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

### 5. Initialize selected storage

For the local tracker, read [plan-spec](../plan-spec/SKILL.md) and its session-ownership reference. Resolve `ROOT` from the selected tracker. Inspect with `ls -ld "$ROOT/docs/plans"` and `rg --files --hidden --no-ignore "$ROOT/docs/plans" -g '*.md'`; absence is expected on first setup. Create missing directories with:

```sh
mkdir -p "$ROOT/docs/plans"/{drafts,next,open,done,discarded,retros}
mkdir -p "$ROOT/docs/agents"/{internal,inbox,handoffs} "$ROOT/media"
```

Create a missing `docs/plans/README.md` through the file-edit tool with the layout and links to the tracker and existing project docs. Queue state comes from folders. Session notes, inbox messages, handoffs, maps, and tickets are created on demand. Reuse existing docs and media; preserve their content and assignments. Run plan-spec's after-write checks. This step creates neither a plan nor a Git repository and does not install skills, change Git tracking, or alter user-level links.

### 6. Done

Tell the user the setup is complete and which engineering skills will now read from these files. Mention they can edit `docs/agents/*.md` directly later; re-running this skill is only necessary if they want to switch issue trackers or restart from scratch.
