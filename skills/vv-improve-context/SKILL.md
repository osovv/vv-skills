---
name: vv-improve-context
description: Maintain project guidance after setup or drift. Check agent instructions, review rules, verification maps, skills and linked docs against the actual repository, then apply and verify approved changes.
---

# Review project guidance

Review decisions future contributors need to make, not documents for their own sake. The maintainer
owns policy. Start read-only. A named topic narrows the pass; no previous report is required.

## Workflow

1. Establish the review checkout, period (seven UTC calendar days by default) and topic.
   - From `git status` and recent changes, inventory relevant tracked and non-ignored instructions,
     skills and docs, including uncommitted work.
   - Note audience and delivery: standing instruction, discovery metadata, on-demand body, human
     guide or shipped asset. If delivery is unknown, say so.
2. Load the matching entry in [References](#references) when reviewing a file or section.
   - When checking a rule or verification path, follow one relevant change from the entry
     instructions to the actual command or procedure. Check a neighboring change that should
     not trigger it. An example in the codebase is not necessarily a supported precedent.
   - Check cross-cutting invariants beyond package paths. Flag silently weakened rules, broken
     scope links and checks that no longer distinguish valid from invalid behavior.
   - For existing design or architecture guidance, keep approved visual decisions and durable
     ownership boundaries aligned with their sources. Don't generate an implementation inventory.
   - Follow a changed claim to its owning code, config, decision or test; follow changed behavior
     back to unchanged guidance.
   - When a standing instruction points to a runbook, check both the trigger and whether the
     destination still does the job.
3. For session evidence use only relevant sanitized summaries supplied for this project.
   If unavailable, state the gap and continue with Git and repository evidence.
4. Link episodes to decisions, not just counts.
   - When relevant, use recurring `.vv/findings/` mechanisms as evidence of a missing guard,
     confusing API or stale example. Do not copy the backlog into instructions, change finding
     status or promote a workaround to policy without a decision.
   - Was a reread after an edit? Was the unopened guide relevant to that task? Look for corrections,
     errors, late or helpful guidance, and real task candidates.
   - Cite supplied observations by source and present facts by checkout location. Do not infer
     intent or task success from activity alone.
5. Present the [decision ledger](#output) in the response. This is not a request to write
   `.vv/findings/` records. For an audit-only request, stop here.
6. Ask only for decisions the evidence cannot settle. Apply the authorized batch under project
   rules, preserving unrelated work, without asking at each mechanical step.
   - Verify the changed command, route or behavior. Before replacing prose with enforcement, show a
     failing invalid case and a passing valid neighbor.
   - Run a feasible model comparison only after agreeing on the task and budget. Return the diff,
     checks and dispositions.

## Rules

- Report every distinct finding, including low-priority and unresolved items.
  - Merge occurrences of the same issue, not different issues; retain occurrence counts and
    traceable evidence.
  - If the result won't fit one response, use consecutive pages with reconciled totals or,
    only with write permission, an agreed local artifact. Never silently take a top-N.
- Stay in the review checkout. Never read session databases, export transcripts or inspect other
  worktrees. Mark unsupported claims unknown.
- Compare the exact scopes before calling two instructions contradictory. Keep qualifiers such as
  "historical", "generated" or "local"; an example list need not be exhaustive. Record a missing
  entry as a problem only if it misroutes a real decision or violates an explicit contract.
- Historical text is not authority. Keep reasoning, raw transcripts and private inputs out of
  reports and Git. No global config edits. Human docs, setup files and shipped skills have consumers
  independent of sampled reads.

## Output

### Ledger format

- Coverage: checkout/revision and dirty state, period, history selector, examined files/sessions and
  gaps.
- Per distinct finding: ID, location, evidence, confidence (confirmed / hypothesis / policy
  question), smallest proposed change and expected behavior.
- Sort by consequence; the maintainer can accept, amend, defer or reject by ID.
- For audit only, leave recommendations as proposals. After an authorized batch, reconcile each
  ID to verified change, unchanged by decision, deferred or blocked.
- Distinguish tool/test evidence from observed model behavior.

## References

- [`references/agents-md.md`](references/agents-md.md) — when writing or reviewing AGENTS.md or
  equivalent standing instructions: choose what belongs inline and verify scoped pointers.
- [`references/repository-docs.md`](references/repository-docs.md) — when reviewing repository
  prose: judge a guide, reference, spec or decision record by its reader, purpose and status, not by
  the size of the root prompt.
- [`references/eval.md`](references/eval.md) — when the disputed claim is about model behavior and
  static evidence cannot settle it: compare context variants on real tasks.

## Completion

All findings within stated coverage are visible, their evidence and limitations are clear, and every
authorized action has a checked result or a specific blocker. Zero changes is a valid result. If
awaiting a maintainer decision, say so instead of declaring the edit complete.
