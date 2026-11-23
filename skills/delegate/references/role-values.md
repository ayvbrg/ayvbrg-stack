# Role values

Use the calling workflow's role name directly in the [model table](../../ayvbrg-mode/references/delegates.md). Repeated rows form a panel, where every member runs, or a pool, where one is chosen. A session model restriction or explicit session effort overrides the saved rows without editing them.

- Pass the model ID unchanged, and apply effort and flags separately. `no effort override` means omit the effort parameter.
- Pi IDs carry their provider, such as `openai/gpt-6.2-sol`, and take effort through `--thinking`. A Claude row with `thinking adaptive` takes effort through `--effort`. Honor `fast true` only on a Claude runner that supports it. An `antigravity` row maps effort to `thought_level` in T3 Code and to `--effort` (or `<model>-<effort>` per `agy models`) on the `agy` CLI.
- Every OpenAI delegate runs on the default tier, whatever the row says. Each runner reference shows how.
- `inherit-parent` and `auto` take the parent's model and effort. Omit native overrides, but pass the actual values to an external CLI. Unknown values leave the assignment unfilled.
- A job with no row needs a recorded selection.

Validate the model and effort against the runner's schema or `--help` before dispatch. The table records intent, not current support.
