---
name: vv-execute
description: Use when the user explicitly asks to execute a VV plan. Check the approved Markdown spec and plan, implement tasks in order, verify, collect required reviews, and commit.
---

# Execute an approved plan

Execute an approved `.vv/specs/<id>/plan.md`: first check the plan, then execute
its tasks in dependency order with verification and commits.

Work directly unless the user requests delegation. Use the host's available agents, not assumed
agent names. If requested delegation or mandatory independent review is unavailable, stop and
request a supported arrangement before edits. Never count self-review as independent.

## Workflow

### Preparation

#### Load the plan

Read `plan.md` and the sibling `spec.md` in full. If `design-context.md` exists, tell reviewers
it is available as background. Only the spec defines requirements.

#### Validate the plan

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

#### Assess complexity

Assess the plan after validation and before implementation. Task count is only a weak signal: 10-15
small, localized, clear tasks can still suit direct execution, while a 2-3 task plan can benefit
from requested delegation if it is risky or cross-cutting.

Consider:

- total task count and whether tasks are small/mechanical or broad/ambiguous
- number of target files and whether changes stay localized
- dependency graph shape and coupling between tasks
- whether public APIs, package exports, CLI behavior, setup flow, config locations, persistence,
  security, migrations, or user data handling change
- clarity and verifiability of acceptance criteria
- whether the plan requires architectural decisions, broad refactors, or integration-heavy
  coordination

Recommend direct execution when tasks are clear, localized, mechanically verifiable, and low-risk
even if there are many small tasks.

Recommend requested native delegation when tasks are ambiguous, high-risk, cross module boundaries,
affect public/setup/config/security/persistence behavior, or the user wants isolated implementation
and independent review.

Delegation is not a token-saving trick: you still read the material changed code and evidence before
accepting the result.

#### Confirm delivery

Confirm that the user's authorization and repository policy allow the planned commits and archival.
If not, stop and resolve the boundary before execution. Never stage unrelated changes or push
without authorization.

If the user chose direct implementation or requested native delegation (or already stated it for
this run), reuse that choice; do not ask again. If neither the choice nor an agreed inline intent is
available, present the recommendation and ask once. Do not auto-pick delegation.

When confirmation is needed: Wait for the user's answer before editing files, dispatching a worker,
or running implementation commands. Requesting independent review does not delegate implementation.

#### Track tasks

List task IDs in dependency order and track their status. Use the host's todo tool if available;
otherwise keep a compact list in the session.

### Delivery contract (both modes)

Before each task or wave, pin its starting revision and any existing working edits. Extract the
outcome, exclusions, criteria, evidence targets and required reviews. Check project and package
rules (`REVIEW.md` or equivalent) and the verification map if present. Follow cross-cutting
invariants to affected consumers. Don't assign earlier work or unrelated dirty files to this unit.

Before creating a new helper, component, type, query or dependency, search by behavior and
consumer. Reuse an existing compatible owner. If boundaries or semantics prevent reuse, explain
why; don't create another example of a legacy workaround. Pass this context to any worker.

### Direct execution (default)

Use this workflow when the user chose direct execution. Write code yourself in the current session;
the plan still governs task order, verification, required reviews, and commits.

#### Extract the task

Read the complete task section through the next task or wave, including nested headings, code
blocks, dependencies, write scope, acceptance criteria, reviews, and verification instructions.

#### Prepare context

Read the target file and any directly relevant local contracts, tests, or surrounding implementation
before editing. Keep context bounded to the current task or wave. If the task depends on previous
tasks, verify those dependencies are completed before editing.

#### Implement

Apply the smallest correct change that satisfies the task contract and acceptance criteria. Follow
repository instructions, semantic markup rules, and existing patterns. If scope expands beyond the
assessed complexity, stop and reroute instead of continuing speculatively.

