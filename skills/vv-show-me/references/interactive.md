# Design an explorable explanation

Name the action the reader will take and the insight it should reveal. If removing a control
doesn't cost the reader an answer, remove it. A useful static comparison beats an animation
that forces the reader to remember the previous frame.

## Pick an interaction that teaches

- **Change an assumption.** In a queue model, vary worker count while keeping arrivals
  fixed. Put the resulting wait next to the control. Show assumptions, limits and a reset
  to the original case. Separate simulated results from measured ones.
- **Link evidence.** Select a pipeline stage to highlight its contribution to elapsed time
  and cost on the same page. Keep totals and units visible. Let the reader inspect exact
  values without a mouse. Don't silently change the denominator when filtering.
- **Step through a mechanism.** Keep one stable drawing. Mark the current operation and
  highlight only the state it changed. Allow stepping backwards. Make a failed step visible
  rather than playing through it as success.
- **Explore a decision.** From an overview, let the reader open the alternatives, trade-offs
  and source observations behind a recommendation. When the next action is another session,
  a copyable question can be more useful than another chart.

## Build for the actual destination

Prefer a portable local page with the essential story visible on first load. Use real
headings, native controls, readable text, visible focus, meaningful alternatives to images
and non-color cues. Stack matching comparisons in reading order on narrow screens. Respect
reduced motion. Keep the result understandable if scripts or a network dependency fail.

Keep data local by default. Don't put confidential material into a hidden panel, page source,
remote diagram service or analytics request. Escape untrusted text; never evaluate it as
code. If a reader needs a bundle, keep its assets together with relative links.

## Try to disprove the explanation

Check the initial result and a boundary independently of the page's own calculation. Exercise
the interaction, reversal or reset, and the empty selection if applicable. Check the actual
delivered file, its links and assets, narrow and wide layouts, and keyboard operation when
possible. Name any untested behavior. A working button doesn't establish a correct model.
