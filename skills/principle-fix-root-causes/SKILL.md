---
name: principle-fix-root-causes
description: "Use when diagnosing or repairing a bug or performance regression, replacing a symptom guard or documented workaround, or investigating failure after a restart."
disable-model-invocation: true
---

# Fix root causes

Trace the observed failure to its cause and repair that cause.

Workarounds can leave the bug in place and make later diagnosis harder. Use reproduction and runtime evidence to establish the repair.

**Pattern:**
- Reproduce the failure first so you can verify the fix.
- Ask why the failure occurs until you identify the cause.
- Resist adding a guard merely to silence the failure. A nil check that hides a crash does not repair its cause.
- If a workaround needs a paragraph-long justification, fix the underlying code instead of adding the comment.
- Search for other instances of the failure pattern. Repair instances that share the confirmed cause and fall within the [authorized task scope](../../rules/authorization.md). Report out-of-scope instances and unconfirmed matches separately, with locations and evidence.
- When stuck, instrument the relevant path and inspect the actual error.

**Restart bugs: suspect state before code**

When something "fails after restart," investigate stale persistent state first: config files, caches, lock files, and serialized state. If clearing a state file restores behavior, prioritize state validation as the fix.
