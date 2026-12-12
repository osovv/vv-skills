---
name: vv-accept
description: As the controller, decide whether a specific delivery satisfies the original task, using review findings, mandatory gates and verification evidence. Use for acceptance, not a fresh audit or permission to fix or merge.
---

# Accept a delivery

The controller owns the decision. A reviewer challenges the implementation; a verifier observes
behavior. Neither a worker's DONE, a reviewer vote nor an empty findings list accepts the task.
No VV package is required.

## Reconstruct the agreement

- Name the unit (task, wave, PR or deliverable), its starting point and exact current state.
  Use the user's request, approved amendments, applicable project and package instructions
  (including `REVIEW.md` or equivalent) and any agreed spec and plan. Keep the original
  exclusions. Don't add requirements after seeing the solution.
- List each criterion, mandatory review, independence requirement and delivery obligation.
  Include preserved contracts and applicable safety invariants, not unrelated legacy debt.
  If the intended result is genuinely ambiguous, ask for the missing decision.
- Match results to this revision, including working edits. Check whether changes to code,
  dependencies, inputs or policy invalidate prior evidence. Never reuse a verdict for different
  behavior or assume unchanged HEAD means an unchanged worktree.

## Account for each obligation

1. Map requirement → delivered behavior → observed evidence. Open the artifact or inspect the
   output. Would it distinguish the required result from a plausible wrong one? Compare the
   completion report with the actual delivery; flag omitted requirements and overclaims.
2. Check that required reviews actually completed and any required approvals apply. If authorized,
   obtain only missing checks (`vv-review` for change review, `vv-verify` for behavior, or use
   equivalent project procedures). Do not restart a completed review. No automatic agent panel.
3. Validate each proposed blocker yourself. Require a violated obligation or a material regression
   caused, worsened or exposed by the change, with a specific comparison, rule or counterexample.
   This includes a first unnecessary duplicate of an existing compatible responsibility. A green
   suite does not excuse a structural regression. A confirmed old problem is not by itself a
   failed task; escalate serious hazards separately. An explicit requirement on the final state
   still holds even if the problem predates the task.
4. A disputed mandatory verdict needs scoped clarification with the counterevidence, not a silent
   override, another search for defects or automatic edits. A missing, cancelled, stale or
   inconclusive required check is a gap, not approval. Advisory notes don't create new obligations.

## Decide and stop

Give the target, one row per obligation (source, evidence, result or gap), validated blockers,
non-blocking notes/known finding IDs, and one decision:

- **CHANGES REQUIRED:** a confirmed blocker remains. Name the smallest correction and the
  affected properties to recheck. Keep any outstanding evidence gaps visible.
- **INCONCLUSIVE:** no confirmed blocker, but required evidence, context or approval is missing.
  Name exactly what would resolve it. Don't send an implementer to fix an unknown defect.
- **ACCEPT:** all obligations are met and no blocker remains. Notes are allowed. Do not claim
  correctness beyond what was checked.

Acceptance alone authorizes no edits, recording, commit, merge or publication. In an authorized
execution workflow return the decision to that workflow. After corrections, revisit the original
blockers, the correction and its material effects; preserve unaffected conclusions. If an issue
persists without a new diagnosis, stop and surface the conflict rather than loop.
