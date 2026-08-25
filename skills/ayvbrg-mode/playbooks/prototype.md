### Prototype

**Throwaway code that answers one question.** Reach for it whenever you are about to ask the user something a running artifact could answer instead. The ask is the slow path, and a sketch hands them a result to react to rather than a decision to make.

1. Write the question down in one sentence, and write what each possible answer would change. A prototype with no question attached becomes an unfinished feature.
2. Call the Skill tool with `prototype`. It branches on the question. "Does this logic or state model feel right" builds a single shareable HTML file that pushes the state machine through the hard cases. "What should this look like" builds several radically different variations on one route, switchable from a bar in the page.
3. Keep it throwaway and mark it so. No tests, no error handling past what makes it run, no abstractions. One command to start it.
4. Surface the state after every action, so the answer is visible rather than inferred.
5. Answer the question. State the verdict and the evidence behind it. An inconclusive prototype is a real result, so say that rather than picking the option you started out liking.
6. Fold the validated decision into the real code. Commit the prototype itself to a throwaway branch out of main, and leave a pointer to that branch on the implementation issue. Main keeps the decision and none of the sketch.
7. When the decision is genuinely a product or preference call that no experiment settles, that is the one to take to the user. Take it with the prototype in hand.

**Reply.** The question, the verdict, the evidence that settled it, and where the sketch lives.
