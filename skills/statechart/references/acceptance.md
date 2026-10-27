# Execution and acceptance

Use this contract when running statechart, importing its package, or proving a generated TLA+ skill. Formal checks apply to the selected property and covered code, not every ordinary edit.

## Bound the run

Choose finite constants and any constraints that describe the intended scope. State those bounds and exclusions in the result. The first TLC exploration has no built-in deadline or state bound. Subsequent verdict reruns can stop at 100,000 distinct states, and a single expensive transition can still stall. Use an outer deadline or host cancellation, and retain the launcher's process-group cleanup. A drawing budget is not an exploration bound.

Views are executable modules. Use trusted view code in scratch. Output needs a new or empty directory. Temporary state uses the OS temp root; renderer tests install packages under `$XDG_CACHE_HOME/statechart` or `~/.cache/statechart`. Redirect both temp and cache into a disposable acceptance directory. Never set `STATECHART_UPDATE` during acceptance, since it rewrites corpus fixtures. Also unset recording/replay overrides unless a test explicitly owns them.

## Choose the toolchain

The POSIX launcher supports Node 22.18 through 22.x, Node 23.6 or later, Bun 1.1.5 or later, or Deno 2.0 or later. The acceptance suite below uses Node. Production modules need no npm dependencies. The full development suite needs `fast-check@4.5.3`; renderer tests install `pele@1.9.0`, `mermaid@11.16.0`, and `jsdom@26.1.0` in the redirected cache. Actual Bun/Deno execution and Windows portability are not established by Node tests.

Without `TLA2TOOLS`, statechart calls mise to locate or install Java at `java@temurin-25` and TLC. Mise must already exist, and installation can use the network and write managed tool directories. With an explicit `TLA2TOOLS` jar, mise is bypassed and `JAVA` or `java` selects Java 11+. `JAVA` alone does not bypass mise. An existing jar is not checksum-validated by the program.

The pinned TLC release is 1.7.4. Its expected SHA-256 is `936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88`. Record the actual checksum, full Java and Node versions, and installed test dependency receipt. Use explicit paths when managed installation is outside the requested scope. Rendering remains separate from checking.

## Pure and replay acceptance

Set `STATECHART_SOURCE` to the candidate skill directory, then run in a disposable shell environment. These commands copy the package without modifying source fixtures. Use the host's deadline mechanism around each test invocation.

```sh
STATECHART_ACCEPTANCE=$(mktemp -d)
STATECHART_ACCEPTANCE=$(cd "$STATECHART_ACCEPTANCE" && pwd -P)
cp -R "${STATECHART_SOURCE:?Select the candidate skill}" "$STATECHART_ACCEPTANCE/statechart"
mkdir -p "$STATECHART_ACCEPTANCE/tmp" "$STATECHART_ACCEPTANCE/cache"
export TMPDIR="$STATECHART_ACCEPTANCE/tmp"
export XDG_CACHE_HOME="$STATECHART_ACCEPTANCE/cache"
unset STATECHART_UPDATE STATECHART_RECORD STATECHART_REPLAY STATECHART_LOG STATECHART_PLAIN
node --version
npm --version
sh -n "$STATECHART_ACCEPTANCE/statechart/scripts/statechart"
cd "$STATECHART_ACCEPTANCE/statechart/scripts"
node --disable-warning=ExperimentalWarning --test test/chart.test.ts test/messages.test.ts test/pipeline.test.ts test/cli.test.ts
```

These checks exercise the pure pipeline and recorded TLC replay. They do not prove that Java, TLC, or the renderer runs.

## Real TLC and full-suite acceptance

Require explicit verified tool paths so missing prerequisites cannot turn real-TLC suites into silent skips. Keep installs in the scratch copy and cache. Record skips and investigate every skipped real-TLC case before reporting full acceptance.

```sh
shasum -a 256 "${TLA2TOOLS:?Select the verified TLC 1.7.4 jar}"
"${JAVA:?Select a working Java executable}" -version
npm install --ignore-scripts --no-audit --no-fund
STATECHART_DIFFERENTIAL_SEED=1 STATECHART_DIFFERENTIAL_RUNS=20 npm test
./statechart test/corpus/Login/Login.tla --view test/corpus/Login/view.mjs --out "$STATECHART_ACCEPTANCE/login"
./statechart test/corpus/FirstRule/FirstRule.tla --out "$STATECHART_ACCEPTANCE/first-rule"
./statechart test/corpus/MediaPlayerProps/MediaPlayerProps.tla --view test/corpus/MediaPlayerProps/view.mjs --out "$STATECHART_ACCEPTANCE/properties"
```

Login must exit 0; FirstRule and MediaPlayerProps must exit 1 with their named findings. Inspect the report, raw TLC output, constraints, and unresolved rules as well as the exit code. Exit 2 indicates an execution/configuration failure; later failures can still preserve exit 1 while leaving other rules unchecked.

Exercise the 500/501 drawing boundary, initial-state and initial-only property cases, invalid configs, interrupted runs, and preservation of a nonempty destination. Separately test missing Java/mise, offline bootstrap, and failed resolution after installation in a disposable tool environment. Node replay does not establish those bootstrap paths. Inspect every view's reachability and outgoing arrows; the tool does not automatically enforce all documented hiding constraints.

A passing result with no initial states is vacuous. A non-temporal PROPERTY may check only initial states. Neither establishes a state invariant over reachable behavior. One shortest counterexample is reported per broken invariant or deadlock rule; temporal counterexamples need not be shortest. Above 500 states the chart contains only failing paths, and a passing model can have no `chart.mmd`.

## Generated-skill acceptance

Map each modeled action to the real code and check that its atomicity matches. Run the generated skill on the baseline, deliberately break the guarded real code in scratch, and require the check to fail. Restore the scratch mutation and recover the baseline result. A never-run check, skipped real-TLC suite, or model-only mutation leaves the generated skill a draft.

For maintenance, test a stale passing model against changed code and a true counterexample against real code. Distinguish drift, a product bug, updated, in-sync, and blocked outcomes. Advance the sync commit only after code correspondence is established. Corpus tests do not prove this generator/maintainer workflow. Preserve findings and do not edit product code without a separate request.
