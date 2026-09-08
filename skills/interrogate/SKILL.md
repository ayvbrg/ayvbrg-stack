---
name: interrogate
description: "Use for requested reviews of code, diffs, branches, pull requests, designs, or in-progress work. Defaults to one combined code review. Callers can explicitly select adversarial mode."
disable-model-invocation: true
---

# Interrogate

Review the requested target without editing it. Select the mode before loading its instructions. An explicit user choice takes precedence over a workflow's default.

## Route

- **`mode=ordinary` is the default.** Plain `$interrogate`, "review this PR", "review since main", and requests for thorough reviews use [Ordinary review](references/ordinary.md). The current agent checks correctness, requirements, and repository standards together.
- **`mode=adversarial` is explicit.** Use [Adversarial review](references/adversarial.md) when the user asks for it or the calling workflow selects it. Work until done's required adversarial review selects this mode. Naming `$interrogate` alone selects ordinary review.

## Prepare context in every mode

Read and complete [Review context](references/context.md) before judging or dispatching reviewers in either mode. A supplied handoff may satisfy its steps after you verify the target identities, read the applicable sources, and record gaps. Reusing context does not skip these obligations or start another intake or panel inside a reviewer leaf.

For PR targets, [PR review](references/pr-review.md) owns intake, context preparation, revision checks, authorized posting, and cleanup. Prepare the shared context at its target-and-sources stage. For other targets, prepare it directly. Then execute only the selected mode's instructions.

Honor a user-specified review method or reviewer count. Routine implementation, cleanup, publication, and confidence questions stay with the owning workflow unless the user requests a review or a workflow explicitly calls one.
