---
name: vv-ui-design-principles
description: Guides interaction and visual design, from choosing where a new action belongs to checking the rendered UI. Use when adding controls to an existing feature, building or redesigning screens and design systems, or auditing consistency, accessibility and generic AI styling.
---

# Design and audit interfaces

Identify who uses the screen and what they're trying to do. If the subject is missing,
propose one and confirm. Stay within the request. For an audit, report without edits
unless fixes are authorized.

## Match the work

The [quality floor](references/quality-floor.md) governs every surface. Read it before
building or auditing product UI and when a threshold is in doubt. Flag conflicts with the
brief or design system and seek confirmation; default to the floor, not the weaker rule.

- **Product work:** check the governing design system, including `DESIGN.md` where present.
  Prefer the closest package guidance, then project defaults. Consult
  [design decisions](references/design-md.md) for discovery, conflicts or gaps. Report
  deviations. Don't rewrite guidance to justify them. Ask before writing a guide.
- **Standalone illustration or report without an audit:** use applicable guidance already
  supplied and the checks below. No design-system setup.
- **Audit, in any output format:** check the surface against its brief, design system and quality
  floor. For an AI-slop audit use the [catalog](references/slop-tells.md). Count only the
  signals you can identify per section; separate deliberate keeps. Otherwise skip the
  catalog.

## Decide what deserves space

Before adding or auditing a control, walk through the task. Does the user start a different task,
change how the current one works, or just need to know its status? Prefer extending
the existing interaction. A request to make a feature discoverable doesn't by itself
justify another permanent entry point.

For example, offer duplex printing among the print options. Keep **Stop** within reach
while a costly print run is underway. The cost of delay can outweigh the space even
for an infrequent action. For a new permanent control, explain what it saves and what it
displaces or makes easier to trigger by mistake.

## Plan before building

- **Extend a product:** find a shipped example serving the same purpose in a similar
  setting. Check the component's supported variants and how its neighbors use them.
  Reuse the composition and density unless the task calls for a difference. Don't
  copy a one-off override just because it's nearby.
- **Redesign:** identify what the brief changes and what must survive. From the
  approved example or current screen, pick observable properties to compare, such
  as which values stay visible together and which action has priority.
- **Create a visual direction:** use real content and plan 4–8 named hex colors
  with roles, one or two typefaces plus a data face if needed, layout, spacing and
  a detail specific to the subject. Revise a plan that fits any brief. Don't pick
  a new palette for an established system unless that's part of the brief.

## Check the result

- For product changes, compare the result on its actual screen with the example or plan, using comparable
  content, state and viewport. Check alignment and emphasis alongside peers. A
  component preview alone can't show what the surrounding layout or styles change.
- Check readability, contrast, keyboard access, visible labels, non-color cues and
  meaningful alternatives. Verify touch targets separately from visible dimensions.
- Test at 375px and 200% zoom. Check overflow, errors, empty and loading states, and content
  without scripts. Respect reduced motion; use at most one purposeful reveal plus feedback.
  Keep feedback on user actions. Distinguish an operation in progress from a
  confirmed result; don't show a successful save just because the user clicked.
- Remove what competes with the task. One familiar choice can be intentional. More than
  two signals in a section call for simplification; more than five across the page call for
  redesigning affected areas. Don't add decoration to compensate.

Report what you compared and what differed, relevant removals or proposed fixes, deliberate
keeps and why, guidance used or missing, and measured violations or fixes. Distinguish
inspection from browser checks.
Don't claim measurements you couldn't take or modify anything outside the request.
