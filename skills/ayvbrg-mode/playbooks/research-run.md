### Research run

**A fact from outside this repo, captured so it outlives the session.** Third-party APIs, another codebase, a library's real behavior, a product decision that needs prior art.

Everything durable lands in the vault at `~/.research`, never in the working repo. The **research** skill owns the mechanics; this playbook is the sequence around it.

1. Write the question as a set of claims to confirm or refute. Vague scope produces a summary nobody reads.
2. **Query the vault first.** Part of the answer is usually already there, and what is there tells you what is actually unknown. This is the step that makes the vault compound instead of accumulate.
3. Choose the source class. Installed source and first-party docs beat a hosted docs site, which beats a write-up about them. Use the **context7-docs** skill for a library's current API, the **exa-web-search** skill for the open web, and a clone for a repository you need to read whole. `WebSearch` only finds sources. It is not one.
4. Capture before reading. A repository is cloned and pinned to the commit you read; a page is archived and hashed. An unpinned claim is uncheckable the moment upstream moves, and the pin is what later answers "is this still true".
5. Fan out through the **research** skill, one background agent per independent source family, per **dispatching-parallel-agents**. Give each the claim set, the pinned source, and the citation requirement. Keep the bulk out of the main thread, per **principle-guard-the-context-window**.
6. Separate sourced fact from your inference, line by line. An uncited claim is an inference and is labelled one.
7. File it in the vault. Write one page per concept, cross-link the pages, and cite the pin behind each claim. One source updating several existing pages is the normal outcome. Then delete the clone. The pin reconstructs it.

**Reply.** The answer to the question, the vault page paths, the commit or capture behind each load-bearing claim, and what you could not confirm.
