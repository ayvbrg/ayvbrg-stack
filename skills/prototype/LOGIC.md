# Logic prototype

One self-contained HTML file, a **shareable demo**, that lets anyone drive a state model by clicking buttons. It answers questions of business logic, state transitions, or data shape: "does this state machine handle X then Y?", "can this data model represent…?", "what should this API feel like?". For "what should this look like", use [UI.md](UI.md).

## Steps

1. **State the question.** One paragraph naming the state model and the question, in a visible intro at the top of the demo, not only a comment, so the answer can be checked later.
2. **Isolate the logic in a pure module.** One `<script>` block holding a small module that could drop into the real codebase. Pick the shape the question needs, not the one easiest to wire:
   - **Pure reducer** `(state, action) => state`: discrete events over one state value.
   - **State machine**: "which actions are legal right now" is part of the question.
   - **Pure functions** over a plain data type: no implicit current state.
   - **Class or module with a clear method surface**: the logic owns ongoing internal state.

   Done when the module touches no DOM, `document`, or button handlers: the page calls into it and nothing flows back, so it lifts out unchanged.
3. **Build the page.** Plain inline HTML/CSS/JS with no framework, bundler, or server, so it opens by double-click and survives being emailed. Write every label in **domain language** for a non-developer (designer, PM, domain expert). Top to bottom:
   1. **Title and one-line explanation**: the question from step 1.
   2. **Current state**: a readable panel of labelled fields, not raw JSON, re-rendered after every click, calling out what just changed where that helps.
   3. **Free-play buttons**: one per action, always available, each dispatching its action and re-rendering.
   4. **Guided walkthroughs**: one **scenario** per tab, with a plain-language description of the setup and what to watch for, then its ordered buttons. Each click performs that action and advances. Starting a walkthrough resets to a known initial state. Choose scenarios that show the awkward cases, such as the happy path, a tricky edge case, and an attempt at something that should be illegal.

   Style it restrained: clean typography, generous spacing, one accent colour, no animation.
4. **Hand it over.** Send or open the file. Reactions like "wait, that shouldn't be possible" are bugs in the idea, the point of the exercise. Add actions or scenarios when asked.
5. **Capture** per the [SKILL](SKILL.md): the validated reducer, machine, or function set lifts into the real module; the HTML shell goes to the throwaway branch, where it stays re-runnable.

The prototype answers one question: leave "what if we support X later" out. The HTML shell never ships to production; only the logic module is worth keeping.
