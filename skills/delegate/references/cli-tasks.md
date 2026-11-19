# CLI tasks

Launch the runner CLI through the parent's task tools, never with a shell `&`, and keep the task ID and run directory.

| Parent | Launch | Collect |
| --- | --- | --- |
| Codex | `exec_command` with a short `yield_time_ms` | Poll a running `session_id` with `write_stdin` |
| Claude Code | `Bash` with `run_in_background: true` | Wait, then `Read` the output file. `TaskStop` abandons it |

An absent execution tool leaves the assignment unfilled. Collect the original process before accepting its result or starting a replacement. A shell task ID collects a process and resumes no conversation.
