---
name: no-comments
description: Spawn comment-sicko over a diff, audit its report, fix what it flags, and encode the constraints behind the comments that survive. Use before review, or for "kill the comments", "this diff is over-commented".
---

# No comments

`comment-sicko` deletes comments and flags reshape targets. It never writes application code. This skill owns everything after its report lands: what you accept, what you restore, what you fix, and what you encode.

Defer to its fresh perspective. The agent that wrote a comment is the one that will argue for it.

Distinct from the **deslop** skill, which sweeps a whole diff for machine-written code and edits it in place. This one is a second opinion on the comments alone.

## Scope

The files or diff the caller names. Otherwise the working tree plus `git diff <base>...HEAD`, base `main`.

## Step 1: Spawn

Spawn `comment-sicko` with the scope and nothing else. Its rules live in its own definition, and a restatement in your brief competes with them.

Done when its report and its diff are both in hand.

## Step 2: Audit the report

Read every deletion against the source. Reject an edit to application code, a deletion outside the scope, a comment one of its keep-list exceptions actually protects, a `MUST KILL` whose stated reason misreads the code, and a flag that treats deliberate code as guilty.

Restore a comment only by naming the exact exception it falls under and proving the constraint holds today on a live path. A kill you cannot refute stands. A keep you cannot prove dies. Reshape flags on surprises in our own code stay actionable, and those comments do not come back.

Call the Skill tool with `how` or `why` on the named symbol before ruling on a thin `IMPORTANT` or `do not remove` claim.

Then audit what it missed: every lint and type suppression in scope. A suppression whose rule catches real bugs or protects correctness or safety becomes a `MUST KILL` on the guilty symbol.

One rejected report earns a revert and a rerun with the failure named. A second fails this skill. Report it open and stop.

Done when every deletion and every flag is accepted, restored with its exception named, or rejected with a reason.

## Step 3: Fix

Fix trivial accepted flags directly: delete the dead path, drop the parameter, use the real API.

Call the Skill tool with `architect` once over the whole accepted set and its surrounding code when any fix needs a shape. Stop at the sketch. This step implements it.

Land the smallest root-cause fix inside the scope and remove every workaround the report named. **principle-fix-root-causes** and **principle-redesign-from-first-principles** set the intent — fix causes, and redesign as though the requirement had always been there. Neither widens the fence. A root cause outside the scope gets the smallest in-scope fix and an open item.

Done when the repository gate passes and no named workaround survives in scope.

## Step 4: Encode the constraints

A constraint comment says `do not remove`, `do not change wording`, or `talk to X first`. It is asking for an enforcement the code does not have, which is **principle-encode-lessons-in-structure** pointed at a comment.

Build the cheapest in-scope type, runtime check, test, or lint that makes the comment redundant, then delete the comment. It is a reversible edit inside the diff you are already reviewing, so it does not wait on the human.

When the encoding would reach outside the diff's scope, delete the comment anyway, report the constraint as open, and sketch the work it needs.

Done when every constraint comment is either encoded or reported open.

## Reply

Deletion count, comments restored with their exceptions, reruns, the architect sketch, fixes landed, encodings offered and taken, constraints left unenforced, and open work.
