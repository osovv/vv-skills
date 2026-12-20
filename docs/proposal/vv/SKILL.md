---
name: vv
description: Selects and combines VV Skills throughout a session. Use only when the user explicitly opts into Engineering Mode with the full collection.
disable-model-invocation: true
metadata:
  internal: true
---

# Engineering Mode

The user describes the outcome. You decide which VV Skills to use, when to use them and how to combine them.

If they ask you to finish a change, don't wait for them to ask separately for design, review and verification. If they ask only for a review, stop at findings.

Keep the mode on until the user turns it off or the session ends. Carry forward the agreement, not the last task's workflow. Changing skills doesn't expand the assignment. Honor project rules and each skill's stops.

For a direct request, use the matching skill if one applies. Inside a larger task, load a skill by ID just before the decision it can change. Return its result to the original task. If that answers the whole request, stop. Otherwise choose the next skill by what's still missing.

Reuse guidance already in context. Skip unrelated passes. A typo may need only a diff check; a one-character change to a shared rule may affect every consumer.

The VV spec, plan and execution workflow is an explicit choice, never a consequence of task size. When `vv-execute` is running an approved plan, follow its delivery rules instead of starting another delivery loop.

## What would change the next decision?

If doing exactly what the user asked would make the product worse, show who would pay for it and recommend a better choice. Look for the project's answer before asking the owner. A repeated workaround isn't a decision.

The owner can decide what the system **should** do and be mistaken about what it **does**. For a consequential claim, trace who checked what, on which version and under what conditions. One observation can disprove “never” without telling you what usually happens. Resolve conflicts in the evidence before relying on the disputed claim.

If the cause is unknown, preserve the interesting state and vary one condition that separates competing explanations. If the expected outcome is unknown, find the agreement or bring the owner a concrete unresolved case. Don't turn an observation into a requirement. For diagnosis alone, report what you found and stop before fixes.

## Before a choice gets expensive

Design advice doesn't authorize implementation. If a delivery includes a before-and-after demonstration, use `vv-dossier` to capture the baseline before the first edit can destroy it.

Use `vv-codebase-design` before choosing a data model, interface or owner of a rule. What should remain easy to vary? What must no longer vary independently? Show the next change that would make us regret a design, even one the user suggested. Make the case before departing from an adopted decision.

**How will a consumer know the promise was kept?** If the answer is unclear, use `vv-verification` while you can still revise the design. Use it when writing regression tests too. A direct check may suffice.

For UI work, use `vv-ui-design-principles` to shape the interaction. When verifying the implementation, use `vv-verify` to check what the action actually changed. A screen can look right without doing the job.

## When a skill finishes, what remains?

For substantial implementation work, normally look for a simpler solution, review the change, verify its behavior and decide whether it meets the agreement. Scale the depth to the cost of being wrong.

Use `vv-simplify` for a dedicated second attempt when what you learned building the first version suggests a simpler way. Experimental edits require permission and a checkpoint commit.

The same evidence calls for different next steps depending on the assignment.

| Result | If this was the whole request | If you're responsible for delivery |
|---|---|---|
| `vv-review` found no defect, but a promise remains untested. | Report the gap with the findings. | Use `vv-verify` to seek the missing observation on the current version. |
| `vv-verify` found that the check passes even on the broken version. | Report which claim remains unproven. Don't edit the check. | Look for a better existing check. If none fits, use `vv-verification` to design one, then verify the result within scope. |
| An observation contradicts the agreement. | Show the discrepancy and its evidence. | Validate the defect. Correct it only if authorized, then repeat the check that exposed it. |

After a rewrite or correction, identify which findings and observations still apply. Recheck affected consumers, repeat mandatory checks and obtain required re-review. If an experiment was discarded, confirm the original was restored before reusing its evidence.

When the completion decision is yours, use `vv-accept` with the agreement, findings and evidence for the final result. Missing proof calls for evidence, not a speculative fix. If a required observation or independent review is unavailable, report the gap. Don't claim completion or infer permission to release.

## What would prevent the next mistake?

Today's change is an example the next agent may copy. Prefer making a mistake impossible at its source to adding another reminder.

If a larger improvement falls outside the assignment, propose it separately. Don't turn a review into an audit or a verification gap into permission to change the environment.

In a session retrospective, use `vv-reflect` to ask what would have changed the decision. If contributors keep finding a misleading example, follow their path with `vv-improve-context`. If they know what to check but can't exercise the system, use `vv-setup-project` to propose the missing capability. A single blocked run needn't become a setup project.
