---
name: local-search
description: Search any local tree with rg, fd, ast-grep, and tokei, once you confirm the tool is installed. Use when about to search files for text, find files by name, extension, or age, match code by structure rather than by regex, or size an unfamiliar directory. Covers a repository, a notes vault, a log directory, or any other tree on this machine.
---

# Local search

Four tools cover searching a tree on this machine. A repository, a notes vault, a
captured-source directory, a log dump. Confirm the tool exists, pick by the question,
then guard the volume, because every line a search prints is spent from the context
window.

## Confirm what is installed

```bash
for t in rg fd ast-grep tokei; do command -v "$t" >/dev/null 2>&1 && echo "$t ok" || echo "$t missing"; done
```

Route only to what reported `ok`. `rg` and `fd` are present in most agent runtimes.
`ast-grep` and `tokei` usually need installing, so check before sending a question to
either. Fall back on the tools every POSIX machine has:

| Missing    | Use instead                                           |
| ---------- | ----------------------------------------------------- |
| `rg`       | `grep -rn --exclude-dir=.git`                         |
| `fd`       | `find . -name '<glob>'`                               |
| `ast-grep` | an `rg` regex, widened to survive line wrapping       |
| `tokei`    | `fd -e <ext> . -X wc -l` per extension you care about |

## Routing

| The question                                                      | The tool   |
| ----------------------------------------------------------------- | ---------- |
| Which lines contain this text                                     | `rg`       |
| Which files are named this, or changed recently, or are this size | `fd`       |
| Which code has this shape, whatever its formatting                | `ast-grep` |
| How big is this tree and in what languages                        | `tokei`    |

`rg` answers most questions and costs the least, so reach for it first. `ast-grep` earns
its extra cost when a regex would break on reformatting, and it needs a correct `--lang`
to match anything. `tokei` orients you once on entering an unfamiliar tree.

## Common patterns

Text, across code or prose:

| The question                                | The command                                      |
| ------------------------------------------- | ------------------------------------------------ |
| How many hits before I print any            | `rg -c 'pattern' .`                              |
| Which files mention it                      | `rg -l 'pattern' .`                              |
| Hits in one language family                 | `rg -n -t ts 'pattern' .`                        |
| Hits in notes, skipping code                | `rg -n -t md 'pattern' .`                        |
| A YAML frontmatter field across notes       | `rg -n -g '*.md' '^tags:.*cli-tools' .`          |
| Everything except tests                     | `rg -n -l 'pattern' -g '!*test*' .`              |
| Two patterns, two file types, one traversal | `rg -n -e 'loadUser' -e 'ripgrep' -t ts -t md .` |

Files:

| The question                     | The command                      |
| -------------------------------- | -------------------------------- |
| Every file with this extension   | `fd -e md .`                     |
| Touched in the last day          | `fd --changed-within 1d -e ts .` |
| Directories only                 | `fd -t d .`                      |
| Run one command over all results | `fd -e md . -X wc -l`            |

Structure, when a regex would be brittle:

| The question                             | The command                                                              |
| ---------------------------------------- | ------------------------------------------------------------------------ |
| Every exported function, however wrapped | `ast-grep run --lang ts --pattern 'export function $F($$$) { $$$ }' src` |
| The same in another language             | `ast-grep run --lang python --pattern 'def $F($$$): $$$' src`            |

`$F` captures one node and `$$$` captures any number, which is what makes the match
survive formatting. The case that decides between `rg` and `ast-grep`, given a
declaration wrapped across two lines:

```console
$ ast-grep run --lang ts --pattern 'export const $A = $B' src/e.ts
src/e.ts:1:export const
src/e.ts:2:  e = 3
$ rg -n 'export const \w+ = ' src/e.ts   # exit 1, no match
```

Size, on arrival in an unfamiliar tree:

```bash
tokei -s code .
```

## Guard the volume

Reach for a count before a listing. `rg -c` turns a result of unknown size into a
decision about whether to print it at all.

Pair the column cap with its preview. `rg -M 200` alone replaces an over-long line with
`[Omitted long matching line]`, so the match is found and the evidence is gone.
`rg -M 200 --max-columns-preview` keeps the first 200 columns and marks the rest.

One walk beats N walks. Multiple `-e` patterns, multiple `-t` types, and multiple path
arguments all collapse into a single `rg` traversal. The cost is that `rg` does not say
which pattern matched, so keep the searches split when you need to know which one fired.
`fd -X` passes every result to one command invocation, where `-x` spawns one per file.

`ast-grep` prints zero context lines by default, which is already stricter than `rg`.

## Traps

**`rg` types are language families, `fd` extensions are literal suffixes.** `rg -t ts`
matches `.ts`, `.test.ts`, and `.tsx`, while `rg -t tsx` exits 2 with `unrecognized file
type`. `fd -e ts` matches `.ts` and `.test.ts` and leaves `.tsx` out.

**`rg -r` is replace, not recursive.** `rg` recurses by default, so the `grep -r` habit
misfires. `rg -rn 'pattern' src` reads as replace-with-`n` and silently prints rewritten
lines with no line numbers, which looks like a mangled file rather than a flag error.
Drop the `-r`.

**`fd -e` does take a compound suffix.** Guides claim it cannot. `fd -e test.ts` matches
`c.test.ts` on fd 10.4.2. The family behaviour above is the only real asymmetry.

**Write `ast-grep`.** Upstream turned `sg` into a shim that warns on stderr and re-execs
`ast-grep`, and most package managers omit it, so the binary is `ast-grep` and every `sg`
example online needs translating.

**`tokei --sort` is already descending.** `-s code` puts the largest language first.
`-r/--rsort` gives ascending, which is the opposite of what the name suggests.

## Reaching past .gitignore

All four honour `.gitignore` by default, which is why they agree on what the tree is.
That default hides exactly the files a search of build output or vendored code wants.
Each tool spells its escape hatch differently:

- `rg --no-ignore --hidden`
- `fd -u`, which is exactly those two
- `tokei --no-ignore --hidden`, which also reads its own `.tokeignore`
- `ast-grep --no-ignore <hidden|dot|exclude|global|parent|vcs>`, which takes a value
  rather than being a bare switch
