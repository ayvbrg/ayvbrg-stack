---
name: setup-ayvbrg-stack
description: "Configure this repo for the ayvbrg skills: write its AGENTS.md map, its working agreements under docs/agents/, and its per-workstream delegate model routing from live CLI catalogs. Run once before first use of the other skills."
disable-model-invocation: true
---

# Set up the ayvbrg stack

Scaffold the per-repo configuration that the rest of the skills assume:

- **The map.** A root `AGENTS.md` indexes this repo's sources of truth, with `CLAUDE.md` symlinked to it.
- **Issue tracker.** Where issues live. GitHub is the default; GitLab and local markdown are also supported.
- **Triage labels.** The strings used for the five canonical triage roles.
- **Domain docs.** Where `CONTEXT.md` and ADRs live, and the consumer rules for reading them.
- **Model routing.** Which model each named workflow role gets per runtime, read from the catalogs this machine can reach.

The map is a map, not a manual: it names where a rule lives and nothing more. A rule written into the map instead of into its working agreement is the failure this skill exists to prevent, because the map loads on every turn and an agreement loads only when its pointer fires.

This is a prompt-driven skill, not a deterministic script. Explore, present what you found, confirm with the user, then write.

## Process

### 1. Explore

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config`. Is this a GitHub repo, a GitLab one, or neither?
- `AGENTS.md` and `CLAUDE.md` at the repo root. Does either exist? Is either already a map? Is one a symlink to the other?
- `CONTEXT.md` and `CONTEXT-MAP.md` at the repo root
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/`. Does this skill's prior output already exist?
- `docs/agents/models.md`. When present, it is the current model configuration rather than a file to replace from defaults.
- `.scratch/`. Its presence signals that a local-markdown issue tracker may already be in use.
- Is the `triage` skill installed? (a `triage` skill folder alongside this one, or `triage` in your available skills.) This decides whether Section B runs at all.
- Monorepo signals include `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, or populated `packages/*` directories with their own `src/`. Their absence means single-context, which fits almost every repo.

This step is complete when every existing setup artifact has been read and each optional section is classified as present, absent, or inapplicable.

### 2. Probe the stack

Find out which delegate runtimes this machine actually has. Each has a binary and an auth check; run both before listing a catalog, because an installed CLI that isn't signed in can't take a delegate.

| Runtime     | Binary         | Authenticated         | Catalog                                                                  |
| ----------- | -------------- | --------------------- | ------------------------------------------------------------------------ |
| Claude Code | `claude`       | `claude auth status`  | no list command; the agent tool takes `opus`, `sonnet`, `haiku`, `fable` |
| Codex       | `codex`        | `codex login status`  | `codex debug models`                                                     |
| Cursor      | `cursor-agent` | not required          | `cursor-agent --list-models`                                             |
| OpenCode    | `opencode2`    | `opencode2 auth list` | `opencode2 models`                                                       |
| Pi          | `pi`           | `pi auth check --model <model> --json` | `pi --list-models`                                          |

A missing binary means that runtime isn't installed on this machine, so it gets no column. Leave it out rather than writing ids nobody can reach.

Read the slug shape off the catalog you just printed, because runtimes disagree about it. Codex returns bare slugs with reasoning effort as a separate axis, so its cell uses `model@effort`. Cursor bakes parameters into the slug, such as `cursor-grok-4.6-xhigh-fast`. OpenCode joins a variant after `#`. Pi accepts `provider/model`, fuzzy aliases, and `auto`; validate real model values with `pi --list-models`, then check credentials with `pi auth check --model`. A slug carried from one column into another is the commonest way this table goes wrong.

This step is complete when every retained runtime is authenticated and has a captured catalog or supported alias set from this session.

### 3. Present findings and ask

Summarise what's present and what's missing, and which runtimes came back installed, signed out, or absent. Then take the sections in order, one section and one answer at a time.

Lead each section with the recommended answer so the user can accept it in a word. Give a one-line explainer only when the choice genuinely branches; skip the section entirely when exploration already settled it (Section B when `triage` isn't installed, Section C when there's no monorepo).

**Section A. Issue tracker.**

> Explainer: The "issue tracker" is where issues live for this repo. Skills like `to-tickets`, `triage`, and `to-spec` read from and write to it. They need to know whether to call `gh issue create`, write a markdown file under `.scratch/`, or follow some other workflow you describe. Pick the place you actually track work for this repo.

Default posture: these skills were designed for GitHub. If a `git remote` points at GitHub, propose that. If a `git remote` points at GitLab (`gitlab.com` or a self-hosted host), propose GitLab. Otherwise (or if the user prefers), offer:

- **GitHub.** Issues live in the repo's GitHub Issues and use the `gh` CLI.
- **GitLab.** Issues live in the repo's GitLab Issues and use the [`glab`](https://gitlab.com/gitlab-org/cli) CLI.
- **Local markdown.** Issues live under `.scratch/<feature>/`, which fits solo projects or repos without a remote.
- **Other.** For Jira, Linear, or another tracker, ask the user to describe the workflow in one paragraph and record it as freeform prose.

Record the choice in `docs/agents/issue-tracker.md`. The GitHub and GitLab templates carry a "PRs as a request surface" flag that defaults to **off**. Leave it off; a user who wants external pull requests in the triage queue can flip the flag later.

**Section B. Triage label vocabulary.** Skip this section if the `triage` skill is not installed. An uninstalled skill needs no labels.

If it is installed, ask exactly one question:

> Do you want to keep the default triage labels? (recommended: **yes**)

The defaults are the five canonical roles, each label string equal to its name: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. On **yes**, write them as-is. If the user says no, usually because their tracker uses names such as `bug:triage`, collect the overrides so `triage` applies existing labels instead of creating duplicates.

**Section C. Domain docs.** Default to **single-context**, one `CONTEXT.md` plus `docs/adr/` at the repo root. This fits almost every repo; write it without asking.

Offer **multi-context**, a root `CONTEXT-MAP.md` pointing to per-context `CONTEXT.md` files, only when exploration found monorepo signals. Then confirm which layout they want.

**Section D. Model routing.**

> Explainer: A delegate is a subagent or an external coding agent doing a bounded piece of work. Each workflow names a route, and each runtime names its models differently, so one row carries the exact model or panel for every runtime this machine can use.

Load the route names, shapes, and defaults from [models.md](./models.md). When `docs/agents/models.md` already exists, keep every available value from it as the current choice and use the seed only for missing rows. Show every route with its current value:

- Scalar routes hold one model.
- Panel routes hold a comma-separated list and launch one delegate per entry. The list length controls fan-out.
- The `arena cross-judge pool` holds candidates. Arena selects one whose model family differs from the parent when possible.
- `inherit-parent` and `auto` both omit the model field. Either alias is valid in every runtime and still counts as a panel entry.

Validate every real model id against the matching catalog from step 2. For Codex, validate the model and effort separately. For OpenCode, validate the base `provider/model`; preserve a configured `#variant` only when the installed runtime accepts it. Mark an invalid current value and propose the closest available id from the same family. Do not silently carry pstack's retired `grok-4.6-fast-xhigh` into Cursor; the 2026-08-23 catalog names that route `cursor-grok-4.6-xhigh-fast`.

Default posture: accept every valid current or seeded value. Ask one batched question only for invalid routes or changes the user requests. A runtime with one usable model can repeat that value across scalar routes and collapse panels to one entry.

This step is complete when every route has a valid value or an inheritance alias in every retained runtime column, and the user has confirmed any changes from the current table.

### 4. Confirm and edit

Show the user a draft of:

- The root `AGENTS.md` map
- The contents of `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, `docs/agents/models.md`, and `docs/agents/triage-labels.md` (the last only when `triage` is installed)

Let them edit before writing.

This step is complete when the user has seen the exact files and model routes that will be written.

### 5. Write

**The map.** Write the root `AGENTS.md` from [agents-map.md](./agents-map.md), keeping only the sections this repo has something to point at. Then `ln -s AGENTS.md CLAUDE.md`, so the two can never drift.

When a root file already exists, fold its live content into the map shape and keep every pointer it already carried, rather than overwriting it. When `CLAUDE.md` exists as a real file, its content merges into `AGENTS.md` and it becomes the symlink. Don't overwrite user edits to surrounding sections.

**The agreements.** Write each from its seed template in this skill folder:

- [issue-tracker-github.md](./issue-tracker-github.md), [issue-tracker-gitlab.md](./issue-tracker-gitlab.md), or [issue-tracker-local.md](./issue-tracker-local.md) → `docs/agents/issue-tracker.md`
- [triage-labels.md](./triage-labels.md) → `docs/agents/triage-labels.md`, only when Section B ran
- [domain.md](./domain.md) → `docs/agents/domain.md`
- [models.md](./models.md) → `docs/agents/models.md`, with today's date on the read-on line

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

Copy the model resolution contract and complete route table together. Do not copy only the values; the scalar, panel, pool, alias, and runtime-cell rules are part of the configuration.

This step is complete when every selected file exists, `CLAUDE.md` resolves to `AGENTS.md`, and the written model table contains every fixed route from the seed.

### 6. Done

Tell the user the setup is complete and which skills will now read from these files. They can edit `docs/agents/*.md` directly later. Re-run this skill only to switch issue trackers, refresh the model table after a runtime ships new models, or restart from scratch.

This step is complete when the user can rerun `/setup-ayvbrg-stack` and knows that new sessions consume the refreshed routes.

## Bounds

Model ids come from a catalog printed this session. An id you remember rather than read is a guess, and a retired id fails when the delegate spawns rather than when the file is written.

Route names and shapes are fixed by [models.md](./models.md). Adding or renaming one also changes every consuming skill and the model-routing check; it is not something one repo decides.

The map holds pointers. When a rule needs writing, it goes in the working agreement the map points at.
