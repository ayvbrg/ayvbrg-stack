# Initialize local planning

Run this from the workspace root once the tracker choice is settled. It needs no plan, worker, commit, or interview.

1. Read [the local tracker template](issue-tracker-local.md), then run `mkdir -p .plans/drafts .plans/open .plans/done .plans/discarded artifacts docs/agents`, and add `artifacts/` to `.gitignore` when it is missing.
2. Move each plan in an older tracker's `.plans/next/` to `.plans/drafts/` with [plan-spec's move](../plan-spec/SKILL.md#layout-and-state). Keep existing records, and report an old `.plans/README.md` index as unused.
3. When migration is authorized, move each flat legacy plan into its own `<slug-id>/plan.md` folder, rehome its tickets only when ownership is clear, repair incoming links, and report ambiguous records.
4. Create or update `docs/agents/issue-tracker.md` from the template, keeping workspace-specific constraints and any agreed link to another tracker.
5. Check with `test -d .plans/open && git check-ignore -q artifacts/x && rg -q -F '## Claim lock' docs/agents/issue-tracker.md`, and confirm that existing records survived.
6. Return the tracker root, the files created or repaired, and any migration still needed.
