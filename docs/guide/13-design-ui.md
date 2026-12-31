# Design UI

![Ayushman points at one of three phone mockups on an easel while his agents point at pinned app screenshots, paint a glowing button, and measure a wide phone.](./images/13-design-ui.jpg)

I don't ask an agent for a finished screen. I tell it what the screen is for. It reads the product, looks at how shipped apps solve the same job, and builds three working versions on the real route. I pick one. Then the agent polishes the winner, tries to break it, and records the change for the PR.

This page follows that loop on one screen, then lists the design skills by the job they do. They come from [jakubkrehel/skills](https://github.com/jakubkrehel/skills), [emilkowalski/skills](https://github.com/emilkowalski/skills), and [mobbin/skills](https://github.com/mobbin/skills). Each skill keeps its upstream license in its directory.

```mermaid
flowchart LR
    A[Write the brief] --> B[Read the product]
    B --> C[mobbin-search]
    C --> D{How big?}
    D -->|page or flow| E[prototype]
    D -->|one component| F[variant]
    E --> G[You pick a winner]
    F --> G
    G --> H[emil-design-eng and better-*]
    H --> I[break-ui and viewport-audit]
    I --> J[interface-review]
    J --> K[Before and after in the PR]
```

## Where to start

| Goal | Start with |
|---|---|
| Design a new screen or flow | [Design a screen](#design-a-screen) from the first step |
| Compare options for one component | `/variant`, then `/state-machine` for its states |
| Build a design you already have | a Figma link or an image for `build-design`. Skip the references and the variants. |
| Polish existing UI | a plain request, such as "tighten the spacing in this sidebar" |
| Fix a visual bug | the [Bug fix](../../skills/ayvbrg-mode/playbooks/bug-fix.md) playbook. Skip the references and the variants. |
| Check a branch before its PR | `/interface-review`, or the Feature playbook |
| Rebuild something you saw | `/explain-interface <url>` |

## Design a screen

The example is a new export screen in a video editor.

### Write the brief

Write one sentence that says what the person came to do. If the screen already exists, list what is wrong with it. Add the facts a mockup usually hides: how often people open the screen, the most and the fewest items it shows, and what happens when the work fails.

```text
job: get a finished video out of the editor in the right format, without knowing what a codec is.
today: the format list is 14 rows of codec names, and a failed export closes the dialog.
people open it a few times a day. 0 to 40 saved presets. exports can fail halfway.
```

Design one thing per run. "Redesign the dashboard" is several screens, so pick the one that matters most and leave the others for later runs.

### Read the product first

A new screen should look as if the same team built it. Before any drafting, have the agent read:

- the color, spacing, radius, type, and motion tokens,
- the shared components, and any design system or checklist the repo keeps,
- the two existing flows closest to the new one, including their copy.

```text
before you design anything, find the two flows in this app closest to export. list the components, tokens and wording they use, with file paths. we reuse those. tell me what the new screen needs that we don't have.
```

The two closest flows also set the size and weight of anything new. A new button copies the button beside it.

### Find references

Look outside only for what the product doesn't answer yet. Run one to three searches, open every image, and keep two to four references that solve the same job. Drop the ones that only look good.

```text
/mobbin-search how do video editors design the export screen? 5 iOS references. for each one you keep, say what we take and what we leave.
```

Take decisions from a reference: the structure, the order of steps, the control it uses. Leave its brand, colors, type, and copy. The product supplies those.

| Keep | Take | Leave |
|---|---|---|
| A reference that shows three presets and hides the rest | Presets first, custom settings behind one tap | Its gradient cards |
| A reference that keeps exporting in the background | Progress that stays visible after you leave the screen | Its mascot and its wording |

Never put a customer's name or an unreleased feature's name in a search. If Mobbin isn't connected, the agent says so and designs without references. It must not name an app from memory as a reference.

### Choose three directions

Agree on the directions before the agent writes code. Each one gets a name, a position on an axis such as layout, density, or interaction model, and a different main reference.

| Direction | Position |
|---|---|
| Presets | Three large choices, custom settings hidden |
| Workbench | Every setting visible beside a live preview |
| Background | Export starts at once, and you adjust it from a progress panel |

Two directions that differ only in color or wording are one direction. Replace one of them. Three is the default, and more than five is too many to compare.

### Build them on the real route

```text
/prototype what should the export screen look like? build the three directions above, one reference each, on the existing route
```

[`prototype`](../../skills/prototype/UI.md) puts the variants behind `?variant=` with a floating switcher. For one component, such as a card, run `/variant` instead. Hold every variant to these rules:

- It works. Buttons respond, menus open, and motion runs.
- It shows real content: plausible file names, real numbers, and as many rows as the screen will have.
- It renders at full size on the real page, one at a time. Thumbnails hide spacing problems.
- It uses the product's tokens and components.
- It meets the same finish as the others, so you compare structure and not polish.

Have the agent open each variant before you do. A variant with a broken button tells you nothing about its direction.

```text
open every variant at 1440x900 and 390x844. fix console errors, broken images, blank areas and sideways scroll before you show me. screenshot each one.
```

### Pick a winner

Ask for the tradeoff of each variant and no favorite:

| Variant | Right when | Costs |
|---|---|---|
| Presets | Most people want the default | Experts need one more tap |
| Workbench | People tune settings on each export | Too dense for a phone |
| Background | Exports are long | A wrong setting is noticed late |

Flip through the variants with the arrow keys, at both widths. Imagine the fiftieth time you use each one, because the variant that impresses you first can be tiring by then. You can mix them, such as "the header from Presets with the progress panel from Background". If none is right, ask for another round around the closest one.

The agent stops here until you choose. After `prototype`, it rewrites the winner to production standard and keeps the other variants on a throwaway branch, as [its skill](../../skills/prototype/SKILL.md) says. After `variant`, reply `keep <name>`, and it removes the picker and the other variants.

### Polish the winner

`prototype` runs this step after you pick. To run it alone, use `emil-design-eng` for interactions and motion, and the `better-*` skill for each weak area.

```text
/emil-design-eng polish the export screen: press states, the progress animation, and the done state
```

Expect it to remove motion as well as add it. A menu that people open a hundred times a day shouldn't animate.

### Try to break it

Check every state before the happy path gets more polish: empty, loading, one item, too many items, partial failure, and full failure. Then check every width.

```text
/break-ui the export screen. long file names, zero presets, 40 presets, an export that fails at 90%
```

```text
/viewport-audit the export screen
```

### Review the branch

`interface-review` reports the interface problems that the branch added or made worse. Fix them before you open the PR.

```text
/interface-review this branch
```

### Show the change

A reviewer can't judge a screen from a diff. Record the same steps on the base commit and on the branch, and put the two side by side in the PR. A screen that is new has no before, so record only the branch.

```text
record the export flow on main and on this branch with the same steps, under 60 seconds each. use a test account. check that the export finishes, then add the before and after to the PR.
```

Look at the last frame yourself. The recording must show the result the PR claims, not only the screen it happens on. Keep other people's names, projects, and emails out of it, and don't commit the video or the screenshots to the branch. If a change has no visible effect, say why in one line instead of recording it.

### Run the loop inside a feature

For a whole feature, give the design steps to `/ayvbrg-mode`. Tell it to stop so you can pick a variant. The [Feature](../../skills/ayvbrg-mode/playbooks/feature.md) playbook runs `interface-review` before the PR when the change touches UI.

```text
/ayvbrg-mode add an export screen. read our two closest flows, then /mobbin-search, then /prototype with three directions. stop for me to pick one before you build it.
```

## Mistakes to skip

| Mistake | Do this |
|---|---|
| "Make it look modern" | Name the job, how often people do it, and what is wrong today |
| Three variants with one layout | Give each variant its own reference and its own position |
| Lorem ipsum and three tidy rows | Use the longest name and the largest count you have |
| A new color, radius, or button style | Use the token or the component that the closest flow uses |
| An extra panel because a reference had one | Remove anything the job doesn't need |
| Approval from a desktop screenshot | Use the variant yourself at 390px and at 1440px |

## How the design skills start

1. The agent picks it from your request. Every session lists these skills' descriptions, and the agent loads the skill that matches:
   - "find references for a paywall" loads `mobbin-search`. `mobbin-search` reads `mobbin-best-practices` first.
   - "polish this modal's animation" loads `emil-design-eng`.
   - "why does this drawer stutter?" loads `improve-animations`.
   - A request about spacing, type, color, shadows, a transition, button copy, or keyboard focus loads the `better-*` skill for that area.
   - "review this screen" loads `better-interface`.
   - `apple-design`, `animation-vocabulary`, `break-ui`, `build-design`, `choreograph`, `fix-layout-shift`, and `gestures` load the same way.
2. You type its name. `variant`, `state-machine`, `break`, `viewport-audit`, `interface-review`, `explain-interface`, and `pick-ui-library` never load from a match. Call them directly, such as `/variant the pricing card`.
3. Another skill or a playbook runs it:
   - `prototype` runs `mobbin-search`, `emil-design-eng`, the `better-*` skills, `break-ui`, `viewport-audit`, and `better-interface`. It sends a single component to `variant`.
   - The Feature playbook runs `interface-review` when the change touches UI.
   - `better-interface`, `variant`, `break`, `viewport-audit`, and `interface-review` send each finding to the `better-*` skill for its area.

Every session lists the descriptions of the skills in the first group, including sessions with no UI work.

## Reference skills

| Skill | Use it when |
|---|---|
| [`mobbin-search`](../../skills/mobbin-search/SKILL.md) | you want to see how shipped apps design the same screen, flow, or website section. It calls `search_screens`, `search_flows`, and `search_sections`, so the Mobbin MCP server must be connected. |
| [`mobbin-best-practices`](../../skills/mobbin-best-practices/SKILL.md) | a Mobbin request is too broad or out of scope, or the MCP is down. It gives the reply for each case. `mobbin-search` reads it first. |
| [`explain-interface`](../../skills/explain-interface/SKILL.md) | you want to know how a site or an effect was built, from a URL or a screenshot. |
| [`build-design`](../../skills/build-design/SKILL.md) | you have a Figma file or a design image, and the code must match it with the project's tokens and components. |
| [`frontend-design`](../../skills/frontend-design/SKILL.md) | you need a visual direction for something new that doesn't look like a template. |

## Option skills

| Skill | Use it when |
|---|---|
| [`prototype`](../../skills/prototype/UI.md) | you want to know what a page or flow should look like. Its UI branch covers [Design a screen](#design-a-screen) from the references to the stress test. |
| [`variant`](../../skills/variant/SKILL.md) | you want options for one component. It builds three versions that differ on one axis, such as structure, density, or emphasis, behind a picker in the real page. |
| [`state-machine`](../../skills/state-machine/SKILL.md) | you want to see every state of one component, such as empty, loading, error, and full, on a throwaway page with mock data. |

## Polish skills

[`emil-design-eng`](../../skills/emil-design-eng/SKILL.md) covers a component's interactions: press and hover states, popover origin, tooltip timing, easing, and whether something animates at all. Ask what it would change, and it answers with a Before, After, and Why row for each issue and leaves the code alone.

Three more of Emil Kowalski's skills cover the motion that `emil-design-eng` leaves out:

| Skill | Use it when |
|---|---|
| [`improve-animations`](../../skills/improve-animations/SKILL.md) | the motion already exists. Add `review`, `audit`, `find`, `remove`, `interrupt`, or `performance` to choose what it does. `audit` writes its plans to `plans/` in the repository, not to `brain/plans/`. |
| [`choreograph`](../../skills/choreograph/SKILL.md) | several elements move together, such as a staggered list or a view swap. |
| [`gestures`](../../skills/gestures/SKILL.md) | the user drags, swipes, or holds something, such as a sheet or a card. |

For one area, use the `better-*` skill:

| Skill | Area |
|---|---|
| [`better-layout`](../../skills/better-layout/SKILL.md) | grouping, alignment, reading order, and responsive structure |
| [`better-typography`](../../skills/better-typography/SKILL.md) | type scale, spacing, font features, wrapping, and truncation |
| [`better-colors`](../../skills/better-colors/SKILL.md) | palettes, semantic tokens, and contrast |
| [`better-ui`](../../skills/better-ui/SKILL.md) | radius, shadows, optical alignment, and icon states |
| [`better-motion`](../../skills/better-motion/SKILL.md) | durations, easing, enters and exits, layout animation, and drag |
| [`better-writing`](../../skills/better-writing/SKILL.md) | labels, errors, empty states, and confirmations |
| [`better-accessibility`](../../skills/better-accessibility/SKILL.md) | keyboard, focus, ARIA, forms, and screen readers, against WCAG 2.2 |
| [`apple-design`](../../skills/apple-design/SKILL.md) | gestures, springs, sheets, and materials in the Apple style |

[`animation-vocabulary`](../../skills/animation-vocabulary/SKILL.md) names a motion effect from your description. [`pick-ui-library`](../../skills/pick-ui-library/SKILL.md) picks a library for one job, such as toasts, drawers, or a command menu.

## Stress-test skills

| Skill | Use it when |
|---|---|
| [`break`](../../skills/break/SKILL.md) | you want one component rendered under every scenario that can reach it. |
| [`break-ui`](../../skills/break-ui/SKILL.md) | you want worst-case data: long names, missing fields, zero items, huge counts, and non-Latin text. |
| [`viewport-audit`](../../skills/viewport-audit/SKILL.md) | you want the app checked at every width from phone to desktop, with fixes and before and after screenshots. |
| [`fix-layout-shift`](../../skills/fix-layout-shift/SKILL.md) | content jumps when fonts, images, or data arrive. |

## Review skills

| Skill | Use it when |
|---|---|
| [`interface-review`](../../skills/interface-review/SKILL.md) | you want a branch, a PR, or uncommitted work checked. It reports only the interface problems that the change added or made worse. |
| [`better-interface`](../../skills/better-interface/SKILL.md) | you want a screen or flow reviewed as it is now. It runs every `better-*` skill and returns one ranked report. |

Back to [the guide index](README.md).
