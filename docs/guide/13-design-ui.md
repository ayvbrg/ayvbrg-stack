# Design UI

When I design a screen, I don't ask an agent for a finished page. I look at how real products solve the same screen, build a few different answers on the real route, pick one, and then polish and stress-test the winner. This page covers the skills for each step.

The design skills come from [jakubkrehel/skills](https://github.com/jakubkrehel/skills), [emilkowalski/skills](https://github.com/emilkowalski/skills), and [mobbin/skills](https://github.com/mobbin/skills). Each one keeps its upstream license in its directory.

```mermaid
flowchart LR
    A[mobbin-search] --> B[frontend-design]
    B --> C{How big?}
    C -->|page or flow| D[prototype]
    C -->|one component| E[variant]
    D --> F[Pick a winner]
    E --> F
    F --> G[emil-design-eng and better-*]
    G --> H[break and viewport-audit]
    H --> I[interface-review]
```

## Start from real references

| Skill | Use it when |
|---|---|
| [`mobbin-search`](../../skills/mobbin-search/SKILL.md) | you want to see how shipped apps design the same screen, flow, or website section. It needs the Mobbin MCP server connected, because it calls `search_screens`, `search_flows`, and `search_sections`. |
| [`explain-interface`](../../skills/explain-interface/SKILL.md) | you saw a site or an effect you like, and you want to know how it was built, from a URL or a screenshot. |
| [`build-design`](../../skills/build-design/SKILL.md) | you already have a Figma file or a design image, and the code must match it with the project's tokens and components. |
| [`frontend-design`](../../skills/frontend-design/SKILL.md) | you need an aesthetic direction for something new, so the result doesn't look like a template. |

Search before you draft. Each option you build later starts from a different reference, so the options differ for a reason.

```text
/mobbin-search how do video editors design the export screen? 5 iOS references, then the pattern they share
```

## Build options, not one answer

| Skill | Use it when |
|---|---|
| [`prototype`](../../skills/prototype/SKILL.md) | the question is what a page or flow should look like. Its [UI branch](../../skills/prototype/UI.md) puts three structurally different variants on the real route behind `?variant=` and a floating switcher. |
| [`variant`](../../skills/variant/SKILL.md) | the question is about one component. It builds three versions that differ on one axis, such as structure, density, or emphasis, behind a picker in the real page. |
| [`state-machine`](../../skills/state-machine/SKILL.md) | you need to see every state of one component, such as empty, loading, error, and full, on a throwaway page with mock data. |

The useful feedback is usually "the header from B with the list from C". Fold the winner into the real code, and keep the losing variants on a throwaway branch, as the prototype skill says.

```text
/prototype what should the export screen look like? use the mobbin references above, one per variant, on the existing route
```

## Polish the winner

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

## Try to break it

| Skill | Use it when |
|---|---|
| [`break`](../../skills/break/SKILL.md) | you want one component rendered under every scenario that can reach it. |
| [`break-ui`](../../skills/break-ui/SKILL.md) | you want worst-case data: long names, missing fields, zero items, huge counts, and non-Latin text. |
| [`viewport-audit`](../../skills/viewport-audit/SKILL.md) | you want the app checked at every width from phone to desktop, with fixes and before and after screenshots. |
| [`fix-layout-shift`](../../skills/fix-layout-shift/SKILL.md) | content jumps when fonts, images, or data arrive. |

## Review

Use [`interface-review`](../../skills/interface-review/SKILL.md) for a branch, a PR, or uncommitted work. It reports only the interface problems the change introduced. Use [`better-interface`](../../skills/better-interface/SKILL.md) for a screen or flow as it is now. It runs every `better-*` skill and returns one ranked report.

```text
/interface-review this branch
```

## Leave it running

[`afk`](../../skills/afk/SKILL.md) works through a project for hours while you are away. It gathers evidence, builds the strongest ideas as small commits on a local `afk/<date>` branch, and leaves a report. It doesn't push or open PRs unless you ask.

```text
/afk I'm back in 4 hours. focus on the onboarding flow. don't push.
```

Back to [the guide index](README.md).
