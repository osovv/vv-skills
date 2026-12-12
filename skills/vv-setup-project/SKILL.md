---
name: vv-setup-project
description: Set up or extend a repository's working engineering environment. Discover local rules, agree on invariants and build review guidance, runnable verification and preventive checks. Not required to use other VV skills.
---

# Set up a project

Leave a working path from a real development task to the checks that protect it. A folder of
templates is not setup. Support partial setup, existing repositories and repeat runs. Don't require
a particular host, runner, installed sibling skill or VV plan.

## 1. Discover before asking

Inspect the repository and current edits. Trace a representative change through its actual
consumers. Find the project's entry instructions, packages, adopted decisions, public contracts,
review and verification guides, tooling, CI gates, fixtures, and UI conventions if applicable.
Check how the host discovers scoped instructions and local skills. Respect generated files and
edit their source instead. Don't inspect private session stores or global config.

Return a short inventory: **area → existing owner → what works → missing protection**. Distinguish
observed habits, intended policy, transitional code and debt. A second implementation may be a
problem, not a new convention. For an empty repo, document only agreed decisions and name what
cannot be exercised yet.

## 2. Establish policy and permission

Ask one unresolved decision at a time, with a concrete example and recommendation:

- Which failures must never happen? Which contracts or ownership boundaries are mandatory?
- If two implementations compete, which one should future changes follow? Are there sanctioned
  exceptions, and when do they expire?
- What must run before delivery, what needs human judgment, and where may evidence be collected?
- Who may record unresolved findings under `.vv/findings/` and when? Keep review itself read-only.
  If the project opts in, document the write boundary, not a second copy of the ledger.

Skip questions already answered by authoritative sources. Present a scoped proposal: what to
keep, link, update, create and leave out; checks to implement, their cost and how to validate
them. Get approval for the write scope. Highlight new dependencies, CI or permission changes
and local skill registration for explicit approval. Do not silently enable services, schedule
jobs, modify user configuration or publish anything.

## 3. Build the approved path

Use [project guidance](references/project-guidance.md) for file ownership and examples. Prefer
existing equivalents over new names. Keep one authority per decision. Preserve unrelated edits.

1. Route agents from the existing entry point to applicable decisions **before** implementation.
   Record review-specific risks and exceptions, not a copy of the universal review procedure.
2. Pick the most consequential gap. Can a narrower API or type remove the invalid choice?
   Otherwise add the smallest agreed check in the native toolchain: import restrictions, AST
   rules, a contract test, an integration fixture or a real user-path probe. See
   [preventive checks](references/prevention.md). Implement the agreed checks, not just advice.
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
- Walk a representative change and an unrelated one from the contributor's entry point. Check
  that applicable rules are discoverable and irrelevant procedures can be skipped. This checks
  routing, not whether every model will follow it.
- Reassess the same inputs: a second pass should not append duplicate headings, rules, commands
  or skills. Preserve local decisions on reruns. If checks cannot run, report the exact gap;
  no claim of working setup for that part.

Report the resulting entry points, changes, observed checks, unverified areas and next decision.
For later drift use `vv-improve-context` or the project's maintenance process. Other VV skills
must remain usable without setup.
