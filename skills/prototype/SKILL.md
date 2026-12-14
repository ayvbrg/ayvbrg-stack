---
name: prototype
description: Prototype a design question with throwaway code. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.
---

# Prototype

A prototype is **throwaway** code that answers one question. The question picks the branch:

- **"Does this logic / state model feel right?"** → read [LOGIC.md](LOGIC.md).
- **"What should this look like?"** → read [UI.md](UI.md).

Take the question from the prompt or surrounding code, or ask if the user is around. If it stays ambiguous and the user is unreachable, pick by the surrounding code (a backend module → logic; a page or component → UI) and state the assumption at the top of the prototype.

## Rules for both branches

1. **Marked throwaway.** Put it next to the module or page it serves, named so a casual reader sees it is a prototype. Throwaway UI routes follow the project's routing convention.
2. **One command to run.** A UI prototype starts from the project's task runner (`pnpm <name>`, `python <path>`, `bun <path>`); a logic demo is one HTML file the user double-clicks.
3. **In-memory state.** If the question explicitly involves a database, use a scratch DB or local file named "PROTOTYPE, wipe me".
4. **Runnable, not polished.** No tests, no abstractions, and error handling only where it keeps the prototype running.
5. **Surface the state.** Render the full relevant state after every action (logic) or variant switch (UI).
6. **Capture it when done.** Fold the validated decision into the real code. Commit the prototype itself, as a **primary source**, to a throwaway branch out of main, and leave a context pointer to that branch on the implementation issue. Record the verdict and the question it settled in the issue or a commit. Main keeps only the validated decision.
