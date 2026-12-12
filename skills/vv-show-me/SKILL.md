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

Read the visual without its caption. Does each label and arrow preserve the source's
conditions and uncertainty? “May happen” must still be optional in the diagram. Don't
invent causes or durations. Label simulations and illustrative examples.

## Deliver

Follow the requested medium and personal or project instructions in context, including
named templates. Don't search for configuration. Apply `vv-write-for-humans` to prose,
captions and labels; load it if available and not already in context. Preserve numbers,
units, quotations and identifiers.

For HTML, use `vv-ui-design-principles` if available. When permitted and possible, open
the delivered page, exercise its main control and compare the result to an independent
expectation. Check for script errors, broken links and layout issues. Say what wasn't
tested and where to find the artifact.

Use only authorized destinations; clarify an unclear path before writing. Keep private
data out of shareable artifacts and escape untrusted content. Explaining something doesn't
authorize starting services or publishing.
