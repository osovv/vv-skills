---
name: vv-plan
description: Use after approval of a VV spec to write a Markdown implementation plan with file contracts, task dependencies, acceptance criteria, and verification steps. Stop before implementation.
---

# Write an implementation plan

Turn an approved spec into a plan an implementer can follow. Specify what to build and how to
verify it. Leave the full implementation to the implementer.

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
- Before proposing a new implementation, search by domain behavior and actual consumers. Identify
  the owner, API or component to reuse. If none fits, name the missing capability, incompatible
  contract or boundary. Don't treat repeated legacy code as precedent.
- Keep a coherent operation together. Split tasks for independently verifiable outcomes or real
  dependencies, not one task per helper. When the spec leaves a design choice open, compare the
  direct implementation with the proposed abstraction. Use `vv-codebase-design` if available.
- Check applicable project and package rules (`REVIEW.md` or equivalent) and verification
  guidance. Trace cross-cutting invariants beyond the files to edit. If a mandatory rule conflicts
  with the approved spec, surface both sources and stop for resolution. Don't plan a bypass.
- For each affected component, reuse its ID and name from the spec, for example
  `### C-01: Cache store`. Describe its purpose, contract, and dependencies by component ID.
  Do not invent components the spec does not define.
- Before defining tasks, list every affected file by exact project-relative path, role, and
  action: **Create**, **Modify**, or **Test**. Follow existing project conventions. Prefer
  focused files grouped by responsibility.

## Write the tasks

Group tasks under headings such as `## Wave 1: Cache operations`. Give each wave a goal.
Order tasks by dependency, with a unique, stable heading such as `### T-001: Read a cache entry`.

For each task:

1. Name the primary file and dependencies by task ID, or write `None`. If the task limits edits,
   list every allowed file, including the primary file, under **Write scope**.
2. Start the task at `pending`. Task states (`pending`, `in_progress`, `done`, `skipped`) are
   separate from the document status.
3. Describe the contract in full: inputs, results, material state changes, errors and effects.
   Where exact syntax matters, give fenced signatures, constants, configuration or a small
   algorithm in the project's idiom. Include constructors, type parameters, return types and
   state fields when they define the contract. Don't invent interfaces or require a foreign
   documentation style to fill out the plan. Do not copy a full implementation.
4. Give each acceptance criterion its own bullet. Include affected mandatory invariants and
   preserved behavior. Identify the property and its oracle: what observable result distinguishes
   correct behavior from a bug? Cover success, failure, edges, boundaries and concurrency
   where relevant.
5. Name the acceptance unit (task or wave) and its starting point relative to dependencies.
   The executor pins the actual revision at execution time. Record integration checks for
   interacting tasks, required independent reviews and verification, and when each is due.
   Put optional reviews in the description. Direct implementation never waives a required review.
6. Give exact verification commands or scenarios, expected results, and inspectable evidence.
   Derive them from the spec and affected consumers, not a preferred implementation. A passing
   check that cannot reach the changed behavior does not count. If installed, use
   `vv-verification` for its `references/oracles.md` and `references/evidence.md`.

### Example task

```markdown
### T-002: Read a cache entry

- **Status:** pending
- **File:** `src/cache.ts`
- **Depends on:** T-001

#### Contract

Use the store introduced in T-001. A read refreshes the entry's eviction priority.

~~~ts
/** Return the stored value and mark the key as most recently used, or undefined on a miss. */
get(key: string): T | undefined;
~~~

#### Acceptance

- Accept T-002 against the state after T-001. Check both cases before committing T-002.
- Reading an unknown key returns `undefined`.
- With capacity two, insert A and B, read A, then insert C. A must still return its value
  and B must be absent.

#### Verification

Run `bun test src/cache.test.ts`. Keep the output for both cases. The eviction case must fail
if reads no longer refresh priority.
```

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
4. Tell the user the plan is ready for `vv-execute`. Direct work is the default; delegation
   requires an explicit request and host support. Stop before implementing anything.

Only record `**Execution:** inline` when agreed. Otherwise omit the field. Never encode
delegation or tracked review checkpoints as plan modes.
