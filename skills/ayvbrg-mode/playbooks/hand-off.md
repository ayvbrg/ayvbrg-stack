### Hand off

**You are stopping and someone else continues.** A different runtime, a fresh session, a colleague, or you tomorrow. Also the right move when context is about to compact mid-task.

1. Leave the work in a resumable state before you write anything. Commit what is coherent, note what is deliberately uncommitted and why, and name the branch and worktree the next agent should attach to. A handoff pointing at a dirty tree nobody can interpret is worse than no handoff.
2. Call the Skill tool with `handoff`. It writes the document to the OS temporary directory rather than the workspace, so the artifact does not leak into the repo.
3. Reference the artifacts rather than restating them. Specs, plans, ADRs, issues, commits, and diffs get a path or a URL. Duplicating them means the handoff goes stale the moment one of them changes.
4. Write what only this conversation knows. The decisions and the reasons behind them, what you tried that did not work and why, the dead ends worth not repeating, and the constraint the user stated that appears nowhere in the code.
5. Name the next concrete action. Not "continue the work" but the file, the command, and the outcome that ends the next step.
6. Include the suggested skills section, naming which skills the next agent should reach for and the playbook it should route to.
7. Redact secrets, keys, and personal data.
8. State what is verified and what is merely believed. The next agent will act on this document, so an untested claim carried forward as fact is the expensive failure here.

**Reply.** The document path, the branch and worktree to attach to, the next concrete action, and what is verified versus assumed.
