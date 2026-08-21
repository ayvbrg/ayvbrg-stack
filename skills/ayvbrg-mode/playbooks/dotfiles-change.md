### Dotfiles change

**The gate is the rebuilt machine, not the diff.** This config owns the shell, the editors, the packages, the secrets, and every agent runtime's global instructions. The failures here are quiet ones. A rebuild that reverts an appearance setting, a Homebrew manifest that uninstalls an app you never declared, a symlink that points at the old path.

1. Read the repository `README.md` and find the owning manifest for what you are changing. Adding a tool to the wrong file means it works today and vanishes on the next rebuild. Edit repository sources rather than the generated targets in the home directory.
2. Capture the current state of whatever the change touches, before you edit. The installed package list, the resolved symlink, the setting's live value, the file the old link pointed at. That capture is what proves the change did only what you meant.
3. Make the smallest edit that lands it, per **principle-laziness-protocol**. One manifest, one entry.
4. Apply through the root bootstrap, which owns the nix-darwin rebuild and user-tool synchronization:
   ```bash
   cd "$HOME/dotfiles"
   ./bootstrap.sh --apply
   ./bootstrap.sh --check
   git status
   ```
5. Diff against the step 2 capture. `./bootstrap.sh --check` reports every managed link. Homebrew changes get the installed-cask list compared, because a bundle that removes an undeclared app does it without asking. Look for what the rebuild changed that you did not ask for, and report it rather than explaining it away.
6. Verify the thing itself on the surface that uses it, per **principle-prove-it-works**. A new shell alias means opening a new shell. A new agent instruction means a runtime actually reads it, and each of Claude, Codex, OpenCode, and Cursor reads through a different link. An editor setting means opening the editor.
7. The bootstrap runs repeatedly, so it converges to the same end state or it is broken, per **principle-make-operations-idempotent**. Run it twice after changing synchronized user tools. The second run must report nothing to do.
8. Secrets stay in the sops-managed store and out of the diff. Verify a key is present without printing its value.
9. Review `git status` and stage only intended files. Generated lock files get their version changes read before they go in.

**Reply.** What changed on the machine, the before and after capture, which sync path applied it, anything the rebuild changed that you did not ask for, and what you verified on the real surface.
