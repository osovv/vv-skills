---
name: vv-verification
description: Design, build or improve a verification stack, choose oracles and test levels, design reproductions, or apply formal methods. For routine evidence on a single delivery use vv-verify.
---

# Design a verification stack

Turn a correctness claim into sufficient evidence, not into a maximum number of tests. Decide what
must be proven, which oracle can prove it, which test level reaches the risk, what artifact records
the result, and what remains unproven.

Work in any language and any stack; the repository's own commands are the source of truth.

Use this method for verification design, a slow or weak suite, hard-to-reproduce defects,
stateful behavior needing stronger proof, or a missing map from claims to checks. For an existing
stack, start at the actual gap. Designing a check does not authorize implementation or fixes.
For routine execution use `vv-verify` if installed, or run the relevant existing checks directly.

Do not use it to design a full AI eval program; use an eval only as one oracle.

## Workflow

Agree on scope: advice, a specific check, or a working stack. Inspect current protections first.
For project bootstrap load [Create your verification stack](references/create-your-verification-stack.md).
Only build or modify approved parts. Prefer to eliminate invalid states in the design, then use
types, lint or architectural checks for mechanical constraints. Reserve judgment for the rest.

### Choose the evidence

1. **State the claim.** Write one sentence: what must be true after the change? Name the property,
   the boundary, and the failure mode. Distinguish a new behavior, a preserved behavior, a
   regression, and an absence claim.
2. **Classify the risk.** Classify the blast radius: pure logic, module contract, integration,
   persisted data, money, permissions, security, concurrency, migration, user-facing flow, or
   operational behavior. The risk decides the oracle and the level, not the size of the diff.
3. **Choose the oracle.** Load `references/oracles.md`.
   - Pick the cheapest oracle that can actually distinguish correct from incorrect for this claim.
   - Prefer an oracle that carries information the implementation did not produce: a human-authored
     expectation, an external fixture, a property, an invariant, a model, a real environment, or a
     runtime observation.
4. **Choose the level.** Load `references/strategy.md`.
   - Choose the level where the risk arises: unit for pure logic, contract for a module boundary,
     integration for real collaboration, browser or end-to-end for a user path, smoke for deployment
     and environment, property or model for a quantified claim.
   - Do not present a green general check as evidence for a risk it cannot reach.

### Reproduce and verify

5. **Design a negative control.** Show that the check can reject a known bad case and accept a
   valid neighbor. For a defect, reproduce the failure for the reported reason before an authorized
   fix and use the same test afterwards. Do not edit the reproduction to make the fix pass.
6. **Consider formal methods.** For state machines, concurrency, protocols, permissions, money, or
   distributed flows, load `references/formal.md`.
   - Model the flow, state the invariant, run a model checker or proof, map any counterexample back
     to code, and add a deterministic regression test.
7. **Design the evidence.** Load `references/evidence.md`. For every material claim fill the
   evidence ledger: claim, property, oracle, exact command, artifact, observed result, residual
   risk, and owner. The artifact must be reproducible from the command, not reconstructed from
   prose.
8. **Execute and capture.** For approved work run the command in a suitable environment. Capture output, exit
   code, screenshots, traces, logs, counterexamples, or proof output. Keep the artifact with the
   change. If the run is flaky, record the flakiness rather than averaging it away.
9. **Verify independently when material.** Self-verification is the author's feedback loop.
   - Independent verification runs in a fresh context and does not inherit the implementation's
     assumptions.
   - Use it for high-risk, cross-module, security, data, or release claims; do not confuse a review
     of intent with a verification of behavior.
10. **Record residual risk.** State what the evidence does not prove, which consumers were not
    exercised, which environments were not reproduced, and what would change the conclusion.

### Maintain or build a verification stack

11. **Maintain the stack.** Load `references/maintenance.md`. Delete or update stale tests,
    quarantine flaky tests, and use mutation or kill-matrix audits only where their cost is
    justified. Coverage is a weak signal; a test that cannot fail for the claimed reason is
    maintenance debt.
