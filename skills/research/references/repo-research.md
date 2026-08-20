# Researching a repository

Reading a repository without producing a pinned `repos/` page is not permitted. A
claim about source that cannot name the commit it was read at is not a claim — it
expires silently the moment upstream moves, and nobody can tell when it did.

## The sequence

### 1. Clone into the vault cache

```bash
VAULT="${RESEARCH_VAULT:-$HOME/.research}"
OWNER=nousresearch REPO=hermes-agent
DEST="$VAULT/.clones/$OWNER/$REPO"

git clone --filter=blob:none https://github.com/NousResearch/hermes-agent "$DEST"
```

`--filter=blob:none` fetches history and trees but defers file contents until read.
Full history stays available for `git log` and `git blame`; the initial download is
a fraction of the size. Drop it only when you need every blob offline.

Already cloned? Update rather than re-clone, and pin what you actually read:

```bash
git -C "$DEST" fetch --all --prune && git -C "$DEST" checkout <ref>
```

`.clones/` is dot-prefixed, so Obsidian ignores it, and gitignored, so the vault's
history stays text. Treat it as a cache: disposable, and re-creatable from any
`pin.sha`.

### 2. Pin

```bash
git -C "$DEST" rev-parse HEAD
git -C "$DEST" rev-parse --abbrev-ref HEAD
git -C "$DEST" status --porcelain          # must be empty
```

A dirty checkout invalidates every line citation. Verify it is clean before reading,
and say so in the page.

Pinning a release rather than a branch head is usually the better choice when the
research is about published behavior:

```bash
git -C "$DEST" tag --sort=-creatordate | head -5
git -C "$DEST" checkout v2026.8.18 && git -C "$DEST" rev-parse HEAD
```

Research often wants both — what shipped, and what `main` has since changed. Two
`repos/` pages, or one page with two pins under distinct ids, both work; say which
is which.

### 3. Read and cite

Every claim names a path and line range **at that SHA**:

```markdown
The compressor archives the previous projection before installing the summary and
retained tail under the same session id.[^hermes-agent]
(`src/hermes/context/compressor.py:214-260`)
```

Line numbers are only meaningful with the SHA beside them. That is the whole reason
the pin exists.

Generated catalogs, lockfiles, and vendored trees are projections of source, not
independent evidence. Say when a claim rests on one.

### 4. Write the `repos/` page

`repos/<owner>-<repo>.md`:

```yaml
---
type: Repository
title: hermes-agent
description: Nous Research's agent harness; source for context-lifecycle research.
resource: https://github.com/NousResearch/hermes-agent
tags: [agent-harness, context-window]
status: stable
generated: { by: claude-opus-5/research, at: 2026-08-20T14:30:00Z }
stale_after: 2026-11-20
pin:
  remote: https://github.com/NousResearch/hermes-agent
  ref: main
  sha: c9c9bb33fc0f2a1e4d8b7c6a5f4e3d2c1b0a9f8e
  cloned: 2026-08-20
  clone_path: .clones/nousresearch/hermes-agent
---
```

The body carries what a future reader needs before opening the clone: what the
repository is, how it is laid out, which parts were actually read, which were not,
and links to every concept page derived from it. Not a summary of the README.

### 5. Cite the page, not the URL

Concepts derived from the repository name it as an internal source:

```yaml
sources:
  - id: hermes-agent
    resource: ../repos/nousresearch-hermes-agent.md
    title: Hermes Agent at c9c9bb3
```

An internal `resource` puts the derivation edge in the vault graph, so a reader can
recurse from a claim into the pin that backs it (OKF §5.1). Pointing at the bare
GitHub URL instead dead-ends the trail at whatever `main` happens to be today.

### 6. Delete the clone when you are done

```bash
rm -rf "$VAULT/.clones/$OWNER/$REPO"
```

The pin is the durable artifact; the clone is a cache. Keep it only while actively
reading, or when a repository is expensive enough to re-fetch that the disk is worth
it. Either way the page stays valid — `pin.sha` reconstructs the exact tree:

```bash
git clone --filter=blob:none <remote> "$DEST" && git -C "$DEST" checkout <sha>
```

## Staleness

`freshness.py` resolves every pin against its remote without touching the cache:

```bash
git ls-remote <pin.remote> <pin.ref>
```

Equal to `pin.sha` means nothing moved. Different means upstream advanced — which is
not the same as the page being wrong. Diff the range before rewriting anything:

```bash
git -C "$DEST" log --oneline <pin.sha>..<new-head> -- <the paths you cited>
```

Empty output means the claims still hold at a newer commit; re-pin and bump
`generated.at`, and leave the prose alone. Non-empty output is a real re-read of the
files that changed, not of the whole repository.

## Multi-repo research

A question spanning several repositories gets one `repos/` page each and one
`topics/` comparison that links them all. Do not fold four repositories into one
page — they move independently, and a single `stale_after` cannot describe four
upstreams.
