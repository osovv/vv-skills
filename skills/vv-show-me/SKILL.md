---
name: vv-show-me
description: Explains a concept, code path, design choice or research finding visually. Use for diagrams, side-by-side comparisons and interactive HTML explainers that show how something works, even when nothing was built.
---

# Show me how it works

For a self-contained question in chat, show the relationship in one inline view with a
short caption. Use the supplied facts. No workspace survey, file or delivery report.

For source in chat, return text only. Don't create temporary files for a size check or
preview. With a tight size limit, budget for working controls first and cut decoration.
If you can't measure within the allowed tools, say the size is unverified.

## Choose the view

What should the reader be able to trace, predict or decide?

- **Why this result?** Trace one input through the deciding branch. For real code, follow
  the implementation. A call tree shows nesting, not the order of independent callbacks.
- **Which alternative?** Apply the same case to both. Show side by side who must
  act, what they must know and which mistakes each choice allows.
- **What did we learn?** Connect findings to sources. Separate decisions from proposals
  and show what would settle an open question.
- **What if something changes?** Let the reader vary one assumption and see its effect.

Read [visual reasoning](references/visual-reasoning.md) when choosing between visual formats, plotting data or designing an interaction. Skip it for a simple inline sketch or comparison when the format is clear.

Read the visual alone. Do the arrows preserve conditions and uncertainty? “May happen”
must still be optional. Don't invent causes or durations. Label simulations and examples.

## Deliver

Follow the requested medium, personal and project instructions and named templates. Don't
search for configuration. Apply `vv-write-for-humans` to prose and labels: preserve meaning,
numbers, units, quotations and identifiers. Load it if available for full articles, not short replies.

For HTML, use native controls and one update path for initial and changed values when
interactive. Run it after the elements exist. Call DOM methods on their receiver. At 375px
let grid and flex children shrink (`min-width: 0`); wrap long labels and confine wide
tables to a scrollable region. Use `vv-ui-design-principles` for product UI or audits
if available.

When permitted and possible, open the page. Check scripts, links and page overflow.
Change and restore an input by keyboard; compare visible results to independent expectations.
At handoff give the location and gaps. If you didn't run the page, say so and give one
action with its expected result. For source-only replies this can be an HTML comment.

Use only authorized destinations; clarify an unclear path before writing. Keep private
data out of shareable artifacts and escape untrusted content. Explaining something doesn't
authorize starting services or publishing.
