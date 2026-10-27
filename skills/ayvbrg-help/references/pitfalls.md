# Pitfalls

Match the user's symptom to a row. Read the owner before you give the fix.

| Symptom | Cause and fix | Owner |
| --- | --- | --- |
| A new or edited skill does not appear | The installed links point at the checkout that last ran the link script. Run `./link-agent-skills.sh check` from the checkout that should supply the skills, then `./link-agent-skills.sh` when the check fails. A merged PR activates nothing by itself. | [REFERENCE](../../../REFERENCE.md#installation-and-updates) |
| An edit to `AGENTS.md` or a Codex role had no effect | The installer copies these files. Run `./link-agent-skills.sh` again after each edit. | [REFERENCE](../../../REFERENCE.md#installation-and-updates) |
| A skill did not load from the user's words | The skill requires explicit invocation. In Codex, its `agents/openai.yaml` sets `allow_implicit_invocation: false`. In Claude Code, its frontmatter sets `disable-model-invocation: true`. Invoke it by name, or start the task in the mode, which runs the skills its playbook needs. | [Skill mechanics](../../writing-for-agents/SKILL-MECHANICS.md) |
| A new model choice had no effect | Saved choices live in the delegation table. A session override changes one session and leaves the table as it was. Codex CI Watcher and Comment Sicko pin their own models in their role files. | [Delegate roles](../../ayvbrg-mode/references/delegates.md) |
| A workflow asks where plans or worktrees go | Use existing preferences or the defaults in the worktree and setup rules. Missing preferences do not require an interview. | [setup-ayvbrg-skills](../../setup-ayvbrg-skills/SKILL.md) |
| Parallel agents overwrote each other | Give each concurrent writer its own worktree and branch. | [Worktree preferences](../../../rules/worktrees.md) |
| "babysit this" started a different skill | Babysit is a playbook inside the mode. Start the mode first, then ask. | [Babysit](../../ayvbrg-mode/playbooks/babysit.md) |
| The PR opened and nobody watched it | Opening a PR starts no babysit. Ask for one after the whole stack exists. | [Opening a PR](../../ayvbrg-mode/playbooks/opening-a-pr.md) |
| The PR went green and did not merge | Babysit stops at merge-ready. Ask the mode to land or ship, which runs Shipping. | [Shipping](../../ayvbrg-mode/playbooks/shipping.md) |
| The reply claims success from a green build | Ask for the real command, output, or stored value. | [Prove It Works](../../principle-prove-it-works/SKILL.md) |
| A skill misbehaved during a task | Repair the skill in its own PR, separate from the task. | [Authoring playbook](../../ayvbrg-mode/playbooks/authoring-a-skill.md) |
