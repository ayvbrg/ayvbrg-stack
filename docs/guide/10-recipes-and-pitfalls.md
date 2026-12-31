# Recipes and pitfalls

![Ayushman reads a recipe card while his six agents cook and Baymax rushes to a pot that is boiling over.](./images/10-recipes-and-pitfalls.jpg)

Copy a prompt, change the nouns, and send it.

## Recipes

```text
bug from a ticket:   /ayvbrg-mode read <ticket link>, the linked thread, and the trace. find the root cause.
                     repro first, then fix. grill me only on product decisions.
new idea:            let's start a /grill-with-docs session on <the idea in plain words>
write the plan:      /ayvbrg-plan write up this design
design before code:  take the decisions and run /architect. answer the open questions with prototypes.
                     show me the plan. don't implement until I say go.
run a plan:          /ayvbrg-mode dispatch plan <slug>. done means green CI and a recording of the real
                     flow. no merge.
resume a plan:       /ayvbrg-mode pick up plan <slug>. full autopilot, no merge.
review a PR:         /interrogate review PR <n>.
babysit:             /ayvbrg-mode babysit PR <n> until every review round is done. don't merge.
someone else's PR:   /takeover PR <n>. use the bug-fix playbook. don't assume the author was right.
stale PR:            /modernize PR <n>
compare designs:     /arena <the question>. cross-judge the answers and combine the best parts.
design a screen:     /mobbin-search <the screen>, then /prototype it on the real route with one reference
                     per variant. stop for me to pick.
one component:       /variant <the component>
UI before a PR:      /interface-review this branch
lost the thread:     /ketchup
too dense:           /bro
show it:             /show-me the retry path as a state diagram
get a prompt:        /ayvbrg-help give me the prompt to <goal>
after a merge:       /ayvbrg-mode close plan <slug>, then /correct
after a correction:  save that to the brain
once in a while:     /meditate, then /ruminate
```

## Pitfalls

- **Naming the skills yourself.** Say the goal and the check. `ayvbrg-mode` picks the playbook, and the playbook calls the skills.
- **Leading with your theory of the cause.** A stated guess narrows the search to where you pointed. Ask for a reproduction first, and share your hunch after.
- **A check that can't fail.** "Make it better" is not a check. "The 60k-row fixture exports every row" is.
- **Answering facts in a grilling session.** If the agent asks you something the code can answer, tell it to look. Your time goes to decisions.
- **Accepting a delegate's report.** Ask what the parent reran. A confident message is evidence, not proof.
- **Host-managed worktrees.** Create every worktree with your workspace script, so cleanup and `.env` links work.
- **Adding machinery.** Agents add flags, allowlists, limits, and new tools by default. Ask "can this be smaller?" and "can this be one PR?" before you accept the shape.
- **Correcting the same mistake twice.** The second time, run `/correct` and fix it with a check, a test, or a rule.
- **Merging during a babysit.** Babysitting never grants a merge. Say "merge" when you mean it.

Next: [Pick a writing skill](11-writing.md).
