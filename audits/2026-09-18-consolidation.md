# Personal skill consolidation

The user requested a smaller, better organized skill catalog, autonomous execution without permission loops, all existing mandatory engineering steps, and job-specific delegate roles. They also requested all principles from Cursor pstack.

## Scope and sources

The starting revision is `6992f64`. The inventory enumerated 272 tracked files under `config/agents`, including 72 skill entrypoints and 70 UI metadata files. The review targets instruction ownership, permission checkpoints, principle references, role routing, and installation mappings. Supporting scripts received reference and ownership inspection, not a new runtime audit.

[Cursor pstack](https://github.com/cursor/plugins/tree/e31650eea443aaea1e84cc15d88c13f40080b275/pstack/skills), retrieved 2026-09-18, supplies the 23 principle topics and the precedent for independently configurable delegate jobs. Its platform-specific model names, panel counts, and setup prompts are not imported. The principle skill includes its MIT license.

Local Writing for agents, Unslop, Skill Creator, and the agent configuration audit rubric guide structure and verification. No stored conversations were searched. The user's statements in this session supply the preference changes.

## Decisions and disposition

| Area | Disposition |
| --- | --- |
| Mandatory workflow steps | Retained, including the first principle read, throughput checkpoints, design exploration, cleanup, verification, and required independent reviews. |
| Principle commands | Consolidated from fifteen commands into one `principles` skill. Callers link to its index or the relevant reference. The catalog now has 58 skills. |
| Additional pstack principles | Added Attack the premise, Build the lever, Migrate callers then delete legacy APIs, Model the domain, Outcome-oriented execution, Sequence verifiable units, Subtract before you add, and Test behavior, not implementation. |
| Shared principle content | Domain shape, migration, sequencing, and tooling guidance have one owner with links from related principles. Existing local refinements remain. |
| Temporary migration breakage | Permitted inside a declared reversible unit. Completed units still pass required verification before dependent work begins. |
| Test assertions | Imported the behavioral testing rule without upstream's overbroad claim that every weak assertion passes an inert implementation. Assertions must distinguish a relevant defect. |
| Permission checkpoints | Removed from requested execution. The task and explicit limits determine operations. Missing metadata is repaired from real request evidence, not fabricated user approval. |
| Bounded requests | Read-only, plan-only, interview, launch-only, and explicitly limited delivery requests keep their requested stopping points. Platform restrictions remain effective. |
| Delegate roles | Replaced generic shared assignments with independent job settings and separate candidate, judge, and review panels. Existing models, effort settings, and counts remain. |
| Previously unspecified jobs | Figure-it-out worker defaults to Sol medium. Figure-it-out judge and Plan simplification reviewer default to Astra medium. |
| Ticket storage | The configured tracker owns placement. The plans provider uses the selected plan's `tickets` directory. The retired setup-skill reference is replaced. |
| Skill UI metadata | To-spec and To-tickets retain their explicit-only policy in both entrypoint and UI metadata. Prompts describe the updated workflows. |
| Distinct teaching workflows | Retained. Multi-session lessons and a current-conversation explanation produce different outputs. |
| Installer layout | Retained. The installers link the whole skill directory, so individual principle commands need no installation mapping. |

## Verification and limits

Verification covers YAML parsing, skill names and descriptions, invocation-policy agreement, Markdown links and anchors, complete principle-index coverage, retired references, delegate-role callers, and whitespace errors. Deliberate template placeholders are excluded from file-link checks.

The installed Skill Creator validator rejects the catalog's existing `disable-model-invocation` field. That is a validator compatibility limitation. The field remains, and the actual frontmatter and matching UI policies are parsed directly.

Grok 4.6's live SDK catalog confirms high and xhigh effort and fast mode. Router metadata lists DeepSeek 4.1 Flash with high effort. The native tool advertises Astra and Sol with the selected effort levels. Metadata availability is not a completed run of every role.

Independent reviews assess the frozen candidate against the user's contract. Structural validation and static route tracing do not establish how every model will follow these instructions in future sessions.

The active installation points to the main dotfiles checkout. Publication of this worktree is separate from activation. The untracked synced skill catalog in the main checkout is outside this change and remains untouched.

## Independent review disposition

Astra at medium effort and Claude Fable 5.1 with no effort override independently reviewed the same frozen candidate. The candidate manifest SHA-256 was `f7d2c2bdc56b44ee38e5a334bf34e59b9c35b57e5e1aac9c73dcf3ba90a82c5e`. Both completed without reviewer substitution. Astra established no actionable findings. Fable identified one missing prerequisite chain for direct plan execution without an existing draft or spec.

The repair makes local execution capture a missing draft before writing its spec, uses To-spec for external trackers, and reuses ready specs before creating missing tickets. Optional wording suggestions and pre-existing metadata improvements were deferred because they do not establish execution defects. Both original assessments were static source reviews, not live workflow evaluations.

Both reviewers independently rechecked the repaired prerequisite route and returned no actionable findings. They reviewed Plan-dispatch content SHA-256 `a8b5b83befc6af65fcee99a0521379ac163ae0fb98162ee42b206f03a2848e47`. The only subsequent source change is this audit record.

Final structural validation parsed 58 skills and checked 682 local links with zero errors. `git diff --cached --check` passed. The narrow Skill Creator check remains unsupported as described above; live installation checking still points at the main checkout, so it does not validate activation of this candidate. Comment cleanup found no eligible comments to remove. No application runtime changed, and no live workflow behavior is claimed as tested.

## Follow-up: mode-owned plan lifecycle

The user requested Ayvbrg mode as the default entry point with automatic durable planning and execution records, while preserving manual idea, Wayfinder, spec, tickets, and implementation stages. The mode now captures or reuses the tracker record, records decisions, prepares a spec and proportionate ticket graph, executes through Plan-dispatch, and reconciles delivery through Plan-sync. Read-only and explicitly bounded requests retain their stopping points.

Every implementation graph, including one ticket, uses Plan-dispatch's two independent final-candidate reviews. Selected task playbooks retain their roles and additional requirements inside that execution loop. Figure it out supplies framing, experiments, judges, and evidence without a competing scheduling loop. Existing records survive handoffs; completed local outcomes receive linked successors for later corrections.

The first review identified missing prerequisite checks in a proposed focused execution path and an undefined correction-after-closure transition. The final route removes the separate focused execution path and defines linked successors. A second review identified recovery, small-plan, external-tracker, worker-end, and durable-file gaps. The revised contracts define evidence-based takeover, single-ticket planning, reuse of the GitHub parent issue, explicit worker-end records, and preservation of workspace records. Direct Plan-dispatch without a supplied task playbook retains its standalone execution contract.

Astra at medium effort and Claude Fable 5.1 with no effort override independently re-reviewed the revised routes and found no blocking defects. Optional cross-reference and launch-wording refinements were deferred; the loaded mode lifecycle supplies the controlling behavior. These are static instruction traces, not live execution evaluations. Final staged-tree validation parsed 58 skills and checked 701 local links with zero errors. Whitespace checks passed. The new changes contain no eligible code comments or suppressions; no application runtime changed.

## Review correction: tracking does not select execution

The user rejected the blanket Plan-dispatch rule after comparison with original pstack routing. This correction supersedes the universal graph-execution rule recorded in the preceding follow-up. Durable tracking remains automatic. Focused work retains its matching playbook and mandatory checks; a concise record needs neither a full spec nor tickets. Explicit graph execution and separate plan workers retain Plan-dispatch's two-reviewer requirement. Figure it out retains its own experiment loop unless the request explicitly switches to graph execution.

The direct local lifecycle now defines capture, dependency and ownership checks, activation from drafts to open, progress, execution end, and Plan-sync closure against record-level acceptance criteria. Saved records and incidental tickets do not change the route on resume. Formal planning and the manual idea-to-implementation sequence remain available. No model assignments or existing playbook review counts were removed.

The affected-scope reviews identified gaps when explicitly converting a direct record to graph execution or a separate worker. Shared graph preparation now validates lifecycle before reservation, promotes drafts even when content exists, and updates active records in place. Separate-worker conversion ends and archives the current assignment while preserving its coordinator, progress, and lifecycle. Persistence wording preserves direct execution despite incidental tickets, and direct records write explicit delivery gates. Status checks distinguish optional tickets from missing required work.

Astra at medium effort and Claude Fable 5.1 with no effort override completed independent static reviews and rechecked the affected repairs. No findings remain from those reviews. The final reference correction was checked by Fable after Astra cleared the routing logic. Structural validation parsed 58 skills and checked 706 local links with zero errors. Whitespace checks passed. No live workflow behavior is claimed as tested; the changed prose contains no eligible code comments or suppressions.
