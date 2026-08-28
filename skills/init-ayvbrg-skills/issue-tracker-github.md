---
provider: github
repository: owner/repo
requests: issues
pull-requests-as-requests: false
---

# Issue tracker

Issues and specifications live in GitHub Issues for the repository named in
frontmatter. Use `gh` from the repository clone and follow the repository's
communication rules before writes.

## Workflow contract

- "Publish to the issue tracker" means create a GitHub issue.
- "Fetch the relevant ticket" means read its body, labels, and complete comment
  history.
- A bare `#42` may name an issue or pull request because GitHub shares their
  number space. Resolve its kind before acting.
- Pull requests join triage only when `pull-requests-as-requests` is `true`.
  Discovery then includes external contributors and excludes owners, members,
  and collaborators. An explicitly named pull request is always in scope.

## Wayfinding operations

- **Map.** One issue labelled `wayfinder:map`. Its body holds Destination,
  Notes, Decisions so far, Not yet specified, and Out of scope.
- **Child.** A GitHub sub-issue of the map with one `wayfinder:<type>` label.
  If sub-issues are unavailable, use a task-list link in the map and put
  `Part of #<map>` at the top of the child.
- **Blocking.** Use native issue dependencies. The dependency endpoint expects
  the blocker's numeric database `id`, not its issue number or GraphQL node ID.
  Fall back to `Blocked by: #<n>, #<n>` only when dependencies are unavailable.
- **Frontier.** Read the map's open children in map order. Drop assigned
  children and any child with an open blocker. The first remaining child wins.
- **Claim.** Assign the child to the driving developer before work.
- **Resolve.** Post the answer, close the child, then append one gist and link
  to the map's Decisions so far.
