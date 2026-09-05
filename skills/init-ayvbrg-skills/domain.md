---
layout: single-context
context-entry: CONTEXT.md
adr-roots:
  - docs/adr
---

# Domain documentation

Read the context entry relevant to the code being changed. Read ADRs from the listed roots when they touch that area. Missing paths are not an error.

For `single-context`, `CONTEXT.md` is the repository glossary and domain map. For `multi-context`, set `context-entry` to `CONTEXT-MAP.md`; it points to the relevant per-context `CONTEXT.md` files. Keep system-wide ADRs in `docs/adr/` and list any context-specific ADR roots in frontmatter.

Use the glossary's terms in code, tests, issues, and plans. When a real concept is missing or a decision changes, use `domain-modeling` to update the context document or record an ADR. Surface contradictions with an existing ADR instead of silently overriding it.
