---
name: vv-review
description: Review one delivery (a PR, commit, task, or working diff) for regressions, avoidable duplication, project rules, or spec compliance. Also use for deep review of a change and scoped re-review. Report only.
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
   If the target is missing, ambiguous or changes during inspection, report what needs resolution.
3. Read applicable project and package instructions, `REVIEW.md` or its equivalent, and the
   contracts they point to. Check cross-cutting invariants by behavior, not just file globs.
   A change to a shared cache may affect tenant isolation. Don't let a patch silently waive the
   rule it is being assessed against.

Use one reviewer by default. Lenses are questions, not agents. For required or requested
independence, the controller gives a fresh read-only reviewer the comparison, contract, applicable
rules, requested checks, prior findings if any and output below. An assigned reviewer works
directly, never spawns reviewers or re-invokes this skill. Label in-session review honestly; it
cannot replace required independence. Honor additional explicitly required passes.

## Initial review

Keep spec and code results distinguishable. Cover both for a comprehensive review; honor a
narrower request. Do not invent a spec when none was supplied.

- **Spec:** trace each requirement to the implementation and evidence. Quote the unmet part,
  contradiction or unauthorized expansion. A missing proof is not proof of a defect.
- **Code:** read each hunk in its enclosing operation. For each deletion or replacement, name the
  guarantee it provided and find its new owner. Trace callers, callees, failures and affected
  consumers, including unchanged code. Try a concrete input, state or ordering that would break
  the contract. Check whether the tests would notice.
- **Reuse:** for each new responsibility, search by behavior, domain vocabulary and call sites,
  not just the new symbol. Compare the existing owner's contract, dependency direction, errors
  and lifecycle. An unnecessary **first** duplicate of an accessible, compatible implementation
  blocks even if tests pass. Cite both implementations and the safe reuse path. Similar syntax
  across distinct domains or a justified migration seam is not enough.
- **Policy:** identify which mandatory invariants apply and what protects them. For a rule
  violation cite the governing rule and offending location. Distinguish conventions from
  requirements; don't repeat mechanical diagnostics without adding impact or a missing check.

For deep review or high-risk paths, use [failure probes](references/failure-probes.md). Spend
more effort testing assumptions, not multiplying reviewers. For a correction, use the narrower
procedure below **instead** of an initial pass.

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
- **Known:** after independent discovery, compare with relevant `.vv/findings/` entries by rule,
  symbol and mechanism. Reference an unchanged ID rather than repeating the note. A new copy,
  wider exposure or different mechanism needs fresh assessment; a prior note is not a waiver.

## Re-review

Ask for the earlier findings and reviewed revision if absent. Do not silently restart. Answer
each prior blocker by ID: fixed, still present, or unverified, with evidence. Inspect just the
correction since that revision and its material effects. Only unresolved blockers and regressions
caused by the correction can request another fix here. Surface any new evidence contradicting a
mandatory gate to the controller immediately; don't start a new audit. Notes never renew the loop.

## Output

Report blockers first, notes separately, one item per root cause with all affected sites. No quota.
Assign each item a short ID (`F1`, `F2`, …) unique within this delivery. Keep it across rounds;
don't renumber surviving issues or reuse a closed ID. Cite any persistent `RF-…` ID separately.

`ID · Block/Note · impact · path:line (symbol) — trigger → expected vs actual; attribution;
evidence or rule; smallest fix direction and how to verify it.`

End with scope, reviewer independence, coverage, open questions and missing checks. Give each
requested pass a verdict: **FAIL** for confirmed blockers, **PASS** for completed review without
blockers (notes allowed), **INCOMPLETE** for missing, failed, cancelled or materially obstructed
review. Preserve known blockers even if incomplete. No findings means none found within scope,
not proof of correctness. Stop before fixes.
