---
name: plan-add
description: Capture a request or idea as a local draft plan with relevant prior work and a bounded workspace snapshot.
---

# Capture a draft

Read [plan-spec](../plan-spec/SKILL.md), the selected tracker, coordinator note, and inbox. Locate the repository with `git rev-parse --show-toplevel`. Search all states before creating a duplicate: `rg -n -F --hidden -- "$TERM" .plans` and `rg --files --hidden .plans/done .plans/discarded -g 'plan.md' | sort`, where `TERM` is the request's distinctive service, symbol, or issue ID. Read matching plans in full. Reuse an unresolved draft or link a finished precedent.

Take a bounded snapshot using observed paths: `rg --files "$AREA"`, `rg -n -F -- "$TERM" "$AREA"`, and `git log -n 10 --oneline -- "$AREA"` when useful. Follow supplied issue or PR links with `gh issue view "$NUMBER" -R "$REPO" --comments` or `gh pr view "$NUMBER" -R "$REPO" --json title,body,state,url`, after resolving the actual number and repository. Read chat or agent transcripts only under their access rules. Record accessible sources and unavailable ones; save a short synthesis, not raw messages.

Choose a unique `<slug-id>` from the user's intent, following [plan-spec](../plan-spec/SKILL.md). For example, "investigate why checkout retries fail" becomes `investigate-checkout-retries`; the repository belongs in `Home`, not the slug. Reuse a matching unresolved draft rather than minting a new ID. Run `mkdir ".plans/drafts/$ID"` only after confirming the path is absent across all states. Write `plan.md` in plan-spec format. Put the original request and source links under Request, the owner, surroundings, open questions, and next action under Current position, and dated evidence and decisions under Journal. Keep hypotheses labeled. Do not invent approvals, deadlines, or owners. Update `.plans/README.md` and the owning coordinator's note in the same turn. Return the draft path and next question. Capture alone does not write a spec or dispatch work.
