# net-loc

`net-loc` prints how many lines of code a branch adds or removes, for the `## Scope` section of a pull request.

## Install

`./install.sh` at the repository root installs every tool. To install only this one, run `uv tool install --editable .` here. To run it without installing:

```bash
uvx --from 'git+https://github.com/ayvbrg/ayvbrg-stack#subdirectory=tools/net-loc' net-loc
```

## Use it

Commit your work first, because `net-loc` compares commits and ignores uncommitted changes.

```bash
net-loc
net-loc v1.2.0
```

The first command compares `HEAD` with its merge base with `origin/main`, or with `main` when `origin/main` does not exist. The second compares `HEAD` with `v1.2.0`. The output has one line per changed file, largest change first, and a total:

```text
   -53  src/app/legacy.py
   +12  src/app/store.py
net-loc -41 across 2 files against 47b04d1dec95, without tests, comments, docstrings, notebooks, docs, licenses and lock files
```

## What it leaves out

- Blank lines, comments, and Python docstrings
- Files under `tests`, `test`, `__tests__`, or `docs`, and files named like `test_x.py`, `x_test.go`, or `x.spec.ts`
- Markdown, reStructuredText, plain text, AsciiDoc, and notebooks
- License files, notices, and lock files

`net-loc` parses Python to find comments and docstrings. In other languages it skips lines that start with a comment marker, so code with a comment at the end of the line counts.

## Test

Run `uv run pytest` in this directory.
