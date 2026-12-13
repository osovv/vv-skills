---
name: vv-verification
description: Design, build or maintain a verification stack, choose oracles and test levels, design reproductions or apply formal methods. Use vv-verify for routine checks on one delivery.
---

# Design a verification stack

What would distinguish the required behavior from a plausible failure? Inspect the
repository's actual runner, fixtures and CI. A missing map isn't permission to build one.

- **Advice:** propose checks, controls and gaps, marked **not run**. Don't edit or run them.
  For a short answer, spend the word budget on those decisions, not a workflow recap.
- **Build or maintain:** implement and exercise only approved checks or infrastructure.
- **Verify one delivery:** use `vv-verify` if installed, or run the relevant existing
  checks directly. Designing a full AI evaluation is a separate task.

## Design the check

1. Separate the required behavior from what the implementation does today. When a
   stated rule and an observed result differ, use the rule as the expectation and the
   observation as a possible failure. If requirements conflict, ask before choosing.
   If a test contradicts the spec, surface the conflict and stop before changing either.
2. Derive each expected result (oracle) from the contract, an independent fixture,
   property, invariant or external observation. Separate required outcomes from suggested
   mechanisms. Ask: could two correct implementations disagree on this assertion? If so,
   drop it or flag the missing requirement. Prefer deterministic checks at supported boundaries.
3. Use the cheapest level that reaches the risk. Exclude invalid states by design or
   check mechanical constraints with types or lint. Exercise pure rules with unit tests,
   public boundaries with contract tests, real collaborators with integration tests,
   user paths in the browser or end to end, deployments with smoke checks and quantified
   claims with properties or models. Don't introduce production interfaces for mocking.
   If isolating a decision would help, compare the cost with a boundary test, consult
   `vv-codebase-design` if useful and available, and propose redesign separately.
4. Give a known failure and a valid control **under the same rule**. For a threshold,
   give expected results below, at and above it.

## Choose depth by the claim

For retries, exercise competing attempts at the real boundary. Write the acceptance
predicate first. For each promised property, give one allowed observation and one that
would fail **that predicate**, keeping the same scenario. Use these as controls rather
than introducing a different operation or timing.

Example: for uniqueness alone, the predicate is `stored count ≤ 1`. Counts 0 and 1
pass, 2 fails. Reuse this predicate in the integration test. Only a separate requirement
can rule out zero or constrain a field in the replies. Keep implementation suggestions
outside the assertions.

For concurrency, decide which question the user asked **before** proposing a test:

- **Safety across orderings or reachable states:** read [formal methods](references/formal.md)
  first, even if the user gives a specific schedule. Identify the legal steps and what
  each step actually does. Don't assume a particular implementation must fail.
  Map the invariant to code and state the limits of the argument.
- **Reproduce one failure:** force the reported order at the real boundary and inspect
  the settled result. Starting two requests together doesn't guarantee overlap.
  A passing schedule doesn't establish safety under other orderings.

Use the same formal guide for other state-space claims or material risks that examples
can't resolve.

For a straightforward rule, stop when the check distinguishes the defect from valid
behavior. Open the following only for unresolved decisions.

- Setting up a project runner and `VERIFICATION.md` → [stack setup](references/create-your-verification-stack.md).
- No obvious independent expectation → [oracle selection](references/oracles.md).
- Choosing between test levels, costs or CI stages → [strategy](references/strategy.md).
- Traceability, proof artifacts or disputed confidence → [evidence](references/evidence.md).
- Stale, flaky, slow or redundant checks → [maintenance](references/maintenance.md).

## Execute and report

Before reporting, apply the same predicate to every control. Remove extra assertions
that reject valid outcomes. A simpler scenario can't replace a control under the
original conditions.

For authorized work, run the checks and controls in a suitable environment. Reproduce
a defect before a fix and rerun the same check afterwards without weakening it. Turn model
counterexamples into deterministic regression cases. Capture exit codes and inspectable
artifacts. Report flakiness; don't average it away. Use fresh independent verification when
authorized for high-risk, cross-module, security, data or release claims. Never substitute
self-checks for required independence.

For each executed claim report the property, oracle, reproducible command, artifact, observed
result, residual risk and owner. Name untested consumers and unavailable checks. Show which
failure each protection caught. Keep the project's verification map aligned with the runner
and maintenance triggers; don't generate forwarding skills by default. Write artifacts and
reports in English unless requested otherwise; use the user's language in dialogue.
