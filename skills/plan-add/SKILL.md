---
name: plan-add
description: Save an idea as a local draft with prior work, relevant service messages, and a bounded snapshot of its surroundings.
---

# Capture a request

Read [plan-spec](../plan-spec/SKILL.md) and its session-ownership reference first, then the selected tracker, your own notes and inbox, and the supplied source. If the layout is missing, run [init-ayvbrg-skills](../init-ayvbrg-skills/SKILL.md) for that project.

1. Search existing plans, including `done/` and `discarded/`, before creating a folder. Set `TERM` to a literal service name, ticket ID, URL, or distinctive phrase:

   ```sh
   rg -n -F --hidden --no-ignore -- "$TERM" docs/plans
   rg --files --hidden --no-ignore docs/plans/done docs/plans/discarded
   ```

   Read matching parent plans, not just snippets. Maps and tickets are context, not duplicate plans. Reuse the same unresolved draft; link completed precedents or a distinct new outcome instead of reopening old work.

2. Take a bounded snapshot of the relevant service: current behaviour, entry points, tests, configuration names, related work, known dependencies, and unanswered questions. Use the repository map, `rg --files "$SERVICE_PATH"`, and `rg -n -F -- "$TERM" "$SERVICE_PATH"` with observed paths. For a Git repository, inspect relevant recent changes with `git -C "$REPO_PATH" log -n 10 --oneline -- "$SERVICE_PATH"`. Capture dated observations and source paths, not a source-tree dump or secret values. Separate facts from hypotheses.

3. Search the user's relevant service messages through the installed connector. For Slack, resolve their identity and use `slack_search_public` with author, service, and known project channel filters, then `slack_read_thread` for matches. Ask before private-channel or DM search when the connector requires consent. For linked GitHub issues:

   ```sh
   gh issue view "$NUMBER" -R "$REPO" --comments
   ```

   Resolve both values from the actual URL. Follow the transcript rule for stored agent chats; this skill does not grant unrestricted history access. Record the search scope, unavailable sources, and useful links. Save a short factual synthesis, not raw messages.

4. For a new draft, choose an unused project ID and run `mkdir "docs/plans/drafts/$ID"`. Write `plan.md` with plan-spec's metadata, Request, Surroundings, Sources, and Open questions. For a reused draft, add evidence as its owning coordinator, or send it to that coordinator's inbox. Retain the original idea, even when vague. Do not invent decisions, approvals, deadlines, or owners.

5. Run plan-spec's after-write checks. Record the draft and its next question in your own coordinator notes.

For a capture-only request, return the draft path and useful observations, then stop. Capture does not itself launch Wayfinder or grilling, choose a design, write a spec, or dispatch work. When a broader workflow called this skill, return the draft to that caller so it can continue the requested outcome.
