---
name: vv-setup-project
description: Set up or extend a repository's engineering environment, including an agent harness to run, exercise and diagnose the application. Discover local rules, agree on invariants and build review guidance, runnable verification and preventive checks. Optional for other VV skills.
---

# Set up a project

Start where an agent needs a human to take over. Is the operation missing, broken or
just hard to find? Restore a working path from a real task to its checks. A folder of
templates is not setup. Support partial setup and repeat runs without requiring a
particular host, runner, sibling skill or VV plan.

## 1. Discover before asking

Start read-only. Identify which parts of setup the user requested. Inspect the repository and
current edits. Trace a representative change through its actual
consumers. Find the project's entry instructions, packages, adopted decisions, public contracts,
review and verification guides, tooling, CI gates, fixtures, and UI conventions if applicable.
Check how the host discovers scoped instructions and local skills. Identify the maintained sources
of generated files. Don't inspect private session stores or global config.
Discovery grants no live access. Confirm the target and permitted operations before any
probe. Keep credentials and sensitive payloads out of artifacts.

For application setup, imagine the maintainer's terminal is gone. Can a fresh agent
perform one real operation, inspect the effects and explain a failure? When the result
raises a new question, can the agent vary an input or inspect the interesting state
before it disappears? A scripted demo alone answers only the questions its author asked.
Skip harness work for unrelated setup. Start with the most specific match. Open another
guide only if a separate question remains:

- [Environment isolation](references/environment-isolation.md) — run multiple checkouts
  or tasks side by side without interference or resource exhaustion.
- [Runtime feedback](references/runtime-feedback.md) — connect actions to live processes,
  browser events, logs and resulting state.
- [Operational access](references/operational-access.md) — establish which deployment
  and telemetry evidence an agent or operator can obtain in each environment.
- [Agent harness](references/agent-harness.md) — when the missing capability is unclear
  or you need to choose between existing tools, instructions, a driver and a product change.

Return a short inventory: **area → existing owner → what works → missing protection**. Distinguish
observed habits, intended policy, transitional code and debt. A second implementation may be a
problem, not a new convention. For an empty repo, report only agreed decisions and what cannot
be exercised yet. For an assessment-only request, stop here.

## 2. Establish policy and permission

Use [project guidance](references/project-guidance.md) to identify the owner of each proposed
decision. For competing implementations, consult `vv-codebase-design` if available. Distinguish
an adopted invariant from a design preference: don't turn the latter into a blocking check.
Ask only about unresolved choices in scope, one at a time, with a concrete example and recommendation:

- Which failures must never happen? Which contracts or ownership boundaries are mandatory?
- If two implementations compete, which one should future changes follow? Are there sanctioned
  exceptions, and when do they expire?
- What must run before delivery, what needs human judgment, and where may evidence be collected?
- Who may record unresolved findings under `.vv/findings/` and when? Keep review itself read-only.
  If the project opts in, document the write boundary, not a second copy of the ledger.

Present what to keep, link, update, create and leave out. For each new guard, use
[preventive checks](references/prevention.md) to propose the mechanism, cost and validation cases.
Stop before writes until the scope is approved. Call out new dependencies, CI or permission changes
and local skill registration for explicit approval. A setup request alone does not authorize
enabling services, scheduling jobs, changing user configuration or publishing.
Propose changes to product interfaces, access or infrastructure separately unless
explicitly in scope.

## 3. Build the approved path

Apply only approved items. Edit maintained sources, not generated outputs. Preserve unrelated
edits and existing equivalents. Keep one authority per decision.
For an approved harness, implement the missing step in the project's toolchain.
If a command works but nobody finds it, repair the entry point or nearest example.
If it lacks a capability, prefer extending it over adding a parallel command.

1. Route agents from the existing entry point to applicable decisions **before** implementation.
   Record review-specific risks and exceptions, not a copy of the universal review procedure.
2. Implement the agreed protections in the project's toolchain, starting with the most
   consequential gap. If a narrower API or type would require an unapproved product change,
   propose it separately rather than widening setup.
3. Map each claim to its independent expectation, command or procedure, observable result,
   required timing, evidence location, known gap and owner. Wire commands into the existing
   runner and agreed CI boundary. Use `vv-verification` for advanced stack design if available.
   Never invent a command to fill the map.
4. Offer a project-local skill only for a genuinely local multi-step operation (e.g. provisioning,
   exercising and safely tearing down a sandbox) or explicit standalone distribution. Don't
   generate copies of global review, verification or maintenance instructions.

## 4. Prove setup works

- Run the documented entry points from the stated starting state. Inspect results and artifact
  paths. Exercise each new guard on an invalid case and a valid neighbor in a safe fixture.
  Show that the failing case failed for the intended reason and the runner propagated the failure.
- For a harness, actually perform the operation on the intended build, observe its result,
  exercise a safe failure where relevant and clean up only resources owned by the run.
  Check what the next agent receives, not just what exists on this machine.
- Walk a representative change and an unrelated one from the contributor's entry point. Check
  that applicable rules are discoverable and irrelevant procedures can be skipped. This checks
  routing, not whether every model will follow it.
- Reassess the same inputs: a second pass should not append duplicate headings, rules, commands
  or skills. Preserve local decisions on reruns. If checks cannot run, report the exact gap;
  no claim of working setup for that part.

Report the resulting entry points, changes, observed checks, unverified areas and next decision.
For later drift use `vv-improve-context` if installed, or the project's maintenance process.
