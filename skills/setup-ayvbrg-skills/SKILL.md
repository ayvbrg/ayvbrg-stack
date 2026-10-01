---
name: setup-ayvbrg-skills
description: Interview the user to configure or repair a workspace's local planning, domain-doc layout, and worktree storage preferences; fulfills Matt skills' setup prerequisite.
---

# Set up the agent workspace

Explore the workspace, ask for its unresolved preferences, then save the answers where other skills read them. Run once per workspace; reruns preserve choices and repair missing pieces. A request to change one setting limits setup to that setting and its pointers.

## 1. Explore

Read [plan-spec](../plan-spec/SKILL.md) for workspace discovery. In a linked worktree, also read [the worktree rule](../../rules/worktrees.md) to find the canonical workspace. Inspect existing `.plans/`, `.scratch/`, `docs/agents/`, root `AGENTS.md` and `CLAUDE.md`, `CONTEXT.md`, `CONTEXT-MAP.md`, and ADR directories. Run `git status --short --branch` and `git remote -v` only in Git checkouts.

Check for monorepo signals such as `pnpm-workspace.yaml`, package workspaces, or populated packages with their own source trees. Identify saved choices, missing configuration, and conflicts. Read current instructions before proposing replacements. Existing plans, domain docs, and worktrees stay in place unless the user requests a migration.

## 2. Ask one topic at a time

Summarize what exists, then ask the first unresolved question below. Lead with a recommendation and a concrete example. Use the host's question tool when available, otherwise ask in chat. Wait for the answer before asking the next dependent question or writing that choice. Recommendations are not answers.

Reuse explicit answers from this session and saved preferences. On a repair run, ask only about missing or conflicting choices. A user can accept the recommendation, give a custom value, or defer a topic. Continue independent inspection or setup for answered topics while an answer is pending. Mark deferred topics incomplete instead of silently choosing defaults. Once the requested choices are settled, summarize the files and values and write them without a second approval round unless the user requested a preview checkpoint.

### Workspace and planning

For a new setup, ask whether this repository owns its local plans or belongs to a parent workspace with a shared `.plans/` tracker. Recommend the observed workspace root and show the resulting absolute tracker path. When the root is already explicit in instructions or the session, reuse it.

The `plan-*` skills use local `.plans/` files, including for repositories with a GitHub remote. Explain that GitHub remains the PR destination. If a different tracker already exists or the user requests one, preserve it and ask whether local plans should complement it. Record an agreed relationship in the tracker document. Replacing the local plan backend requires a separate change to its consumers; do not claim that recording another tracker enables that backend. Do not create a separate global orchestrator workspace.

### Domain documents

For a new setup, ask where the glossary and ADRs should live. Recommend the existing locations, or root `CONTEXT.md` and `docs/adr/` when absent. Offer a multi-context layout only when exploration found distinct contexts. If selected, ask for the context boundaries and their paths. Save the chosen paths in `docs/agents/domain.md` and adapt the consumer template to match them. Existing docs establish the choice on repair runs unless the user asks to change it.

### Worktree storage

Read [the worktree rule](../../rules/worktrees.md). Ask where new worktrees should be stored. Offer a workspace-relative `.worktrees` directory or a shared `~/worktrees` directory, and accept a custom path. Show how a relative root resolves against the canonical workspace.

Then ask for the directory format beneath that root. Offer `{repo}/{task}-{id}` and `{repo}-{task}-{id}` as examples. Explain the placeholders defined in the rule and show an expanded path using the selected root. Validate the answer under the rule; explain an invalid value and ask for a correction. Save the selected Root and Format in `docs/agents/worktrees.md` using [the worktree template](worktrees.md). Setup configures future creation and does not create or move worktrees.

## 3. Write the answered configuration

For full setup, initialize local planning through [the local planning procedure](local-planning.md) after the workspace choice is settled. For a worktree-only or domain-only request, skip that procedure.

Create `docs/agents/` under the canonical workspace if needed. Write only documents whose choices are settled:

- `issue-tracker.md` follows the local planning procedure and owns tracker and session-record details.
- `domain.md` starts from [the domain consumer template](domain.md). Replace its example locations and layout with the selected ones. Keep glossary and ADR creation lazy; [domain-modeling](../domain-modeling/SKILL.md) creates them when terms or decisions are resolved.
- `worktrees.md` contains the selected Root and Format. The shared worktree rule owns their interpretation.

Add or update one `## Agent skills` block in the canonical workspace's `AGENTS.md`. Preserve surrounding instructions and equivalent pointers. If that file is absent, create it with only this block. Include only pointers whose documents exist:

```markdown
## Agent skills

- Local plans and working records: before writing notes or worker briefs, tracking progress, coordinating work, handing off a session, or changing a plan, read `docs/agents/issue-tracker.md`.
- Domain vocabulary and decisions: before writing a spec or tickets or changing domain terms, read `docs/agents/domain.md`.
- Worktrees: before creating, assigning, or cleaning up worktrees, read `docs/agents/worktrees.md`.
```

When setup starts in a child repository of a shared workspace, add pointers there to the canonical workspace and these documents using paths that resolve from that repository. Workers receive the absolute workspace and configuration paths. Keep procedures in their owning documents. Do not create Claude or Cursor integration files.

## 4. Verify and report

Read each generated document and its pointers. Verify that paths resolve, choices match the answers, and repair preserved existing records and surrounding instructions. Run the local planning procedure's checks when that part of setup ran.

For worktrees, expand a sample path using the selected Root and Format without creating a worktree. For domain docs, verify that the consumer document names the selected glossary and ADR paths, including files intentionally left for lazy creation.

Report the saved choices, files created or repaired, and pending questions. Name which skills read each document and explain that the user can edit `docs/agents/*.md` directly later. Claim full setup only when all requested topics are settled and verified.

Setup creates configuration and missing tracker indexes. It creates no work item, session record, dispatch, commit, or publication.
