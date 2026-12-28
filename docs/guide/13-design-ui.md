# Design UI

![Ayushman points at one of three phone mockups on an easel while his agents point at pinned app screenshots, paint a glowing button, and measure a wide phone.](./images/13-design-ui.jpg)

I don't ask an agent for a finished screen. I look at how shipped apps solve the same screen, have the agent build three different versions on the real route, and pick one. Then the agent polishes the winner and tries to break it before the PR. In this page you follow that loop on one screen, learn how each design skill starts, and find the skill for each step.

The design skills come from [jakubkrehel/skills](https://github.com/jakubkrehel/skills), [emilkowalski/skills](https://github.com/emilkowalski/skills), and [mobbin/skills](https://github.com/mobbin/skills). Each skill keeps its upstream license in its directory.

```mermaid
flowchart LR
    A[mobbin-search] --> C{How big?}
    C -->|page or flow| D[prototype]
    C -->|one component| E[variant]
    D --> F[You pick a winner]
    E --> F
    F --> G[emil-design-eng and better-*]
    G --> H[break-ui and viewport-audit]
    H --> I[interface-review]
    I --> J[PR]
```

## Design a screen

The example is a new export screen in a video editor. Send one prompt per step.

1. Search Mobbin for the same screen. Ask for five examples and the pattern they share.

   ```text
   /mobbin-search how do video editors design the export screen? 5 iOS references, then the pattern they share
   ```

2. Run `prototype` on the route where the screen lives. Its [UI branch](../../skills/prototype/UI.md) starts each variant from a different Mobbin reference. It puts the variants behind `?variant=` with a floating switcher. For one component, such as a card, run `variant` instead.

   ```text
   /prototype what should the export screen look like? use the mobbin references above, one per variant, on the existing route
   ```

3. Flip through the variants with the arrow keys and pick one. You can also mix them, such as "the header from B with the list from C".
4. Polish the winner. `prototype` runs this step after you pick. To run it alone, use `emil-design-eng` for interactions and motion, and the `better-*` skill for each weak area.

   ```text
   /emil-design-eng polish the export screen: press states, the progress animation, and the done state
   ```

5. Feed the screen worst-case data, then check it at every width.

   ```text
   /break-ui the export screen. long file names, zero presets, a failed export
   ```

   ```text
   /viewport-audit the export screen
   ```

6. Run `interface-review` on the branch. It reports only the interface problems that the branch added or made worse. Fix them before you open the PR.

   ```text
   /interface-review this branch
   ```

For a whole feature, give the design steps to `/ayvbrg-mode`. Ask for references and a prototype first, and tell it to stop so you can pick a variant. The [Feature](../../skills/ayvbrg-mode/playbooks/feature.md) playbook runs `interface-review` before the PR when the change touches UI.

```text
/ayvbrg-mode add an export screen. start with /mobbin-search and /prototype, and stop for me to pick a variant before you build it
```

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

## Where to start

| Goal | Start with |
|---|---|
| Design a new screen or flow | `/prototype` |
| Compare options for one component | `/variant`, then `/state-machine` for its states |
| Polish existing UI | a plain request, such as "tighten the spacing in this sidebar" |
| Check a branch before its PR | `/interface-review`, or the Feature playbook |
| Rebuild something you saw | `/explain-interface <url>`, or a Figma link for `build-design` |

## Find references

| Skill | Use it when |
|---|---|
| [`mobbin-search`](../../skills/mobbin-search/SKILL.md) | you want to see how shipped apps design the same screen, flow, or website section. It calls `search_screens`, `search_flows`, and `search_sections`, so the Mobbin MCP server must be connected. |
| [`mobbin-best-practices`](../../skills/mobbin-best-practices/SKILL.md) | a Mobbin request is too broad or out of scope, or the MCP is down. It gives the reply for each case. `mobbin-search` reads it first. |
| [`explain-interface`](../../skills/explain-interface/SKILL.md) | you want to know how a site or an effect was built, from a URL or a screenshot. |
| [`build-design`](../../skills/build-design/SKILL.md) | you have a Figma file or a design image, and the code must match it with the project's tokens and components. |
| [`frontend-design`](../../skills/frontend-design/SKILL.md) | you need a visual direction for something new that doesn't look like a template. |

## Build options

| Skill | Use it when |
|---|---|
| [`prototype`](../../skills/prototype/UI.md) | you want to know what a page or flow should look like. Its UI branch runs steps 1 to 5 of [Design a screen](#design-a-screen). |
| [`variant`](../../skills/variant/SKILL.md) | you want options for one component. It builds three versions that differ on one axis, such as structure, density, or emphasis, behind a picker in the real page. |
| [`state-machine`](../../skills/state-machine/SKILL.md) | you want to see every state of one component, such as empty, loading, error, and full, on a throwaway page with mock data. |

After `variant`, reply `keep <name>`. It keeps that version and removes the picker and the other variants. After `prototype`, fold the winner into the real code and keep the other variants on a throwaway branch, as [its skill](../../skills/prototype/SKILL.md) says.

## Polish

[`emil-design-eng`](../../skills/emil-design-eng/SKILL.md) covers a component's interactions: press and hover states, popover origin, tooltip timing, easing, and whether something animates at all. Ask what it would change, and it answers with a Before, After, and Why row for each issue and leaves the code alone.

Three more of Emil Kowalski's skills cover the motion that `emil-design-eng` leaves out:

| Skill | Use it when |
|---|---|
| [`improve-animations`](../../skills/improve-animations/SKILL.md) | the motion already exists. Add `review`, `audit`, `find`, `remove`, `interrupt`, or `performance` to choose what it does. `audit` writes its plans to `plans/` in the repository, not to `.plans`. |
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

## Stress-test

| Skill | Use it when |
|---|---|
| [`break`](../../skills/break/SKILL.md) | you want one component rendered under every scenario that can reach it. |
| [`break-ui`](../../skills/break-ui/SKILL.md) | you want worst-case data: long names, missing fields, zero items, huge counts, and non-Latin text. |
| [`viewport-audit`](../../skills/viewport-audit/SKILL.md) | you want the app checked at every width from phone to desktop, with fixes and before and after screenshots. |
| [`fix-layout-shift`](../../skills/fix-layout-shift/SKILL.md) | content jumps when fonts, images, or data arrive. |

## Review

| Skill | Use it when |
|---|---|
| [`interface-review`](../../skills/interface-review/SKILL.md) | you want a branch, a PR, or uncommitted work checked. It reports only the interface problems that the change added or made worse. |
| [`better-interface`](../../skills/better-interface/SKILL.md) | you want a screen or flow reviewed as it is now. It runs every `better-*` skill and returns one ranked report. |

Back to [the guide index](README.md).
