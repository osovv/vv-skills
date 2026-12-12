# Choose what the reader should compare

These are illustrative examples, not required formats.

## Trace a decision

Suppose a scheduler can run jobs in parallel, but only one job per account. Why does a
newer job start first? A module diagram would hide the deciding fact.

```text
Running:  A1                      One worker is free.
Waiting:  A2 → B1
          │    └─ account B free → start B1
          └────── account A busy → leave A2 queued
```

If A1 finishes before selection, A2 starts instead. The rule is “oldest eligible job”,
not “newest first”. The example needs both the queue order and the account constraint.

For real code, anchor the decision to the relevant symbol or source. Show a *possible*
interleaving as such. A call tree shows nesting; it doesn't establish the order of two
independent callbacks. To explain a race, line up the two actors against the same events.

## Compare alternatives at the point of use

For “should we cache a price?”, hold the price change fixed:

| Reader | At booking | After a rate change | Which fact matters? |
|---|---|---|---|
| Quote screen | $40 | $45 | What would a new booking cost? |
| Signed receipt | $40 | $40 | What did this customer agree to? |

These are two requirements, not two competing implementations of the same requirement.
Before recommending a design, establish which question the caller asks. If that is the
unresolved choice, show its consequences rather than deciding it in the diagram.

## Make research inspectable

Start with the finding that changes the reader's decision. A short overview can lead to
a map of dependencies, then to the evidence behind one proposal. Keep a direct route back.
For each disputed conclusion separate the observation, interpretation and missing test.
Attribute quotes and link the primary source near the claim. Distinguish a group's decision
from one participant's suggestion.

- Use aligned positions for magnitude, a line for ordered change, a table for exact lookup.
  If bar length encodes magnitude, start at zero. Keep scales stable across panels.
- Show units, sample sizes, denominators, time windows and missing values where relevant.
  A missing run isn't zero. Compare like populations or expose the change in composition.
- Check the headline against a subgroup or alternate assumption. If the conclusion reverses,
  show both readings. Don't turn a correlation into a causal story.
- Give a readable text or table equivalent for a consequential chart. A color key alone
  doesn't tell someone which option wins, by how much, or under what conditions.
