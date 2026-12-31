---
name: vv-setup-project
description: Prepares a repository for agents to make and verify changes. Use to capture product and engineering principles, guide reviewers, map checks, prevent recurring mistakes or build a harness to run and diagnose the application.
---

# Set up a project

Prepare the repository so a new contributor can understand the product, make sound engineering decisions and verify their work without relying on the maintainer's memory. Find the gaps yourself and bring concrete proposals. Don't wait for the user to name the files or tools they need.

## Understand the project

Start read-only. Pick a representative change and follow it from the contributor's entry point through the code, its consumers, tests and CI. Inspect current edits, package rules, examples and relevant project history. Check which instructions and local skills the host actually delivers. Before any probe, confirm the target and permitted operations. Keep credentials and sensitive payloads out of artifacts.

Recover decisions the owner has already explained in the conversation or project materials. What did they choose, over what alternative, and why? Distinguish agreed policy from habits, workarounds and your own inferences. In an empty repository, start from the agreed goals and flag what you can't yet check.

## Setup checklist

For a full setup, consider every row, starting with project guidance. For a narrower request, skip unrelated rows. Read the guide for each applicable row before proposing changes.

| What to check | What to read |
|---|---|
| Can a new contributor find the product goals, domain terms, engineering principles and review risks? | [Project guidance](references/project-guidance.md) |
| For a UI project, can someone place a new action, choose a supported component variant and check it in context? | [Design decisions](references/project-guidance.md#design-decisions) |
| Which recurring manual checks could a tool or small script automate? | [Engineering guardrails](references/engineering-guardrails.md) |
| How do you design tests, choose checks and identify what still needs live acceptance? | `vv-verification` if available, otherwise the project's tests and runner |
| Can you run a real operation, inspect its effects and diagnose a failure? | [Agent harness](references/agent-harness.md) |
| Can concurrent tasks or checkouts interfere with each other? | [Environment isolation](references/environment-isolation.md) |
| Can you trace an action through the running application, including background work? | [Runtime feedback](references/runtime-feedback.md) |
| Which deployment and diagnostic evidence can you obtain without an operator? | [Operational access](references/operational-access.md) |

## Propose improvements

Lead with the most consequential gap. Show the evidence, the decision or operation it affects and the smallest useful change. Draft key wording or show how a proposed tool would work, what it costs to maintain and how to test it. Group independent changes so the owner can accept them separately. Briefly account for what already works, what's unverified and what doesn't apply. A missing file alone isn't a gap.

For an assessment only, stop here. For unresolved design trade-offs, consult `vv-codebase-design` if available. Ask about remaining decisions one at a time, with a concrete example and recommendation. Don't turn a preference into a blocking rule. If the project uses `.vv/findings/`, clarify who may record findings and when. Review itself stays read-only.

Wait for approval of the scope before writing. Get explicit approval for new dependencies, CI or permission changes and local skill registration. A setup request alone doesn't authorize enabling services, scheduling jobs, changing user configuration or publishing. Propose changes to product interfaces, access or infrastructure separately unless explicitly in scope.

## Implement and verify

Apply only approved changes at the maintained source. Preserve unrelated edits and reuse existing guidance and tools. Offer a local skill only for a project-specific procedure that needs one or when standalone distribution is requested.

- **Guidance:** Walk a relevant change and an unrelated one from the entry point without relying on this conversation. Show when a rule matters and when it can be skipped. Point test authors and reviewers to the same verification guide.
- **Checks:** Connect approved checks to the existing runner and agreed CI gates. Run a known violation and a similar allowed case in isolation. Confirm the diagnostic and exit status distinguish them.
- **Harness:** Run the documented operation on the intended build. Inspect the result, exercise a safe failure where relevant and clean up only resources you created.

Check that repeating setup wouldn't duplicate rules, commands or skills. Report what changed, where to start, what you observed and what remains unverified. For later drift, use `vv-improve-context` if available or the project's maintenance process.
