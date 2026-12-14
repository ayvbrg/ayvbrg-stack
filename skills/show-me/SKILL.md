---
disable-model-invocation: true
name: show-me
description: Explain the current topic visually with concise diagrams, code-shape sketches, and focused HTML artifacts.
---

Explain the current topic visually. Skip the preamble, keep prose brief, and pick the fewest, smallest views that answer the current question. Place each visual next to the short text it supports, and keep only the calls, files, props, states, and boundaries that question or the options under discussion need.

- Show logic or an algorithm as pseudocode:

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  return fresh result
```

- Show runtime control flow as a call tree:

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

- Show UI structure as a component tree, including state and module boundaries that matter:

```tsx
<SessionPage> (apps/example/src/routes/session.tsx)
  useSessionEvents()
  <SessionToolbar>
    <RunSkillButton> (packages/ui)
```

- Show file responsibility or a broad refactor as a shallow file tree:

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

- Show component interaction, control flow, or data flow with Mermaid:

```mermaid
sequenceDiagram
    participant User
    participant UI
    participant Daemon
    User->>UI: choose command
    UI->>Daemon: send expanded prompt
    Daemon-->>UI: stream result
```

- Show a change to an existing shape as a `diff` in that shape. For a component change:

```diff
 <SessionPage>
   useSessionEvents()
   <SessionToolbar>
+    <RunSkillButton />
   <SessionTimeline>
+    <SkillResultCard />
```

For a file-layout change:

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```

For a call-tree or call-stack change:

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
-  navigateToSession
+  navigateToSession
+    subscribeToEvents
```

For a state or control-flow change:

```diff
 on(save)
-  write content
+  if content is unchanged
+    return cached result
+  write new content
+  invalidate cache
```

- Show the whole block when most of it is new, when omitted context would hide ownership or order, or when the user needs a copyable target shape:

```ts
function expandSkill(command: string): string {
  const skillName = command.slice(1)
  return `use the ${skillName} skill`
}
```

- Show a visual UI, layout, state comparison, or concept too dense for Mermaid as one focused HTML file (diagram, infographic, or short slide deck). Match the product's colors, type, spacing, and components, use real labels and data, and support desktop and mobile.

## Present the visual

- **T3 Code:** requested visuals and explanations of trends, comparisons, and flows go through HTML, including diagrams other hosts would show as Mermaid. Pass the complete HTML (read it from the file if saved) to `html_preview`, inspect its image and console output, and fix visible defects. Then pass the same HTML to `html_render` with the preview's content height, within the tool's accepted range. Follow its layout contract: transparent outer page with no outer card or side padding, host theme variables, fixed pixel chart heights. The visual is shown only once `html_render` returns; a saved file, screenshot on disk, or prose description shows nothing. Start no server.
- **Other hosts:** use the inline artifact viewer, or open the saved HTML with the host's file-opening command.
- **An image to post, send, or use elsewhere:** export a `.png` with the image export tool (not `html_render`) and give its absolute path. Preserve any explicitly requested export format.
