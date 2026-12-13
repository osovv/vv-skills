---
name: vv-verification
description: Design, build or maintain a verification stack across static checks, automated tests, live acceptance and formal methods. Choose oracles, write behavioral tests or reproduce defects. Use vv-verify to exercise one delivery and report evidence.
---

# Build a verification stack

What must be true? Which failures can we prevent, which should we catch automatically,
and which need observation of the running system?

- **Advice:** propose checks, controls and gaps, marked **not run**. Don't edit or run them.
  For a short answer, spend the word budget on those decisions, not a workflow recap.
- **Build or maintain:** implement and exercise only approved checks and procedures.
  A missing map isn't permission to build one.
- **Verify one delivery:** use `vv-verify` if installed, otherwise exercise the
  approved checks and live scenarios directly. Report evidence, not a release decision.

## Combine complementary levels of verification

When building or assessing a stack, read [stack setup](references/create-your-verification-stack.md).
Inspect existing protections and gaps across the project. For a single check, start
with its contract and nearby protections; don't redesign the stack.

| Question | Protection |
|---|---|
| Which mistakes can we rule out before execution? | Types, schemas and static analysis |
| Which behavior must survive every change? | Repeatable automated tests with independent expectations |
| Can a consumer accomplish the task on this build? | A harness for agent-led live acceptance and exploration |
| Which claims extend beyond individual examples? | Properties, models or proofs with explicit assumptions |
| What happens under actual operating conditions? | Runtime observations and measurements |

These are complementary, not ranked. For each material claim, identify a plausible
failure, what would reveal it and what remains unobserved. Combine levels when
they expose different failures. Don't require every level for every claim.

Look for gaps in both directions. If agents repeatedly replay routine regressions,
automate the stable assertions and keep the harness for exploration. If a green
suite leaves a user journey unobserved, exercise it through the project's harness.
Use approved access and isolated data, confirm the build, inspect the outcome and
clean up. Report missing capabilities rather than expanding access. A live run
doesn't replace required human approval.

## Design the observation

1. If the code behaves differently from the stated rule, use the rule to set the
   expected result. Treat the observed difference as a possible defect. If requirements
   conflict, ask before choosing.
   If a test contradicts the spec, surface the conflict and stop before changing either.
2. Derive each expected result (oracle) from the contract, an independent fixture,
   property, invariant or external observation. Separate required outcomes from suggested
   mechanisms. Ask: could two correct implementations disagree on this assertion? If so,
   drop it or flag the missing requirement. Prefer deterministic checks at supported boundaries.
3. Model behavior as `(action, world) → (result, new world, effects)`. Arrange the
   relevant starting conditions, act through a supported interface and observe what
   matters to consumers. Check required changes **and forbidden effects**. An error
   response alone can't show that nothing was published. For a pure transformation
   the result may suffice.
4. Give a known failure and a valid control **under the same rule**. For a threshold,
   give expected results below, at and above it.

## When writing tests

Use the **Testing Trophy** for applications:
exclude invalid states by design, enforce mechanical rules statically, then center the
suite on integration tests through the nearest stable consumer boundary with real
internal collaborators. Reserve end-to-end runs for risks that require the assembled
system.

**Do not add unit tests by default.** Honor explicit project requirements, but
nearby unit tests are precedent, not a mandate. Copying them can lock in private
design choices and leave the product path untested. Don't expose internals or add
production interfaces for mocking.

Justify any proposed exception: name the independently specified public algorithm,
the consequential cases it needs, and why static checks and a realistic integration
scenario would leave a material gap. If you can't, test the consumer path instead.
Where the application composes that algorithm, still check the wiring.

Apply **fractal testing** at every scale. Look for existing protection first. Test
what this boundary adds; carry a representative case through the parent to check
composition, not the whole input matrix. Repeat a variation only if it can fail
differently here. Could the implementation be replaced without editing the scenario?
Assert on the contract, not private methods, call order or representation unless
the contract itself requires that observation.

When writing both code and tests, ask how a shortcut could pass without doing the
work. Challenge it with an independent observation or a fresh case. Writing the test
first doesn't make its expectation independent.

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

Also read the guide for other claims about all reachable states or when examples
alone leave a material risk unresolved.

## Guides for unresolved decisions

Skip these when a simple check distinguishes the defect from valid behavior.

- No independent expectation, weak properties or tests that reward shortcuts → [oracles](references/oracles.md).
- Dividing guarantees across levels or CI stages → [strategy](references/strategy.md).
- Live acceptance, controlled effects or fixtures → [agent harness](references/harness.md).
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
