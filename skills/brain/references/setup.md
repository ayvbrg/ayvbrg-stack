# Set up a brain

Run this from the project root: the repository root, or the workspace root when one brain serves several repositories. It is safe to rerun. Keep every existing note, plan and hook rule.

1. Create `brain/memories/` and `brain/plans/`. Copy `~/.agents/skills/brain/assets/*.base` into `brain/`, unless they are already there.
2. Add `artifacts/` and `brain/.obsidian/workspace*.json` to `.gitignore` when they are missing.
3. Add the hook rules below to `.agents/hooks/rules.toml`, skipping any `id` it already has. They belong in the project, because the global rules file would run them where no brain exists.
4. Add one line to `AGENTS.md`: ``[brain/](brain/index.md) holds memories and plans. Read and write it through the `brain` and `ayvbrg-plan` skills.``
5. When the project has an older `memory/` folder or `.plans/` tracker, list what each holds and ask before you move or delete it. Give every moved entry exactly one note, and repair the links that pointed at the old path.
6. Run `uv run ~/.agents/skills/brain/scripts/brain_index.py brain`. Setup is done when it prints nothing and `brain/index.md` lists every note.

```toml
[[context]]
id = "brain-index"
when = "session-start"
message = "The project's brain index follows. Open each note whose description matches the task, and announce it. Load the `brain` skill before you save, correct or forget a memory."
file = "brain/index.md"

[[edit]]
id = "brain-index-generated"
path = 'brain/index.md'
action = "block"
message = "brain/index.md is generated. Put a memory in the note that covers it, or change that note's `description`, then run `uv run ~/.agents/skills/brain/scripts/brain_index.py brain`."

[[edit]]
id = "brain-entry-format"
path = 'brain/memories/**/*.md'
content = '(?m)^- (?!.*\[(source: [^\]]*; )?added: \d{4}-\d{2}-\d{2}(; updated: \d{4}-\d{2}-\d{2})?\]\s*$)\S'
when = "after"
action = "note"
message = "End each memory entry with `[source: <link>; added: YYYY-MM-DD]`."

[[stop]]
id = "brain-index-current"
run = "test -d brain && uv run --quiet ~/.agents/skills/brain/scripts/brain_index.py brain || true"
action = "note"
message = "The brain has problems. Fix the ones in files you changed:"

[[stop]]
id = "brain-committed"
run = "git status --porcelain -- brain/"
action = "note"
message = "brain/ has uncommitted changes. Commit yours with `git commit --only -m 'docs(brain): ...' -- <paths>` and leave other writers' changes in place."
```
