# Changelog

## Unreleased

- `vv-ui-design-principles` now weighs new controls against existing workflows, distinguishes extensions from redesigns and checks visible dimensions separately from touch targets.
- `vv-setup-project` now checks whether contributors can find and apply UI decisions, from choosing an interaction to verifying it on a populated screen.

## v0.3.0 — 2026-12-23

The collection stays at 21 skills. No skill was added, removed or renamed, and the
required tools, approval steps, and the paths and formats of saved work are unchanged.

### What's changed

- `vv-write-for-agents` now asks agents restating session state to preserve user corrections, decision status and the scope of delegated authority.
- `vv-write-for-agents` now distinguishes drafting a prompt for the user from preparing and sending an already authorized subagent assignment.
- `vv-execute` recognizes when a worker or reviewer cannot proceed without requiring a status label. A completed review that finds a defect still goes through validation.

- `vv-review` now asks what must eventually happen and whether separate reads can combine facts that never held together.
- `vv-setup-project` now tells agents writing `REVIEW.md` to check claims about current behavior against code and tests, while keeping project commitments distinct from implementation details.

- `vv-verification` now contrasts tests that can miss a defect with checks that expose it. It shows how to write project rules for test authors and reviewers, distinguish simulated requests from actual delivery and interpret comparisons between versions.
- `vv-show-me` now shows how to choose a visual from the reader's question, including when a table hides timing and when an interactive view adds value.
- Project setup now follows a checklist from product priorities to operational access. Each section points to the relevant guidance. The agent looks for manual checks worth automating, including with custom lint rules and repository scripts. Verification guidance separates test design from what today's checks prove.
- Skill descriptions now identify decisions that arise during a larger task, such as
  choosing an API, writing regression tests and checking the finished change. Each
  description stands alone. The VV planning workflow remains opt-in.
- Specification interviews leave reversible local choices to the agent. A user can
  explicitly let the executor choose whether to delegate implementation. Neither
  plan approval nor permission to review alone grants that choice. Unanswered
  reflection proposals stay pending. Reflection can propose an engineering fix
  without implementing it. Simplification weighs a fresh perspective against
  the cost of handing off a small change.
- VV now states the [engineering preferences](ENGINEERING_PHILOSOPHY.md) behind
  the collection. Design advice favors direct procedures and visible data access.
  Judge library complexity by the work it saves callers and the choices they keep.
  Agents should challenge costly proposals without treating preferences as project rules.
- Project setup and maintenance distinguish missing capabilities from working tools
  hidden by stale guidance. Repeated questions across successful changes can also
  reveal missing rationale. Delivery and review distinguish precedent from policy.
- Verification and execution favor real component interactions over private-method
  tests. Check independent algorithms directly for coverage, precision or diagnosis.
  The testing guide shows how to distribute cases across nested components.
- Writing and handoff guidance distinguishes preferences, decisions and forecasts.
  Reports and visual explanations show what changes for the user or caller.
  UI feedback distinguishes a pending action from confirmed success.

## v0.2.0 — 2026-12-14

The collection grows from 17 to 21 skills. The four additions are `vv-show-me`,
`vv-dossier`, `vv-pr` and `vv-simplify`.

### Upgrading from v0.1.0

The Skills CLI updates only installed skills by default. To add **all** missing
skills, including any you previously skipped, run
`npx skills@1.10.1 update --project --source osovv/vv-skills --discover`.

### What's changed

- `vv-verification` combines static checks, automated tests and live acceptance
  with properties, models and runtime evidence. It favors integration tests over
  isolated tests of implementation details. `vv-execute` carries that preference
  into assignments, and `vv-verify` describes when to exercise the running product.

- `vv-reflect` separates observed mistakes from suspected causes. `vv-improve-context`
  checks which lessons still apply before combining them. `vv-show-me` and `vv-dossier`
  distinguish measured data from what a summary alone cannot show.

- `vv-setup-project` helps agents run and diagnose applications, isolate concurrent
  work and find authorized paths to deployment and telemetry evidence. `vv-codebase-design`
  and `vv-plan` flag missing ways to observe runtime behavior. `vv-verify` suggests
  probes for real interactions, and `vv-improve-context` looks for recurring workarounds
  in supplied session summaries.

- `vv-simplify` rethinks a just-finished change, tries a simpler implementation
  from a checkpoint commit and checks that the required behavior still holds.

- `vv-plan` lists the files the agent expects to change separately from the files
  it may edit. If the plan missed a test file, `vv-execute` can update it and
  report the change when it already has permission. If permission is unclear,
  the agent stops and asks.
