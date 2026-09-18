---
name: maintain-verification-skill
description: "Use when the user wants a full audit of an existing project verification skill and feature map, or a targeted repair to a mapped feature, launch instruction, or verification helper."
disable-model-invocation: true
---

# Maintain a verification skill

Maintain a project-local verification skill and its feature map, including skills produced by [Create a verification skill](../create-verification-skill/SKILL.md). Verify each feature in scope against source and live behavior.

## Choose the coverage scope

- **Full audit.** Use for a general maintenance or audit request. Inspect every feature file and exercise every mapped feature live. Check recent source changes for features missing from the map.
- **Targeted repair.** Use for a named correction. Inspect and exercise the affected feature and any shared verification helpers the correction changes. Include other features that depend on the changed helper behavior. Check related map entries and report unrelated drift separately.

State the scope and included features before the pass. Expand targeted coverage when a correction affects more features. A targeted result makes no claim about features outside that scope.

## Outcomes

Report the coverage scope with one outcome:

- **clean:** every feature in scope received source and live coverage, with no corrections to publish. No branch or PR.
- **changed:** one PR contains verified documentation, harness, or map corrections.
- **blocked:** required coverage could not finish or a verified correction could not be published safely. State the blocker.

## Edit scope

Edit only the verification skill's directory: its `SKILL.md`, `features/`, and owned helper scripts. Report product regressions without changing product code or rewriting the map to describe broken behavior as correct.

## Pass

0. **Locate the target.** Find the project-local skill with Launch and Drive sections and a feature map, usually `.agents/skills/verify-*/`. If several candidates remain, ask which one. If none exists, stop and offer [Create a verification skill](../create-verification-skill/SKILL.md).

1. **Check the index.** Read the feature map README and list its sibling files. Correct missing, extra, duplicate, or dead entries within the selected scope. Keep the check lightweight, without a generated inventory.

2. **Inspect source.** Start one read-only Verification source reader from [Delegate roles](../ayvbrg-mode/references/delegates.md) per feature file in scope. Each returns a feature summary, source entry points, suspected documentation drift or none, and one concise live-verification recipe. Source readers neither drive the app nor edit files. Include changed shared helpers and their affected behavior in the assignments.

3. **Reconcile.** Collect a summary for every feature file in scope. Combine overlapping recipes into as few app states as practical. Spot-check cited drift without repeating clean source checks. For a full audit, inspect recent changes for features missing from the map. For a targeted repair, inspect changes relevant to the correction. Require a concrete source path before reporting a missing feature.

4. **Verify live.** Follow [Live verification](#live-verification), even when source looks clean. The coordinator owns app control. Exercise every feature in scope at least once and verify changed shared-helper behavior.

5. **Triage.** Correct inaccurate or missing feature descriptions. If the app works but the harness cannot drive it, repair the harness. Follow the [helper requirements](../create-verification-skill/SKILL.md#2-generate-the-skill): scripts are executable and their invocation is documented in the skill. Report broken product behavior to the user and keep it out of this PR. Exercise every harness correction live before publication.

6. **Publish or report.** For changed, reread every changed file and publish one PR of verified corrections through [Opening a PR](../ayvbrg-mode/playbooks/opening-a-pr.md). For clean or blocked, create no PR. Report the scope, outcome, and actual coverage, including anything unverified.

## Live verification

Follow the target skill's Launch section. Servers and UIs may use one long-lived instance with serial interaction. Short-lived CLIs may use a fresh isolated session per interaction. The target skill decides the launch model.

Maintain these conditions throughout the pass:

- **Check instance health.** Run Doctor before the first interaction, on each fresh session, and after a failed interaction or unexpected result. If Doctor cannot detect the failure, such as a stuck UI in a healthy process, reset to a known state or relaunch before continuing.
- **Preserve evidence.** After every cleanup, confirm that captured evidence still exists at its named location.
- **Clean up each attempt.** Remove temporary resources and state when they are no longer needed, including after failed interactions. For a shared instance, remove the attempt's temporary resources without removing the instance.

If skill drift causes Doctor to fail, correct it within the edit scope and retry once before reporting blocked. Restart only what the correction invalidated.

Mark an unreachable feature `verified-unreachable` only when you name the concrete prerequisite, such as authentication, entitlement, OS, or external state, and the route attempted. A missing prerequisite in the map is documentation drift. This status records why the feature could not be reached; it does not establish that the feature works.

After the final interaction, including verification of triage corrections, tear down the resources the run created. Preserve the evidence as the target skill requires.

Keep concise run notes in a scratch location: scope, features covered, unreachable prerequisites, confirmed drift, outcome, and unverified areas. Do not commit these notes.
