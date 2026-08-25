### Investigation

**Read-only. The deliverable is a cited answer, not a change.** Resist the pull to start fixing what you find.

1. Pin the question. One sentence, and the form of answer that would settle it. "How does X work", "why is Y shaped this way", "what would this change break", "should we do A or B".
2. Fan out only when the question needs independent lanes. Call the Skill tool with `how` for runtime flow and ownership, `why` for design rationale and regression history, and `blast-radius` for what a change reaches beyond its diff. Run only the lanes the question needs, in parallel when more than one is needed, and combine what they return.
3. Ground every claim in a real `file:line`. A search that finds nothing is a finding, so record it. Never invent a caller, a flag, or an API.
4. Grade your confidence and say where each fact stopped. You said so. You pointed at the line. You showed the bad case cannot happen. You ran it. You reproduced it in the running system. Anything you could not get to "you ran it" is marked unproven rather than rounded up.
5. When the question is a fork between two designs and the evidence does not settle it, run the **Prototype** playbook rather than asking. When the fork is contested and expensive, take it to the user rather than deciding it yourself.

**Reply.** The answer, the evidence behind it with real citations, the confidence level of each load-bearing fact, and what you checked and cleared.
