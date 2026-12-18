---
name: vv-verification
description: Designs and builds tests and verification strategies. Use when writing regression tests during a fix, choosing how to test a feature, reproducing a defect or planning static checks, live acceptance or formal verification.
---

# Design checks that catch mistakes

Start with a change and a mistake a consumer would notice. What would still look right if the mistake slipped through? What would give it away?

- **Advice:** propose checks, controls and gaps, marked **not run**. Don't edit or run anything. In a short answer, give the decisions rather than a workflow recap.
- **Build or maintain:** implement and exercise only approved checks and procedures. For one test, read the project's verification guidance, contract and nearby checks. Don't redesign the stack or create a missing guide.
- **Verify one delivery:** use `vv-verify` if installed, otherwise exercise the approved checks and live scenarios directly. Report evidence, not an acceptance decision. Designing a full AI evaluation is a separate task.

## Decide what would count as success

Derive the expected outcome (the **oracle**) from the agreed rule, independent reference data or an invariant. Don't copy current output. If requirements conflict, ask. If a test contradicts the specification, surface the conflict and stop before changing either.

Choose a starting state that makes a missed change visible. Act through a supported interface. Check the result, the new state and any required or forbidden effects. For a pure transformation the result may suffice.

Suppose a calendar lets you save a meeting as a draft or send invitations. Both actions save the meeting. Only sending should notify guests.

| Avoid | Prefer | Mistake you can now catch |
|---|---|---|
| Check that saving returned success. | Reopen the calendar from a fresh session and read the meeting back. | Only the screen changed. |
| Check that the invitation service was called. | Send to one guest. Inspect the recipient and meeting details in the outgoing request. | The request named the organizer instead of the guest. |
| Check that no invitation appeared immediately after saving a draft. | Let pending work finish. Check for no outgoing invitation, then send and confirm the same observer sees it. | A background job sent the draft, or the observer never worked. |

Give a failing observation and a valid control under the same rule. For a threshold, give expected results below, at and above it. Could two correct implementations disagree on an assertion? Remove it or flag the missing requirement. Writing the test first doesn't make its expectation independent.

## Choose what runs together

**Prefer integration tests for application behavior (Testing Trophy).** Rule out mistakes with types, schemas and static checks where possible. For the rest, drive the smallest stable interface that exposes the risk. Run the real components behind it, including real storage when persistence matters. Reserve full journeys for risks that need the assembled system. This is a preference, not a quota.

**Simulate external systems, not your own code.** Keep your adapter real and simulate the service across the protocol. A mock of your client can hide a malformed request. Control inputs and time to isolate runs. Don't introduce production interfaces just for mocking.

**Test standalone rules directly.** Exercise an algorithm with its own contract using real inputs and independent expectations, without mocks. Check how the application uses it too. Don't build a suite around each class or private step. Could you replace the internals without rewriting the scenario?

**Apply the same approach at each scale (fractal testing).** Treat a capability as a small working application with a public contract and real internal dependencies. At the next level, use that capability intact. Test what the combination promises that its parts don't. Repeat a case only when it can fail there for a different reason.

Honor explicit project decisions. Don't mistake a common workaround for policy. Propose redesign separately.

## Choose further checks

For a routine test, stop designing once you can distinguish the defect from valid behavior. Read the relevant guide when a question remains. For a project strategy, stack assessment or `VERIFICATION.md`, start with the first row.

| Question | Guide |
|---|---|
| How should contributors design tests, run checks and recognize gaps? | [Verification stack](references/create-your-verification-stack.md) |
| Which cases belong at each boundary or CI stage? | [Strategy](references/strategy.md) |
| How do you isolate runs, drive actions and observe effects? | [Test support](references/test-support.md) |
| Could a shortcut pass, or do two implementations disagree? | [Oracles](references/oracles.md) |
| What requires a running product or an actual recipient? | [Live acceptance](references/create-your-verification-stack.md#design-a-live-acceptance-procedure) |
| Can any allowed sequence violate the rule? | [Formal methods](references/formal.md) |
| What supports a disputed claim or an audit? | [Evidence](references/evidence.md) |
| Can you replace or retire a fragile test without losing protection? | [Maintenance](references/maintenance.md) |

For competing retries, write a pass condition for each property before testing the real boundary. Give passing and failing observations under the same operation and timing. For “at most one,” counts 0 and 1 pass, 2 fails. Only a separate requirement can rule out zero or constrain replies. Reuse the same conditions in the test.

For concurrency, distinguish **reproducing one failure** from **ruling it out in all reachable states**. For reproduction, force the reported order at the real boundary and inspect the result after completion. Starting requests together doesn't ensure overlap. For any-order claims, read the formal guide first, even if given one example. Identify steps, permitted orders, assumptions and how they map to code. Also use the guide when examples leave a material risk unresolved.

## Exercise and report

For authorized work, run the checks and controls. For live checks, confirm the build and permitted access, use isolated data, inspect downstream effects and clean up. Report missing capabilities rather than expanding access.

Reproduce a defect before fixing it and rerun the same check afterwards without weakening it. Turn model counterexamples into deterministic regressions where possible. Ask what else can fail for the same reason. Try another instance and a nearby legal case. Prefer preventing the whole class of mistakes at its source. Propose changes outside scope separately.

Capture exit codes and inspectable artifacts. Report flakiness rather than averaging it away. Use fresh independent verification when authorized for high-risk, cross-module, security, data or release claims. Never substitute self-checks for required independence.

For each executed claim report the property, oracle, reproducible steps, artifact, observed result, residual risk and owner. Identify which failure each check caught, untested consumers and unavailable checks. Keep project guidance aligned with changes in how to verify behavior. Write artifacts and reports in English unless requested otherwise; use the user's language in dialogue.
