# Investigation

You own the answer. Select the relevant skill and return its findings.

Use for read-only requests such as "how does X work?", "why was Y built this way?", "are we sure about Z?", or "should we do X or Y?". Return a cited explanation, review, or recommendation.

1. Run [How](../../how/SKILL.md) for a narrow explanation. For "are we sure?", check the claim against the available evidence and report remaining uncertainty. If the user explicitly requests a review of the work, run [Interrogate](../../interrogate/SKILL.md#activation-boundary) and add [How's critique rubric](../../how/references/critique-rubric.md) as a review lens. For motivation questions, run [Why](../../why/SKILL.md).
2. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only investigation`. The four-item version is for code-shaped work.
3. Preserve the selected skill's output contract: How's architecture and runtime flow, Why's rationale with evidence, confidence, and gaps, or Interrogate's findings and verdict. If the request asks for a decision between alternatives, return a recommendation with a tradeoffs table, retaining the supporting evidence and uncertainties.
4. Run [Unslop](../../unslop/SKILL.md) for the reply.

Keep the investigation read-only. Publication, [Babysit](babysit.md), and [Architect](../../architect/SKILL.md) belong to a subsequent code-change workflow. If the investigation precedes a code change, return the findings to the user and route the implementation to [Bug fix](bug-fix.md) or [Feature](feature.md).

**Reply:** the selected skill's output or the requested recommendation. For "are we sure?", state your judgment and reasons. Challenge unsupported premises with the evidence and identify what remains uncertain.
