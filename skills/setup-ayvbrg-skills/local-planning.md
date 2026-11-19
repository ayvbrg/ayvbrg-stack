# Initialize local planning

Run this after setup settles the workspace and its tracker choice, from that workspace.

1. Read [the local tracker template](issue-tracker-local.md), then run `mkdir -p .plans/drafts .plans/next .plans/open .plans/done .plans/discarded .plans/inbox .plans/handoffs docs/agents`.
2. Under the template's index lock, create a missing `.plans/README.md` with Drafts, Next, Open, Blocked, and Recently finished headings, and a missing `.plans/inbox/workspace.md` linked from it. Keep existing records and links.
3. When migration is authorized, move each flat legacy plan into its own `<slug-id>/plan.md` folder, rehome its tickets only when ownership is clear, repair incoming links, and report ambiguous records.
4. Create or update `docs/agents/issue-tracker.md` from the template, keeping workspace-specific constraints and any agreed link to another tracker.
5. Check with `test -f .plans/README.md && test -f .plans/inbox/workspace.md && test -d .plans/handoffs && rg -q -F '## Indexes' docs/agents/issue-tracker.md`, and confirm that existing records and index links survived.
