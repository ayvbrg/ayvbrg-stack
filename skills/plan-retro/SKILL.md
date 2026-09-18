---
name: plan-retro
description: Review selected completed or discarded plans and authorized history to propose evidence-backed workflow improvements.
---

# Learn from completed work

Read [plan-spec](../plan-spec/SKILL.md), its session-ownership reference, selected plan folders, their maps, tickets, `progress.md`, published handoffs, and your own notes. Read `~/.agents/rules/transcripts.md` before stored agent history. A retro grants no unrestricted transcript, private-note, or Slack search.

1. Find selected outcomes:

   ```sh
   rg --files --hidden --no-ignore docs/plans/done docs/plans/discarded -g '*.md' | sort
   gh pr view "$PR_URL" --comments
   gh issue view "$NUMBER" -R "$REPO" --comments
   ```

   Read relevant discussions for observed references only. Stay within authorized apps, projects, channels, and dates. Keep raw transcripts private. Separate user corrections, human reviews, agent reports, and inference.

2. Compare the request, decisions, attempted changes, checks, and delivered result. Look for repeated failure mechanisms rather than repeated words. Use the project's documented recurring risks when relevant.

3. Cite at least two independent incidents before calling a lesson recurrent. One serious incident may justify a fix; label it as one incident. Fictional walkthroughs are not incident evidence.

4. Prefer a contract test or existing check for a mechanical mistake. For judgment, propose the smallest change at its actual owner. Include old behavior, exact proposed edit, scope, and a scenario that could demonstrate improvement.

5. Write `docs/plans/retros/YYYY-MM-DD-<topic>.md` with Sources, Observations, Proposed changes, Validation, and Disposition. Preserve existing retros; choose a distinct suffix on collision. Mark proposals proposed, accepted, rejected, or applied. Send cross-plan lessons to the relevant coordinator's inbox. Wording changes alone do not prove behavioral improvement.

6. If the request is proposal-only, leave every change proposed. If the request asks to improve or fix the named targets, apply validated in-scope changes without another selection round. Rerun relevant checks after edits and preserve limitations. Do not expand into global skills, product code, policy, or team tickets outside the requested targets.

Run plan-spec's after-write checks for the retro link. Return supported proposals and any requested applied changes. Do not reopen plans, weaken verification, or dispatch fixes outside the requested outcome.
