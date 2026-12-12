---
name: vv-show-me
description: Explain a concept, code path, design choice, research result or discussion visually. Use for “show me how”, diagrams, comparisons and interactive HTML explainers, even when nothing was built. For evidence of what a delivery actually did, use vv-dossier.
---

# Show me how it works

For a self-contained question in chat, show the relationship in one inline view with a
short caption. Use the supplied facts. No workspace survey, file or delivery report.

## Choose the view

What should the reader be able to trace, predict or decide?

- **Why this result?** Trace one input through the deciding branch. For real code, follow
  the implementation. A call tree shows nesting, not the order of independent callbacks.
- **Which alternative?** Apply the same case to both. Put the difference side by side.
- **What did we learn?** Connect findings to sources. Separate decisions from proposals
  and show what would settle an open question.
- **What if something changes?** Let the reader vary one assumption and see its effect.
  For data or interactive articles, see [visual reasoning](references/visual-reasoning.md).

Read the visual alone. Do the arrows preserve conditions and uncertainty? “May happen”
must still be optional. Don't invent causes or durations. Label simulations and examples.

## Deliver

Follow the requested medium, personal and project instructions and named templates. Don't
search for configuration. Apply `vv-write-for-humans` to prose and labels: preserve meaning,
numbers, units, quotations and identifiers. Load it if available for full articles, not short replies.

For HTML, support keyboard and narrow screens. Consult `vv-ui-design-principles` if available
for product UI or design audits. When permitted and possible, open the page, exercise its
main control against an independent expectation and check scripts, links and layout.
Give the location and any untested behavior.

Use only authorized destinations; clarify an unclear path before writing. Keep private
data out of shareable artifacts and escape untrusted content. Explaining something doesn't
authorize starting services or publishing.
