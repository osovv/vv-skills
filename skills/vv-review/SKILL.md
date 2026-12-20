---
name: vv-review
description: Reviews a PR, commit, task or working diff for regressions, avoidable duplication and unmet requirements. Use for code or spec review during delivery and scoped re-review after fixes. Reports findings without edits or an acceptance verdict.
---

# Review a change

Try to disprove the claims behind **this change**. Read as far as the effects travel; attribute
findings to the delivery, not to everything you read. For the health of an existing domain or
system use `vv-audit` instead. Review does not accept work, edit files, record debt, post comments,
or delegate fixes.

## Establish the comparison

1. Name the task, acceptance criteria, exclusions, and exact base and candidate. Use the PR's
   actual target and merge base, a commit's parent, the supplied range, or the task's starting
   state. Include relevant staged, unstaged and new files for working changes, not unrelated
   edits. Do not charge a task for earlier work on the branch. For named files without a baseline
   you can assess a contract, not infer when a bug appeared.
2. Resolve refs to revisions. Read files and callers at those revisions, not a different checkout.
   If the target is missing, ambiguous or changes during inspection, stop the affected pass as
   **INCOMPLETE**. Name the missing input or the revision that changed.
3. Read applicable project and package instructions, `REVIEW.md` or its equivalent, and the
   contracts they point to. Check cross-cutting invariants by behavior, not just file globs.
   A change to a shared cache may affect tenant isolation. Don't let a patch silently waive the
   rule it is being assessed against.

Use one reviewer by default. Lenses are questions, not agents. Honor additional required passes.
For independent review the controller supplies the pinned comparison, contract, applicable rules,
pass type, checks and [output format](#output) to a fresh read-only reviewer. Include prior
findings and the last reviewed revision for a correction. The assigned reviewer works directly:
no nested reviewers or recursive skill calls. Label in-session review honestly; it cannot replace
required independence.

## Choose the pass before inspecting the code

- **Initial review:** use the [initial checks](#initial-checks) within the requested scope.
- **Re-review:** skip the initial checks. If the earlier findings or reviewed revision are
  missing, request them and report **INCOMPLETE**. Otherwise check each previous blocker by ID:
  fixed, still present, or unverified, with evidence. Inspect only the delta since that review
  and its material effects on consumers. Only a surviving blocker or a regression caused by
  the correction can request another fix here. Surface new evidence contradicting a mandatory
  gate to the controller immediately. Notes never renew the loop.

## Initial checks

Keep spec and code results distinguishable. Cover both for a comprehensive review; honor a
narrower request. Do not invent a spec when none was supplied.

- **Spec:** trace each requirement to the implementation and evidence. Quote the unmet part,
  contradiction or unauthorized expansion. A missing proof is not proof of a defect.
- **Code:** read each hunk in its enclosing operation. For each deletion or replacement, name the guarantee it provided and find its new owner. Trace callers, callees, failures and affected consumers, including unchanged code. Try a concrete input, state or ordering that would break the contract. Check whether the tests would notice. When reviewing tests, use the project's verification guidance. Could a test pass because it replaces the component whose behavior is at risk? Distinguish a missing guarantee from a style preference.
- **Safety and progress.** What must never happen? What must eventually happen, and
  under which assumptions? A process can keep running without making progress.
- **Reuse:** for each new responsibility, search by behavior, domain vocabulary and call sites,
  not just the new symbol. Compare the existing owner's contract, dependency direction, errors
  and lifecycle. An unnecessary **first** duplicate of an accessible, compatible implementation
  blocks even if tests pass. Cite both implementations and the safe reuse path. What
  rule change must reach both callers? If each can legitimately change without the
  other, sharing the rule can introduce the coupling you're trying to prevent.
  Similar syntax or a justified migration seam is not enough.
- **Complexity:** what must a caller now know or keep synchronized? Trace any new hidden I/O,
  shared writes, competing state or forwarding layers to a concrete consequence. A clear long
  procedure or a privately mutated accumulator isn't a defect. Neither the author's
  preference nor a dozen similar call sites excuse a demonstrated regression.
  If useful, consult `vv-codebase-design` for a counterexample, not a new acceptance criterion.
- **Policy:** identify which mandatory invariants apply and what protects them. For a rule
  violation cite the governing rule and offending location. Distinguish conventions from
  requirements; don't repeat mechanical diagnostics without adding impact or a missing check.

For deep review or high-risk paths, use [failure probes](references/failure-probes.md).

## Test each candidate

Compare base and candidate on the same scenario where possible. Try to refute the claim: look
for an earlier guard, intentional change, incompatible reuse target or an unreachable path.
Use safe, read-only checks when available. Distinguish executed observations from a demonstrated
code path. An uncertain trigger goes under open questions with a discriminating check, not bugs.

- **Block:** unmet agreed requirement, unauthorized scope, applicable mandatory rule breach,
  or a material functional or structural regression introduced, worsened or made reachable by
  this change. An unchanged line can be the failure site; name the change that causes it.
- **Note:** a concrete, worthwhile but non-blocking improvement. Omit taste and unrelated old
  defects. Escalate serious pre-existing hazards separately, without assigning the fix to this PR.
  An explicit safety gate on the resulting state still applies regardless of age.

After classification, match relevant `.vv/findings/` records by rule, symbol and mechanism.
For an unchanged note, cite its existing ID once. A new copy, wider exposure or different
mechanism needs fresh assessment. A known record never waives a blocker.

## Output

Report blockers first, notes separately, one item per root cause with all affected sites. No quota.
Assign each item a short ID (`F1`, `F2`, …) unique within this delivery. Keep it across rounds;
don't renumber surviving issues or reuse a closed ID. Cite any persistent `RF-…` ID separately.

`ID · Block/Note · impact · path:line (symbol) — trigger → expected vs actual; attribution;
evidence or rule; smallest fix direction and how to verify it.`

End with scope, reviewer independence, coverage, open questions and missing checks. Give each
requested pass the first applicable verdict:

1. **INCOMPLETE** — the review was missing, cancelled, failed to run or materially obstructed,
   including a prior blocker that could not be rechecked. Still report any confirmed blockers.
2. **FAIL** — the completed review found a blocker.
3. **PASS** — the review completed without blockers. Notes are allowed.

No findings means none found within scope, not proof of correctness. Stop before fixes.
