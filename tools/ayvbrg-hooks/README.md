# ayvbrg-hooks

The Python package behind the `ayvbrg-hook` and `slop-check` commands. [`install.sh`](../../install.sh) installs it with `uv tool install --editable`.

[hooks/README.md](../../hooks/README.md) says what each hook does, when each runner calls it, and how to write `rules.toml` rules.

Run the tests from this directory:

```bash
uv run --group dev pytest
```
