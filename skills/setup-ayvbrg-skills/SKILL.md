---
name: setup-ayvbrg-skills
description: Set up or repair a workspace's local plan tracker, session-record indexes, and domain-doc pointers; fulfills Matt skills' setup prerequisite.
---

# Set up the planning workspace

Run once per workspace; repeat safely to repair missing pieces. This is the Codex stack's replacement for the upstream `setup-matt-pocock-skills` name referenced by Matt's unmodified skills. The user's tracker choice is local `.plans`, including for repositories with a GitHub remote. GitHub remains the PR delivery surface, not the plan or ticket tracker. Do not create a separate global orchestrator workspace.

1. Read [plan-spec](../plan-spec/SKILL.md) and resolve the canonical workspace root through its discovery rule. Run `git status --short --branch` and `git remote -v` only when that root is a Git checkout. Inspect existing `.plans/`, `.scratch/`, `docs/agents/`, root `AGENTS.md` and `CLAUDE.md`, `CONTEXT.md`, `CONTEXT-MAP.md`, `docs/adr/`, and context-scoped ADR directories when present. Check for monorepo signals such as `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, or populated packages with their own source trees. Summarize the observed state and intended files, then carry out the settled choices. Preserve existing plans, instructions, glossary, and ADRs. An existing conflicting tracker or domain layout needs a concrete migration decision before changing it.
2. Read [the local tracker template](issue-tracker-local.md). Run `mkdir -p .plans/drafts .plans/next .plans/open .plans/done .plans/discarded .plans/coordinators .plans/inbox .plans/handoffs docs/agents`, then `rg --files --hidden .plans docs/agents -g '*.md' | sort`. Under the template's index lock, create missing `.plans/README.md` with Drafts, Next, Open, Blocked, and Recently finished links. Initialize `.plans/coordinators/workspace.md` and `.plans/inbox/workspace.md` as link-only TOCs, not session records. Link those TOCs from the plan index. Create no coordinator or message until one is needed. Preserve existing entries on repair. When migration is authorized, use the template's record rules to move active legacy records before replacing their former files with TOCs. Move flat plans into their own `<slug-id>/plan.md` folders and rehome their maps and tickets only when ownership is clear. Repair incoming links and report ambiguous ownership.
3. Create or update `docs/agents/issue-tracker.md` from the template. Include its record naming, working-record paths, index maintenance, status vocabulary, coordinator ownership, inbox, and handoff rules. Preserve workspace-specific constraints and merge changes into existing instructions. Create or update `docs/agents/domain.md` from [the domain consumer template](domain.md), recording the observed single- or multi-context layout and actual ADR locations; keep example paths from becoming false project facts. Keep `CONTEXT.md` and `docs/adr/` lazy: [domain-modeling](../domain-modeling/SKILL.md) creates them only when a term or decision is resolved. These project docs own the durable tracker and domain details; do not copy their procedures into `AGENTS.md`.
4. Add or update one `## Agent skills` block in the root `AGENTS.md`. Preserve surrounding instructions and any equivalent existing pointers. If no root `AGENTS.md` exists, create one with only this block. Use these trigger-based pointers, adapting the wording only when the repository already has a clearer equivalent:

   ```markdown
   ## Agent skills

   - Local plans and working records: before writing notes or worker briefs, tracking progress, coordinating work, handing off a session, or changing a plan, read `docs/agents/issue-tracker.md`.
   - Domain vocabulary and decisions: before writing a spec or tickets or changing domain terms, read `docs/agents/domain.md`.
   ```

   The tracker doc owns session records and their TOCs; keep that operational detail there. Do not create Claude or Cursor integration files.
5. Run `test -f .plans/README.md`, `test -d .plans/handoffs`, `test -f .plans/coordinators/workspace.md`, `test -f .plans/inbox/workspace.md`, `test -f docs/agents/issue-tracker.md`, and `test -f docs/agents/domain.md`. Run `rg -n -F '## Status vocabulary' docs/agents/issue-tracker.md`, `rg -n -F '## Coordinators and inbox' docs/agents/issue-tracker.md`, `rg -n -F '## Session handoffs' docs/agents/issue-tracker.md`, and `rg -n -F 'docs/agents/' AGENTS.md`. Reread the resulting pointers and documents to verify the workspace contract is present, links resolve, and earlier instructions were not displaced. Report the files created or repaired and which planning and engineering skills now read them; the user can edit `docs/agents/*.md` directly afterward.

The generated tracker document owns working records and coordination. Setup creates missing folders, TOCs, documents, and pointers, then stops. It creates no work item, session record, dispatch, commit, or publication.
