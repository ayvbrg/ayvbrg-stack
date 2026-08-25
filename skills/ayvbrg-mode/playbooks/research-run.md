### Research run

**A fact from outside this repo, captured so it outlives the session.** Third-party APIs, another codebase, a library's real behavior, a product decision that needs prior art.

1. Decide it is a research run at all. A question the checked-out code answers is an **Investigation**. This playbook is for what lives outside the working repo.
2. Call the Skill tool with `research` and follow its Research operation end to end. It owns the claim set, the vault query, the capture-before-reading rule, the fan-out, and where the page lands, and its source-routing table sends you to the Skill tool with `context7-docs` for a library's current API and `exa-web-search` for the open web. Do not restate its sequence here or improvise around it.
3. Fan the independent source families out by calling the Skill tool with `dispatching-parallel-agents`, so the bulk stays off this context window, per **principle-guard-the-context-window**.
4. Read what came back as claims rather than answers. A subagent citing a vault path is not evidence that the path says what the subagent said it says.

**Reply.** The answer to the question, the vault page paths, the commit or capture behind each load-bearing claim, and what you could not confirm.
