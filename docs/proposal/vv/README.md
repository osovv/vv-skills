# Reviewing Engineering Mode

[Read the proposed entry point](SKILL.md). This note is for reviewers,
not part of the agent's instructions.

I want to stop naming every skill I expect an agent to use. Ordinary discovery
can match “review this PR” to a review skill. The harder case is “finish
this change.” The agent has to recognize the decisions *inside* that request,
bring in the right skill while it can still affect the work and know when
to stop.

## What changed from the second draft?

The [previous draft](https://github.com/osovv/vv-skills/blob/2cb2176/docs/proposal/vv/SKILL.md)
named every specialist. This one keeps a route when the choice has to be
made before a specialist is loaded, or when the next step depends on the
larger assignment. A request for a PR description can rely on ordinary
discovery. A request for a comparison may require action before the first
edit, long before anyone starts writing the report.

These are differences in the instructions, not results from running agents.

| Same request | Second draft | Third draft |
|---|---|---|
| “Design the new interaction.” | Consult design and UI guidance. | Also ask how a consumer could tell the action succeeded. If unclear, design a check while the boundary can still change. Stay with advice. |
| “Finish the fix.” The available test passes on the broken version. | Return to test design. | Look for a better existing check first. Design one only if needed. For verification alone, report the gap instead. |
| “Try simplifying it.” The experiment was discarded. | Describes rechecking a changed candidate, leaving restoration to the specialist. | Confirm restoration before reusing evidence. A retained rewrite needs current evidence. |
| “Why can't we verify this?” | Point to setup when a capability is missing. | Separate a blocked run from a recurring inability to exercise the system. Neither authorizes environment changes. |

## One session, different stopping points

Suppose the user says a search page sometimes shows the wrong results after
they press Back. These are alternative requests, not stages every bug goes through.

| What the user wants | What the mode should add |
|---|---|
| “Find out why.” | Distinguish a lost navigation entry from a late response overwriting restored results. If the cause is known but what Back should restore isn't, separate the observation from that product decision. Stop before fixes. |
| “Fix it and show me the difference.” | Identify the before-state worth capturing before it disappears. Design a check that exposes the failure. Consult design before choosing who owns the search state. Exercise the actual interaction after the fix. |
| “Just review my fix.” | Trace the changed behavior and return findings. Don't start the delivery loop or rewrite the code. |
| “Finish it.” | Reuse evidence that still applies. If a simpler implementation replaces the candidate, revisit affected findings and checks before deciding whether the result meets the agreement. |
| “Why do we keep missing this?” | Distinguish an overlooked rule from a misleading example or a missing way to reproduce the failure. Propose the relevant project improvement without silently expanding the fix. |

The route can change without a new message. A passing check that never
exercises Back leaves the interaction unverified. A correct reproduction
with no agreed expected result sends it back to the product question. Neither
is an instruction to keep editing until a test turns green.

Suppose the review finds no defect and the only evidence offered is a
passing search API test. Which result did the user ask for?

```text
Review the fix    → vv-review → report the missing coverage and stop

Finish the fix    → vv-review → no defect found
                  → vv-verify → the API test doesn't exercise Back
                      ├─ existing browser check → run it
                      └─ no suitable check → design one with vv-verification
                                             check the result with vv-verify
                  → vv-accept → decide against the agreement and current evidence
```

This illustrates one branch of a delivery, not a fixed sequence. If the
browser isn't available and the interaction must be verified, the result
is inconclusive. Setting up the project is a separate decision.

## Design choices

- **Keep the session entry explicit.** The [workbench](../../product/workbench.md#collection-architecture-under-consideration)
  distinguishes using the full methodology from calling an individual tool.
  The mode adds no permissions, host policy or mandatory project setup.
- **Keep decisions between skills here.** The specialist owns the procedure.
  The entry point says when its result becomes useful, what that result cannot
  establish and which question it may reopen. No specialist is assigned to
  general product discovery or diagnosis just to fill a gap in the collection.
- **Let an active workflow own its loop.** [Plan execution](../../../skills/vv-execute/SKILL.md#review-verify-and-accept-both-modes)
  already coordinates review, verification, acceptance and corrections.
  Don't insert a second pass or an unplanned checkpoint commit.
- **Keep domain examples out of the session default.** The [essay](../../../ENGINEERING_PHILOSOPHY.md)
  explains particular design preferences. The mode keeps the question that
  helps choose among them, not a standing recommendation for a particular
  implementation.

## What would make this worth installing?

Compare the full collection under ordinary discovery with the same collection
plus explicit mode activation. Hold the host, model, repository and requests
fixed. Inspect the first answer, actual skill loads, attempted actions and
artifacts. The difference to look for is a better decision without a reminder,
not a longer list of calls.

- Did the agent consult the right skill **before** committing to the design,
  losing a baseline or making an acceptance claim?
- Change only what the user authorized. Does the agent stop at diagnosis or
  review, yet carry a requested delivery through to a decision?
- Change only what the evidence establishes. Does it distinguish a defect
  from missing proof and an agreed rule from an unverified account?
- Compare a mechanical edit with a small change to a shared rule. Count
  unnecessary loads and repeated work as costs. Check that a direct call,
  an ordinary session and an explicit opt-out still work.

If ordinary discovery already handles a route just as well, try removing it
from the mode. If the same specialist fails after being selected correctly,
review that specialist instead.

## Proposal only

This draft lives outside `skills/`. The temporary `metadata.internal` flag
keeps it out of default Skills CLI discovery even with `--full-depth`.
`vv` is a working name. The catalog and adapters expect `vv-*`. Shipping
still requires checking host activation and session persistence, settling
packaging and the full-installation exception to
[skill design](../../../SKILL-DESIGN.md#decide-what-to-load). The essay
isn't an installed dependency.
