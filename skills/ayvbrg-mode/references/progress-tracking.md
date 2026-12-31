# Progress tracking

Work that belongs to a plan keeps the plan current as it runs. Work with no plan uses the session's own todo list.

**At the start,** the owner session sets `state` to `open` and `owner` to itself in `spec.md`. When `owner` names another session that is still live, report that and stop. Only the owner session edits the spec and tickets.

**The brief** gives the worker the absolute paths of the spec and its tickets, and of `artifacts/<slug>/` for its notes and evidence.

**The worker** checks each step before it starts the next, and keeps skipped steps with their reasons. Its result names, for every assigned ticket, the outcome, the checks it ran, the evidence paths, and any blocker with the next action.

**The owner session** checks a result before it records one, then updates the ticket's `state`, `pr` and boxes. Rejected or failed work stays unfinished, with its blocker and next action in the ticket. A decision that changes the plan edits the spec and adds a dated line to `## Log`. When the plan can't be written, put the proposed update in the reply and carry on with work whose blockers are verified.
