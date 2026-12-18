---
name: vv-verify
description: Use to check a specific change before reporting it works, including after your own implementation or a correction. Run relevant checks, observe live behavior when needed and report evidence and gaps. For test design use vv-verification instead.
---

# Verify the result

Prove or disprove specific properties of a named revision. Do not fix the product, weaken checks,
bootstrap tooling or declare acceptance. This works with a task, a PR, a spec or a user request.

1. **Identify the subject.** Record revision, relevant working changes, build, environment and
   fixtures. Confirm the artifact you can exercise comes from that state, not a different build.
   List the promised behavior, behavior to preserve, applicable project invariants and material
   questions raised by review. Check `REVIEW.md` or the project's equivalent for rules triggered
   by effects outside the changed package. Derive expected results from the requirement, not the
   implementation, an agent's report or a stale snapshot. If expectations conflict, identify
   the disputed property and ask for resolution before judging it.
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

   For live acceptance, perform the task yourself through the Agent Harness or
   supported interface. Use isolated data, inspect the outcome and clean up only
   resources owned by the run. Don't substitute a test report for a required interaction.
   Confirm the actual client route and running instance, especially with concurrent
   checkouts. If choosing a probe for a CLI, API, browser, worker or persistent state,
   consult [surface probes](references/surface-probes.md). Skip it for pure rules.

3. **Try to break it.** Pair the normal case with a counterexample to a material assumption.
   For a fix, reproduce the failure on the base when feasible, then use the same test on the
   candidate. For a regression, distinguish an existing failure from a new or worsened one.
   If a check would pass on the broken version, it cannot establish that claim.
   Keep a failing observation visible until explained or disproved. Replacing the
   check doesn't resolve the contradiction.
4. **Run and inspect.** Use approved environments and isolated test data. Inspect commands,
   outputs, exit codes and artifacts yourself. For independent verification use a fresh context
   and fresh observations, not the author's account. Label self-verification as such. Never
   substitute it if independence is required. Do not run unsafe operations or change project
   files to obtain a result. Report unavailable prerequisites.
5. **Account for the current result.** A changed input invalidates affected observations. Repeat
   those checks and any mandatory gates. Do not average away flakiness or rerun until green.

## Return evidence, not a test count

Account for every claim, including skipped ones. Give its source, expected property, exact command
or interaction, observed values, inspectable artifact or concise sanitized output, and limits.
Distinguish a proposed experiment from a run. Classify each claim:

- **Demonstrated:** the check reached the target behavior, matched the expected result and
  distinguished it from the bad case.
- **Contradicted:** the observation on the correct target violates the expected property.
- **Inconclusive:** the target, expectation or evidence is insufficient. Name the missing input or
  smallest next experiment. A setup failure isn't a product failure; a green unrelated suite
  isn't a pass.
