# Design UI

![Ayushman points at one of three phone mockups on an easel while his agents point at pinned app screenshots, paint a glowing button, and measure a wide phone.](./images/13-design-ui.jpg)

When I design a screen, I don't ask an agent for a finished page. I look at how real products solve the same screen, build a few different answers on the real route, pick one, and then polish and stress-test the winner. This page walks through that loop on one example, then lists every design skill by the step it belongs to.

The design skills come from [jakubkrehel/skills](https://github.com/jakubkrehel/skills), [emilkowalski/skills](https://github.com/emilkowalski/skills), and [mobbin/skills](https://github.com/mobbin/skills). Each one keeps its upstream license in its directory.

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

## Design a screen, step by step

The example is a new export screen in a video editor. Each step is one prompt.

1. **Look at real references.** Search Mobbin for the same screen. Ask for a handful of examples and the pattern they share.

   ```text
   /mobbin-search how do video editors design the export screen? 5 iOS references, then the pattern they share
   ```

2. **Build three different answers.** Run `prototype` on the route where the screen lives. Its [UI branch](../../skills/prototype/UI.md) starts each variant from a different Mobbin reference and puts the variants behind `?variant=` with a floating switcher. If you are designing one component, such as a card, use `variant` instead.

   ```text
   /prototype what should the export screen look like? use the mobbin references above, one per variant, on the existing route
   ```

3. **Pick a winner.** Flip through the variants with the arrow keys. The useful answer is often a mix, such as "the header from B with the list from C". Tell the agent which parts you want.
4. **Polish the winner.** The prototype skill runs this step for you. To run it on its own, use `emil-design-eng` for interactions and motion, and the `better-*` skill that owns each weak spot.

   ```text
   /emil-design-eng polish the export screen: press states, the progress animation, and the done state
   ```

5. **Try to break it.** Feed it worst-case data, then check every width.

   ```text
   /break-ui the export screen. long file names, zero presets, a failed export
   ```

   ```text
   /viewport-audit the export screen
   ```

6. **Review the diff.** Run `interface-review` on the branch. It reports only the interface problems the change introduced, so you fix those before the PR.

   ```text
   /interface-review this branch
   ```

For a full feature, put the design steps inside `/ayvbrg-mode`. Ask for references and a prototype first, and say that you pick the winner before it builds the rest. The [Feature](../../skills/ayvbrg-mode/playbooks/feature.md) playbook runs `interface-review` on its own when the change touches UI.

```text
/ayvbrg-mode add an export screen. start with /mobbin-search and /prototype, and stop for me to pick a variant before you build it
```

## How the skills start

A design skill starts in one of three ways.

1. **The agent picks it from your words.** The agent sees these skills' descriptions in every session and loads the one your request matches:
   - "find references for a paywall" loads `mobbin-search`, which reads `mobbin-best-practices` first.
   - "polish this modal's animation" loads `emil-design-eng`.
   - A request about one area, such as spacing, type, colors, shadows, a transition, button copy, or keyboard focus, loads the `better-*` skill for that area.
   - "review this screen" loads `better-interface`.

   `apple-design`, `animation-vocabulary`, `break-ui`, `fix-layout-shift`, and `build-design` also load this way.
2. **You call it by name.** `variant`, `state-machine`, `break`, `viewport-audit`, `interface-review`, `explain-interface`, and `pick-ui-library` never load from a match. Type them, such as `/variant the pricing card`.
3. **A skill or playbook runs it.**
   - `/prototype` runs `mobbin-search`, `emil-design-eng`, the `better-*` skills, `break-ui`, `viewport-audit`, and `better-interface`, and hands a single component to `variant`.
   - The Feature playbook in `/ayvbrg-mode` runs `interface-review` when a change touches UI.
   - `better-interface`, `variant`, `break`, `viewport-audit`, and `interface-review` send each finding to the `better-*` skill that owns it.

In practice:

| You want to | Start with |
|---|---|
| design a new screen or flow | `/prototype` |
| try options for one component | `/variant`, then `/state-machine` for its states |
| polish existing UI | plain words, such as "tighten the spacing in this sidebar" |
| check a branch before its PR | `/interface-review`, or let the Feature playbook run it |
| copy something you saw | `/explain-interface <url>`, or a Figma link for `build-design` |

The skills that load from your words add their descriptions to every session's skill list, even in sessions with no UI work.

## Find references

| Skill | Use it when |
|---|---|
| [`mobbin-search`](../../skills/mobbin-search/SKILL.md) | you want to see how shipped apps design the same screen, flow, or website section. It needs the Mobbin MCP server connected, because it calls `search_screens`, `search_flows`, and `search_sections`. It reads [`mobbin-best-practices`](../../skills/mobbin-best-practices/SKILL.md) first, which says what Mobbin can't do and what to say when the MCP is down. |
| [`explain-interface`](../../skills/explain-interface/SKILL.md) | you saw a site or an effect you like, and you want to know how it was built, from a URL or a screenshot. |
| [`build-design`](../../skills/build-design/SKILL.md) | you already have a Figma file or a design image, and the code must match it with the project's tokens and components. |
| [`frontend-design`](../../skills/frontend-design/SKILL.md) | you need an aesthetic direction for something new, so the result doesn't look like a template. |

## Build options

| Skill | Use it when |
|---|---|
| [`prototype`](../../skills/prototype/SKILL.md) | the question is what a page or flow should look like. Its UI branch runs steps 1 to 5 above for you. |
| [`variant`](../../skills/variant/SKILL.md) | the question is about one component. It builds three versions that differ on one axis, such as structure, density, or emphasis, behind a picker in the real page. |
| [`state-machine`](../../skills/state-machine/SKILL.md) | you need to see every state of one component, such as empty, loading, error, and full, on a throwaway page with mock data. |

Fold the winner into the real code, and keep the losing variants on a throwaway branch, as the prototype skill says.

## Polish

[`emil-design-eng`](../../skills/emil-design-eng/SKILL.md) is the general polish skill. Use it when you build or review a component's interactions: press and hover states, popover origin, tooltip timing, easing, and whether something should animate at all. It reports in a Before, After, Why table.

For one discipline, use the narrower skill:

| Skill | It owns |
|---|---|
| [`better-layout`](../../skills/better-layout/SKILL.md) | grouping, alignment, reading order, and responsive structure |
| [`better-typography`](../../skills/better-typography/SKILL.md) | type scale, spacing, font features, wrapping, and truncation |
| [`better-colors`](../../skills/better-colors/SKILL.md) | palettes, semantic tokens, and contrast |
| [`better-ui`](../../skills/better-ui/SKILL.md) | radius, shadows, optical alignment, and icon states |
| [`better-motion`](../../skills/better-motion/SKILL.md) | durations, easing, enters and exits, layout animation, and drag |
| [`better-writing`](../../skills/better-writing/SKILL.md) | labels, errors, empty states, and confirmations |
| [`better-accessibility`](../../skills/better-accessibility/SKILL.md) | keyboard, focus, ARIA, forms, and screen readers, against WCAG 2.2 |
| [`apple-design`](../../skills/apple-design/SKILL.md) | gesture-driven UI, springs, sheets, and materials in the Apple style |

Two helpers answer narrow questions. [`animation-vocabulary`](../../skills/animation-vocabulary/SKILL.md) names a motion effect you can only describe. [`pick-ui-library`](../../skills/pick-ui-library/SKILL.md) picks a library for a job, such as toasts, drawers, or a command menu.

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
| [`interface-review`](../../skills/interface-review/SKILL.md) | you want a branch, a PR, or uncommitted work checked. It reports only the interface problems the change introduced or made worse. |
| [`better-interface`](../../skills/better-interface/SKILL.md) | you want a screen or flow reviewed as it is now. It runs every `better-*` skill and returns one ranked report. |

Back to [the guide index](README.md).
