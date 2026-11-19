---
name: research
description: Investigate a question using high-trust primary sources and file reusable findings in the configured wiki. Use when the user wants a topic researched, documentation or API facts gathered, or reading legwork delegated.
---

# Research

Resolve the wiki from `AGENT_RESEARCH_VAULT` when set. Otherwise use `/mnt/data1/ayushman/codes/dashverse-workspace/wiki`. Require `AGENTS.md`, `index.md`, and `research/SCHEMA.md` at that path. If the wiki is unavailable, report the path and the missing file.

Read the wiki's `AGENTS.md`, `.docs/research.md`, `.docs/security.md`, and `research/SCHEMA.md`. Search `index.md` and the relevant notes before investigating. Use primary sources for new claims and recheck existing findings when the answer depends on current behavior.

Start a fresh background research agent through the host's delegation workflow. Pass the resolved wiki path and its research contract. Have the agent return findings and citations. File the reusable synthesis once in the wiki's existing research note or under `research/`, following its schema and capture rules. Link the finished note in the reply.
