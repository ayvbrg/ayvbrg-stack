# Failure diagnosis

Before retrying, collect the attempt's state, exit status, stderr, last events, and partial diff, with secrets redacted. Change the cause before retrying.

| Evidence | Next action |
| --- | --- |
| Unknown flag or usage error | Check that subcommand's `--help` and fix the command. Codex resume takes different flags from exec. |
| Authentication failure | Check `pi auth check --provider openai`, `codex login status`, or `claude auth status`, and report missing access. |
| Unsupported model, effort, or tier | Outside T3, follow the calling skill's permitted fallback, preferring the same family at the closest effort, and route the substitute through the same runner rules. In T3, report it unavailable. |
| Connection failure | Verify the endpoint or listener, and retry only after the cause changes. |
| Missing or stale result | Leave the assignment incomplete. An earlier reply cannot satisfy it. |
| Resume cannot load | Keep the evidence, release the writer, and start fresh. |

Report the cause, the correction, the settings that ran, and unresolved work. Repeated unchanged failures stay unfilled while independent work continues.

**Reviews.** Keep the required number of completed, independent assessments. A reviewer that fails before finishing is replaced with a fresh one on the same frozen candidate and brief. A review that finds defects is complete. Disclose any lost model diversity.
