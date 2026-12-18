# Oracle Design

## Contents

- [Agent-written tests and reward hacking](#agent-written-tests-and-reward-hacking)
- [Oracle catalog](#oracle-catalog)
- [Selection matrix](#selection-matrix)
- [Reference data](#reference-data)
- [The external-information test](#the-external-information-test)
- [Anti-patterns](#anti-patterns)

An oracle is the mechanism that decides whether an observed result is correct. The hardest part of
verification is not running the code; it is knowing what the right answer is.

## Agent-written tests and reward hacking

You can satisfy the visible check and still miss the requirement. Even in a real integration test, the same misunderstanding can shape the fixture, implementation and assertions.

1. State the obligation from the contract before choosing examples. Distinguish
   an approved example from a snapshot of today's behavior. A characterization
   test records what happens, not whether it should happen.
2. Imagine a shortcut: return a constant, handle only the fixture, skip the write,
   or report success without the effect. Pick the most plausible one and design
   an observation that would distinguish it. Vary an input whose consequence the
   rule actually specifies. Don't invent a stricter rule to defeat a shortcut.
3. Check what actually ran. Inspect changes to fixtures, assertions, snapshots,
   selection filters and skips. A failure disappearing because the case stopped
   running isn't a fix. Preserve independent acceptance cases outside the tuning
   loop when available; don't claim a fresh case was held out if it wasn't.

Test-first development (TDD) can pin down a known defect. Red then green shows
the check discriminated between two versions, not that it captured the right
requirement. Revisit the original acceptance criteria, including anything the
test never observes. If the criteria and test conflict, surface that before edits.

## Oracle catalog

### Example-based oracle

An explicit expected output for a specific input. Cheap and precise for stable, small, fully
specified values. Weak when the expected value is copied from the implementation, when the output is
long prose, or when the example does not cover the risky branch.

### Target or reproduction oracle

A test written to reproduce a specific defect or a specific requirement, not generated from the
current implementation. It answers "does this exact failure still happen?" This is the strongest
cheap oracle for bug fixes.

Write it before the fix, confirm it fails for the reported reason, then fix without editing the
reproduction.

### Property-based oracle

A property that must hold for all generated inputs: round-trip, idempotence, monotonicity,
invariance under a transformation, bounds, ordering, or a relation between input and output.
Property-based testing explores inputs a human would not write.

Try a degenerate implementation against the property. Returning an empty sequence
always satisfies "sorted"; also require the same elements with the same multiplicities.
Check that generated cases reach the relevant conditions, keep the seed and reduce
a failure to a small reproducible example. Sampling isn't proof for all inputs.

### Invariant plus proof oracle

State an invariant from the specification, require the implementation to produce evidence that the
invariant holds, and have a test check the evidence. This is the core of evidence-based testing (see
`evidence.md`).

Recompute the predicate from observable facts. A log repeating the implementation's
verdict is not independent evidence.

### Formal model oracle

Model the state machine or protocol, state the invariant, and let a model checker explore the
reachable states. TLA+ is a common choice; Lean is used for dependent proofs of algorithms.

The oracle is the formal model, and the result is a proof or a counterexample. This is stronger than
examples for state and concurrency claims, and it is only as good as the model (see `formal.md`).

### Runtime and browser oracle

Observe the running system: a screenshot, a video, a DOM state, a network trace, a log marker, a
metric, or a trace. This is often the only oracle that reaches rendering, deployment, and
environment behavior.

Compare the observation with a separately defined expectation. A screenshot shows
what was rendered, not whether a change persisted.

### Human acceptance oracle

A human with the intent decides whether the observed behavior is acceptable. Use it for ambiguous
product semantics, visual craft, and exploratory acceptance. It is expensive and not reproducible at
scale; encode the decision as a fixture, property, or rubric where possible.

### LLM judge or verifier oracle

Another model scores the output against a rubric, or a verifier model scores candidate answers.
Useful for fuzzy or distributional behavior; probabilistic, sensitive to prompt and model version,
and vulnerable to proxy gaming.

Discrete judges can have a high tie rate, and verifier trajectories must be inspected for shortcuts.
Treat an LLM judge as one oracle, not as ground truth.

### Differential oracle

Compare versions or independent implementations from equivalent starting states with the same inputs. Decide whether the contract requires compatibility or whether you're using differences to find questions. Check that both runs completed and that you observed the relevant effects.

Suppose two search engines must return every matching title, in any order. The catalog contains exactly two matches, A and B.

| Observation | Avoid | Prefer |
|---|---|---|
| The comparison command exited successfully. | “Both engines agree.” | Check whether success means it collected both results or actually enforced equality. |
| Both return only A. | “Both are correct.” | Check against the catalog. Both missed B. |
| One returns A, B and the other B, A. | “The new engine regressed.” | Accept both orders. The contract allows either. |
| One returns A, B and the other only A. | “Trust the older engine.” | Use the catalog to identify which result is incomplete. |

Without an independent expectation, report a difference, not a verdict about which version is wrong. If exact compatibility is itself required, a difference in a promised value violates that requirement even if the older behavior looks surprising.

### Metamorphic oracle

Assert a relation between outputs for related inputs, without knowing the exact output: scaling an
input scales the output, permuting inputs permutes outputs, adding a neutral element does not change
the result.

General testing theory, not a specific source. Useful when an exact expected value is unavailable
but a reliable relation exists.

## Selection matrix

| Claim | First check | Complementary evidence | Avoid |
|---|---|---|---|
| A specific bug is fixed | Target or reproduction test | Property that the bug violated | A new happy-path test only |
| A public interface is stable | Contract test | Consumer-driven contract | Unit test of a private helper |
| A value is correct for known inputs | Example-based | Property-based | Snapshot of the implementation's own output |
| A transformation is correct for all inputs | Property-based | Differential against a reference | A handful of examples |
| A state machine cannot reach a bad state | Invariant plus proof | TLA+ model check | A single-path integration test |
| An algorithm is correct | Property-based | Lean or another dependent proof | Example tests only |
| A user can complete a flow | Browser or end-to-end | Recorded video plus DOM assertions | Backend-only test |
| The artifact works in the target environment | Smoke in that environment | Canary or staged rollout | Local unit test |
| A model output is acceptable | Eval with a rubric | Held-out eval plus human review | One manual chat |
| A fuzzy output is acceptable | Human acceptance | LLM judge with calibration | Uncalibrated judge as gate |

## Reference data

For expected values, prefer reference data that comes from the real contract:
official update payloads, provider sandbox responses, recorded production traces with secrets
removed, or approved golden files.

- **Official fixtures:** copy the documented shape, not your own serialization.
- **Approved fixtures:** a human reviews the expected artifact once; the test compares against it.
  Useful for generated output, reports, and rendering.
- **Recorded traces:** capture a real interaction, sanitize it, and replay it. Useful for
  integration and agent behavior.
- **Synthetic minimal fixtures:** construct the smallest input that exercises the property; keep
  them readable.

A fixture is stale when the contract changes and nobody updates it. Treat fixture maintenance as
part of the test.

## The external-information test

Before trusting an oracle, ask:

1. Did this expected value come from the implementation, or from an independent source?
2. Could the implementation change while the oracle stays correct?
3. Could the oracle fail for the reason I care about?
4. Would a wrong implementation be able to satisfy this oracle without doing the work?

If the answer to 1 is "from the implementation", or the answer to 4 is "yes", the oracle is weak.

## Anti-patterns

- Asserting on a full snapshot of your own output.
- Recomputing the expected value with the same function under test.
- A mock that returns exactly what the implementation expects, with no contract check.
- A browser test that walks an unrealistic safe path.
- An LLM judge with no calibration, no held-out set, and no human spot check.
- A test that asserts only that no exception was thrown.
- A test that passes for any input, or that cannot fail for the claimed reason.
- A stale expected value kept alive because "the test is green".
- A test that encodes the current implementation as the specification.
