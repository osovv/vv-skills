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

1. State the observable claim, boundary and failure mode, including behavior to preserve.
   Ask about unsettled business decisions. If a test contradicts the spec, surface the
   conflict and stop before changing either.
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
   give expected results below, at and above it. Don't extend an assertion to a different
   operation or timing unless the contract covers it.

## Choose depth by the decision

For retries, separate the durable effect from the reply. Exercise competing attempts at
the real boundary. Test the oracle itself with permitted and forbidden observations:
“no duplicates” allows zero or one record and rejects two; “exactly one” also rejects
zero. Independently check only the promised reply fields. Don't turn a suggested storage
design, transport status or retry policy into a requirement, even in a control.

For state machines, concurrency, protocols, permissions, money or distributed flows,
consult [formal methods](references/formal.md). State the invariant and its mapping to code.
If formal tools are disproportionate or unavailable, name the alternative and its limits.

Otherwise a straightforward rule needs no guide. Open the following only for unresolved
decisions. Skip oracle and strategy lookups if the requirement and boundary settle both.

- Setting up a project runner and `VERIFICATION.md` → [stack setup](references/create-your-verification-stack.md).
- No obvious independent expectation → [oracle selection](references/oracles.md).
- Choosing between test levels, costs or CI stages → [strategy](references/strategy.md).
- Traceability, proof artifacts or disputed confidence → [evidence](references/evidence.md).
- Stale, flaky, slow or redundant checks → [maintenance](references/maintenance.md).

## Execute and report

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
