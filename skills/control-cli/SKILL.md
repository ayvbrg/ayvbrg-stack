---
name: control-cli
description: Drive, inspect, and profile an interactive CLI or TUI through a local harness. Use for CLI UX checks, startup regressions, memory leaks, hangs, prompt flows, or terminal demos.
---

# Control CLI

Exercise the CLI through a repeatable local harness with deterministic input, capturing transcripts and profiles as evidence.

## Harness loop

1. Identify the command under test and the smallest reproducible workspace.
2. Reuse a repo-native harness when one exists (package scripts, e2e tests, demo recorders, expect scripts, PTY helpers): it knows the app's startup, env, and prompts. Otherwise launch the CLI in an isolated `tmux` session, or a PTY script when tmux is unavailable, with deterministic env vars. Adapt commands to the current repo's scripts and runtime; keep a temporary harness in `/tmp`.
3. Capture the screen before interacting.
4. Send one action at a time (text, Enter, arrows, Escape, Ctrl-C, resize), then wait for a concrete screen pattern or prompt before the next. If you must sleep instead, say why. Send no credentials or destructive commands.
5. Save the transcript and any profile artifacts. For a requested demo, record with repo-local demo tools or asciinema-compatible tools.
6. Clean up tmux sessions, temp dirs, inspector processes, and demo artifacts unless the user asks to keep them.

**Complete when:** the transcript records the screen after each action, and cleanup is done or the user asked to keep the session.

## Minimal tmux harness

```bash
SESSION="cli-harness-$(date +%s)"
tmux new-session -d -s "$SESSION" -- <command-under-test>
tmux capture-pane -pt "$SESSION"
tmux send-keys -t "$SESSION" "help" Enter
tmux capture-pane -pt "$SESSION"
tmux kill-session -t "$SESSION"
```

For Node CLIs, find the inspector URL in the terminal output, then attach Chrome DevTools-compatible tooling (CPU profiles, heap snapshots, live evaluation; Bun's inspector works the same way):

```bash
NODE_OPTIONS="--inspect=127.0.0.1:0" tmux new-session -d -s "$SESSION" -- <node-cli-command>
```

## Minimal PTY harness

Keep it temporary unless the user asks for a reusable test.

```python
import os
import pty
import select
import subprocess
import time

master_fd, slave_fd = pty.openpty()
proc = subprocess.Popen(
    ["<command>", "<arg>"],
    stdin=slave_fd,
    stdout=slave_fd,
    stderr=slave_fd,
    close_fds=True,
)
os.close(slave_fd)

deadline = time.time() + 30
buffer = b""
while time.time() < deadline:
    ready, _, _ = select.select([master_fd], [], [], 0.25)
    if not ready:
        continue
    chunk = os.read(master_fd, 4096)
    buffer += chunk
    if b"<ready text>" in buffer:
        os.write(master_fd, b"help\n")
        break

print(buffer.decode(errors="replace"))
proc.terminate()
os.close(master_fd)
```

For richer terminal control, use `pty.fork()` or an existing PTY library.

## Profiling recipes

- Startup regression: time baseline and treatment startup on the same machine, env, and command.
- Slow operation: start a CPU profile, perform the operation, stop the profile, and compare top self-time functions.
- Memory leak: force GC if available, take a heap snapshot, repeat the operation, force GC again, and take another snapshot.
- Hang: capture the screen, active handles/resources, and a stack/CPU sample before interrupting.
