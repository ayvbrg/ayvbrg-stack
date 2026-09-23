### Prototype

**Own the decision. The prototype is a throwaway instrument; Feature owns the real build.**

1. Name the question the prototype must answer: layout, interaction, density, state behavior, or timing. If no decision needs an observation, route to Feature.
2. When the design space is open, gather prior art and offer distinct directions. Record the choice to compare before building.
3. Run [Prototype](../../prototype/SKILL.md) through the skill-dispatch rule for a UI or state-model question. Its UI and logic references own artifact shape and build commands. For a pure timing question outside those branches, build the smallest disposable measurement directly. Link the artifact from the selected `.plans` map or plan when one exists.
4. Observe every variant on the matching surface. For UI, capture each variant and drive its interaction. For logic or timing, record the output or measured timing that answers the question. The observation is the check.
5. Present the variants, evidence, tradeoffs, and recommendation. Record the user's verdict when given. Hand the chosen direction to Feature or `architect` for production implementation.

**Reply:** the decision, variants, observed evidence, tradeoffs, recommendation, and runnable artifact path. State that the prototype is disposable.