Apply [Review, verify and accept](#review-verify-and-accept-both-modes) yourself. Correct only
validated blockers within the agreed write scope. After acceptance follow the shared commit step.

#### When to stop and reroute

Direct execution is allowed only while the work remains clear, bounded, and low-risk. Stop and ask
the user whether to switch to requested native delegation when:

- the implementation crosses unexpected module or architecture boundaries
- public API, CLI behavior, package exports, setup flow, config locations, persistence, security,
  migrations, or user data handling become materially affected and were not already part of the
  assessment
- acceptance criteria are ambiguous or incomplete
- verification fails without a clear local cause
- repeated direct attempts do not converge

### Requested native delegation

Use this workflow only when the user explicitly requested delegation. Implementation ownership
belongs to workers; architecture, important code reading, acceptance decisions, and final synthesis
stay in this session.

#### Dispatch a task

For the next dependency-ready task, dispatch one bounded implementation worker with a complete
packet:

- **Goal:** task ID, component, and outcome from the spec and plan.
- **Contract:** include the task's full contract and preserve any fenced code.
- **Acceptance:** list each criterion, applicable invariants and required checks. Include only
  validated blockers in a correction packet, never the entire findings report.
- **Dependencies:** identify affected consumers and a diagnostic scenario for the property at risk.
- **Verification:** run the specified checks and compare the results with each criterion.
- **Write scope:** include the task's declared files and restrictions.

Assume the implementer has no prior session context.

The worker completes its own local edit, test, and fix cycle before reporting; do not interrupt it
mid-cycle. One active implementation worker is the default.

#### Handle the report

Read the worker's ordinary report:

- **DONE:** read the changed code and inspect the evidence yourself. A completed attempt is
  not acceptance.
- **DONE_WITH_CONCERNS:** check the concerns against the contract before classifying them.
  An observation alone is not a request for another implementation pass.
- **NEEDS_CONTEXT or BLOCKED:** a hard stop. Do not re-dispatch the unchanged stopped worker.
  Diagnose the stop from the report and the changed code, then return to the user for an explicit
  decision (fresh dispatch with the missing context, a different approach, or a plan change).

### Review, verify and accept (both modes)

These are separate decisions, not three mandatory agents. Use the named skills when available
or follow the procedure here. The controller owns acceptance. Honor every check and independent
pass due under the plan, user request or project policy.

1. **Review (`vv-review`).** Inspect the actual delta against the task and preserved contracts.
   For independent review give a fresh read-only reviewer the base, candidate, scope, criteria,
   rules and checks. One reviewer by default when independence is needed, not one per lens;
   no recursive delegation. Ask for specific counterexamples and separate blockers from notes.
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
   - **Accept** only with all criteria met, required passes obtained and no unresolved blocker.
     Carry unresolved notes across rounds; omission in a scoped re-review doesn't close them.
     Non-blocking notes may remain. With explicit ledger write authority, use `vv-findings` if
     available to reconcile confirmed outstanding notes in `.vv/findings/` within write scope;
     otherwise report them as unsaved. Never expand scope to record them. Check any ledger edits
     under applicable rules; they don't by themselves reopen product review.
   - **Inconclusive:** obtain the missing evidence or scoped clarification of a disputed verdict.
     If unavailable, stop and explain the gap. Never turn a mandatory FAIL into PASS yourself.
   - **Changes required:** for each confirmed blocker give ID, location, violated contract,
     trigger or evidence, smallest correction and verification target. Correct locally in direct
     mode or send only this packet to the implementation worker in delegated mode.

#### Converge after a correction

Keep the original base for attribution. Compare the fix against the last reviewed revision.
Recheck each blocker by ID and inspect regressions from the fix, including affected consumers.
Repeat invalidated verification and all mandatory gates for the current result. Obtain scoped
re-review where required. Don't audit unchanged work again or fix notes to make a list empty.
New evidence that a mandatory obligation is unmet must still reach the controller.

Respect stricter limits. Allow at most two automatic correction rounds per unit, each with a
specific diagnosis. If the same issue persists without a new diagnosis, requirements conflict,
the fix needs wider scope or the budget runs out with blockers open, stop and surface the
unresolved facts for a decision. A limit never means acceptance.

#### Commit

After acceptance, commit only the unit's authorized changes. Mark the task done in the plan after
the commit (or an allowed Git skip with a warning) and continue in dependency order.

### Closing (both deliveries)

#### Archive and report

After the last task, prepare archival: ensure `.vv/specs/archive/` exists, resolve a non-clobbering
destination `.vv/specs/archive/<id>-<timestamp>/`, update the linked spec and plan top-level
statuses to applied, move the entire `.vv/specs/<id>/` directory there, and commit the archival
change separately.

If the archive move fails, stop and report the exact source and destination paths; do not claim
execution is complete.

Then report the selected delivery, completed tasks, changed files, acceptance evidence and gaps,
outstanding notes and archive paths. Stop. A separate system audit is not a condition of delivery.

## Rules

- Write execution output in English by default. Use the user's language only for dialogue; if the
  user explicitly requests a different output language, follow that request.
- Direct execution is the default. Native delegation happens only when the user explicitly requested
  it; an already-stated choice is reused without asking again.
- Reuse an agreed `**Execution:** inline` in the plan when compatible with the user's choice.
- If execution intent is missing, or the plan and the user conflict, stop and ask for one explicit
  decision before any writes. Do not guess and do not silently switch policy mid-run.

### Commits and verification

- **Commit discipline:** after verification and required reviews, commit the task's changes.
  - Follow the repository's commit rules and recent history (`git log --oneline -10`).
  - Put a business reference in the subject only if the convention permits it; otherwise use the
    body/footer when needed. Do NOT include internal T-NNN task IDs.
  - If git is unavailable, skip with a warning; if the commit fails, report the failure and stop.
  - Commit per task by default, or per wave when the plan defines waves or several small tasks are
    tightly coupled. Do not collapse a multi-wave plan into one final commit.
- **Verification:** choose checks at the level where the risk arises. A green general check that
  cannot reach the changed path is not evidence for a material criterion.
- Respect the host's model settings and the user's delegation policy.
- NEEDS_CONTEXT and BLOCKED from a worker or reviewer are hard stops.
- A reviewer FAIL report is a findings result, never approval; a missing, cancelled, or failed
  review is never reported as passed.

## Output

### Supported delivery

- **direct:** implement in the current session. Track progress, verify acceptance, collect required
  independent reviews, and commit per task or wave.
- **requested native delegation:** walk tasks in dependency order, dispatch implementation worker
  with the extracted contract and acceptance criteria per task as a plain subagent call, read the
  material changed code and evidence yourself, spend independent review where it matters, and commit
  per task.

| Delivery | Implementer | Reviews | Commit |
|---|---|---|---|
| direct | current session | every required review, in addition to acceptance verification | per task or wave |
| requested native delegation | implementation worker per task, plain subagent calls | every required review; additional review where risk warrants it | per task or wave |

## Completion

All tasks are complete, acceptance criteria passed, requested reviews delivered their findings (and
every review that was required actually completed), and task or wave commits are complete.

The package is archived at `.vv/specs/archive/<id>-<timestamp>/` with the linked spec and plan
top-level statuses set to applied, the archival change is committed separately, and the final
summary reports the selected delivery, completed tasks, changed files, acceptance outcome, and
archive paths.

A failed archive move means execution is not complete.
