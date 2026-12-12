---
name: vv-verification
description: Design, build or improve a verification stack, choose oracles and test levels, design reproductions, or apply formal methods. For routine evidence on a single delivery use vv-verify.
---

# Design a verification stack

Design a check that distinguishes the required behavior from a plausible failure. Use the
repository's own runner, fixtures and CI. A missing map is not permission to scaffold a stack.

## Choose the assignment

Inspect current protections and agree on the scope before acting. Load only the references
needed for the current claim.

- **Advice or check design:** choose the evidence, then return a proposal. Don't edit files,
  run the proposed experiments or report predicted results as observations.
- **Build or maintain:** implement and exercise only the approved checks or infrastructure.
  For project bootstrap load [Create your verification stack](references/create-your-verification-stack.md).
  For an existing suite, start with the actual gap, slow path or stale case.
- **Routine verification of one delivery:** use `vv-verify` if installed, or run the relevant
  existing checks directly. An eval can be one oracle; full AI eval design is a separate task.

## Choose the evidence

1. **State the claim.** Write one sentence: what must be true after the change? Name the property,
   the boundary, and the failure mode. Distinguish a new behavior, a preserved behavior, a
   regression, and an absence claim. If the property depends on an unsettled business decision,
   ask for it. If an existing test contradicts the current spec, surface the conflict and stop
   before changing either side.
2. **Classify the risk.** Identify the affected boundary: pure logic, module contract, integration,
   persisted data, money, permissions, security, concurrency, migration, user-facing flow, or
   operational behavior. The risk decides the oracle and the level, not the size of the diff.
3. **Choose the oracle.** Use `references/oracles.md` to identify a source of truth independent
   of the implementation and its author: an agreed expectation, external fixture, property,
   invariant, model or real-world observation. Prefer the cheapest discriminating deterministic
   check over manual review or model judgment.
4. **Choose the level.** Use `references/strategy.md` to match the check to the risk. Prefer to
   exclude invalid states by design, then use types, lint or architecture checks for mechanical
   constraints.
   - Choose the level where the risk arises: unit for pure logic, contract for a module boundary,
     integration for real collaboration, browser or end-to-end for a user path, smoke for deployment
     and environment, property or model for a quantified claim.
   - Test observable behavior through a supported boundary. Don't prescribe new production
     interfaces solely to mock private steps. If a real rule is entangled with infrastructure,
     compare the cost of a boundary test with isolating the decision (`vv-codebase-design` if
     available). A proposed redesign needs separate authorization.
   - Do not present a green general check as evidence for a risk it cannot reach.
5. **Choose controls.** Specify a known bad case, the precise reason it should fail and a valid
   neighbor that must still pass. For state machines, concurrency, protocols, permissions, money
   or distributed flows, consult `references/formal.md`. State the invariant and how the model
   maps to real code. If tooling is unavailable or disproportionate, choose a feasible alternative
   and name what remains unproven.
6. **Plan evidence.** Use `references/evidence.md` to specify the command, artifact, owner and
   limits of each claim. For advice, go directly to [Output](#output).

## Build or maintain within the approved scope

- For a defect, reproduce it for the expected reason before an authorized fix. Run the same
  check afterwards. Never weaken the reproduction to obtain a pass. For a formal check, run
  the model or proof, map counterexamples to code and capture a deterministic regression case.
- Run the check and controls in a suitable environment. Capture exit codes and inspectable
  results such as traces, screenshots, counterexamples or proof output. Report flaky results
  rather than averaging them away. If the check misses the behavior, report the gap, not success.
- For high-risk, cross-module, security, data or release claims, use independent verification
  in a fresh context when authorized. Never replace required independence with the author's
  self-check or a review of intent. Report unavailable independent verification.
- For suite maintenance use `references/maintenance.md`. Within scope, update or delete
  confirmed stale tests, quarantine flaky ones and consider removing redundant checks.
  Use mutation or kill-matrix audits only where justified. Line coverage alone doesn't establish
  that a check would catch a defect.
- Align `VERIFICATION.md` or its equivalent with the real runner, owners, residual gaps and
  maintenance triggers. Don't generate local forwarding skills by default.

## Output

Use English for artifacts and reports unless requested otherwise. Use the user's language for
dialogue. For advice, return the proposed checks, controls and gaps, marked **not run**.
For executed checks give one evidence row per material claim:

| Claim | Property | Oracle | Command | Artifact | Result | Residual risk | Owner |
|---|---|---|---|---|---|---|---|
| Checkout rejects an expired card | No charge is created for an expired card | Contract test plus recorded provider request | `bun test test/checkout/expired-card.test.ts` | Test output and recorded request body | Pass; no charge request observed | Provider sandbox differs from production | Payments team |

A row is complete only if the command is reproducible and another person can inspect the artifact.
Name any untested consumers or environments and what could change the conclusion. For a working
stack, show which failure each protection actually caught, not just a list of passing commands.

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
