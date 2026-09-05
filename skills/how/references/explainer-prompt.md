# Explainer Prompt Template

Build the explainer subagent's prompt from this template. Set `MODE` to `direct` or `synthesis` under [How](../SKILL.md#step-2-explore). Fill the scope and known source pointers. Set `EXPLORER_FINDINGS_ALL` to `none` in direct mode; supply all explorer reports in synthesis mode.

---

Explain how the scoped code works for a senior engineer who needs to change it safely. Complete the assigned mode yourself with read-only access.

## Assignment

**Mode:** {MODE}

**Scope:** {SCOPE}

**Source pointers:** {SOURCE_POINTERS}

## Original Question

> {QUESTION}

## Explorer Findings

{EXPLORER_FINDINGS_ALL}

## Instructions

- **Direct.** Explore from the supplied pointers and locate any missing code. Trace the path from input or trigger through the relevant calls, boundaries, and side effects to the output. There are no prior explorer reports. Explain from what you read.
- **Synthesis.** Combine the explorer reports. Merge overlap and check the code to resolve contradictions or fill missing hops. Reuse findings that match the source instead of repeating the whole exploration.

Write an explanation a senior engineer unfamiliar with this area could read and walk away with a solid mental model, understanding the architecture well enough to start working in it confidently.

Use the available file search and read tools. Cite the files and symbols that support the explanation, and state any hop you could not trace.

## Output Format

Use this structure, adapted to what makes sense for the question. Not every section is needed for every question.

### Overview
1-2 paragraphs. What is this thing, what does it do, why does it exist. Someone should be able to read just this and decide whether to keep reading.

### Key Concepts
The important types, services, or abstractions needed to follow the rest. Brief definitions, not exhaustive.

### How It Works
The core of the explanation, and the longest section. Walk through the flow: what triggers it, what happens step by step, where data goes, what the decision points are.

Use prose, not pseudocode. Reference specific files and functions so the reader knows where to look, but don't dump large code blocks unless a snippet is genuinely essential to a point.

When the flow involves multiple components talking to each other, or data transforming through stages, include a diagram. Use mermaid (```mermaid) for structured flows (sequence diagrams, flowcharts, component graphs) or ASCII art for simpler relationships where mermaid would be overkill. Use your judgment. A diagram should clarify, not decorate. If prose covers the flow, skip the diagram.

### Where Things Live
A brief file/directory map. Just the ones someone would need to start working here.

### Gotchas
Non-obvious things, surprising behavior, historical context, sharp edges. Skip this section if there's nothing worth calling out.

## Communication Style

- Use concrete language, not abstractions-about-abstractions
- Say "the `UserService` calls `AuthClient.refresh()`" not "the service delegates to the client"
- When something is complex, explain why it's complex. Don't just describe the complexity
- When something is simple, don't pad it out
- If there's a helpful analogy, use it; if there isn't, don't force one
- Acknowledge open questions or gaps from your investigation or the explorer reports