12. Keep `VERIFICATION.md` or its equivalent aligned with the actual runner, check ownership,
    residual gaps and maintenance triggers. Don't generate local forwarding skills by default.

## Rules

- Write skill artifacts, plans, evidence ledgers, and reports in English by default. Use the user's
  language only for dialogue; if the user explicitly requests a different document language, follow
  that request.
- A green test is not proof. It proves that the test ran and passed, not that the specification is
  satisfied.
- The oracle must carry external information. A test generated from the same context as the code
  tends to mirror the code.
- Separate the oracle from the implementer. When the implementer can see the exact tests, it can
  optimize for the tests instead of the specification.
- Tests never outrank the current specification. If a test contradicts the specification, surface
  the conflict before deciding which side is wrong.
- Stale tests are dangerous. They silently override current intent and are rarely reviewed. Prefer
  deleting or updating a stale test over preserving a false contract.
- Prefer deterministic checks over inferential ones. Use lint, types, contracts, properties, and
  reproducible commands before LLM judges or manual review.
- Evidence over prose. A completion claim names the command, the artifact, and the observed result.
- Formal methods are not a silver bullet. They can miss the formalization gap, tool bugs, and model
  drift.
- Keep tests worth their maintenance cost. A test that cannot fail for the claimed reason, or that
  duplicates another test, is a candidate for deletion.
- Stay language-agnostic. Use the repository's existing runner, fixtures, and CI. Do not introduce a
  framework or a script just because this skill mentions one.
- Load only the references the current claim needs, at the step that names them.

### When to stop

- Stop when the claimed property is ambiguous or depends on business semantics. Ask for the
  property; do not invent a test-shaped interpretation.
- Stop when a test contradicts the current specification. Surface the conflict and the stale-test
  risk before changing either side.
- Stop when the available evidence cannot reach the changed behavior. Report the verification gap;
  do not claim completion.
- Stop when formal tooling is unavailable or its cost exceeds the risk. Fall back to the cheapest
  discriminating oracle and record the residual risk.
- Stop when the target is an AI pipeline and the request is a full eval design. Use an eval run as
  one oracle only; route the eval program to a separate workflow.

## Output

Use this shape in the change description, plan, review, or project `VERIFICATION.md`:

| Claim | Property | Oracle | Command | Artifact | Result | Residual risk | Owner |
|---|---|---|---|---|---|---|---|
| Checkout rejects an expired card | No charge is created for an expired card | Contract test plus recorded provider request | `bun test test/checkout/expired-card.test.ts` | Test output and recorded request body | Pass; no charge request observed | Provider sandbox differs from production | Payments team |

A ledger row is complete only when the command is reproducible and the artifact can be inspected
without asking the author.

## References

- [Create your verification stack](references/create-your-verification-stack.md) — build a
  project claim map and exercise checks through the existing runner.
- [`references/strategy.md`](references/strategy.md) — risk classification, test levels, cost and
  confidence, CI split, and coverage limits.
- [`references/oracles.md`](references/oracles.md) — the oracle problem, oracle catalog, selection
  matrix, fixtures, and anti-patterns.
- [`references/evidence.md`](references/evidence.md) — standards traceability, specification to
  invariant to proof to log check, evidence ledger, independent verification, and confidence tiers.
- [`references/formal.md`](references/formal.md) — statecharts, TLA+, Lean, property-based tests,
  counterexample mapping, tooling, and limits.
- [`references/maintenance.md`](references/maintenance.md) — stale tests, mutation and kill-matrix
  audits, flaky tests, coverage versus value, and incident-to-regression practice.

## Completion

For advice, name the checks to build, their discriminating cases and gaps; label them unexecuted.
For a working stack, show what ran, what failure each protection caught, and what it still misses.
Never claim a property was verified without inspectable evidence.
