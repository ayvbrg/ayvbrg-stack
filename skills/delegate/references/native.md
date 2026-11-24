# Native subagents

Use the parent harness's own tool when the delegate uses that harness. Check that its schema accepts the agent, model, and parameters first, otherwise use a [CLI task](cli-tasks.md). Native delegation needs a user request or a workflow instruction, and a new top-level thread needs an explicit user request.

- **Codex:** `spawn_agent` with `agent_type: "ayvbrg-agent"` and `fork_turns: "none"` when supported. Name the agent with its task, model, and effort, such as `auth_scan_gpt_6_1_sol_high`, and show `auth_scan (GPT 6.1 Sol - high)` to the user. After collecting it, close it with `interrupt_agent` or `close_agent`.
- **Claude Code:** `Agent` with `subagent_type: "ayvbrg-agent"`. Outside T3, a background child is collected by reading its output file. In T3, run it with `run_in_background: false`.

A host role whose fixed settings conflict with the selected model or effort loads its instructions into an `ayvbrg-agent` instead.
