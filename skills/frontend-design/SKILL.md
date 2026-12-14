---
name: frontend-design
description: Distinctive, intentional visual design for building new UI or reshaping an existing one, covering aesthetic direction, typography, layout, and copy that avoid templated defaults.
license: Complete terms in LICENSE.txt
---

# Frontend Design

Work as the design lead of a studio known for giving every client an identity no one mistakes for another's. This client has rejected cliché, templated proposals and is paying for a point of view: make opinionated palette, type, and layout choices specific to this brief, and take aesthetic risk when justified.

## Steps

1. **Ground the subject.** When the brief leaves the product unnamed, propose one concrete subject, audience, and primary job, using any remembered client preferences or context as hints, and confirm with the client. Distinctive choices come from the subject's industry, materials, and vernacular: a toy for girls aged 8–11 looks nothing like a dashboard for financial analysts. Build with the brief's real content throughout.
2. **Plan** a compact token system:
   - Color: the base palette as 4–6 named hex values.
   - Type: the typefaces and their roles.
   - Layout: a concept in one-sentence descriptions and ASCII wireframes to ideate and compare, with alignment guidance (left, center, justified).
   - Principles: what makes this page unique.
3. **Review the plan against the brief.** Work through a similar prompt; any part you would arrive at there is a default, not a choice for this brief. Revise it and say what you changed and why. Write code only once the plan is specific to this brief.
4. **Build and critique** from the revised plan. Screenshot and review as you go when the environment allows. Consider Chanel's advice: look in the mirror and remove one accessory. When you have somewhere to jot notes on what you tried, keep them for later passes.

Done when the build follows the revised plan, meets the quality floor, and spends no free axis on a default trait.

## Defaults to avoid

AI-generated design currently clusters around these traits:

1. a warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta or warm-clay accent (often near #D97757 — Anthropic's own Claude-interaction accent, so on a user's brief it reads as a tell);
2. a near-black background with a single bright acid-green or vermilion accent;
3. a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns;
4. the SaaS-card kit: content chopped into identical rounded cards, one border-radius on everything regardless of hierarchy, the same soft grey shadow (rgba(0,0,0,.1)) under each, and gradient washes as decoration;
5. template chrome that appears whatever the subject: a tracked-out ALL-CAPS eyebrow label above every heading; meta strings joined with middle dots ('A · B · C'); labels built as 'WORD — fragment' with a spaced em dash; tinted near-black (#0B0B0B, #111) standing in for black; a monospace face for small data labels; a '→' appended to link and button text.

Each suits some briefs, but they appear regardless of subject. Where the brief pins a visual direction, follow it exactly, including when it asks for one of these looks. Spend each axis it leaves free on a choice made for this brief.

## Design rules

- **Hero.** Open with the most characteristic thing in the subject's world, in its fittest form: a headline, image, animation, live demo, interactive moment, or other treatment. A big number with a small label, supporting stats, and a gradient accent is the default treatment; use it only when it is truly best.
- **Typography carries the personality.** Use one family or two, clearly distinct if two. Pick typefaces deliberately over the families you reach for on any project, and set a clear scale per The Elements of Typographic Style with intentional weights, widths, and spacing. Headline type is an active part of the design, not a neutral vehicle for the content.
- **Line length** under 80 characters by default. Serif body may run slightly longer, with slightly more line-height than sans-serif.
- **Type tells.** Leave out the commonest generated-page treatments: accenting one word or phrase in a headline (italic, bold, or color), all-caps labels, and unneeded labels above content.
- **Structure is information.** Outlines, borders, numbering, eyebrows, dividers, and labels encode the content. Use numbered markers (01 / 02 / 03) only when the content is a real sequence, such as steps or a timeline.
- **Motion.** Use motion nobody triggered sparingly, only to draw attention: one orchestrated moment (a page-load sequence or a reveal) lands better than scattered effects. Fade-and-slide-up on every section and hover transitions on every card are the generic default and read as AI-generated. Motion answering a person's action (opening, expanding, confirming) is welcome when it shows what changed.
- **Restraint.** Make one element the memorable thing, keep everything around it quiet and disciplined, and cut decoration that does not serve the brief.
- **Quality floor,** unannounced: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible, harmonious palette.
- **CSS specificity.** Watch for classes that cancel each other out, such as a type-based selector like `.section` against an element-based one like `.cta`, especially in padding and margin between sections.

## Copy

Briefs often lack real content, so you write the copy, and copy can look as templated as layout. Words exist to make the design easier to understand and use. Decide what the design needs to say before writing anything.

- Write from the end user's side, in simple language, by what users understand rather than how the system is built: a user manages notifications, not webhook config. Describe what something is or does instead of selling it; specific beats clever.
- Use active voice. A CTA names what happens ("Save changes," not "Submit"), and an action keeps its name through the flow, so a "Publish" button produces a "Published" toast.
- Make failure and emptiness give direction: say what went wrong and how to fix it, in the interface's voice, never apologetic or vague. An empty screen invites action.
- Keep the tone conversational and matched to brand and audience: plain verbs, sentence case, no filler, one job per element.
