---
name: context7-docs
description: Context7 library documentation and code examples. Use when implementation depends on current package, framework, SDK, or API docs, or when the user asks to consult Context7.
disable-model-invocation: true
---

# Context7 Docs

Use the global `context7` server through `mcporter`; resolve the library and query its current documentation on demand.

## Steps

1. Set the config path and verify the server:

   ```bash
   MCPORTER_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/mcporter/mcporter.json"
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list context7 --status --json --exit-code
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" list context7 --brief
   ```

   Continue when the status is `ok`, both Context7 tools are present, and `source.kind` is `local` with the global config path.
2. Unless the user supplied an exact `/org/project` or `/org/project/version` ID, resolve the library:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call context7.resolve-library-id \
     --args '{"libraryName":"React","query":"server component data fetching"}' \
     --output json
   ```

   Select by exact name and requested version first, then documentation coverage, source reputation, benchmark score, and task relevance. Make at most three resolution calls per question.
3. Query the selected library with the concrete implementation question:

   ```bash
   zsh -lic 'mcporter "$@"' _ \
     --config "$MCPORTER_CONFIG" call context7.query-docs \
     --args '{"libraryId":"/facebook/react","query":"How should a server component fetch data? Include a minimal example and constraints."}' \
     --output json
   ```

   Make at most three documentation calls per question; refine the query instead of repeating it.
4. Answer with the selected library ID and version when available. Separate retrieved guidance from any inference or adaptation to the user's codebase.

**Complete when:** the answer names the resolved library, addresses the exact question with current documentation evidence, and flags any unresolved version ambiguity.

If startup fails, confirm `bunx` is available. If a signature changes, inspect it with `mcporter list context7.<tool> --schema --all-parameters` before calling it.
