# Local issue tracker

This workspace uses `.plans/` as its local issue tracker. This document supplies the tracker-specific operations called for by `wayfinder`, `to-spec`, and `to-tickets`. Their generic GitHub labels and `.scratch/` example paths map to the local files and statuses below. GitHub issues are source links when supplied; GitHub PRs deliver code. Resolve the workspace root from its instructions or explicit tracker path, falling back to `git rev-parse --show-toplevel` for a standalone repository. Read the installed `plan-spec` skill for the lifecycle contract. Pass the absolute root and tracker path to workers, including from product worktrees.

## Plan folder and lifecycle

Each plan is one `.plans/<state>/<slug-id>/` folder. The states are `drafts`, `next`, `open`, `done`, and `discarded`. For a new plan, derive `<slug-id>` from the user's requested intent or outcome in short lowercase hyphenated words, such as `restore-login-after-timeout`. Keep repository context in `Home`, reuse an existing plan for the same intent, and keep the slug stable and unique across states. Create only children the plan needs:

```text
.plans/<state>/<slug-id>/
  plan.md
  spec.md
  map/map.md
  map/issues/<NN>-<slug>.md
  map/research/<NN>-<slug>.md
  tickets/<NN>-<slug>.md
```

`plan.md` is the work record. It holds the original request, links to `spec.md`, map, and tickets, the main session, blocker, and next action, dated Journal entries, PRs, delivery evidence, and resolution. `spec.md` is the settled build contract and exists only after `to-spec` runs. Use `rg --files --hidden .plans -g 'plan.md' | sort` to find plans and `rg --files --hidden "$PLAN_DIR" -g '*.md' | sort` to inspect one. For a state transition set `SOURCE` and `DEST` to observed absolute plan folders; run `test ! -e "$DEST" && test ! -L "$DEST" && mv -n "$SOURCE" "$DEST"`, then require `test ! -e "$SOURCE" && test -f "$DEST/plan.md"`. Repair incoming links under [main-thread records](#main-thread-records-and-inbox) and [index maintenance](#indexes).

## Record filenames

Name session-owned records `<timestamp>-<session-id>-<slug>.<ext>`. Use the UTC creation timestamp from `date -u +%Y%m%dT%H%M%SZ`, the full host session or thread ID, and a lowercase hyphenated subject. Normalize filename-unsafe ID characters to hyphens and retain the original ID inside the record. When the host has no ID, create one local UUID for that session and reuse it.

Create the name once. Resume the same record for the same session and subject. Use a new timestamp for a distinct record or revised brief. If the destination exists, wait for a new second before creating it. Another session writes its own progress or notes record and links its predecessor when relevant.

Apply this convention to notes, progress, briefs, task decision trails, inbox messages, and handoffs. Plan folder IDs, `plan.md`, `spec.md`, maps, and ticket IDs remain stable and keep their assigned writer. Artifact runs retain the workspace's evidence naming.

## Indexes

`.plans/inbox/workspace.md` indexes messages. Legacy `.plans/coordinators/` files remain historical context; new work does not require that directory or its TOC. Record directories use `README.md` as their TOC once they contain records, including `.plans/handoffs/`. Keep these indexes link-only with short subject labels. Current state, owner, and next action belong in the linked records.

Run shared tracker-record, lifecycle, and TOC edits through `~/.agents/skills/plan-spec/scripts/plan-index-lock`. Pass the canonical workspace root, active session ID, and a short record-update command with its arguments. A heredoc after the call reaches that command's standard input. For a claim, reread and compare the observed `Main session` or legacy `Owner` under the lock before changing it. For later mutations of an existing plan or its shared artifacts, require `Main session` still names this session. Initialize a new plan with the creating main thread's session; workspace TOC-only updates need no plan claim. Merge index links while holding the same lock. Limit the command to the required record reads, writes, and collision-checked lifecycle move. Run task execution, model calls, and waits outside the lock. The installed `plan-spec` skill owns the complete main-thread and resumption rule.

```bash
~/.agents/skills/plan-spec/scripts/plan-index-lock "$root" "$session" \
	uv run --no-project python - <<'PY'
# read, check, and write the records here
PY
```

Call the script rather than inlining a lock. Inline lock cleanup puts `rm -f` in the command, and Codex asks for approval on it even with full access.

Only successful acquisition grants a write interval. On contention the script exits 75 without running the command and prints `.plans/.index-write-lock/owner`. Then leave pending links in your own record and retry later. Before removing an abandoned lock, confirm that its recorded process and session have stopped on the recorded host. Missing holder metadata requires an ownership check; age alone does not establish abandonment.

Records remain discoverable with `rg --files --hidden .plans -g '*.md' | sort` while an index update waits. An index entry grants no ownership and proves no completion.

## Working records

For tracked work, read `~/.agents/skills/ayvbrg-mode/references/progress-tracking.md` for worker updates, main-thread acceptance, and completion checks. The record paths and ownership below apply to this workspace.

Keep retained working records with their plan. Reuse the plan for the same intent. If authorized work needs persistent notes but has no plan, create a minimal `plan.md` in `drafts` for unstarted work or `open` for work already underway. This creates no spec, tickets, worker session, or new authorization.

Create only the files needed, relative to the selected plan directory:

| Record | Path and owner |
| --- | --- |
| Accepted decisions, assignments, current position, and delivery | `plan.md`, maintained by the main thread |
| Checklist, executed checks, and evidence links | `progress/<timestamp>-<session-id>-<slug>.md`, written by that session |
| Worker or delegate assignment | `briefs/<timestamp>-<session-id>-<slug>.md`, written by the sender before dispatch and unchanged afterward |
| Session or worker notes | `notes/<timestamp>-<session-id>-<slug>.md`, written by that session |
| Detailed task decision trail, when required | `decisions/<timestamp>-<session-id>-<slug>.tsv`, written by that session |

Link records from their directory TOCs and link those TOCs from `plan.md`. Workers return results to the main thread, which accepts them into `plan.md` under the shared-record lock. A changed assignment gets a new brief linked to its predecessor. Private notes become review or handoff context only when explicitly selected. A TOC enables discovery, not permission to share its contents.

Include the stable plan ID alongside plan links in briefs, messages, and handoffs. After a lifecycle move, preserve immutable records and their captured paths as history. Resolve their plan ID across state folders to find its current location. Repair mutable incoming links and TOCs; historical paths in immutable records are exempt from link repair.

Retain screenshots, recordings, test results, source snapshots, and audit reports under the workspace's evidence policy. A run-specific decision log stays with the evidence it explains. Link evidence from working records instead of copying it. Disposable scratch can use a temporary directory.

When resuming records in legacy locations, migrate active records and repair incoming links. Preserve immutable brief contents. If the original creation time or writer is unknown, use the migration timestamp and migrating session, and record that provenance in `plan.md`. Preserve completed historical evidence runs.

## Status vocabulary

The imported `to-spec` and `to-tickets` skills use the triage role `ready-for-agent`. In this local tracker, write it as `Status: ready-for-agent` in the spec or ticket file; it is a line in Markdown, not a GitHub label. Ticket execution may then use `blocked`, `in-progress`, or `done`. The plan folder's `drafts`, `next`, `open`, `done`, or `discarded` state is separate from these file statuses. If a triage skill is installed later, document its additional roles separately in `docs/agents/triage-labels.md`.

## Spec and implementation ticket operations

`to-spec` publishes the selected plan's `spec.md`, not a separate issue. Use its template as top-level sections and add observable acceptance, a declared delivery gate, and exact verification commands, working directories, and expected results. Map its `ready-for-agent` label to `Status: ready-for-agent` near the top of `spec.md`. Keep the original request and subsequent work in `plan.md`; add a dated Journal link when the spec is created or materially revised. `plan-write` moves the folder to `next` only after the spec and tickets are ready. If no plan exists, use `plan-add` to create a draft first.

`to-tickets` reads `spec.md` and publishes one file per ticket under the **same** plan folder's `tickets/`. This configured path replaces the skill's generic `.scratch/<feature-slug>/issues/` example. Set `PLAN_DIR` to the observed absolute plan folder, run `mkdir -p "$PLAN_DIR/tickets"` and `rg --files --hidden "$PLAN_DIR/tickets" | sort`, and name files `<NN>-<slug>.md` in dependency order. Use the skill's local ticket template with `Spec: ../spec.md`, `Status: blocked|ready-for-agent|in-progress|done`, and `Blocked by: <ticket IDs>|none`. The frontier is tickets whose blockers are done. Keep existing IDs, statuses, and evidence on reruns; link tickets from `plan.md`. Local status lines replace triage labels. `to-tickets` does not move or close the parent plan.

For execution in Codex, invoke `$ayvbrg-mode dispatch plan <slug-id>` or `$ayvbrg-mode implement <slug-id>`. Both route to its Autopilot playbook. It reads `plan.md` first, then uses a settled `spec.md` and ticket graph when both exist. A spec with `Delivery mode: multi-PR` and `## Delivery phases` opens one PR per phase according to its dependency graph. When either spec or tickets are absent, `plan.md` is the work brief and any available artifacts are supporting evidence; actionable drafts can move directly to `open`. Planning sessions remain separately invoked. The coding run leaves the plan `open` after opening PRs. Run `plan-sync` later to check the applicable delivery gate and close the plan when its evidence is complete.

## Wayfinding operations

The map issue labelled `wayfinder:map` is `$PLAN_DIR/map/map.md`; its child issues are `$PLAN_DIR/map/issues/<NN>-<slug>.md`. If no draft owns the destination, run `plan-add` first. Set `PLAN_DIR` to that observed folder; run `mkdir -p "$PLAN_DIR/map/issues" "$PLAN_DIR/map/research"` and `rg --files --hidden "$PLAN_DIR/map/issues" -g '*.md' | sort`. Put the map's Destination, Notes, Decisions so far, Not yet specified, and Out of scope in `map.md`. A child file has `Type: research|prototype|grilling|task`, `Status: open|claimed|resolved|out-of-scope`, `Claimed by: <session or none>`, and `Blocked by: <IDs>|none`, then `## Question`. These lines replace labels, assignee, open/closed state, and native blocking. Claim before work by writing the session ID and `Status: claimed`. The frontier is open, unclaimed children with every blocker resolved.

Resolve a child by adding `## Answer` with evidence, setting `Status: resolved`, and adding one title-linked gist to the map's Decisions so far. Use `Status: out-of-scope` with a reason in the map when ruled out. For local research, the main thread calls the existing `research` skill with one exclusive `$PLAN_DIR/map/research/<NN>-<slug>.md` path. That skill dispatches a background agent using the `research` row in the delegate table (resolve model, effort, and runner from that row); the local note replaces Wayfinder's generic throwaway research branch. An already-dispatched research worker writes its note directly without nested delegation. The main thread alone updates map and ticket status after accepting the result. Link prototypes from the relevant decision ticket.

## Main-thread records and inbox

Follow Main thread and resumption in the installed `plan-spec` skill at `~/.agents/skills/plan-spec/SKILL.md`. The user-facing conversation supplies the main-thread role. `Main session` in `plan.md` names its current shared-record writer. Workers keep their assigned progress, notes, files, and branches; the main thread accepts their results. Keep unfinished assignments and lifecycle handles in Current position.

New work uses the plan and its session-owned progress or notes. Existing `.plans/coordinators/` records, their TOC, and old `Owner` links remain readable history. Preserve them without requiring a new coordinator record, predecessor participation, or an eligibility check. A missing historical record is a provenance gap, not a role failure.

For persistent local delivery, the sender writes one immutable `.plans/inbox/<timestamp>-<sender-session-id>-<slug>.md` with `From`, `To`, `Date`, a plan link, and the requested action. `To` names the recipient plan ID. Index the message in the inbox TOC. The responsible main thread records acceptance and outcome in the plan or its own progress, then writes a new linked reply when needed. Read old messages addressed to a predecessor record only when their plan and scope match the resumed assignment. Sender-owned messages remain unchanged.

On a state transition, update the plan and mutable incoming links you own under the shared-record lock. Preserve immutable records under the historical-link rule. Keep exact link changes for other writers in your own record or a scoped local inbox message. Folder state remains authoritative while an index update waits. Filesystem inbox delivery requires a shared workspace. Record remote or cross-repository waits with the real task handle, source link, and release evidence. External messages require the user's authorization.

## Session handoffs

A handoff note is an optional checkpoint, not an admission grant. When leaving work for another session, write `.plans/handoffs/<timestamp>-<session-id>-<slug>.md` with `From`, `To` when known, `Date`, `Why`, active plan IDs, task handles, grants, dirty worktrees, evidence, and the first resume action. Index it in `.plans/handoffs/README.md`.

A successor reads the available checkpoint and relevant plan evidence. The user's continuation lets the current main thread claim the plan under plan-spec, even when the outgoing session ended without a handoff. Record the predecessor and next action in Journal. Keep surviving workers' scopes until Delegate's writer-handoff rule releases them. A copied workspace alone establishes neither a task's termination nor live inbox delivery. Preserve authorization boundaries and earlier records.
