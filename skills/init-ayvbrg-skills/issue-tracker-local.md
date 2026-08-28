---
provider: local-markdown
root: .scratch
requests: markdown-files
---

# Issue tracker

Issues and specifications live under `.scratch/` in this repository. These
paths are the tracker interface:

```text
.scratch/<feature>/spec.md
.scratch/<feature>/issues/<NN>-<slug>.md
```

Each issue has a `Status:` line. Append conversation history under
`## Comments`. "Publish to the issue tracker" means create the corresponding
file. "Fetch the relevant ticket" means read the referenced file.

## Wayfinding operations

- **Map.** `.scratch/<effort>/map.md` holds Destination, Notes, Decisions so
  far, Not yet specified, and Out of scope.
- **Child.** `.scratch/<effort>/issues/NN-<slug>.md` contains the question plus
  `Type:` and `Status:` lines.
- **Blocking.** `Blocked by: NN, NN` names child files. Every named child must
  have `Status: resolved` before the dependent child enters the frontier.
- **Frontier.** Scan children in number order. The first open, unblocked,
  unclaimed file wins.
- **Claim.** Set `Status: claimed` and save before work.
- **Resolve.** Append `## Answer`, set `Status: resolved`, then append one gist
  and link to the map's Decisions so far.
