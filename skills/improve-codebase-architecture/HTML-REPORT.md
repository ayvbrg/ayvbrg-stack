# HTML Report Format

One static, self-contained HTML file. The only scripts are the Tailwind CDN and the Mermaid ESM import; no app code, no interactivity beyond Mermaid's rendering. Use Mermaid for graph-shaped structure (call graphs, dependencies, sequences) and hand-built divs and inline SVG for editorial visuals (mass diagrams, cross-sections). Mix the two so the report does not look generic.

## Scaffold

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Architecture review for {{repo name}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
    </script>
    <style>
      /* small custom layer for things Tailwind doesn't cover cleanly:
         dashed seam lines, hand-drawn-feeling arrow heads, etc. */
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

## Sections

**Header**: repo name, date, and a compact legend: solid box = module, dashed line = seam, red arrow = leakage, thick dark box = deep module. No introduction; straight into the candidates.

**Candidate card**: one `<article>` per candidate. The diagram carries the weight; if it needs a paragraph to be understood, redraw it.

- **Title**: short, names the deepening ("Collapse the Order intake pipeline").
- **Badge row**: recommendation strength (`Strong` = emerald, `Worth exploring` = amber, `Speculative` = slate), plus the dependency category (`in-process`, `local-substitutable`, `ports & adapters`, `mock`).
- **Files**: monospaced list, `font-mono text-sm`.
- **Before / After diagram**: the centrepiece, two columns side by side. See the patterns below.
- **Problem**: one sentence on what hurts.
- **Solution**: one sentence on what changes.
- **Wins**: bullets of ≤6 words naming the gain in glossary terms, covering locality, leverage, and how tests improve: _"locality: bugs concentrate in one module"_, _"leverage: one interface, N call sites"_, _"interface shrinks; implementation absorbs the wrappers"_, "Delete 4 shallow wrappers". Leave out _"easier to maintain"_ and _"cleaner code"_.
- **ADR callout**, if applicable: one line in an amber-tinted box.

**Top recommendation**: one larger card with the candidate's name, one sentence on why, and an anchor link to its card.

## Diagram patterns

Pick the pattern that fits each candidate, and vary them across the report.

### Mermaid graph (dependencies and call flow)

A `flowchart` or `graph` for "X calls Y calls Z, and look at the mess", inside a Tailwind-styled card, with `classDef` colouring leakage edges red and the deep module dark. Sequence diagrams suit "before: 6 round-trips; after: 1."

```html
<div class="rounded-lg border border-slate-200 bg-white p-4">
  <pre class="mermaid">
    flowchart LR
      A[OrderHandler] --> B[OrderValidator]
      B --> C[OrderRepo]
      C -.leak.-> D[PricingClient]
      classDef leak stroke:#dc2626,stroke-width:2px;
      class C,D leak
  </pre>
</div>
```

### Hand-built boxes and arrows (when Mermaid's layout fights you)

Modules as bordered, labelled `<div>`s; arrows as inline SVG `<line>` or `<path>` positioned absolutely over a relative container. Use it for an "after" that should read as one thick-bordered deep module with greyed-out internals, which Mermaid cannot weight right.

### Cross-section (layered shallowness)

Horizontal bands (`h-12 border-l-4`) for the layers a call passes through. Before: 6 thin layers each doing nothing. After: 1 thick band labelled with the consolidated responsibility.

### Mass diagram (interface as wide as implementation)

Two rectangles per module, interface surface and implementation. Before: the interface is nearly as tall as the implementation (shallow). After: a short interface over a tall implementation (deep).

### Call-graph collapse

Before: a call tree as nested boxes. After: the same tree collapsed into one box, the now-internal calls faded inside it.

## Style

- Editorial, not corporate dashboard: generous whitespace, `font-serif` headings optional (it suits stone/slate).
- One accent (emerald or indigo), plus red for leakage and amber for warnings.
- Diagrams about 320px tall, so before and after sit side by side without scrolling.
- Module labels inside diagrams in `text-xs uppercase tracking-wider`, so they read as schematic, not UI.

## Tone

Plain, concise English with the vocabulary from the SKILL. Write bullets, not hedges or throat-clearing ("it's worth noting that…"); cut any bullet that can go. Reach for an existing glossary term before inventing one. Phrasings that fit:

- "Order intake module is shallow: interface nearly matches the implementation."
- "Pricing leaks across the seam."
- "Deepen: one interface, one place to test."
- "Two adapters justify the seam: HTTP in prod, in-memory in tests."
