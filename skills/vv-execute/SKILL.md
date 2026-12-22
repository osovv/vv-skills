---
name: vv-execute
description: Implements an approved VV plan with verification, required reviews and authorized commits. Use only when the user explicitly requests VV plan execution, not for ordinary implementation tasks.
---

# Execute an approved plan

The controller owns acceptance in both delivery modes. Use the host's available agents
and model settings. If requested delegation or required independent review is unavailable,
stop before edits and ask for a supported arrangement. Self-review isn't independent.
Use English for execution output unless requested otherwise and the user's language in dialogue.

## Validate the plan

Read `.vv/specs/<id>/plan.md` and its sibling `spec.md` in full. Only the spec defines
requirements. Tell reviewers about `design-context.md` if present; it's background.

Before any writes or delegation, check the following:

1. Both files are readable, in the same active `.vv/specs/<id>/` directory, and the plan's spec
   link resolves to that `spec.md`. Reject archived packages and unsupported formats.
2. Both documents have a single `**Status:** approved` below the title. Task states, quoted
   text, code samples, and approval mentioned elsewhere never count. Stop on a missing,
   conflicting, or unknown status. Ask for approval of drafts; never rerun applied work.
3. Each component ID and name in the plan matches the spec. The plan may use a subset.
4. The plan has at least one wave with a task. Each task heading has a unique ID and title
   (for example `### T-001: Read a cache entry`). Dependencies resolve without cycles.
5. Each task names a primary file, contract, dependencies, at least one testable acceptance
   criterion, and a verification command or scenario. Check any write limits and review obligations.
6. If the plan declares a retired mode (`classic` or `delegated`) or tracked review checkpoints,
   ask for an approved amendment using per-task checks. A historical mention is not a declaration.

On failure, stop and explain the issue with file and line numbers where available. Never infer
approval or silently convert, repair, or downgrade an approved plan.

## Confirm delivery

Confirm that the user's authorization and repository policy allow the planned commits and archival.
If not, stop and resolve the boundary before execution. Never stage unrelated changes or push
without authorization.

Prefer direct work for clear, local, low-risk tasks. Weigh risk and coupling against
the cost of reconstructing context and checking handoffs. Recommend delegation for
a separable outcome, not a head count. Keep tightly coupled decisions together.

