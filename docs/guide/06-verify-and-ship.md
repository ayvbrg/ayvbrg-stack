# Verify and ship

![A go-kart crosses the finish line under a prove it banner while Baymax times it, Perry films it and Ayushman waves the flag.](./images/06-verify-and-ship.jpg)

"Prove it" is the most common thing I say to agents. In this page you prove a change on the real app, open small PRs, and drive them to ready.

## Prove it on the real thing

A passing unit test proves the unit. It doesn't prove the feature. The bar is the real artifact: run the feature, read the stored value, record the flow.

| Skill | Use it when |
|---|---|
| [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) | your project has no scripted way to drive the real app. It writes a project-local verify skill with a map of features to recipes. |
| [`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md) | that map has drifted from the app. |
| [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) | tests can't reach the case that breaks, such as a race, a retry, or a state machine. It checks one property with a model checker and writes a skill that rechecks it. |
| [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md) | the code under a formal model changed. |
| [`/statechart`](../../skills/statechart/SKILL.md) | someone needs to see a TLA+ model as a state diagram, with the bad states marked. |
| [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) | you measured a speedup or a regression and need to trust the number. |

In my workspace every change goes through a router script that reads the changed paths and prints which verify skill, feature recipe, and formal check apply. Formal checks run only for the paths they cover. Each formal skill keeps red runs that reproduce real production bugs, so you can see that the model catches them.

Ask for the proof you want:

```text
done means a recording of the full flow on the dev app, the stored row before and after, and the e2e report.
```

"Inconclusive" and "verified on a different surface" are not passes.

## Open small PRs

[Opening a PR](../../skills/ayvbrg-mode/playbooks/opening-a-pr.md) runs at the end of every build playbook:

1. Work in a worktree off trunk.
2. Run `/deslop` before each commit.
3. Rebase into small, ordered commits.
4. Prefer five narrow PRs to one large one. Stack a PR on another only when it depends on it.
5. File each PR with [`/file-pr`](../../skills/file-pr/SKILL.md).

File PR writes a title in the form `type(scope): subject` and a body of at most 40 lines under these headings, in order: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`. `Why` opens with the user's problem in plain words. `Verification` shows a before and an after. The body ends with a note that names the models that wrote the change.

PRs open ready for review, never as drafts.

## Babysit to ready

```text
/ayvbrg-mode babysit PR 123 until every review round is done and the review bot approves with no nits. don't merge.
```

The [Babysit](../../skills/ayvbrg-mode/playbooks/babysit.md) playbook:

- Declares a mode: `drive` fixes everything, `threads-only` answers review threads, `check` only reports.
- Waits with a watcher, never with a hand-written polling loop. In T3 Code it uses `watch_pull_request`.
- Works in this order: update the base, address the review threads, fix CI.
- Triages bot findings skeptically and fixes only what it can show is real.
- Never merges. Babysitting is not permission to merge.

I name which reviewers' comments to address in full, and which to triage. A workspace babysit playbook is a good place to record that.

## Pick up other people's PRs

- [`/takeover`](../../skills/takeover/SKILL.md) adopts a PR or branch that a teammate or a bot opened. It keeps the original commits and credit, then verifies the work itself. I add "use the bug-fix playbook, and don't assume the original author was right."
- [`/modernize`](../../skills/modernize/SKILL.md) brings a stale PR up to date with its base. It decides between rebasing, reworking, and closing. It pushes with `--force-with-lease` and never merges.
- [`/make-pr-easy-to-review`](../../skills/make-pr-easy-to-review/SKILL.md) cleans the history and the description without changing code.

## Prompts to copy

```text
verify this on the real app. record the whole flow and show me the stored row before and after.
```

```text
/create-verification-skill for this app. cover login, upload, and export first.
```

```text
/create-formal-verification-skill for the account pool. check that two pods never hand out the same account.
```

```text
/benchmark-checklist the 40% speedup you reported. what limits it, and was it measuring the right thing?
```

```text
open small PRs for this, one per repo. stack only what depends on something else.
```

```text
/ayvbrg-mode babysit PR 123 until every review round is done. address the lead reviewer in full, triage the bots. don't merge.
```

```text
/takeover PR 456. use the bug-fix playbook. don't assume the original author was right.
```

```text
/modernize PR 789, then babysit CI.
```

Next: [Run a whole plan](07-dispatch.md).
