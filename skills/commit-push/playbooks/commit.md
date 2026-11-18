# Commit

Create one commit containing only the intended changes.

Write the commit message for a reader who did not see this conversation: the problem, the result, and the evidence. Apply the `unslop` skill.

1. Use the conversation context already available to recover the change's scope, intent, and rationale. Read stored history only for an explicit recall request, under [Transcripts](../../../rules/transcripts.md). Inspect `git status`, `git diff`, and `git diff --staged`.
2. Separate intended changes from pre-existing or unrelated work. Run [deslop](../../deslop/SKILL.md) over the intended code diff before staging. Pass its file scope and comparison base. Reuse a completed pass when that scope and diff are unchanged. Then stage additions, modifications, and deletions with `git add -A`. When the tree contains unrelated work, limit the command to intended paths with `git add -A -- <path>...`. Never disturb unrelated work.
3. Inspect `git diff --staged --name-status` and `git diff --staged`. Sanity-check every added file. Before committing, flag anything random or likely accidental: build output, logs, temporary files, credentials, `.env` files, or secret-bearing material.
4. Confirm the index is complete and contains only intended work. Repair it when ownership is clear. Ask before committing only when scope cannot be resolved safely.
5. Run the repository gate that applies to the staged change. Record every command that ran and any check that could not run. Never bypass hooks or weaken tests to make the gate pass. Reuse a successful gate from cleanup when it covers the final staged change and its relevant inputs are unchanged.
6. Follow the repository's commit convention. When none exists, choose a Conventional Commits type and optional scope that match the primary change. Write the subject in imperative mood, no longer than 72 characters, with no trailing period. A caller-supplied prefix wins. Add no `Co-authored-by` trailer.
7. Write the message with [technical-writing](../../technical-writing/SKILL.md), applying every layer except Diátaxis, then apply [unslop](../../unslop/SKILL.md). Reuse an unchanged message already prepared under these skills. Use this shape, keeping every entry concrete and truthful:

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

   Omit the parentheses when there is no scope. Add or remove bullets to match the actual change; do not pad a section with filler.
8. Pass the message on standard input with `git commit -F - <<'EOF'`. A temporary message file needs a forced removal, and Codex asks for approval on `rm -f` even with full access.
9. Verify the commit SHA, subject, committed paths, and remaining working tree.

Complete when the commit exists, contains only intended files, and every remaining change is preserved as out of scope.
