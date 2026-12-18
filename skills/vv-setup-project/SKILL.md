---
name: vv-setup-project
description: Prepares a repository for agents to make and verify changes. Use to capture product and engineering principles, guide reviewers, map checks, prevent recurring mistakes or build a harness to run and diagnose the application.
---

# Set up a project

Treat “set up this project” as a request to assess the whole path from a contributor's first decision to evidence that a change works. Don't ask the user to choose files or name the gaps first. For a narrower request, cover only the relevant items. Setting up review guidance doesn't require a product interview or a new test harness.

## 1. Discover before asking

Start read-only. Inspect the repository and current edits. Trace a representative change through its consumers. Check contracts, examples, tests and CI. Look at relevant project history when the reason for a choice is unclear. Find the maintained sources of generated files. Confirm the target and permitted operations before any probe. Keep credentials and sensitive payloads out of artifacts.

### Setup checklist

For a full setup, read [project guidance](references/project-guidance.md) first. For a narrower request, read it when assessing or writing project instructions, product principles, a glossary or review guidance. Use the examples to decide what belongs in each document and what to leave out.

For a full setup, account for every row, including on repeat runs. These are questions for you to investigate, not an interview script or a list of files to create.

| Area | What can the next contributor do without the maintainer? |
|---|---|
| Product | Identify who needs the product, why, and which outcome takes priority when goals conflict. |
| Language | Distinguish domain terms whose confusion would change behavior. |
| Entry point | Find the instructions, package rules and local skills the host actually delivers before acting. |
| Engineering | Choose between plausible designs using agreed principles, exceptions and a sound example, including UI conventions where relevant. |
| Review | Recognize costly failures specific to this product and distinguish a blocker from a preference. |
| Engineering guardrails | Let tools catch recurring mistakes instead of relying on someone to spot them in every review. |
| Verification | Design a meaningful test, run the right checks and explain what a passing result leaves open. |
| Operation | Start an isolated instance, exercise a real workflow, inspect effects, diagnose failure and clean up. |
| Live acceptance | Identify which claims need a deployed system, what access is approved and what evidence is still missing. |

For a judgment call, look for a choice the owner has already explained in the conversation or project materials. What did they prefer, over what alternative, and why? Check the next plausible case. Today's implementation shows what happens, not necessarily what should happen.

### Investigate missing capabilities

When assessing or designing the project's verification strategy, use `vv-verification` if available. Otherwise, start from the project's existing checks and identify which claims they can and cannot establish.

Look for checks contributors repeat by hand in reviews, release instructions and past fixes. Use [engineering guardrails](references/engineering-guardrails.md) to explore what the project could prevent, reject or flag automatically. If no built-in rule fits, consider a small custom lint rule, analyzer or repository script. Don't wait for the user to suggest a tool.

For application setup, start from the documented prerequisites without relying on the maintainer's terminal or this conversation. Can you perform one real operation, inspect the effects and explain a failure? Can you vary an input or inspect the relevant state before it disappears? A scripted demo alone answers only the questions its author asked.

Skip harness work for unrelated setup. Start with the most specific match. Open another guide only if a separate question remains:

- [Environment isolation](references/environment-isolation.md) — run multiple checkouts
  or tasks side by side without interference or resource exhaustion.
- [Runtime feedback](references/runtime-feedback.md) — connect actions to live processes,
  browser events, logs and resulting state.
- [Operational access](references/operational-access.md) — establish which deployment and telemetry evidence you can obtain in each environment and what requires an operator.
- [Agent harness](references/agent-harness.md) — when the missing capability is unclear
  or you need to choose between existing tools, instructions, a driver and a product change.

Lead with the most consequential gap. For each gap show the evidence, the decision or operation it affects and the smallest proposed fix at its source. Group the rest briefly as covered, unverified or not applicable, with reasons. Missing files alone aren't gaps. For an empty repo, start from agreed goals and flag what cannot be exercised yet. For an assessment-only request, stop here.

## 2. Establish policy and permission

Bring a proposal the owner can review. Draft the key wording in the conversation and show which decision it changes. Mark inferred priorities as proposals, not policy. Don't turn a preference into a blocking check. For competing implementations, consult `vv-codebase-design` if available. Ask only about unresolved choices in scope, one at a time, with a concrete example and recommendation:

- Which failures must never happen? Which contracts or ownership boundaries are mandatory?
- If two implementations compete, which one should future changes follow? Are there sanctioned
  exceptions, and when do they expire?
- What must run before delivery, what needs human judgment, and where may evidence be collected?
- Who may record unresolved findings under `.vv/findings/` and when? Keep review itself read-only.
  If the project opts in, document the write boundary, not a second copy of the ledger.

Present what to keep, link, update, create and leave out. For each proposed guardrail, show where it would run, what it would catch, what it would cost to maintain and how to test it.

Stop before writes until the scope is approved. Call out new dependencies, CI or permission changes and local skill registration for explicit approval. A setup request alone does not authorize enabling services, scheduling jobs, changing user configuration or publishing. Propose changes to product interfaces, access or infrastructure separately unless explicitly in scope.

## 3. Build the approved path

Apply only approved items. Edit maintained sources, not generated outputs. Preserve unrelated
edits and existing equivalents. Keep one authority per decision.
For an approved harness, implement the missing step in the project's toolchain.
If a command works but nobody finds it, repair the entry point or nearest example.
If it lacks a capability, prefer extending it over adding a parallel command.

1. Route agents from the existing entry point to applicable decisions **before** implementation. Give reviewers project-specific failures to look for, not a copy of the review procedure. Point authors and reviewers of tests to the same verification guidance.
2. Implement the agreed protections in the project's toolchain, starting with the most
   consequential gap. If a narrower API or type would require an unapproved product change,
   propose it separately rather than widening setup.
3. Connect approved checks to the existing runner and agreed CI gates. Link to the project's verification guide from the contributor entry point. Report missing checks rather than inventing commands.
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
- Walk a representative change and an unrelated one from the contributor's entry point. Without relying on the setup conversation, show which guidance changes a decision, what mistake it helps catch and when it can be skipped. This checks the path, not whether every model will follow it.
- Reassess the same inputs: a second pass should not append duplicate headings, rules, commands
  or skills. Preserve local decisions on reruns. If checks cannot run, report the exact gap;
  no claim of working setup for that part.

Report the resulting entry points, changes, observed checks, unverified areas and next decision.
For later drift use `vv-improve-context` if installed, or the project's maintenance process.
