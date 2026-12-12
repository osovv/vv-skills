---
name: vv-show-me
description: Explain a concept, code path, design choice, research result or discussion visually. Use for “show me how”, diagrams, comparisons and interactive HTML explainers, even when nothing was built. For evidence of what a delivery actually did, use vv-dossier.
---

# Show me how it works

Show the relationship the reader would otherwise have to hold in their head. For a
self-contained chat question, use the supplied facts, give one inline view with a short
caption and stop. No workspace survey, file or delivery report.

## Choose the view

What should the reader be able to trace, predict or decide? Choose the form yourself.
For example:

- **Why this result?** Trace one input through the deciding branch. For real code, follow
  the implementation. A call tree shows nesting, not the order of independent callbacks.
- **Which alternative?** Apply the same case to both. Put the difference side by side.
- **What did we learn?** Connect findings to sources. Separate decisions from proposals
  and show what would settle an open question.
- **What if something changes?** Let the reader vary one assumption and see its effect.
  For data or interactive articles, see [visual reasoning](references/visual-reasoning.md).

Check a nearby case where the answer changes. Does the view explain why? Label illustrative
examples and simulations. Don't let an arrow imply unsupported causality or a timeline
invent durations.

## Deliver

Follow the requested medium and personal or project instructions in context, including
named templates. Don't search for configuration. Apply `vv-write-for-humans` to prose,
captions and labels; load it if available and not already in context. Preserve conditions,
uncertainty, numbers, units, quotations and identifiers even when restating an answer.

For HTML, use `vv-ui-design-principles` if available. Check interactions, links and layout
when possible. Return the artifact location, what to try and any material gaps.
Use only authorized destinations; clarify an unclear path before writing. Keep private
data out of shareable artifacts and escape untrusted content. Explaining something doesn't
authorize starting services or publishing.
