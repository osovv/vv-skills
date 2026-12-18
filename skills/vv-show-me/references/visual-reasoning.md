# Choose the visual that answers the question

What should the reader be able to see without reconstructing it from prose? Choose the simplest view that makes that relationship visible. If a sentence is clearer, use it unless the reader asked for a visual.

| Reader's question | Consider | Make visible |
|---|---|---|
| Which path does an input take? | Flow diagram | The condition at each fork and the resulting action |
| Who sends what to whom? | Sequence diagram | Participants, messages and their order |
| Where does the time go? | Timeline | Duration, overlap and waiting on a common time axis |
| What depends on this component? | Dependency graph | Direction of dependency and affected consumers |
| How do the alternatives differ? | Side-by-side views or a table | The same input and the decisions or outcomes that differ |
| How does a value change over time? | Line chart | Time intervals, units and gaps in measurements |
| What contributes to the total? | Bar breakdown | The parts, their sizes and the whole they belong to |
| Why did the algorithm produce this result? | Step-by-step trace | The state before and after each decisive step |

## Same facts, different questions

Suppose a photo app starts saving an image and generating a preview at the same time. Saving takes four seconds and the preview takes two. The app shows “Ready” once both finish.

**Which step takes longer?** A table lets the reader compare exact durations.

| Step | Duration |
|---|---:|
| Save image | 4 s |
| Generate preview | 2 s |

**Why is the photo ready after four seconds instead of six?** The table hides the overlap. Align both steps on one timeline:

```text
Seconds    0   1   2   3   4
Save       |===============|
Preview    |=======|
                           ↑ Ready
```

**Would a faster preview help?** For this case, one sentence suffices: even an instant preview would leave the app waiting four seconds for the save.

If the reader wants to explore when that answer changes, let them vary each duration and see the finish time move. Start with the original values, allow a reset and test a case where the preview takes longer. Label the result as a simulation, not a measurement.

## Keep the comparison honest

- Use the same inputs, units and scales for alternatives. Start magnitude bars at zero. Show denominators, sample sizes and time windows where they affect interpretation. Missing isn't zero.
- Keep colors tied to the same categories when sorting or filtering. Use labels or patterns as well as color. Show the scale if color represents a value.
- Plot only what the evidence supports. A mean and sample size don't give a distribution. An arrow showing order doesn't establish cause. If a choice is unresolved, show the consequences of each option without presenting either as settled.
- When a filter changes the population, show what the new total includes. If the trend reverses within subgroups, show both views.

## Make interaction earn its place

Give the reader a question they can answer by changing one input, selecting a stage or stepping through a process. Keep the effect near its control. If interaction adds nothing, keep the view static.

Check a boundary case independently of the page's calculation. Provide text equivalents, keyboard controls and visible focus. Keep the main point readable on narrow screens and without scripts. Test reset and empty states.

Keep assets local by default. A hidden panel or remote diagram request can expose the same data as the page itself.
