---
name: vv-pr
description: Use whenever preparing or updating a PR for review, including during implementation. Write a title and illustrated description explaining why the change matters, what changed and how it was checked. Not a code review or acceptance decision.
---

# Explain a change for review

Write for someone who understands the project but wasn't present during implementation.
Show the change at the scale at which it was made. Start with the whole, then
zoom into the mechanisms, decisions and examples a reviewer would otherwise
have to reconstruct across files. Keep prose brief. Spend space on illustrations
and explanations.

For a draft in chat, return text only. Don't create files, even temporarily.
Publishing, committing and pushing follow the permissions of the enclosing task.

## Establish the scope

Use the supplied material for a self-contained request. For repository work, read the
task, the full diff against the actual target branch and enough surrounding code to
understand both designs. Read relevant design decisions and verification results.
For a stacked change, distinguish what this PR introduces from what it inherits.

Before drafting, identify the main change and each independent responsibility,
contract or execution path that moved, appeared or disappeared. Separate them
from their consequences. One correctly wrapped line can demonstrate a fix
without explaining a rewrite of the entire layout system.

Describe the net result at the revision under review. When updating a PR, replace
obsolete explanations and results rather than appending a history of attempts.
Preserve unrelated author content.

When preparing a PR alongside implementation, keep representative results from
authorized checks before the old behavior or temporary setup disappears. Capture
and publish only what permissions allow. Redact private data and mark omissions.

## Description template

Name the main effect in the title. Follow the project's naming conventions and
terminology. Put relevant ticket, design and dependency links above the first section.

Use the following `##` headings in order. Translate them consistently into the
project's language. An existing project template takes precedence.

### Summary

Explain the problem and the resulting change in one or two sentences. For a design
change, say how callers' responsibilities change. When removing a capability, explain
why keeping it was worse and who now owns any remaining risk. Include an experiment
in the opening only if its result helps explain that decision. Follow immediately
with a visual that captures the central idea:

- Replacement or refactor: compare the previous and resulting structures.
- New capability: show it in use.
- Fix: show where the same scenario takes a different turn.
- Broad change: map the major parts and how they fit together.

Choose the view that explains the title, even when a different result is easier
to capture. A reviewer who stops here should understand the scope of the PR.

### Demonstration

Show each distinct user-facing capability in action. Use this section when
the results need their own walkthrough. Otherwise show them in Summary or
alongside the relevant mechanism and omit this heading. Skip it for internal
changes. Name examples for the tasks they solve and group equivalent variants.

- CLI: pair each invocation with the relevant lines of actual output in a fenced block.
- UI: a screenshot or short clip of the interaction and resulting state.
- API or tool: a request and the relevant part of the response.
- Configuration: the setting and its effect.
- Bug fix: the same input before and after the fix, with both outcomes.
- Performance: comparable measurements under the same workload.

Prefer artifacts from the revision under review. Preserve formatting. If an
observation is missing, say which one. A passing check isn't captured output.
Never invent observations. Label illustrations and keep them separate from evidence.

### Review notes

Use short bullets for decisions that might look accidental, compatibility
constraints, deliberate omissions or assumptions shared across components.
Explain why each matters. Omit this section if empty.

### How it works

Give each substantial mechanism its own explanation, including internal changes.
Use descriptive `###` headings. Introduce each view with the point it illustrates,
show the relationship directly, then explain any consequence the reader might miss.

For example, after a map of a new layout system, trace a paragraph from text
to pixels, compare the line-breaking rules on a narrow page and show which
measurements survive a resize. A list of components or a single screenshot
leaves those questions unanswered.

Order the views by how the system works. Use as many as the change needs.
If an earlier illustration already answers a question, build on it rather
than repeating it. For a small fix fully shown in Summary, a sentence may suffice.

### Evidence

Connect each important outcome to an observation that distinguishes it from a
plausible failure. Prefer comparable before and after results. Refer back to
demonstrated results rather than repeating them.

Give the scenario, the observed result and a way to inspect or reproduce it.
Use screenshots for visible differences, measurements for performance claims and
named checks for behavioral guarantees. Suite totals alone don't establish the claim.

Distinguish observations from expectations. Preserve material failures, missing checks
and limits of the environment. Don't invent a baseline or present earlier results as
verification of the current revision.

Keep the decisive comparison inline. Put exhaustive case matrices, lengthy logs
and secondary experiments behind accessible links or collapsible sections.

### Merge danger

**Door:** Would reverting the code restore the previous behavior?

**Blast radius:** Who or what could be affected if the change goes wrong?

Identify when a two-way door becomes one-way. A deployment might be reversible
until the first write in a format older versions can't read. Name any required
rollout order or recovery steps.

For a routine change, a single sentence explaining why it's easy to undo is enough.

## Visual language

These are illustrative sketches, not facts for the PR. Use names and relationships
from the actual change. Keep the structure that explains the decision and omit
incidental plumbing. Mark simplified sketches as such.

Use focused `diff` blocks when an existing shape changes. Retain the unchanged
context that makes the change visible. Show the complete resulting shape when
most of it is new or the reader needs something copyable.

### Ownership: what moved, and what stayed local?

```diff
- Screen → measure → wrap → draw pixels
- Print  → measure → wrap → draw on paper
+ Layout → measure → wrap → lines
+ Screen → Layout → draw pixels
+ Print  → Layout → draw on paper
```

For module boundaries, annotate a shallow file tree with responsibilities.
For UI state, show the relevant component tree:

```diff
 <Gallery>
+  selectedColor
   <Palette>
-    selectedColor
   <Preview>
-    selectedColor
+  <ColorLabel>
```

### Algorithm: where does the outcome change?

A word that fits exactly stays on the current line.

```diff
 place(word)
-  if widthAfterAdding(word) >= limit
+  if widthAfterAdding(word) > limit
     startNewLine()
   append(word)
```

### Execution: which operation happens first?

For one actor, trace the calls and side effects. For competing actors, align
their timelines and mark the point where behavior diverges.

```text
Search for "a"                Search for "ab"
start request 1
                              start request 2
                              display results for "ab"
request 1 finishes last
  ├─ before → replace "ab" results with "a" results
  └─ after  → ignore request 1; keep "ab" results
```

### Recovery: which transitions are possible?

```text
Playing ── pause ─────────→ Paused ── play → Playing
        └─ buffer empty ──→ Buffering
                              ├─ refilled → Playing
                              └─ pause ───→ Paused
```

### Contract: what must the consumer do differently?

Show the changed type or schema next to the code that relies on it.

```diff
- find(text, pattern) → index or −1
+ find(text, pattern) → { start, length } or none

- if match != −1: highlight(match, 1)
+ if match != none: highlight(match.start, match.length)
```

### Quantities and decisions: what changes the answer?

Align the arithmetic, then compare cases on both sides of the boundary.

```text
Page width                 640 px
Left and right margins    − 64 px  (2 × 32)
Usable line width          576 px
```

| Width after adding a word | Before: wrap at ≥ 576 px | After: wrap at > 576 px |
|---|---|---|
| 575 px | Keep | Keep |
| 576 px | Wrap | Keep |
| 577 px | Wrap | Wrap |

## Deliver

Read the description without the conversation or diff. Does the opening show
the main change? Can a reviewer trace each substantial mechanism and see what
users get without running the branch? Replace buried comparisons, sequences
and calculations with illustrations. Check that the reader knows where to
focus, what supports the claims and what remains uncertain.

Return the requested title and body. When asked to publish, confirm the published
text and return its URL. If you can't confirm publication, say so.
