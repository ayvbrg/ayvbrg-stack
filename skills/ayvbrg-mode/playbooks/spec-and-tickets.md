### Spec and tickets

**Turn a settled discussion into something an agent can build from.** The input is a conversation that already reached shared understanding. When it has not, run the **grilling** skill first, or the **grill-with-docs** skill when the decisions deserve ADRs as they land.

1. Confirm the repo is configured. The tracker and the triage label vocabulary come from `docs/agents/issue-tracker.md`. When it is missing, the fix is the **setup-matt-pocock-skills** skill, not guessing at labels.
2. Run the **to-spec** skill. It synthesizes what the conversation already settled rather than interviewing you again. Use the project's domain glossary throughout and respect the ADRs in the area.
3. Sketch the test seams as part of the spec, and prefer existing seams to new ones at the highest point you can reach. Fewer seams across the codebase is the goal, and one is ideal. Check the seams against the user's expectations before publishing.
4. Publish the spec to the tracker with the `ready-for-agent` label.
5. Run the **to-tickets** skill to break the spec into tracer-bullet tickets. Each one is a vertical slice that ends in something observable, declares its blocking edges, and carries acceptance criteria an agent can check without asking.
6. Sequence them so each lands verifiable on its own, per **principle-sequence-verifiable-units**. A ticket that only makes sense alongside three others is one ticket wearing four numbers.
7. Triage the queue through the **triage** skill when tickets need categorising or verifying before an agent picks them up.

From here the queue goes to **Autonomous run**, or a single ticket goes to **Feature**.

**Reply:** the spec link, the ticket list with their blocking edges, the seams you chose, and what you deliberately left out of scope.
