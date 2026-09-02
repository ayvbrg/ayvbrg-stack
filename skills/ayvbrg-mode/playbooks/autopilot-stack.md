# Autopilot-stack

**You own the stack, never the landing. Build and verify the queue with full autonomy, then hand the operator one linear Graphite stack she reviews and lands herself.** For "autopilot-stack", "stack them, don't ship", "build the stack, I'll land it". The sibling of **Autopilot-full**. The owner loop and the verification gate are the same; only the terminal differs. There a clean verdict authorizes the owner's merge. Here it appends a link to the one reviewed chain, and nothing auto-ships.

1. **Run the shared lifecycle.** Apply Autopilot-full steps 1 through 4. Use its root audit tick, but re-read this Autopilot-stack playbook from trunk. Stop each owner after the clean verdict instead of merging.
2. **Hold the operator gates.** A stated plan is not a go. On explicit go, write the objective to `GOAL.md`. On stop, send every owner a zero-writes hold.
3. **Verify at STACK-READY.** Swarm-verify the exact head SHA. Findings return to the owner. Nothing enters the stack without a clean verdict.
4. **Append on a clean verdict, never ship.** No owner merges, arms auto-merge, or closes. Append the pull request to the linear Graphite stack.
5. **Keep one topology writer.** Owners push only their branches after a remote-tip check. The root registers each append with Graphite and submits from the stack tip.
6. **Absorb drift at the root.** Restack the chain, let each owner fix conflicts in its slice, and compare patch IDs. Any changed patch gets a fresh swarm verdict. Apply Autopilot-full's countersign rule.
7. **Deliver the chain.** Return one bottom-up Graphite stack with a verifier verdict on every link. The operator lands it.

**Choosing between the autopilots.** Autopilot-full when the PRs are independent and landing authority is granted. Autopilot-stack when the operator wants review before landing, the work is sequenced or coupled, or merge authority is withheld.

**Reply:** links to the stack root and tip, a one-line verdict summary per link, and anything parked or excluded with the reason.
