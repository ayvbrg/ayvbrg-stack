# Model prompting

Tune a brief to the resolved model, fallbacks included. A workflow that requires the same prompt across models keeps it frozen.

- **GPT-6 models:** per the [GPT-6 prompting guide](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra#prompting-best-practices), name the deliverable, where authorized work ends, the required checks and when verification stops, the result format, and whether further delegation is allowed. Keep required steps and leave implementation choices open.
- **Unattended `claude-opus-5-5`:** per the [Opus 5.5 guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#unattended-agentic-runs), progress reports are interim, the worker keeps acting until the completion criteria hold or a blocker stops it, and a named checklist shows the remaining work. When coordinating, pass measured elapsed time and enforce a hard limit through a runner timeout.
