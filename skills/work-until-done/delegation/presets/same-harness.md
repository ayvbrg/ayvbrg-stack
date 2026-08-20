### Same-harness preset

**You own every role through the active agent runtime.**

Use this preset when the user selects Same harness. Every session planner,
issue implementer, review fixer, adversarial reviewer, and PR author runs as a
fresh agent in the same harness as the orchestrator.

Read the matching runtime adapter before the first dispatch:

- Claude Code: `../runtimes/claude.md`
- Codex: `../runtimes/codex.md`
- Cursor: `../runtimes/cursor.md`
- OMP: `../runtimes/omp.md`
- OpenCode: `../runtimes/opencode.md`
- Pi: `../runtimes/pi.md`

The adapter owns tool fields, agent types, background behavior, completion
delivery, and follow-up mechanics.

All work inherits the parent model. Dispatch every role without a model
override and let the runtime hand each fresh agent the model the orchestrator
is already running on, so a delegated role reasons at the same strength as the
agent that dispatched it. Resolving a model per role is what the external
presets are for.

A user-supplied model policy wins over inheritance. Record it in `STATE.md`
before the first dispatch, hold one role's model steady through a candidate,
and record any later change with its reason.

The runtime's lower concurrency limit wins over the session cap. This preset
adds no external delegation record.

**Complete when:** every role ran through the active runtime adapter on the
inherited model or the recorded policy, and every result is in `STATE.md`.
