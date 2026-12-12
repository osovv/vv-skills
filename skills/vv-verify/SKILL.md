---
name: vv-verify
description: Verify one change or deliverable against observable claims. Run the project's checks, try counterexamples and report evidence and limits. Use vv-verification to design or maintain the stack instead.
---

# Verify the result

Prove or disprove specific properties of a named revision. Do not fix the product, weaken checks,
bootstrap tooling or declare acceptance. This works with a task, a PR, a spec or a user request.

1. **Fix the subject.** Record revision, relevant working changes, build, environment and fixtures.
   List the promised behavior, behavior to preserve, applicable project invariants and material
   questions raised by review. Check `REVIEW.md` or the project's equivalent for rules triggered
   by effects outside the changed package. Use the actual requirement as the oracle, not the implementation,
   an agent's report, or a stale snapshot. Surface conflicting expectations before judging them.
2. **Choose a discriminating check per claim.** Read `VERIFICATION.md` or the project's equivalent,
   relevant instructions, CI and tests. Without a map discover the real commands; do not invent
   them. Keep required checks. Choose the cheapest additional experiment that reaches the risk:

   | Risk | Observe |
   |---|---|
   | Pure rule | Boundary examples or properties with an independent expectation |
   | Integration, storage, queue | Actual collaborators and resulting state, including failure or retry |
   | CLI, API, UI | The built interface and user-visible postcondition, not just build success, HTTP status or a screenshot of a button |
   | Isolation | An authorized fixture succeeds; another isolated identity cannot see or change it, including after warming shared state |
   | Performance | Comparable workload, environment and baseline; state variance and limits |

3. **Try to break it.** Pair the normal case with a counterexample to a material assumption.
   For a fix, reproduce the failure on the base when feasible, then use the same test on the
   candidate. For a regression, distinguish an existing failure from a new or worsened one.
   If a check would pass on the broken version, it cannot establish that claim.
4. **Run and inspect.** Use approved environments and isolated test data. Inspect commands,
   outputs, exit codes and artifacts yourself. For independent verification use a fresh context
   and fresh observations, not the author's account. Label self-verification as such. Never
   substitute it if independence is required. Do not run unsafe operations or change project
   files to obtain a result. Report unavailable prerequisites.
5. **Account for the current result.** A changed input invalidates affected observations. Repeat
   those checks and any mandatory gates. Do not average away flakiness or rerun until green.

## Return evidence, not a test count

For each claim give the source, expected property, exact command or interaction, observed values,
inspectable artifact or concise sanitized output, and remaining gaps. Mark **demonstrated**,
**contradicted**, or **inconclusive**. Separate failed setup from a failed product assertion.
State the narrowest next experiment for unresolved claims. A green unrelated suite, a skipped
required case and an unexamined screenshot do not count as evidence.
