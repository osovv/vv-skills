---
name: vv-simplify
description: Use for a separate simplification pass on recently implemented work. Reconsider the solution, apply authorized simplifications and verify the original behavior requirements. For design during implementation or advice on an existing module use vv-codebase-design.
---

# Simplify a finished change

Solve the original task again, knowing everything learned from the first implementation.
Search aggressively for a simpler solution. Preserve the contract, not the architecture.

## Protect the starting point

For discussion or recommendations only, stay read-only. For an implementation pass:

1. Recover the original request, user decisions, constraints and acceptance checks. Identify
   the task's starting revision and the work it produced, including staged, unstaged and new
   files. If you can't tell which work the user means, ask. The diff tells you where to
   start looking, not which files you're allowed to edit.
2. **Before experimenting, secure a checkpoint commit of the implementation.** If the
   task is already committed, record that revision. Otherwise inspect the exact changes
   to include and commit only the task's work with permission. Preserve unrelated edits
   and staging, including changes in the same file. Check the commit and remaining status.
   If permission is missing, work overlaps or you can't safely isolate the checkpoint,
   stop before edits and ask for the missing permission or a clean checkpoint.
   This checkpoint doesn't authorize a push or a final commit.
3. Identify what must survive at the caller: results, errors, ordering, persistent effects
   and compatibility where relevant. Capture baseline observations for the cases that
   distinguish the alternatives. If the current code contradicts the requirements, flag
   the discrepancy rather than silently fixing it or making it a new requirement.

## Give one agent the whole problem

Honor the agreed mode. If you have a choice, handle a small local cleanup directly.
When you're invested in a design worth challenging, a fresh look can justify the
cost of a handoff. Delegate only when available and authorized for implementation.
Give one writer the original task and decisions, scope and exclusions, starting
and checkpoint revisions, protected work, known constraints, baseline and checks. Pass
evidence for constraints, not a defense of the design. Include the instructions below
and require the worker to preserve the checkpoint and unrelated edits and staging.
Let it edit, try alternatives and verify the result. Keep one writer; don't split the
questions among specialists. If working directly or already assigned this pass, do it
yourself without further delegation.

## Challenge the implementation

Sketch the most direct solution from the caller's point of view before polishing the diff.
What would you never have built had you known then what you know now? Consider replacing
the entire implementation. Use these questions to find a better solution, not a quota of edits:

- **Eliminate.** What fails if you remove an option, layer or intermediate value?
  Mentally inline forwarding steps. Is the operation easier to follow, or must every
  caller now remember a subtle rule? Check which useful choices disappear too. A
  shorter path that forces every caller to use the same policy may cost more to undo.
- **Reuse.** Search by responsibility and inspect real callers. Can an existing operation
  do the job with the same errors, lifetime and domain rules?
- **Change the level.** Could a different input type, a platform facility or one change
  at the owner eliminate several checks instead of just moving them?
  Conversely, could one local operation replace a general mechanism built for one case?
- **Remove coordination.** Which facts have to agree? Can one be derived, or an ordering
  obligation disappear? Keep historical snapshots distinct from live values.
- **Remove work.** Trace repeated reads, conversions, queries and computations. Can you
  avoid them without adding another cache, changing freshness or reordering effects?

Compare the strongest alternative with keeping the current code. What would a caller or
maintainer no longer have to know, synchronize, change or execute? Fewer lines alone
don't answer that question. For a difficult design choice, consult `vv-codebase-design`
if available, or trace a nearby case where the proposed simplification might break down.

## Try it and check the result

Apply the simpler solution within the task and edit permissions. You can change code
outside the original diff: trace other consumers first and check their contracts too.
If evidence is thin, run a focused experiment or isolate a smaller step. Propose rather
than apply changes that require wider authority or a new product decision. Respect
explicit timing constraints. Leave unrelated cleanup and bug fixes out.

Exercise the original requirement and a case that could distinguish the new path from
the old one. Compare with the checkpoint and rerun affected checks and required gates.
Don't weaken tests to fit the rewrite. If an experiment fails, loses a guarantee or
doesn't simplify the result, undo only your own experiment and check the resulting state.
Stop if concurrent edits make that unsafe. Keeping the original is a valid outcome.

If you delegated, inspect the actual delta against the checkpoint and the affected
behavior yourself. Resolve objections with a concrete requirement, consumer or experiment,
not the fact that the first design was intentional.

Report the checkpoint, what became simpler, checks and observed results, and any material
limits or deferred decision. Distinguish an unverified result from a verified improvement.
