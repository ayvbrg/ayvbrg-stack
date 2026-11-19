---
name: plan-add
description: Capture a request or idea as a local draft plan with relevant prior work and a bounded workspace snapshot.
---

# Capture a draft

1. **Read** [plan-spec](../plan-spec/SKILL.md) and the tracker.
2. **Search every state** for each distinctive word in the request (a service, symbol, or issue ID) with `rg -n -i -F --hidden -- "$QUERY" .plans`. An active plan with the same intent is reused: claim it per [Main thread and resumption](../plan-spec/SKILL.md#main-thread-and-resumption), journal the new wording, and return. A match in `done` or `discarded` is a precedent to link.
3. **Snapshot** what the request touches: its files, matches, `git log -n 10 --oneline -- "$AREA"`, and supplied issues or PRs through `gh`. Read transcripts under the [transcript rule](../../rules/transcripts.md). Summarize for Current position, naming the sources you could not reach.
4. **Create** the draft under the shared-record lock. Recheck that the slug is free in every state, write `.plans/drafts/<slug-id>/plan.md` with this session as `Main session`, and link it under Drafts in `.plans/README.md`. Record an approval, deadline, or owner only when a source states it.
5. **Return** the draft path and the next open question.
