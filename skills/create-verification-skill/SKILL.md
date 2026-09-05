---
name: create-verification-skill
description: "Use when the user wants a reusable project-local skill for verifying the real app, or a delivery workflow needs repeatable launch, interaction, evidence capture, and cleanup instructions that the project lacks."
disable-model-invocation: true
---

# Create a verification skill

Create a project-local skill at `.agents/skills/verify-<app>/` that launches the real app, exercises a user path, and captures evidence. Write the instructions for an agent with no prior knowledge of the app.

## 1. Interview the repo, not the user

Answer these from the codebase and only ask the user what you cannot observe:

- **Surface:** what does a user actually touch? A web UI, a CLI/TUI, a desktop app, an API, a mobile app, a library? A repo can have several; pick the primary one and note the rest.
- **Run:** how does the app start locally? Prefer the repo's own documented dev command (package scripts, Makefile, README quickstart). Note ports, env vars, seed data, auth.
- **Drive:** how can an agent interact with it programmatically? Existing harnesses first — Playwright/Cypress specs, expect scripts, PTY helpers, curl-able endpoints, a debug port. Only then pick a generic recipe: browser/CDP for web and Electron, a tmux/PTY harness for CLI/TUI, plain HTTP for services.
- **Observe:** what evidence can be captured? Screenshots, terminal transcripts, response bodies, logs, exit codes, DB state.
- **Isolate:** can two instances run side by side (ports, data dirs, profiles)? If not, say so in the generated skill: refusing to double-drive a shared instance beats corrupting the user's session.

If the checkout doesn't build or start as-is, fix that first (or report it precisely) before generating; a skill written against a broken base teaches wrong steps. When an irrelevant missing asset blocks startup (a static dir the API never serves, a sample config), the generated skill may create it, clearly marked as verification scaffolding, and remove it in cleanup.

## 2. Generate the skill

Write `.agents/skills/verify-<app>/SKILL.md` with YAML frontmatter (`name: verify-<app>` and a `description` that names the app, the surface, and when to reach for it — without frontmatter the skill never registers) and these sections, each grounded in what the interview actually found (no placeholders left):

- **Launch:** the exact command that starts the app for verification, and how to tell it's ready (a log line, a port answering, a prompt). Include teardown. For a short-lived CLI or TUI there is no server to keep alive: launch means build the binary (or install deps) once, then start each drive in its own isolated PTY or tmux session.
- **Doctor:** one read-only check that answers "is this instance worth driving?" — process up, right version/build, port owned by us, auth valid. An agent runs this first whenever anything looks off.
- **Drive:** the harness recipe with real selectors/commands from this repo, not examples. Prefer stable handles (ARIA labels, data attributes, prompt strings, route paths) over coordinates and tab order.
- **Evidence:** what to capture for a proof and where it goes. State the proof standards: exercise the real user path, not internal setters or test-only endpoints; capture the action and the resulting state, not just the final screen; verify side effects (files written, rows inserted, messages sent) alongside what's visible; mocks only where a production boundary already isolates the external system. When the safe path is a dry-run or test mode, verify what it actually skips by observing (files, network, git refs) rather than trusting its name: some dry-runs still touch the network or open a browser.
- **Cleanup:** how to tear down instances the run created. Never kill by process name; kill what you started. Cleanup removes instances and scratch state, never the evidence: proof artifacts survive the teardown, in a location the skill names.
- **Helpers:** any script the skill ships is executable and its invocation is shown in the skill body. A helper the reader has to reverse-engineer is not a helper.

## 3. Seed the feature map

Create `.agents/skills/verify-<app>/features/README.md` and one file per identified user-facing feature. Aim for the top three to five features initially, using routes, commands, menus, or docs. Follow the [feature-map example](references/feature-map-example/).

Each feature file explains what the feature does, how a user reaches it, how the verification tools drive it, and which observable end state proves it works. Use these four H2s: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, and `Gotchas`.

The map defines what later verification runs can cover. A map entry describes a check; it does not prove that the check has run. Record which feature and entry points were exercised during generation, and which remain unverified.

## 4. Prove the generated skill before handing it over

Run the generated instructions end to end at least once:

1. Launch the app.
2. Run Doctor.
3. Exercise one mapped feature through its documented user path.
4. Capture the evidence.
5. Run cleanup and confirm that the evidence survives at the named location.

One mapped feature is enough to validate the generated workflow. It establishes that launch, interaction, evidence capture, and cleanup work for that path. It does not establish coverage of the whole feature map or other entry points.

Fix failures and rerun the affected workflow. Run cleanup after failed attempts too, so they leave no abandoned processes or occupied ports. A skill whose instructions have not completed this live check remains a draft.

## 5. Offer the maintenance loop

Offer [Maintain a verification skill](../maintain-verification-skill/SKILL.md) for broader feature coverage and future map corrections. Suggest a cadence only if the user asks.

**Reply:** the generated skill path, the feature and entry points exercised, the live result, surviving evidence paths, and the features or entry points that remain unverified.
