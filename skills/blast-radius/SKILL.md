---
name: blast-radius
description: "Use when the user asks for the blast radius of a change, asks \"what could this break?\", or wants downstream risks and the safety claims behind an untrusted diff checked before shipping."
disable-model-invocation: true
---

# Blast radius

Find what a change breaks somewhere else, before it ships. Use for "blast radius of X", "what could this break", or reviewing a small diff you don't trust yet.

Use [How](../how/SKILL.md) for code behavior and [Why](../why/SKILL.md) for design rationale. Blast radius investigates downstream breakage.

Go beyond the caller list to find breakage that symbol searches miss.

## Prove the safety claim

A convincing explanation can still be wrong. Identify the one or two facts the change's safety depends on and prove them by running code. Include the evidence in the writeup.

### Evidence levels

For each safety claim, reach the highest level practical at low cost and report where you stopped.

1. Assertion alone. This does not establish the claim.
2. Source citation. A real `file:line` or the library's own source supports the claim.
3. Failure-path analysis. A step-by-step trace shows why the bad case cannot occur.
4. Executed proof. A script or test calls the real code and fails if the claim is wrong.
5. Application reproduction. The claim is checked in the running app.

Mark any safety claim below level 4 as unproven. Level 4 usually needs a small script that imports the library the app ships and calls the exact function at issue.

## Steps

1. Read the diff and the symbols it adds, changes, and deletes. Identify behavior changes, including effects the diff does not spell out. Run [Why](../why/SKILL.md). Its [code-anchor step](../why/SKILL.md#step-1-anchor-the-question) collects the PR and commit history.
2. Identify the key safety claim. For example, "this call only drops already-dead cache entries and has no other effects." Focus on the claim that rules out the main failure cases.
3. Look where grep stops. Read the source of the library you call, and check its pinned version and any local patch. Work out when things run: microtasks, unmount and teardown, Solid versus React. Follow what a symbol search misses: the JSON an API returns, a DB column, a wire format, another language reading the same bytes, a feature flag, code three hops downstream.
4. Assess each risk's likelihood and cost. Separate confirmed risks from those checked and cleared. Follow [Why's evidence standard](../why/SKILL.md#evidence-standard), cite real `file:line` references, and record searches that found nothing. Never invent a caller or an API.
5. Prove the key safety claim. Write a script or test that runs the real code, run it, and include the result. If you cannot prove the claim cheaply, mark it unproven.
6. For a large or broad change, run [Arena](../arena/SKILL.md). Ask several models the same question and combine their findings. Different models catch different bugs.

## What to hand back

- **What it does.** What changed, including the part that isn't obvious.
- **Key safety claim.** State the claim, its evidence level, and the proof. Mark it unproven if verification falls short.
- **Risks.** List confirmed risks with the failure mechanism, `file:line`, likelihood, impact, and verification method. Include proof for the significant risks.
- **Cleared.** What you checked and why it's fine.
- **Before you merge.** The cheapest test or repro that catches the real bug, including the script you wrote.

Apply [Unslop](../unslop/SKILL.md) to the writeup, cite real code, and remove private information before any public release.
