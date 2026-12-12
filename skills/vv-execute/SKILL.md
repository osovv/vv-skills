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

#### Verify

Run the acceptance criteria for the task or wave. For each criterion:

- Can you point to a test, command, or deterministic check that proves it?
- Does the check pass?
- Does the check actually exercise the changed behavior at the level the risk arises, or is it a
  green general check that cannot reach the changed path?
- Did the implementation miss any edge cases?

If criteria fail with a clear local cause, fix and rerun verification. If criteria fail and the root
cause, expected behavior, or safe fix path is unclear, stop and ask the user whether to switch the
remaining execution to requested native delegation.

#### Accept the task or wave

Before accepting a task or wave, collect every independent review due for it, including reviews
required by the plan or user. A missing review or unresolved blocking finding prevents acceptance.

Address confirmed findings yourself in direct mode and verify the current revision. Once the
acceptance criteria pass and the commit is complete or intentionally skipped with a warning, mark
the task complete and continue in dependency order.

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
- **Acceptance:** list each criterion and every material finding from `plan.md`.
- **Dependencies:** identify affected consumers and a diagnostic scenario for the property at risk.
- **Verification:** run the specified checks and compare the results with each criterion.
- **Write scope:** include the task's declared files and restrictions.

Assume the implementer has no prior session context.

The worker completes its own local edit, test, and fix cycle before reporting; do not interrupt it
mid-cycle. One active implementation worker is the default.

#### Handle the report

Read the worker's ordinary report:

- **DONE:** verify the material changed code and evidence yourself. Run the test command from the
  plan (if specified) and check each acceptance criterion against evidence that actually reaches the
  changed behavior. A DONE report is a completed attempt, not acceptance.
- **DONE_WITH_CONCERNS:** read the concerns before proceeding. Address correctness or scope concerns
  by updating the packet; note observations and continue verification.
- **NEEDS_CONTEXT or BLOCKED:** a hard stop. Do not re-dispatch the unchanged stopped worker.
  Diagnose the stop from the report and the changed code, then return to the user for an explicit
  decision (fresh dispatch with the missing context, a different approach, or a plan change).

When verification fails, dispatch a follow-up implementation worker with the specific failure
details as a scoped correction packet in the format [Collect reviews](#collect-reviews) defines.

#### Collect reviews

Collect each required review for the current revision. Give independent read-only reviewers the
relevant spec, acceptance criteria, diff and scope. Ask for a verdict with findings by location,
impact, evidence and verification target. Consider additional review for material risk.

Collect their findings:

- **PASS findings:** proceed to commit.
- **Any FAIL:** send the worker a scoped correction packet.
  - For each finding include `Location`, `Symbol/Scope`, `Expected fix direction`, `Evidence`,
    and `Verification target`.
  - Verify the fix. Run a scoped re-review of the prior findings against the fix and its material
    effects. Unrelated optional improvements do not renew the loop.
- **NEEDS_CONTEXT:** stop and surface the reviewer's request to the user instead of re-dispatching.

Review agents are read-only: a review never edits reviewed files.

#### Commit

After acceptance criteria pass and all required reviews pass for the current result, commit the
task's changes under the commit discipline in [Rules](#rules), mark the task complete, and continue
in dependency order.

### Closing (both deliveries)

#### Archive and report

After the last task, prepare archival: ensure `.vv/specs/archive/` exists, resolve a non-clobbering
destination `.vv/specs/archive/<id>-<timestamp>/`, update the linked spec and plan top-level
statuses to applied, move the entire `.vv/specs/<id>/` directory there, and commit the archival
change separately.

If the archive move fails, stop and report the exact source and destination paths; do not claim
execution is complete.

Then report the selected delivery, completed tasks, changed files, acceptance outcome, and archive
paths, and ask the user whether they want a review; `vv-review` can check the implementation against
the spec.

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
