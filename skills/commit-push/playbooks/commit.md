# Commit

Create one commit containing only the intended changes.

1. Read the session history to recover the change's scope, intent, and
   rationale. Inspect `git status`, `git diff`, and `git diff --staged`.
2. Separate intended changes from pre-existing or unrelated work. After the
   scope is clear, stage additions, modifications, and deletions with
   `git add -A`. When the tree contains unrelated work, limit the command to
   intended paths with `git add -A -- <path>...`. Never disturb unrelated work.
3. Inspect `git diff --staged --name-status` and `git diff --staged`.
   Sanity-check every added file. Before committing, flag anything random or
   likely accidental: build output, logs, temporary files, credentials,
   `.env` files, or secret-bearing material.
4. Confirm the index is complete and contains only intended work. Repair it
   when ownership is clear. Ask before committing only when scope cannot be
   resolved safely.
5. Run the repository gate that applies to the staged change. Record every
   command that ran and any check that could not run. Never bypass hooks or
   weaken tests to make the gate pass.
6. Follow the repository's commit convention. When none exists, choose a
   Conventional Commits type and optional scope that match the primary change.
   Write the subject in imperative mood, no longer than 72 characters, with no
   trailing period. A caller-supplied prefix wins. Add no `Co-authored-by`
   trailer.
7. Use this commit-message shape, keeping every entry concrete and truthful:

   ```text
   <type>(<scope>): <short summary>

   Summary:
   - <what changed>
   - <what changed>

   Rationale:
   - <why>
   - <why>

   Tests:
   - <command or "not run (reason)">
   ```

   Omit the parentheses when there is no scope. Add or remove bullets to match
   the actual change; do not pad a section with filler.
8. Write the message to a file created by `mktemp`, run `git commit -F`, then
   remove the file.
9. Verify the commit SHA, subject, committed paths, and remaining working tree.

Complete when the commit exists, contains only intended files, and every
remaining change is preserved as out of scope.
