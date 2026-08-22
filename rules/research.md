---
description: Where durable findings from outside the working repo are recorded. Fires before writing up a fact about a third-party API, another codebase, a library's behavior, or prior art.
globs:
alwaysApply: false
---

# Research

Durable findings from outside the working repo live in the research vault at
`$RESEARCH_VAULT` (`~/.research`). A repo points at the vault rather than keeping
its own copy, so it never grows a `docs/research/` directory.

The `research` skill owns reading, writing, and refreshing the vault.

Reading a repository produces a vault page pinned to the commit you read. Citing
a web page means capturing it first and citing the capture. A claim that cannot
name its commit or capture is an inference, so label it one.
