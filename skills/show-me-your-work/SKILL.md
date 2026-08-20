---
name: show-me-your-work
description: "Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision, its evidence, and its result. Local by default, committed when a reviewer needs the trail to trust the result. Use for /show-me-your-work, autonomous or multi-phase runs, or work reviewed after stepping away."
disable-model-invocation: true
---

# Show me your work

For work reviewed after the fact, a decision trail lets the reviewer reconstruct what was decided, why, and on what evidence, without rerunning the work or reading the whole transcript. Keep one canonical log so a future agent can find it.

## The format

A single TSV file, one row per decision. TSV because GitHub renders it as a sortable table, `column -s$'\t' -t` and spreadsheets read it, and a row appends with one command. Cells stay single-line. Evidence is a pointer rather than prose.

Copy [`references/decision-log-template.tsv`](references/decision-log-template.tsv) to start a clean log. Columns:

- **ts.** ISO8601 timestamp. The timeline axis.
- **phase.** The phase or workstream.
- **decision.** What was chosen or done, one line.
- **why.** The reason in plain words. When a principle drove it, say it plainly ("explored options first, this was a one-way door") rather than as a jargon tag.
- **evidence.** A link or path that proves it. A commit SHA, a pull request number, a `file:line`, or an artifact, trace, or screenshot path. Never a paragraph.
- **result.** The outcome or predicate state. `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

An illustration, plain-spoken so a reviewer reads it at a glance. Do not copy these rows into a real log.

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	harness	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	widget	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Logging a row

Write each entry the way you would tell a teammate what you did. Plain words, concrete actions. The **unslop** skill applies to log text too. A reviewer should understand each row without decoding it.

Use the helper so rows stay well-formed:

```bash
~/.agents/skills/show-me-your-work/scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>
```

It stamps `ts`, writes the header on first use, strips stray tabs and newlines, and prefixes any cell starting with `=`, `+`, `-`, or `@` with a single quote so opening the log in a spreadsheet cannot execute a formula. A bare `printf` works too, and it carries the same bytes to mind when cells come from generated or user-supplied text.

Log decision points and checkpoints rather than every action. A fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. For loop runs, one row per iteration. Skip the trivial and the self-evident.

## Where it lives

By default the log is a working artifact and stays out of git. Keep it at `decisions.tsv` in the work directory, or `.audit/<task-slug>.tsv` when several efforts run at once. The local log keeps the run honest and can be discarded after.

Commit it when the work is ambitious enough that a reviewer needs the trail to trust the result. A large port, a multi-week migration, anything where confidence has to be shown rather than assumed. A committed log renders as a table in the pull request.

## Rules

- One row is one decision or checkpoint. A row that does not fit on one line means the decision is not crisp yet.
- Append-only. A wrong call gets a new row that supersedes it. History is never edited or deleted.
- Prefer evidence produced by committed scripts over hand-made one-offs, so a reviewer can re-run it, per **principle-build-the-lever**.

## Audit the log before handing back

Check that the log told the truth. Walk it against what actually happened in this session:

- Every row maps to a real action. Cut invented or aspirational entries.
- Each row's evidence resolves and shows what the row claims.
- A fork, pivot, or abandoned approach that shaped the work and is not logged is a gap. Add it.
- Drop padding. A row nobody would audit does not earn its place.

Fix the log, not the story. When the work diverged from what a row claims, the row is wrong.

Reading the session's own transcript makes this sharper where the harness exposes it. Stay inside the current session's records. Reading other projects' transcripts crosses into unrelated private work.

## Cross-model review of the trail

Before handing back, spawn a read-only reviewer on a different model family from the one that did the work. Self-review does not substitute, because the point is fresh eyes you cannot bring yourself. It reads the trail and the run's artifacts, then flags what the user should look at. This is a scan for what is risky or suboptimal rather than a redo of the work.

- Decisions logged with weak or absent evidence.
- Verification claimed without proof.
- Choices that look risky in hindsight. Premature, scope-creeping, or papering over a symptom.
- Gaps the user would miss on a casual skim.

Every reply for a run that produced a trail ends with an **Attention** section. Lead with the reviewer's model on its own line, then list each flag pointing at specific rows or moments. "No flags" is a valid value. Omitting the model name is not.

The self-audit asks whether the log told the truth. This asks what the user should still scrutinize even when it did.

## Reviewing the trail

Read top to bottom, follow the evidence pointers, spot-check. GitHub renders a committed TSV as a table, and `column -s$'\t' -t decisions.tsv` renders it in a terminal. A row whose evidence does not resolve, or whose result is unverified, is the audit catching a gap.

## Composing this skill

Other skills route their audit trail here rather than inventing one. Reference it by name and let it own the format.
