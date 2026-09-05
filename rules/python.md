---
description: "Run Python through uv. Fires before running any Python: a one-off snippet, an ad hoc dependency, a script, or a test run."
globs: "**/*.py,**/pyproject.toml"
alwaysApply: true
---

# Python

Run Python through `uv`. `uv run --no-project python -c '...'` for a one-off, `uv run --no-project --with <pkg> python script.py` for an ad hoc dependency, and `uv run pytest` inside a uv project.
