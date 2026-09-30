---
name: plan-add
description: Capture a request or idea as a local draft plan with relevant prior work and a bounded workspace snapshot.
---

# Capture a draft

Read [plan-spec](../plan-spec/SKILL.md), the selected tracker, progress, and relevant inbox messages. Locate the repository with `git rev-parse --show-toplevel`. Search all states before creating a duplicate: `rg -n -F --hidden -- "$TERM" .plans` and `rg --files --hidden .plans/done .plans/discarded -g 'plan.md' | sort`, where `TERM` is the request's distinctive service, symbol, or issue ID. Read matching plans in full. Reuse an unresolved draft or link a finished precedent.

Before changing an existing match, follow [Main thread and resumption](../plan-spec/SKILL.md#main-thread-and-resumption). A stale or missing owner record does not require a duplicate plan.

Take a bounded snapshot using observed paths: `rg --files "$AREA"`, `rg -n -F -- "$TERM" "$AREA"`, and `git log -n 10 --oneline -- "$AREA"` when useful. Follow supplied issue or PR links with `gh issue view "$NUMBER" -R "$REPO" --comments` or `gh pr view "$NUMBER" -R "$REPO" --json title,body,state,url`, after resolving the actual number and repository. Read chat or agent transcripts only under their access rules. Record accessible sources and unavailable ones; save a short synthesis, not raw messages.

Choose a unique `<slug-id>` from the user's intent, following [plan-spec](../plan-spec/SKILL.md). For example, "investigate why checkout retries fail" becomes `investigate-checkout-retries`; the repository belongs in `Home`, not the slug. Reuse a matching unresolved draft rather than minting a new ID. Under the shared-record lock, recheck that the ID is absent across all states, then run `mkdir ".plans/drafts/$ID"`, write `plan.md` in plan-spec format with this main thread's `Main session`, and merge its link into `.plans/README.md`. Put the original request and source links under Request, the owner, surroundings, open questions, and next action under Current position, and dated evidence and decisions under Journal. Keep hypotheses labeled. Do not invent approvals, deadlines, or owners. Return the draft path and next question. Capture alone does not write a spec or dispatch work.
