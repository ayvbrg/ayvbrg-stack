---
provider: gitlab
repository: group/project
requests: issues
merge-requests-as-requests: false
---

# Issue tracker

Issues and specifications live in GitLab Issues for the project named in
frontmatter. Use `glab` from the repository clone and follow the repository's
communication rules before writes.

## Workflow contract

- "Publish to the issue tracker" means create a GitLab issue.
- "Fetch the relevant ticket" means read its description, labels, and complete
  note history.
- GitLab numbers issues and merge requests separately. Resolve which kind the
  user means before acting on a bare number.
- Merge requests join triage only when `merge-requests-as-requests` is `true`.
  Discovery then excludes project members and owners. An explicitly named merge
  request is always in scope.

## Wayfinding operations

- **Map.** One issue labelled `wayfinder:map`. Its description holds
  Destination, Notes, Decisions so far, Not yet specified, and Out of scope.
- **Child.** An issue with `Part of #<map>` at the top and one
  `wayfinder:<type>` label. A native epic may own the map when the project uses
  epics.
- **Blocking.** Use GitLab's native blocking link when the tier supports it.
  Fall back to `Blocked by: #<n>, #<n>` otherwise.
- **Frontier.** Read the map's open children in map order. Drop assigned
  children and any child with an open blocker. The first remaining child wins.
- **Claim.** Assign the child to the driving developer before work.
- **Resolve.** Post the answer as a note, close the child, then append one gist
  and link to the map's Decisions so far.
