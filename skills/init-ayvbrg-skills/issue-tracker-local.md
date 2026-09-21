---
provider: local-markdown
project: <project-slug>
root: docs/plans
---

# Issue tracker

Records live under `docs/plans/` at this tracker's workspace root. Reuse existing paths. For new work, use `docs/plans/<id>/` and set `RECORD` to that directory. Keep the same ID and location as work progresses.

## Workflow contract

- **Fetch.** Find the record by ID under the configured root. Read `plan.md` and its linked records.
- **Spec.** Write `plan.md` with `to-spec`'s template. Preserve metadata and capture evidence in Further Notes.
- **Tickets.** Publish the validated `to-tickets` breakdown as one file per ticket in `$RECORD/tickets/<NN>-<slug>.md`, numbered from `01` in dependency order, blockers first. Use the per-ticket template in `to-tickets` and link blocking tickets. On reruns, reuse IDs and preserve status and evidence.
- **Parent.** Add ticket links and the breakdown's request source to the spec's Further Notes. Preserve the rest of the spec.
- **Status.** Triage state is recorded as a `Status:` line near the top of each issue file (see `triage-labels.md` for the role strings)
- Comments and conversation history append to the bottom of the file under a `## Comments` heading

## Wayfinding operations

Used by `wayfinder`. The **map** is a file with one **child** file per ticket.

- **Map** (the Notes / Decisions-so-far / Fog body); Reuse the selected record, or create its directory and `plan.md` on demand. Save Wayfinder's map body in `$RECORD/map/map.md` and link it from `plan.md`.
- **Child Ticket** `$RECORD/map/issues/d01-<question>.md` numbered from `01`, with the question in the body. A `Type:` line records the ticket type (`research`/`prototype`/`grilling`/`task`); a `Status:` line records `claimed`/`resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `$RECORD/map/issues/` for files that are open, unblocked, and unclaimed; first by number wins.
- **Claim**: set `Status: claimed` and save before any work.
- **Resolve.** append the answer under an `## Answer` heading, set `Status: resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `$RECORD/map/map.md`.