Before edits, dispatch or implementation commands, honor the user's choice and any
agreed `**Execution:** inline`. Stop on conflict. Delegating implementation requires
host support and explicit user authorization. Trust or permission to investigate or
review isn't enough. An explicit grant to choose between direct and delegated
implementation authorizes either: choose and state the initial mode without
asking again. The [direct execution stops](#direct-execution) still apply.
If the choice is still open and isn't yours, recommend a mode and ask once.
Never silently switch modes.

## Delivery contract (both modes)

Track task IDs and status in dependency order using the host's todo tool or a session list.

Before each task or wave, pin its starting revision and any existing working edits. Read the
complete task sections, including nested headings and fenced code. Extract the outcome,
dependencies, write limits, exclusions, criteria, evidence targets and required reviews.
Verify that dependencies are complete before starting. Check project and package
rules (`REVIEW.md` or equivalent) and the verification map if present. Follow cross-cutting
invariants to affected consumers. Don't assign earlier work or unrelated dirty files to this unit.

Honor agreed limits even if an older plan has no **Write scope** field. Its absence
doesn't grant permission. If permission is unclear, the edit exceeds a limit or it
would change an agreed decision, stop before editing, even for a file the plan lists.

If the plan missed a file but the work is otherwise unchanged, check the user's
authorization, project rules and task boundaries. If all three clearly allow the edit,
continue in the agreed mode and report what changed and why. Don't rewrite the plan.

Before adding a helper, component, type, query or dependency, search by behavior and
consumer. Reuse a compatible implementation or explain why it doesn't fit. In new
examples and call sites, use the API the next contributor should copy for that task.
Leave unrelated examples alone. Tell any worker which API to use and when it applies.

Where the contract leaves implementation open, start with a direct procedure in the project's
idiom. Keep private working data local. Add a boundary only for a concrete responsibility or
guarantee, not to meet a size target or make mocking convenient. For a consequential choice,
consult `vv-codebase-design` if available. A design preference cannot amend an approved plan.

When adding tests, use `vv-verification` if available. Honor explicit requirements.
Otherwise drive real internal collaborators through the consumer's interface with
independent expectations. Test the behavior each boundary adds, not each private step.
Check important public algorithms directly for coverage, precision or faster diagnosis;
keep a representative integration. Pass these defaults to workers writing tests.

### Direct execution

Implement in this session only while the work is clear, bounded and low-risk. Read targets,
contracts, relevant consumers and tests before editing. Make the smallest correct change
following local instructions and semantic markup. A nearby example isn't a mandate.

Stop and ask whether to switch to delegation if scope expands, a new module, architecture,
public API, export, CLI, setup, config, persistence, migration, security or user-data risk
emerges, criteria are unclear, verification fails without a local diagnosis or attempts
stop converging.

### Requested native delegation

Only for this mode, read [worker handoff](references/delegation.md) before dispatch.
Workers implement. Keep architecture, code inspection, evidence checks, acceptance and
final synthesis here. If a worker challenges your design, test the counterexample against
the contract before insisting on your approach. A completion report isn't acceptance.

## Review, verify and accept (both modes)

These are separate decisions, not three mandatory agents. Use the procedure below.
Use available named skills for a requested pass or when a decision needs more detail; don't
reload instructions already in context. Honor every check and independent pass due under
the plan, user request or project policy.

Stop if a worker or reviewer cannot proceed. Treat `NEEDS_CONTEXT`, `BLOCKED`
and equivalent reports in any format as hard stops. Diagnose the obstacle from
the report and any changes already made, then ask the user for an explicit
decision. Don't repeat the same assignment unchanged.

A reviewer who completes the review and finds a blocking defect has finished the
assignment. Validate the finding. Never count a failed, missing or cancelled review
as approval.

1. **Review (`vv-review`).** Inspect the actual delta against the task and preserved contracts.
   For independent review give a fresh read-only reviewer the base, candidate, scope, criteria,
   rules and checks. Consider additional review where material risk warrants it. Default to one
   reviewer when independence is needed, not one per lens; no recursive delegation. Ask for
   specific counterexamples and separate blockers from notes.
   Keep independent verdicts distinct. A missing required review cannot be replaced by self-review.
2. **Verify (`vv-verify`).** Run the plan's checks. For each criterion inspect expected vs
   observed behavior and the artifact at the boundary where failure matters. Challenge a material
   assumption with a counterexample. Exercise the combined result when tasks interact. A green
   suite that misses the path is insufficient. Report what cannot be checked.
3. **Decide (`vv-accept`).** Reconcile each requirement, scope limit and mandatory gate against
   the current revision and evidence. Validate proposed blockers: an unmet obligation or material
   functional or structural regression introduced, worsened or exposed here, including the first
   avoidable duplicate of a compatible existing responsibility. Unrelated old bugs and optional
   improvements aren't correction work. Escalate serious old hazards separately. Mandatory
   final-state invariants still apply.
   Use the first applicable decision:
   - **CHANGES REQUIRED:** a confirmed blocker remains. Keep any evidence gaps visible and
     follow [the correction procedure](#converge-after-a-correction).
   - **INCONCLUSIVE:** a required check, approval or piece of evidence is missing, stale or
     disputed. Obtain just the missing evidence or scoped clarification. If unavailable, stop
     and explain the gap. Never turn a mandatory FAIL into PASS yourself.
   - **ACCEPT:** all criteria are met, required passes obtained and no blocker remains. Notes
     are allowed. Proceed to [commit](#commit).

### Converge after a correction

Respect stricter limits. Allow at most two automatic correction rounds per unit, each with a
specific diagnosis. If the same issue persists without a new diagnosis, requirements conflict,
the fix needs wider scope or the budget runs out with blockers open, stop and surface the
unresolved facts for a decision. A limit never means acceptance.

Correct only validated blockers within the agreed write scope. In direct mode fix locally.
In delegated mode preserve the original assignment's contract,
scope and restrictions. Give the worker the current revision and only the validated blockers as
correction work, not the entire report. For each include its stable ID, location, violated
contract, trigger or evidence, smallest correction and verification target.

Keep the original base for attribution. Compare the fix against the last reviewed revision.
Recheck each blocker by ID and inspect regressions from the fix, including affected consumers.
Repeat invalidated verification and all mandatory gates for the current result. Obtain scoped
re-review where required. Don't audit unchanged work again or fix notes to make a list empty.
Carry unresolved notes across rounds; omission in a scoped re-review doesn't close them.
Return new evidence of an unmet obligation to the controller. Repeat the
[acceptance decision](#review-verify-and-accept-both-modes) on the current result.

### Commit

After acceptance, reconcile confirmed outstanding notes via `vv-findings` only if installed and
explicitly authorized to write `.vv/findings/` within scope. Otherwise report unsaved notes.
Check ledger edits under applicable rules; they don't by themselves reopen product review.

Commit only authorized changes per task, or per wave for planned waves or tightly coupled
small tasks. Never collapse multiple waves into one final commit. Follow repository rules
and `git log --oneline -10`. Put business references in the subject only by convention;
otherwise use the body or footer. Omit internal T-NNN task IDs.

Stop on commit failure. Mark the task done in the plan only after committing or an allowed
skip with a warning if Git is unavailable. Continue in dependency order.

## Archive and report

Only after all tasks are accepted, required reviews complete and authorized commits accounted
for, ensure `.vv/specs/archive/` exists, resolve a non-clobbering
destination `.vv/specs/archive/<id>-<timestamp>/`, update the linked spec and plan top-level
statuses to applied, move the entire `.vv/specs/<id>/` directory there, and commit the archival
change separately.

If the archive move fails, stop and report the exact source and destination paths; do not claim
execution is complete.

Then report the selected delivery, completed tasks, changed files, acceptance decision, supporting
evidence, residual gaps, outstanding notes and archive paths. Stop. A separate system audit is
not a condition of delivery.
