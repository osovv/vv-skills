---
name: vv-accept
description: Decide whether a delivery meets the original agreement. Use for an acceptance request or when you own the decision to mark a task complete. Reconcile review findings, required checks and evidence. Not a fresh review or permission to fix or merge.
---

# Accept a delivery

As controller, decide from the original agreement and the current result. A worker's DONE,
a reviewer vote or an empty findings list is not acceptance. No VV package is required.
Decide the question entrusted to you. Don't send a settled acceptance decision back
to the user just because someone else owns the release. A rollout condition gates
acceptance only if the agreement makes it one. Acceptance alone authorizes no edits,
recording, commit, merge or publication.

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
2. Check that required reviews completed and approvals still apply. If authorized, obtain only
   missing or invalidated checks. Use `vv-review` for change review and `vv-verify` for behavior
   when installed, or equivalent project procedures. Don't launch an automatic agent panel.
   After a correction, revisit the original blockers, fix and material effects. Preserve
   unaffected conclusions. If an issue persists without a new diagnosis, surface it and stop.
3. Validate each proposed blocker yourself. Require a violated obligation or a material regression
   caused, worsened or exposed by the change, with a specific comparison, rule or counterexample.
   This includes a first unnecessary duplicate of an existing compatible responsibility. A green
   suite does not excuse a structural regression. Disliking the ORM, test style or shape of
   a procedure doesn't establish one. A confirmed old problem is not by itself a
   failed task; escalate serious hazards separately. An explicit requirement on the final state
   still holds even if the problem predates the task.
4. A disputed mandatory verdict needs scoped clarification with the counterevidence, not a silent
   override, another search for defects or automatic edits. A missing, cancelled, stale or
   inconclusive required check is a gap, not approval. Advisory notes don't create new obligations.

## Decide and stop

Give the target, one row per obligation (source, evidence, result or gap), validated blockers
and non-blocking notes with any known IDs. Return the first applicable decision to the caller:

- **CHANGES REQUIRED:** a confirmed blocker remains. Name the smallest correction and the
  affected properties to recheck. Keep any outstanding evidence gaps visible.
- **INCONCLUSIVE:** no confirmed blocker, but required evidence, context or approval is missing.
  Name exactly what would resolve it. Don't send an implementer to fix an unknown defect.
- **ACCEPT:** all obligations are met and no blocker remains. Notes are allowed. Do not claim
  correctness beyond what was checked.

The calling workflow owns any next action.
