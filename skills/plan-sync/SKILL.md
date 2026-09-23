---
name: plan-sync
description: Reconcile open local plans with PRs, CI, reviews, rollout evidence, and declared delivery gates.
---

# Reconcile delivery

Read [plan-spec](../plan-spec/SKILL.md), the tracker, open `plan.md`, its `spec.md` and tickets when present, coordinator note, and inbox. For each recorded PR, run `gh pr view "$URL" --json state,mergedAt,headRefOid,url` and `gh pr checks "$URL"`. Read worker results and any linked rollout or operator evidence. Use the spec's acceptance and delivery gate when present; otherwise use the request and the gate recorded in `plan.md` Delivery. An opened PR, green check, or merge alone proves only the corresponding gate.

Before changing an owned plan, resolve its `Owner` link and follow the tracker's handoff rules if another session owns it. Update `plan.md` Current position, Journal, and Delivery with verified PR state, revision, checks, review, release order, blockers, owner, and next action. If review or CI needs changes, send the worker a bounded follow-up through the active task channel when available; keep the plan `open`. For a dependency owned by another coordinator, create a sender-owned message addressed to that exact coordinator record under the tracker's inbox rules. Record its link and requested action in the plan. A filesystem inbox reaches only coordinators sharing this workspace; an external message requires user authorization.

For `Delivery mode: multi-PR`, compare the spec's Delivery phases with recorded phase PRs. Require a PR and verified evidence for each phase's own gate and all program-level acceptance before resolution; a checked parent PR does not satisfy a child phase's gate. When the applicable acceptance and delivery gate have evidence, write `plan.md` Resolution with PR URLs, tested revisions, exact commands and results, and remaining follow-up. Move the whole folder from `open/<slug-id>` to `done/<slug-id>` using plan-spec's collision-checked command. For abandoned work, record why and move it to `discarded/<slug-id>` instead. Update `.plans/README.md` and coordinator note in the same turn. Return what changed and what still waits.
