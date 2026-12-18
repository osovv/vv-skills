---
name: vv-ui-design-principles
description: Use when designing, building or auditing a UI, including a component added as part of a feature. Check readability, accessibility, consistency with DESIGN.md and clusters of generic AI styling. An audit alone does not authorize edits.
---

# Design and audit interfaces

Start with the subject, audience and the one job of the screen. If the subject is missing,
propose one and confirm. Choose the visual direction from the brief. Don't mistake a familiar
font or color for a defect, or replace one default with another.

## Match the work

- **Product design or build:** check the governing `DESIGN.md` before choosing tokens.
  Prefer the closest package guidance, then project defaults. Consult
  [design decisions](references/design-md.md) for discovery, conflicts or creating a guide.
  Report deviations; don't rewrite the guide to justify them. If it's missing, propose a
  guide from the plan and ask before writing.
- **Standalone illustration or report without an audit:** use applicable guidance already
  supplied and the checks below. No design-system setup.
- **Audit, in any output format:** check the surface against its brief, `DESIGN.md` and quality
  floor. For an AI-slop audit use the [catalog](references/slop-tells.md). Count only the
  signals you can identify per section; separate deliberate keeps. Otherwise skip the
  catalog. Report without edits unless fixes are authorized.

For a product build, plan before coding: 4–8 named hex colors with roles, one or two typefaces
plus a data face if needed, layout and spacing, and one detail specific to this subject. If
the same plan would fit an unrelated brief, revise it. Use real content.

## Check the result

The [quality floor](references/quality-floor.md) governs every surface. Read it before
building or auditing product UI and when a threshold is in doubt. Flag conflicts with the
brief or `DESIGN.md` and seek confirmation; default to the floor, not the weaker rule.

- Check body text (16px minimum), contrast (4.5:1 for body, 3:1 for large text and focus),
  44px targets, visible labels, keyboard access, non-color cues and meaningful alternatives.
- Test at 375px and 200% zoom. Check overflow, errors, empty and loading states, and content
  without scripts. Respect reduced motion; use at most one purposeful reveal plus feedback.
  Keep feedback on user actions. Distinguish an operation in progress from a
  confirmed result; don't show a successful save just because the user clicked.
- Remove what competes with the task. One familiar choice can be intentional. More than
  two signals in a section call for simplification; more than five across the page call for
  redesigning affected areas. Don't add decoration to compensate.

Report relevant removals or proposed fixes, deliberate keeps and why, design guidance used
or missing, and measured violations or fixes. Distinguish inspection from browser checks.
Don't claim measurements you couldn't take or modify anything outside the request.
