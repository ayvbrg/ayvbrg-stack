# Publish a pull request

Publish the intended branch and leave an accurate open pull request.

Follow [Repository delivery](../../../rules/authorization.md#local-work-and-git) for the task scope. Read [GitHub communication](../../../rules/github.md) before drafting the PR. Confirm that the developer explicitly requested a PR for this work before creating one. A workflow call alone does not authorize creation. Without that request, complete the authorized commit or push operation and return its result. Honor an explicit local-only or preparation-only limit by returning the prepared work and verification at that boundary.

1. Confirm `gh auth status`, the remote repository, target base, and a non-default current branch. Inspect the full branch diff and commit list against the base.
2. Inspect any existing PR and preserve the intended base and stack relationships. Prepare the change according to [Opening a PR](../../ayvbrg-mode/playbooks/opening-a-pr.md), including cleanup, commit organization, and repository readiness requirements.
3. Run [Push](push.md) to commit any remaining intended changes, verify the final head, and publish the branch. Use its returned SHA and verification results for the PR.
4. Build the title and body from the user's intent, governing issues, current diff, dependencies, risks, and completed verification. Follow the title, description, and attribution guidance in [Opening a PR](../../ayvbrg-mode/playbooks/opening-a-pr.md). Remove placeholders and stale claims.
5. Create or update the pull request through a body file created by `mktemp`. Mark completed work ready for review unless the user requested a draft. Preserve any user-reserved draft boundary.
6. Re-read the pull request URL, head SHA, base, title, and body from GitHub. Confirm the published head equals the verified local head and the base matches the intended topology.

Complete when the remote branch matches the reviewed local head and the open pull request accurately describes it. Return the pull request URL and full head SHA. Return control to the calling workflow for any authorized monitoring or merging.
