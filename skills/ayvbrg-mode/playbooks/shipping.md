# Shipping

**You own what lands. Verify each PR independently, establish dependency order, then land only the verified set through each repository's merge path.** For "land the PRs", "ship it", "merge these", or the second half of a set that **Babysit** already drove to green.

This is the half after `playbooks/babysit.md`. Babysit makes PRs mergeable. Shipping decides what is safe to merge. Green is not safe, and the gap between those two words is where this playbook lives.

1. **Map topology and dependencies before merging anything.** Record each PR's repository, base, head, schema or environment prerequisites, consumers, and production trigger. Same-repository branches and cross-repository siblings use the same dependency graph. Repository boundaries do not imply order. Contracts do.
2. **Verify every PR independently.** One subagent per PR, not batched, each exercising the real surface against base versus head. Each returns `PASS`, `PASS+NOTES`, or `FAIL` and posts that verdict on its own PR so the record outlives the chat. Safe means a verdict from an agent that did not write the code. CI green and bot approval are not verdicts.
3. **Select only a dependency-complete verified set.** Start with prerequisites and stop each dependent path at the first PR without `PASS` or `PASS+NOTES`. Independent verified paths may land. Report each stopped path and the PR that blocks it.
4. **Re-check that verdicts describe the current code.** Compare the reviewed head SHA with the current head. When rebases or conflict resolutions changed it, compare `git patch-id` and re-verify any changed patch.
5. **Merge through the owning repository's native path.** Inspect its merge policy and use the required method for that repository. A merge-title release marker is a deploy action and needs explicit authorization under the Autonomy rule.
6. **Walk the dependency graph after every merge.** Confirm the merge completed, re-check the next PR's base and checks, then continue. Apply inert schema, migration, configuration, and secret prerequisites before code that consumes them when the deployment contract requires that order.
7. **Stop at the verified boundary.** Report what landed, every remaining blocked or unverified PR, and what would make each one landable. Extending the set starts again at step 1.

**Reply:** the dependency order, each PR's verdict and reviewer, what merged, how each merge was confirmed, and what every remaining gap needs.
