---
name: automate-me
description: "Use for automate me or requests to capture, create, update, or refresh a repeatable workflow as an agent playbook. Produces a discoverable playbook from the current task and user conventions."
---

# Automate me

Turn a repeatable task into one playbook. Keep the name `automate-me` as the entry point.

## Flow

1. **Ground the instructions.** Explicitly invoke the installed OpenAI Docs skill at `~/.codex/skills/.system/openai-docs/SKILL.md` for current GPT-6 prompting and agent-instruction guidance. Complete its official search-and-fetch phase before reading any other authoring reference or inspecting the target workspace. Only then explicitly invoke [Writing for agents](../writing-for-agents/SKILL.md), including its pointer and completion-criterion guidance. Use the host's native skill tool when available; otherwise read these exact files and follow their workflows under [Skill dispatch](../../rules/skills.md). Record the fetched sources and the guidance that affected the draft. If GPT-6 guidance is unavailable, report that gap and use only verified general guidance without substituting another model.
2. **Find the workflow.** Start from the current conversation, supplied artifacts, and the workspace's `docs/agents/playbooks/TOC.md` when present. Read matching playbooks in full. Update the existing workflow when its outcome matches; create one for a distinct outcome. Use stored history only when the user explicitly requests recall or a history search under [Transcripts](../../rules/transcripts.md). Ask only for missing intent that would change the workflow's outcome or boundaries.
3. **Choose the destination.** Preserve an existing playbook's path. A new workspace playbook goes in `docs/agents/playbooks/<outcome>.md`. Use ayvbrg-mode's bundled `playbooks/` only when the user requests a change to that shared stack. Name the outcome in short lowercase hyphenated words. Confirm the destination has no conflicting workflow before writing.
4. **Write the playbook.** Use a Markdown title, a precise invocation trigger, required inputs and boundaries, ordered steps with observable completion criteria, verification, and the final reply's required contents. Link existing skills and references instead of copying their rules. Use the current tools and scoped authorization. Capture repeatable decisions; leave session-specific paths, IDs, results, and one-off preferences in the work record. Apply [Unslop](../unslop/SKILL.md).
5. **Make it discoverable.** Add or update the workspace TOC entry with the trigger and a relative link. For a bundled playbook, update ayvbrg-mode's Playbooks list. Keep the trigger in one authoritative router and check it reaches the intended file. Discovery is complete when the relevant router selects this playbook for its trigger and leaves unrelated tasks on their existing route.
6. **Verify and deliver.** Check every link and required input. Exercise at least a fresh-work case, a resumed-work case when applicable, and an out-of-scope case using realistic prompts. Require agents to reach the promised outcome or report the exact blocked step. Retain the draft and test evidence for review. Complete repository delivery through [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md), respecting any explicit publication limit.

## Reply

Return the playbook path, invocation trigger, changed behavior, documentation sources, verification results, and PR or remaining blocker.
