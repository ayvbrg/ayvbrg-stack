# Progress tracking

Keep the selected plan's progress record current as part of executing the work. Assigned workers use their caller-provided records; untracked read-only tasks use a local checklist. The workspace tracker owns record paths, status vocabulary, write ownership, and delivery gates.

## Assign ownership

Before work starts, identify each record and its writer. A worker owns its assigned checklist and progress record. The main thread owns shared plan and ticket state unless the tracker assigns another writer.

Include the record paths, ticket IDs, and tracking owner in each worker brief. When a worker cannot access the tracker, require its result to contain the proposed updates and evidence for the main thread.

## Record progress

Mark assigned work in progress before execution. After each verified step, update its checklist and record the check result or evidence link before starting the next step. Record a failed check or blocker with the unfinished work and next action. Keep skipped steps with their reasons.

Before returning a result, reconcile every assigned item with the actual outcome. Include the updated record paths, completed ticket IDs, checks, blockers, and next action in the result. A worker's completion report leaves shared tickets pending main thread acceptance.

## Accept results

After verifying a worker result, the main thread records the accepted outcome in the shared tracker before advancing dependent work. Update affected ticket statuses and acceptance checkboxes with verification evidence. Update the plan's current position and the session's progress record when they exist. Rejected or failed work remains unfinished with its blocker and next action recorded.

## Finish or hand off

Before a final reply, pause, handoff, or context compaction, read the records for the assigned scope and reconcile them with the evidence. Every completed item needs its required verification. Every unfinished item needs its current state and next action. Apply the declared delivery gate separately from ticket completion.

Save updates in the authoritative records when accessible. If access or ownership prevents an update, retain the proposed changes and evidence in an accessible record and report the tracking limitation. Continue dependent work when its implementation prerequisites are verified; an unavailable tracker does not undo completed work or create a new permission gate.
