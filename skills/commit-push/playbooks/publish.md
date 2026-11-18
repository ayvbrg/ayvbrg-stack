# Publish a pull request

Publish the intended branch and leave an accurate open pull request.

Follow [Opening a PR](../../ayvbrg-mode/playbooks/opening-a-pr.md) for delivery scope and explicit operation limits. Draft and file the PR with [File PR](../../file-pr/SKILL.md).

1. Confirm `gh auth status`, the remote repository, target base, and a non-default current branch. Inspect the full branch diff and commit list against the base.
2. Inspect any existing PR and preserve the intended base and stack relationships. Prepare the change according to [Opening a PR](../../ayvbrg-mode/playbooks/opening-a-pr.md), including cleanup, commit organization, and repository readiness requirements.
3. Run [Push](push.md) to commit any remaining intended changes, verify the final head, and publish the branch. Use its returned SHA and verification results for the PR.
4. Build the title and body from the user's intent, governing issues, current diff, dependencies, risks, and completed verification. Follow the title, description, and attribution guidance in [Opening a PR](../../ayvbrg-mode/playbooks/opening-a-pr.md). Remove placeholders and stale claims.
5. Create or update the pull request with the body on standard input: `gh pr create --body-file - <<'EOF'` or `gh pr edit --body-file - <<'EOF'`. Publish completed work ready for review. Never create a draft; use `gh pr ready <number>` if the delivery PR is still a draft.
6. Re-read the pull request URL, head SHA, base, title, and body from GitHub. Confirm the published head equals the verified local head and the base matches the intended topology.

Complete when the remote branch matches the reviewed local head and the open pull request accurately describes it. Return the pull request URL and full head SHA. Return control to the calling workflow for any authorized monitoring or merging.
