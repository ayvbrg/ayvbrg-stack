---
name: plan-add
description: Capture a request or source link as a local plan draft without designing or dispatching the work.
---

# Capture a request

Read [plan-spec](../plan-spec/SKILL.md) first, then the selected tracker, `.scratch/notes.md`, and the supplied source. If the layout is missing, run [init-ayvbrg-skills](../init-ayvbrg-skills/SKILL.md) for that project.

1. Search all lifecycle folders before creating a file. Set `TERM` to a literal ticket ID, URL, or distinctive phrase:

   ```sh
   rg -n -F --hidden --no-ignore -- "$TERM" .scratch
   rg --files --hidden --no-ignore .scratch/done .scratch/discarded
   ```

   No match is valid. Add evidence to an existing plan for the same outcome while preserving its lifecycle. Link distinct requests instead of merging them.

2. Preserve the user's task shape. Record the concrete symptom or outcome, source, environment, entry point, and uncertainties. A request to debug or investigate is not permission to implement or deploy. Use project terminology.

3. Write the lightweight draft from plan-spec to `.scratch/drafts/<id>.md` using the project's naming convention. Retain useful original phrasing. Do not invent implementation decisions, owners, deadlines, approvals, or results.

4. Read linked sources only as needed. For a GitHub issue:

   ```sh
   gh issue view "$NUMBER" -R "$REPO" --comments
   ```

   Resolve both values from the actual URL. Read a supplied Slack thread or tracker item through the installed connector. Record unavailable access. Capture does not require a broad history search.

5. Run plan-spec's after-write checks. Add the draft to the index and its next question to coordinator notes.

Return the draft path and unresolved question. Stop before product edits, team-facing publication, or notifications. Wayfinder or grilling establishes decisions; [to-spec](../to-spec/SKILL.md) later synthesizes them into this same file.
