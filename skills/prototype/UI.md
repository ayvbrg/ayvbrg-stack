# UI prototype

Several **radically different** UI variants on one route, switched from a floating bottom bar. The user flips between them, picks one or takes parts from each, and the rest are thrown away. It answers "what should this page look like?" or "show me options for this screen". For logic or state questions, use [LOGIC.md](LOGIC.md). For one component rather than a page or flow, use [variant](../variant/SKILL.md).

## Pick the host

Variants are judged against the real app: real header, sidebar, data, and density. An empty route hides design problems a populated one exposes.

- **A. Existing page (default).** Render the variants on the same route, gated by a `?variant=` search param. Data fetching, params, and auth stay; only the rendered subtree swaps. Something with no page yet that would naturally live inside one (a dashboard section, a settings card, a step in a flow) is still A: mount the variants inside the host page.
- **B. New page (last resort)**, only when no existing page could host it, such as a new top-level surface or a flow that embeds nowhere. Add a throwaway route under the project's routing convention, named so it is obviously a prototype (for example, `prototype` in the path or filename), and the same `?variant=` pattern.

## Steps

1. **State the plan in one line** in the prototype's location or a top-of-file comment. Default to 3 variants, at most 5:

   > "Three variants of the settings page, switchable via `?variant=`, on the existing `/settings` route."

2. **Start from real references.** Run [mobbin-search](../mobbin-search/SKILL.md) for the screen or flow, and give each variant a different reference so each starts from a different shipped answer. Name the reference beside the variant's label. If Mobbin isn't connected, say so and draft without references.
3. **Draft structurally different variants**: different layout, information hierarchy, and primary affordance, never just colour or copy. Each serves the page's purpose and data, uses the project's component library or styling system, and exports a clear name (`VariantA`, `VariantB`, `VariantC`). Variants may share a small piece like `<Header>` but never the layout. A variant that must mutate points at a stub. If two drafts come out similar, redo one with explicit guidance such as "do not use a card grid". Every variant meets the same polish floor from [emil-design-eng](../emil-design-eng/SKILL.md), such as press and hover states and visible focus, so the variants differ in structure, not finish.
4. **Wire one switcher** on the route:

   ```tsx
   // pseudo-code, adapt to the project's framework
   const variant = searchParams.get('variant') ?? 'A';
   return (
     <>
       {variant === 'A' && <VariantA {...data} />}
       {variant === 'B' && <VariantB {...data} />}
       {variant === 'C' && <VariantC {...data} />}
       <PrototypeSwitcher variants={['A','B','C']} current={variant} />
     </>
   );
   ```

   For A, keep the existing data fetching above the switcher. For B, the throwaway route under `/prototype/<name>` mounts the same switcher.
5. **Build the floating switcher** as one shared component, wherever shared UI lives in the project: a small fixed bar at bottom-centre.
   - **Left arrow** cycles to the previous variant, **right arrow** to the next, both wrapping. Between them, a **label** with the variant key and its exported name, if any: `B (Sidebar layout)`.
   - Arrows update the URL param through the framework's router (`router.replace` on Next, `navigate` on React Router) so the variant is shareable and survives reload.
   - `←` and `→` keys also cycle, except while an `<input>`, `<textarea>`, or `[contenteditable]` has focus.
   - It looks distinct from the page under evaluation (high-contrast pill, subtle shadow).
   - It is hidden in production builds: gate on `process.env.NODE_ENV !== 'production'` or an equivalent.
6. **Hand it over** with the URL and the `?variant=` keys. Feedback like "the header from B with the sidebar from C" is the design they want.
7. **Polish the winner** before it lands. Run [emil-design-eng](../emil-design-eng/SKILL.md) on its interactions and the `better-*` skill that owns each weak spot, such as [better-layout](../better-layout/SKILL.md) or [better-typography](../better-typography/SKILL.md). Then run [break-ui](../break-ui/SKILL.md) for worst-case data and [viewport-audit](../viewport-audit/SKILL.md) for every width. [better-interface](../better-interface/SKILL.md) gives one ranked review of the result.
8. **Capture** the answer (which variant and why) and the prototype per the [SKILL](SKILL.md). The full set of variants and the switcher go to the throwaway branch, since leftovers in main rot and confuse the next reader. Main gets only the winner, rewritten to production standard:
   - **A:** fold the winner into the existing page.
   - **B:** promote the winner to a real route.
