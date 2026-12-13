# Test Maintenance

A verification stack decays. Tests become stale, duplicate, flaky, or slower than the value they
provide. Maintenance is part of verification, not an afterthought.

## Stale tests

A stale test encodes an old contract. It can silently override the current specification because a
failing implementation is "wrong" by the test's definition.

This is a real specification-drift risk: tests can take priority over the specification, especially
test suites nobody remembers or reviews.

Policy:

1. Every test should name the property or requirement it protects.
2. Surface conflicts with the specification before changing either side. After an agreed
   requirement change, reconcile affected checks within the approved scope.
3. If a test cannot fail for the claimed reason, find out what it actually protects.
4. Compare apparent duplicates before choosing which to keep.
5. A test written for a one-off investigation is not a permanent regression test unless it is
   promoted deliberately.

A useful pruning instruction is a bounded, reviewable goal: instead of "clean up the tests", ask for
"remove the least useful tests while keeping the critical claims covered". The principle is a
measurable outcome, not a vague tidy-up.

## Mutation testing and kill matrix

Mutation testing changes the implementation in small ways and checks whether a test fails.
A kill matrix records which test detects which change. If a mutation survives, check that
it changes promised behavior and that the relevant test ran before concluding there's a gap.

Use mutation testing as a targeted audit:

- On a critical module where the test suite is large and its value is unclear.
- Before deleting tests, to see which ones are load-bearing.
- After a defect escapes, to check whether the existing tests would have caught the class of defect.

Do not run full mutation testing on every change. Aggressive mutation testing can be extremely
expensive, with a poor return on tokens and time. A kill matrix is a scalpel, not a default gate.

Identical results on sampled mutations don't prove redundancy. Check for distinct
consumers, environments, required gates and diagnostic value before pruning.

## Flaky tests

A flaky test is worse than a missing test because it trains everyone to ignore failures.

- Keep required gates. If quarantine is approved, keep the gap visible and assign an owner.
- Fix the cause: time, ordering, shared state, network, randomness, or an unstated environment
  assumption.
- If a narrower deterministic check can cover part of the risk, name what still requires
  the original environment. Don't count partial coverage as a replacement.
- Never average a flaky test into "mostly passing".

## Coverage versus value

Coverage is a map of executed lines, not a measure of verified behavior. Use it to find unexercised
code, then ask what claim that code needs. Do not use a coverage target as evidence for correctness,
and do not preserve a low-value test just because it raises a number.

A useful review question: "If this test were deleted, which defect would escape?" If the answer is
"none that another test would not catch", the test is a candidate for deletion.

## Incident to regression test

Every production incident should produce a regression test or eval that fails before the fix and
passes after it. The test should reproduce the class of failure, not only the exact symptom. Keep it
in the permanent set.

If the incident cannot be reproduced deterministically, record the environment and the evidence, and
add the closest deterministic check.

The incident becomes a new requirement or eval, and the loop returns to the specification. The test
is the memory of the failure.

## Test-code quality

Test code is code. Apply the same standards:

- Arrange, act, assert in a readable order.
- One reason to fail per test where practical.
- No hidden sleeps, real network calls, or shared mutable state in the deterministic suite.
- Assert on structured values, not long unstable prose.
- Make the failure message name the property and the observed value.
- Keep fixtures small and owned; a fixture that nobody understands is a liability.
- Exercise the supported interface even when a private helper contains the decision.

## Compare protection before replacing tests

When a refactor breaks a unit test, check for a real regression first. If only
private wiring changed, prefer moving the guarantee to a supported boundary over
rewriting the test around new internals. Propose the move if it's outside scope.
Don't retire the old check until the replacement demonstrates the same protection.

Map existing scenarios to obligations and known failures, not production classes.
Choose a representative slice. Run the candidate alongside the existing checks
before retiring any protection. In an approved isolated environment, compare:

| Control | Expected signal | Investigate |
|---|---|---|
| Known good behavior | Both pass | Setup failures, stale expectations |
| Historical regression or targeted mutation | The relevant assertion fails | Missed defect, wrong failure reason or equivalent mutation |
| Different implementation satisfying the same contract | Scenarios still pass | Assertions coupled to internals or a missed obligation |

Use an existing equivalent revision or alternate implementation when available.
If you can only inspect a hypothetical rewrite, label that judgment untested.
Distinguish updating a driver from rewriting business expectations. Compare
runtime, isolation, readability and how easily a failure can be diagnosed.

Retain unique protections and mandatory gates. With pruning in scope, remove or
merge confirmed duplicates, rerun affected checks and record remaining gaps.

Do not prune by coverage alone. Do not keep a test because it is old, green, or expensive to
understand. Keep it because it protects a claim.

## Anti-patterns

- Keeping a stale test because "it passes".
- Adding a test for every line of implementation.
- Treating a coverage percentage as a correctness claim.
- Running mutation testing on every change and calling the cost "quality".
- Ignoring a flaky test until it blocks a release.
- Fixing an incident without a regression test.
- A test that fails for an unrelated reason and is retried until green.
- A test suite nobody can run locally.
