---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
disable-model-invocation: true
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones, for testability and AI-navigability.

Call the Skill tool with "codebase-design" for the vocabulary and its principles (the deletion test, "the interface is the test surface", "one adapter = hypothetical seam, two = real"). Use exactly: module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality. Never substitute component, service, unit, layer, or wrapper for module; API or signature for interface; boundary for seam. Domain nouns come from `GLOSSARY.md`: if it defines "Order", say "the Order intake module", not "the FooBarHandler" or "the Order service". ADRs in `docs/adr/` record decisions this skill does not re-litigate.

## Steps

### 1. Explore

**Scope before you scan (YAGNI).** Deepening pays off in future changes, so weight recently changed code:

- If the user named a direction (a module, subsystem, or pain point), take it.
- Otherwise walk back a good stretch of `git log --oneline` for hot spots, the files and areas that keep coming up, and look there first. If changes are scattered with no hot spot, widen the net.

Read `GLOSSARY.md` and the ADRs for that area. Then spawn a sub-agent with a fresh context window to walk the code organically and note friction:

- Where does one concept need bouncing between many small modules?
- Where are modules **shallow**?
- Where were pure functions extracted for testability while the bugs hide in how they're called (no **locality**)?
- Where do tightly coupled modules leak across their seams?
- What is untested, or hard to test through its current interface?

Apply the **deletion test** to each suspect: a candidate is one whose deletion would concentrate complexity, not just move it.

### 2. Present candidates as an HTML report

Write one self-contained HTML file per [HTML-REPORT.md](HTML-REPORT.md) to `<tmpdir>/architecture-review-<timestamp>.html`, outside the repo, resolving `<tmpdir>` from `$TMPDIR`, falling back to `/tmp` (`%TEMP%` on Windows). Open it (`xdg-open <path>` on Linux, `open <path>` on macOS, `start <path>` on Windows) and give the user the absolute path.

Surface a candidate that contradicts an ADR only when the friction warrants reopening the ADR, and mark it in the card: _"contradicts ADR-0007, but worth reopening because…"_. Skip theoretical refactors an ADR forbids.

Propose no interfaces yet. Once the file is written, ask: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, call the Skill tool with "domain-modeling" and "grilling" to walk the decision tree: constraints, dependencies, the shape of the deepened module, what sits behind the seam, which tests survive. Keep the domain model current as decisions crystallize:

- **Naming a deepened module after a concept missing from `GLOSSARY.md`, or sharpening a fuzzy term?** Update `GLOSSARY.md` right there, creating it if absent.
- **User rejects the candidate with a load-bearing reason?** Offer: _"Want me to record this as an ADR so future architecture reviews don't re-suggest it?"_ Offer only when a future explorer would need the reason; skip ephemeral ("not worth it right now") and self-evident ones.
- **Exploring alternative interfaces?** Call the Skill tool with "codebase-design" and use its design-it-twice pattern.
