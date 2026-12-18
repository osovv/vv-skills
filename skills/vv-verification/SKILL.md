---
name: vv-verification
description: Use when designing or changing tests, including regression tests during a fix or feature. Reproduce defects, choose independent expectations or build a verification stack with static checks, live acceptance and formal methods. Use vv-verify to check a specific delivery and report evidence.
---

# Design tests and verification

What must be true? Which failures can we prevent, which should we catch automatically,
and which need observation of the running system?

- **Advice:** propose checks, controls and gaps, marked **not run**. Don't edit or run them.
  For a short answer, spend the word budget on those decisions, not a workflow recap.
- **Build or maintain:** implement and exercise only approved checks and procedures.
  A missing map isn't permission to build one.
- **Verify one delivery:** use `vv-verify` if installed, otherwise exercise the
  approved checks and live scenarios directly. Report evidence, not an acceptance decision.
  Designing a full AI evaluation is a separate task.

## Combine complementary levels of verification

When building or assessing a stack, read [stack setup](references/create-your-verification-stack.md).
Inspect existing protections and gaps across the project. For a single check, start
with its contract and nearby protections; don't redesign the stack.

| Question | Protection |
|---|---|
| Which mistakes can we rule out before execution? | Types, schemas and static analysis |
| Which behavior must survive every change? | Repeatable automated tests with independent expectations |
| Can a consumer accomplish the task on this build? | Live acceptance and exploration through the Agent Harness |
| Which claims extend beyond individual examples? | Properties, models or proofs with explicit assumptions |
| What happens under actual operating conditions? | Runtime observations and measurements |

These are complementary, not ranked. For each material claim, identify a plausible
failure, what would reveal it and what remains unobserved. Combine levels when
they expose different failures. Don't require every level for every claim.

Automate stable checks agents repeat by hand. Where the suite misses a user outcome,
design a [live procedure](references/create-your-verification-stack.md#design-a-live-acceptance-procedure)
using the project's tools for operating the running product. Confirm the build,
use approved access and isolated data, inspect the result and clean up. Report
missing capabilities rather than expanding access or bypassing required approvals.

## Design the observation

1. Follow the governing rule, not current output. Treat a mismatch as a possible
   defect. If requirements conflict, ask. If a test contradicts the spec, surface
   the conflict and stop before changing either.
2. Derive the expectation (oracle) from the contract, independent reference data,
   an invariant or an external observation. Could two correct implementations
   disagree on this assertion? Drop it or flag the missing requirement.
3. Model behavior as `(action, world) → (result, new world, effects)`. Arrange the
   relevant starting conditions, act through a supported interface and observe what
   matters to consumers. Check required changes **and forbidden effects**. An error
   response alone can't show that nothing was published. For a pure transformation
   the result may suffice.
4. Give a known failure and a valid control **under the same rule**. For a threshold,
   give expected results below, at and above it.

## When writing tests

Apply the **Testing Trophy** to applications: rule out invalid states statically,
favor deterministic integration tests at the nearest stable consumer boundary with
real internal collaborators, and reserve end-to-end runs for risks requiring the
assembled system.

When simulating an external system, keep your adapter real if its translation is at risk.
State where the simulation starts. A local test can establish what the client sends, not
what a deployed service accepts or records.

**Test the operation, not its private methods.** Five private steps need zero direct
tests. Don't mock them to verify call order or add production interfaces for mocking.
Honor explicit requirements, not precedent.
Test important algorithms with their own public contract directly when that buys
coverage, precision or faster diagnosis. Still check how the application uses them.
Propose redesign separately.

**Fractal testing:** treat a capability as a small working application. Drive its entry
point with its real internal dependencies. Control the world outside it. Check what
its own contract adds. One level up, use that real capability again, but test the new
ways the composition can fail. Don't replay a covered matrix unless the parent can
fail differently across those cases. Could you replace the internals without editing
the scenario? Assert only what the consumer can rely on.

When a bug escapes, ask what else can go wrong for the same reason. Could one change
at the owner rule out the whole family? Prefer that to a growing list of examples.
Try a different instance of the mistake and a nearby legal case. Propose changes outside
the assignment separately.

Challenge a shortcut that could pass without doing the work. A test double can record
an interaction; it can't tell you what the interaction **should** have been. Use an
independent expectation. Writing the test first doesn't make it independent.

## Retries and concurrency

For competing retries, exercise the real boundary. Write the acceptance predicate
first. Give passing and failing observations for each property without changing the
operation or timing.

Example: for uniqueness alone, the predicate is `stored count ≤ 1`. Counts 0 and 1
pass, 2 fails. Reuse this predicate in the integration test. Only a separate requirement
can rule out zero or constrain a field in the replies. Keep implementation suggestions
outside the assertions.

Before proposing a concurrency test, identify which question the user needs answered:

- **Can the rule ever be violated?** Read [formal methods](references/formal.md) first,
  even if the user gives one example. Identify the possible steps, what each does and
  which orders are allowed. Show how the rule maps to code and what the analysis
  leaves unverified. Don't assume a particular implementation must fail.
- **Can we reproduce this failure?** Force the reported order of operations in the
  affected system and inspect the result after the operations finish. Starting two
  requests together doesn't guarantee overlap. Passing this test covers only that order.

Also use formal methods guidance for other claims about all reachable states
or when examples alone leave a material risk unresolved.

## Guides for unresolved decisions

Skip these when a simple check distinguishes the defect from valid behavior.

- No independent expectation, weak properties or tests that reward shortcuts → [oracles](references/oracles.md).
- Choosing test boundaries, cases or CI stages → [strategy](references/strategy.md).
- Isolating integration tests, driving actions or observing effects → [test support](references/test-support.md).
- Traceability, proof artifacts or disputed confidence → [evidence](references/evidence.md).
- Replacing a suite, mutation testing or pruning fragile checks → [maintenance](references/maintenance.md).

## Execute and report

Apply the same pass condition to every control. Remove assertions that reject valid
outcomes. A simpler scenario can't replace a control under the original conditions.

For authorized work, run the checks and controls in a suitable environment. Reproduce
a defect before a fix and rerun the same check afterwards without weakening it. Turn model
counterexamples into deterministic regression cases. Capture exit codes and inspectable
artifacts. Report flakiness; don't average it away. Use fresh independent verification when
authorized for high-risk, cross-module, security, data or release claims. Never substitute
self-checks for required independence.

For each executed claim report the property, oracle, reproducible steps, artifact, observed
result, residual risk and owner. Name untested consumers and unavailable checks. Show which
failure each protection caught. Keep the project's verification map aligned with the runner
and maintenance triggers; don't generate forwarding skills by default. Write artifacts and
reports in English unless requested otherwise; use the user's language in dialogue.
