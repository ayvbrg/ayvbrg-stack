---
name: improve-codebase-architecture
description: "Use when the user wants to find and compare architectural improvements, identify shallow modules or poor testability, or choose a codebase deepening opportunity to explore before implementation."
disable-model-invocation: true
---

# Improve codebase architecture

Find architectural friction and propose deepening opportunities: refactors that turn shallow modules into deep ones. The aim is testability and code that agents can navigate.

Use the project's domain model and the shared architecture vocabulary:

- Run [Codebase design](../codebase-design/SKILL.md). Use its exact vocabulary and principles throughout exploration, the report, and the design discussion.
- Use `CONTEXT.md` for domain names. If it defines "Order," write "the Order intake module." Use ADRs in `docs/adr/` to understand existing decisions.

## Process

### 1. Explore

**Scope before you scan.** Deepening a module makes future changes easier. Give recently changed code extra weight when choosing where to look:

- If the user named a module, subsystem, or pain point, use that scope.
- Otherwise, inspect a substantial stretch of commit history with `git log --oneline`. Prioritize files and areas that change repeatedly. Broaden the scan if changes are scattered with no clear concentration.

Read the project's domain glossary (`CONTEXT.md`) and any ADRs in the area you're touching first.

Dispatch one Architecture explorer through [Delegate roles](../ayvbrg-mode/references/delegates.md) to explore the selected scope. Give it the relevant domain context, ADRs, and Codebase design vocabulary and principles. Use these questions to guide exploration without treating them as a rigid checklist:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the deletion test from [Codebase design](../codebase-design/SKILL.md#principles) to each suspected shallow module. If deletion makes complexity disappear, the module was a pass-through. If complexity reappears across callers, the module was earning its keep.

### 2. Present candidates as an HTML report

Write a single HTML file in the OS temp directory. Resolve the directory from `$TMPDIR`, falling back to `/tmp`, or use `%TEMP%` on Windows. Write to `<tmpdir>/architecture-review-<timestamp>.html` so each run gets a fresh file outside the repo. Open it with `xdg-open <path>` on Linux, `open <path>` on macOS, or `start <path>` on Windows. Tell the user the absolute path.

Use Tailwind and Mermaid via CDN. Mix Mermaid call graphs, dependency graphs, and sequences with custom CSS and SVG visuals for mass diagrams, cross-sections, and collapsed call graphs. Give every candidate a before-and-after visualization. Follow [HTML report format](HTML-REPORT.md) for the scaffold, diagram patterns, and style.

For each candidate, render a card with:

- **Files**: the files and modules involved
- **Problem**: why the current architecture is causing friction
- **Solution**: plain English description of what would change
- **Benefits**: explained in terms of locality and leverage, and how tests would improve
- **Before and after diagram**: side-by-side visuals that show the shallowness and the proposed deepening
- **Recommendation strength**: one of `Strong`, `Worth exploring`, `Speculative`, rendered as a badge

End the report with a **Top recommendation** section: which candidate you'd tackle first and why.

If a candidate contradicts an ADR, include it only when the observed friction warrants revisiting that decision. Mark the conflict in the card and explain why the ADR deserves another look.

When the request is to compare or choose opportunities, defer interface proposals and ask which candidate the user wants to explore. When the request already asks to implement the best improvement, choose the top supported candidate, record why, and continue to design without another selection checkpoint.

### 3. Grilling loop

After the candidate is selected by the user or by the broader implementation request, run [Grilling](../grilling/SKILL.md) when unresolved product or architecture intent needs a live interview. Otherwise record the resolved constraints, dependencies, deepened module, seam, and surviving tests directly.

Run [Domain modeling](../domain-modeling/SKILL.md) to record resolved terms and decisions during the discussion:

- **Naming a deepened module after a concept not in `CONTEXT.md`?** Add the term to `CONTEXT.md`. Create the file lazily if it doesn't exist.
- **Sharpening a fuzzy term during the conversation?** Update `CONTEXT.md` right there.
- **User rejects the candidate for a lasting reason?** Record an ADR when the request includes documenting the architecture decision and a future explorer needs the reason. Otherwise include the ADR proposal in the report. Skip temporary reasons such as "not worth it right now" and self-evident ones.
- **Want to explore alternative interfaces for the deepened module?** Use Codebase design's [Design it twice](../codebase-design/DESIGN-IT-TWICE.md) parallel subagent pattern.
