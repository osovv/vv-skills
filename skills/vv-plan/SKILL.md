---
name: vv-plan
description: Use to turn an approved VV spec into a Markdown implementation plan with file contracts, task dependencies, acceptance criteria and verification steps. Not general planning advice. Stop before implementation.
---

# Write an implementation plan

## Before planning

1. Read `.vv/specs/<id>/spec.md` in full. If absent, ask the user to run `vv-spec` first.
   Never plan from an archived package or silently convert an older format.
2. Check the document status directly below the title. It must say `**Status:** approved`.
   A draft, an applied spec, a missing or ambiguous status, or an approval mentioned only in
   an example is not enough. Stop and explain what is missing.
3. If `design-context.md` exists beside the spec, read it for rationale. Only `spec.md` defines
   requirements. Do not expand the scope or override the spec with design notes.
4. Read [the plan template](references/plan-template.md). The target is `plan.md` beside `spec.md`.
   If a plan exists, establish its status before drafting. Never rewrite an archived or applied
   plan or silently replace an approved one. Changing approved execution policy requires an
   agreed amendment. Use English for the plan unless requested otherwise, the user's language
   for dialogue, and stable filenames, IDs and `**Status:**` lines across languages.

## Map the change

- Link to `[Specification](spec.md)` and, if present, `[Design context](design-context.md)`.
  Relative links keep working when the package moves to the archive.
- Summarize the change, creation date, waves, affected modules, complexity, and why.
- Search by behavior and consumer. Reuse an existing compatible owner or explain the missing
  capability, incompatible contract or boundary. A repeated workaround isn't policy.
- Split by independently verifiable outcomes or dependencies, not helpers. Pin decisions
  other tasks rely on. Leave local choices to the implementer: if a different solution
  meets every obligation, could it still pass this plan? Don't turn a sketch into a
  requirement. Compare each optional layer with the direct path. What can callers now
  forget? Consult `vv-codebase-design` if available for unresolved choices.
- Check applicable project and package rules (`REVIEW.md` or equivalent) and verification
  guidance. Trace cross-cutting invariants beyond the files to edit. If a mandatory rule conflicts
  with the approved spec, surface both sources and stop for resolution. Don't plan a bypass.
- For each affected component, reuse its ID and name from the spec, for example
  `### C-01: Cache store`. Describe its purpose, contract, and dependencies by component ID.
  Do not invent components the spec does not define.
- Before defining tasks, list the files you expect to change. Give each file's exact
  project-relative path, role and action: **Create**, **Modify**, or **Test**. This list
  describes the work, not permission to edit. Put any file restrictions in the task.

## Write the tasks

Group tasks under headings such as `## Wave 1: Cache operations`. Give each wave a goal.
Order tasks by dependency, with a unique, stable heading such as `### T-001: Read a cache entry`.

For each task:

1. Name the primary file and dependencies by task ID, or write `None`. If the task limits edits,
   list every allowed file, including the primary file, under **Write scope**.
2. Start the task at `pending`. Task states (`pending`, `in_progress`, `done`, `skipped`) are
   separate from the document status.
3. Specify inputs, results, state changes, errors and effects. Where exact syntax is contractual,
   include fenced signatures, types, constants or configuration in the project's idiom.
   Don't invent interfaces, impose a documentation style or copy a full implementation.
4. Give each criterion its own bullet, including preserved behavior and mandatory invariants.
   Name the observable property and its independent expectation (oracle). Cover failures,
   boundaries and concurrency where relevant.
5. Name the acceptance unit (task or wave) and its starting point relative to dependencies.
   The executor pins the actual revision at execution time. Record integration checks for
   interacting tasks, required independent reviews and verification, and when each is due.
   Put optional reviews in the description. Direct implementation never waives a required review.
6. Give exact verification commands or scenarios, expected results and inspectable evidence.
   Derive them from the spec and consumers, not a preferred implementation. Consult the
   oracle or evidence guide in `vv-verification` if installed and the choice is unclear.
   For runtime checks, trace how the executor will reach the intended build, prepare
   state and observe the effect. Identify shared resources that require isolation or
   sequencing. If a necessary capability is missing, plan it only within approved
   scope; otherwise flag the prerequisite and the check it blocks.

For example, to check that reads refresh eviction priority, fill a two-entry cache with A
and B, read A, then insert C. A must remain and B must be absent. Don't require a particular
data structure.

## Check the plan

- **Coverage:** map each requirement to a task and a check the executor can run. Surface gaps in
  the spec; don't invent requirements or pre-judge code that hasn't been written.
- **Consistency:** confirm IDs, names, paths, types, and signatures agree across tasks.
  Dependencies must resolve without cycles. Define referenced symbols before using them.
- **Specificity:** replace placeholders, vague validation rules, unspecified error handling,
  “similar to task N”, and generic test instructions with actual contracts and checks.
- **Evidence:** could an implementer write a failing test for each condition? Does the proposed
  check exercise the affected consumers and preserve required behavior?

Fix issues inline. No second pass is required unless the user requests changes.

## Approval and completion

1. Save `plan.md` with `**Status:** draft` beneath the title. Show its path and ask for approval.
   Do not offer execution choices before approval.
2. For revisions, keep the draft status, edit, repeat the checks, and present it again.
3. Change the status to `approved` only after explicit user review and approval, or under a
   recorded grant that explicitly covers plan approval. Always honor a reserved approval stop.
   Identify who approved it. Only `vv-execute` may set `applied` after successful execution.
4. Tell the user the plan is ready for `vv-execute`. Pass on any agreed mode or
   explicit grant to choose between direct and delegated implementation. Otherwise
   leave the choice open for the executor to confirm with the user. Delegation needs
   explicit user authorization and host support. Stop before implementation.

Only record `**Execution:** inline` when agreed. Otherwise omit the field. Never encode
delegation or tracked review checkpoints as plan modes.
