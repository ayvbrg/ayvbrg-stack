### Sweep

**The same mechanical edit at many sites.** "Remove X and every reference to it", "add Y to all of these", "update the docs for the other runtimes too", "rename this across the workspace".

The failure mode is a sweep that reports done at 90%. The stragglers are the ones that break, and they are always in the place your first search did not look.

1. Build the site list before you edit anything. Search by several angles rather than one. The symbol, the string, the filename, the config key, the doc that mentions it in prose, the generated artifact nobody greps. Write the list down. It is the completion criterion.
2. Count it. "Every modified site accounted for" is checkable. "Updated the references" is not.
3. Do the first site by hand and read the result. It tells you whether the transformation you had in mind survives contact with a real case.
4. Build the lever, per **principle-build-the-lever**. A script or codemod that does the edit is the artifact a reviewer reruns, and it catches the sites you would have hand-edited inconsistently. A ten-site sweep is faster by hand. A hundred-site sweep by hand will drift.
5. Run the sweep, then re-run the searches from step 1. A clean search on every angle is the proof. A site the script skipped is a bug in the script, so fix the script rather than patching that site by hand.
6. Verify the units that behave rather than the count that changed, per **principle-prove-it-works**. A removed dependency means the thing still builds and runs. A renamed symbol means the callers still resolve.
7. Commit in units that each end in a check, per **principle-sequence-verifiable-units**. One commit per repo, per layer, or per script run, so a bad hunk reverts alone.
8. When the sweep spans repos, each repo gets its own branch and its own pull request, cross-linked. Run **Opening a PR** for each.

**Reply.** The site count, the search angles you used, the lever if you built one, the re-run search output proving it is clean, and any site you deliberately left alone.
