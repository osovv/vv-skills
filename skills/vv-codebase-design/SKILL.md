---
name: vv-codebase-design
description: Design or reshape a codebase so the intended implementation is easy to discover and reuse. Use for ownership, module boundaries, competing APIs, invariants and migration paths, not visual design or a PR verdict.
---

# Design for the next change

Start with a change someone will actually make. What will a new contributor or agent find first,
what example will they copy, and which mistakes does the current shape make easy? Return a
proposal unless implementation is explicitly authorized. Treat the alternatives below as design
choices, not permission to move callers or remove APIs.

## Find the decision owner

1. Pick a representative task and one adjacent variation. Name the decision each caller needs
   and which module owns it, if any. Start from the entry points a newcomer
   would use: domain vocabulary, callers, public exports, examples and tests. Trace the decision
   to its owner, including data, defaults, errors, lifecycle and the boundaries it crosses.
2. Read applicable project and package decisions. Separate supported paths, temporary migration
   seams and accidental precedent. Frequency alone cannot establish policy. Resolve genuine domain
   ambiguity with the maintainer before choosing between incompatible contracts.
3. Before proposing a new helper, component, dependency or service, search for the responsibility
   under other names. Compare contracts and dependency direction. Ask: if the rule changes,
   **which implementations must change together for the same reason?**

## Compare the smallest alternatives

- **Reuse** the existing public operation if its contract fits. Improve its name, location,
  export or example if consumers couldn't find it. Don't leave a competing implementation as
  the easiest example to copy.
- **Extend the owner** if the new case shares the same invariant. Keep the decision and the
  state needed to enforce it together. Prefer a small public operation over making every caller
  coordinate validation, storage and cleanup in the right order.
- **Separate** concepts with different authorities, failure modes or reasons to change. Don't
  centralize similar syntax behind a flag-heavy abstraction or create an import cycle for DRY.
  Add a boundary only for a demonstrated need, not a speculative next consumer.
- **Retire** a competing path by identifying consumers (including external and stored formats),
  migrating callers, updating examples, verifying compatibility, then removing the obsolete path
  when permitted. For temporary coexistence name the owner, allowed uses and exit condition.
  Never delete an API on the strength of an empty symbol search.

## Make the supported path the easy path

Choose the strongest practical protection for each important decision. Prefer construction that
excludes invalid states, then types, constrained exports, dependency rules, executable checks
and targeted guidance for what still needs judgment. Keep the error message actionable: name the
allowed operation. Don't add a second config, wrapper or guide when the owner can do the job.

Example: a report needs currency display. If the money module already defines rounding, units
and locale, use its formatter. A file interchange format may instead require exact minor units,
independent of locale. Share the money representation, not the presentation contract. A rule
against new display formatters must allow the owner and unrelated numeric formatting.

## Demonstrate the design

Walk the original task and the neighboring case through the proposed API. What must a caller
know, what can no longer go wrong, and what remains a runtime obligation? Show how to catch the
undesired alternative **and** accept the valid neighbor. If implementing, run those checks, verify
real consumers and search again for stale examples. Distinguish predictions from observations.

Return the current and proposed owner, the evidence for the choice and the trade-off against the
closest alternative. If the current path already fits both cases, recommend keeping it. For a
change, describe migration order, compatibility risks and how to verify both cases. Recommend
documentation only for a durable boundary or rationale the code cannot express. No class
inventory, mandatory architecture file or broad rewrite as a side effect of design.
