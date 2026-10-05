# Program records

Read [Plan spec](../../plan-spec/SKILL.md) and the workspace tracker before writing program records. Use the existing plan and its session-owned working-record paths. Keep the plan ID and folder lifecycle authoritative; do not create a second plan database or require an `orch` CLI.

Resolve these logical names to timestamped, session-owned filenames under the tracker's existing directories. Record their absolute paths and single writers in the main thread's progress record and link it from `plan.md`. Owners receive that map in their briefs. A replacement session keeps prior records as history and takes over shared state only under Plan spec's claim and lock rules.

| Logical name | Local record and owner |
| --- | --- |
| `preferences.md` | Main thread's notes record with standing orders and the delivery grant. |
| `overview.md` | Existing `plan.md` Journal, PRs, and Delivery fields; main thread writes under the tracker lock. |
| `units.tsv` | Main thread's progress record: unit ID, plan/ticket reference, prerequisite units and receipt/head revisions, track, state, writer handle, branch, PR, head SHA, brief path. Units reference existing tickets rather than copying their specification. |
| `frontier.json` | Stacker's progress record derived from fetched refs and live PR state; include a generation and intended parent for every link. |
| `ledger.tsv` | Main thread's progress record: PR, head SHA, prerequisite revisions, verdict, verifier, method, receipt path. Verifiers return evidence in their own records; the main thread accepts it here. |
| `inbox/` | Tracker inbox, with session-owned completion pointers and a main-thread consumed-pointer record. |
| `gates.md` | Main thread's notes record for unresolved decisions and user-reserved operations. |
| `decisions.tsv` | Each participant's [Show me your work](../../show-me-your-work/SKILL.md) record. |
| `status.md` | Main thread's derived progress report from units, frontier, and ledger; never a separate source of truth. |

At a drain, snapshot pending pointers, reconcile task status and current heads, accept receipts into the unit and ledger rows, then derive counts, frontier, and gates. Shared plan/index updates use the short tracker lock; execution, network waits, and model calls happen outside it. Track liveness and evidence by the returned runtime handles, not by transcript modification times.