- `vv-verification` uses the requirement to decide what a test should expect.
  If a new fare starts at noon but the code still charges the old fare at 12:00,
  the test should catch the bug, not preserve it.
- When two updates can overwrite each other, `vv-verification` explains how to
  reproduce the lost update and why passing that test doesn't prove that every
  possible order of operations is safe.
- Install the OpenCode V2 plugin from GitHub with `opencode plugin add github:osovv/vv-skills#main`.
  OpenCode tracks the branch and can update just this plugin on demand.
- Install the full plugin directly from GitHub in Claude Code, Codex, GitHub Copilot CLI
  or Antigravity CLI. The [installation guide](README.md#installation) also covers
  DeepSeek Harness and individual skills.
- Check that skills.sh groups cover every shipped skill exactly once. Use the same
  file layout rules for local checks and committed trial inputs.
- Reject inconsistent trial comparisons before printing totals and flag empty final
  replies even after progress messages. New `plan.json` files store `ids` and `revisions`
  instead of a bare ID list. The updated reporter reads both formats.
- Choose skills by task in the README and on skills.sh. The README includes a worked
  verification example from [PR #8](https://github.com/osovv/vv-skills/pull/8).
- `vv-accept` now describes the request to decide whether a change meets its requirements.
  The acceptance criteria and permissions are unchanged.
- `vv-pr` starts each pull request description with an illustrated summary.
  For larger changes it shows each mechanism separately, using structural diffs,
  timelines, calculations and worked examples. User-facing results can appear
  alongside the explanation or in a dedicated walkthrough.
- Short answers, visual explanations and delivery reports no longer call for a full
  editorial or UI audit. The UI style catalog is for explicit AI-slop audits.
- Verification, project guidance and writing skills now route to guides by the decision
  at hand. VV specs and plans use the same evidence vocabulary without requiring two
  extra reads. `vv-execute` loads worker handoff details only for requested delegation.
- `vv-verification` separates retry effects from promised replies. Presentation skills
  check whether controls and literal examples still work on narrow screens.
- `vv-show-me` explains ideas and research with inline visuals or interactive artifacts.
- `vv-dossier` presents delivery outcomes with evidence, failed checks and gaps, including
  work completed by others. Neither skill requires a template or another skill.
- `vv-codebase-design` now explains its design philosophy in the skill itself: start with
  a direct procedure, model domain decisions with values, and distinguish private mutation
  from shared state. These are defaults for open choices, not new review requirements.

## v0.1.0 — 2026-12-12

First release of the 17-skill collection.

### Upgrading from a preview

- **Breaking for preview users:** VV now writes `spec.md`, `design-context.md`, `plan.md`,
  handoffs, lessons, runbooks, and their indexes in Markdown. Existing XML files are untouched.
  Finish active work with the earlier skills or create a new Markdown draft from the old notes
  and approve the spec and plan again. Renaming a file does not convert it.
- **Verification:** use `vv-verify` for routine checks and `vv-verification` for stack design.
  Setup no longer generates two local skill wrappers by default. Existing local procedures are preserved.
- A normal update refreshes installed skills only. To add all missing skills to a project, run
  `npx skills@1.10.1 update --project --source osovv/vv-skills --discover`.

### What's included

- Take a change from a design interview through an approved spec and plan to implementation with `vv-spec`, `vv-plan`, and `vv-execute`.
- Separate change review (`vv-review`), evidence collection (`vv-verify`) and controller acceptance (`vv-accept`). `vv-plan` and `vv-execute` look for reuse before creation. Corrections target confirmed blockers, not unrelated legacy issues. Automatic corrections stop after at most two rounds per unit.
- Use `vv-audit` for wider investigations and `vv-findings` for shared, unresolved Markdown records in `.vv/findings/`. Closed records live in Git history, not an archive directory.
- Use `vv-codebase-design` for procedure-first design, data modeling, state ownership, effects, queries, reuse and refactoring. Its on-demand guides compare alternatives against real callers. Design preferences alone never block a review.
- `vv-spec` and `vv-plan` can describe a single operation without introducing layers or prescribing JSDoc across languages. Set up working project checks and guidance with `vv-setup-project`, and maintain them with `vv-improve-context`.
- Design interfaces with `vv-ui-design-principles` and write for different audiences with `vv-write-for-humans` and `vv-write-for-agents`.
- Maintain project guidance with `vv-improve-context`, capture lessons with `vv-reflect`, and record unfinished work with `vv-handoff`.
