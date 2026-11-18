---
name: plan-add
description: Capture a request or idea as a local draft plan with relevant prior work and a bounded workspace snapshot.
---

# Capture a draft

1. **Read.** [Plan spec](../plan-spec/SKILL.md) and the tracker.
2. **Search every state.** For each distinctive word in the request (a service, symbol, or issue ID), run `rg -n -i -F --hidden -- "$QUERY" .plans`. Read each matching plan in full, with its progress and inbox messages. A plan in `drafts`, `next`, or `open` with the same intent is reused: claim it per [Main thread and resumption](../plan-spec/SKILL.md#main-thread-and-resumption), add the new wording as a Journal entry, and go to step 5. A match in `done` or `discarded` is a precedent to link.
3. **Snapshot the surroundings.** Set `AREA` to the directories the request touches, then run `rg --files "$AREA"`, `rg -n -i -F -- "$QUERY" "$AREA"`, and `git log -n 10 --oneline -- "$AREA"`. Follow supplied links with `gh issue view "$NUMBER" -R "$REPO" --comments` or `gh pr view "$NUMBER" -R "$REPO" --json title,body,state,url`. Read transcripts under the [transcript rule](../../rules/transcripts.md). Write a short synthesis for Current position, listing the sources you reached and the ones you could not.
4. **Create the draft.** Choose the slug per plan-spec. Under the shared-record lock, recheck that the slug is absent from every state, run `mkdir ".plans/drafts/$SLUG"`, write `plan.md` with this session as `Main session`, and link it under the Drafts heading of `.plans/README.md`. Request holds the original request and source links. Current position adds the synthesis and the open questions to plan-spec's fields. Journal holds the dated evidence and decisions. Delivery and Resolution stay empty headings. Record an approval, deadline, or owner only when a source states it.
5. **Return** the draft path and the next question. Capture ends at the draft.
