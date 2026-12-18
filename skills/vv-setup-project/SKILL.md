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

For “set up this project,” investigate every area below, including on repeat runs. For a narrower request, follow only the relevant sections. A request for review guidance doesn't call for a product interview or a new test harness.

### Product and engineering guidance

Read [project guidance](references/project-guidance.md) first. Use its examples to decide what belongs in the project and what to leave out.

- Who needs the product, and what takes priority when goals conflict?
- Which domain terms would lead to different behavior if confused?
- Which engineering principles, exceptions and examples help you choose between plausible designs? Include UI conventions where relevant. For unresolved design trade-offs, consult `vv-codebase-design` if available.
- Which risks would a skilled reviewer new to the product overlook?
- Can you reach these decisions from the project's entry point before you need them?

### Engineering guardrails

Read [engineering guardrails](references/engineering-guardrails.md). Look for checks people repeat by hand in reviews, releases and past fixes. What could the API prevent or a tool detect? Consider a small custom rule, analyzer or script when no built-in check fits. Leave judgment calls to reviewers.

### Verification

Use `vv-verification` if available to assess the strategy and guide the design of checks. Otherwise, start from the project's tests and runner. Can you tell how to design a test, which checks a change requires and what a passing result leaves open? Identify claims that need live acceptance and any missing way to observe the result.

### Agent harness

Read [agent harness](references/agent-harness.md) to trace a real operation from the documented prerequisites to cleanup. Can you run it, inspect its effects, vary an input and diagnose a failure? If a working command is hard to find, improve the entry point. If a capability is missing, look for the smallest extension to the existing tools.

### Environment isolation

When tasks or checkouts may run concurrently, read [environment isolation](references/environment-isolation.md). Identify shared resources and decide what each run needs to isolate or use in sequence.

### Runtime feedback

When a result depends on a running process, read [runtime feedback](references/runtime-feedback.md). Trace the action to the right instance and the effect that proves it worked, including any background work.

### Operational access

When deployment or diagnostics matter, read [operational access](references/operational-access.md). Establish what evidence you can obtain in each environment and what requires an operator.

## Propose improvements

Lead with the most consequential gap. Show the evidence, the decision or operation it affects and the smallest useful change. Draft key wording or show how a proposed tool would work, what it costs to maintain and how to test it. Group independent changes so the owner can accept them separately. Briefly account for what already works, what's unverified and what doesn't apply. A missing file alone isn't a gap.

For an assessment only, stop here. Otherwise, ask about unresolved decisions one at a time, with a concrete example and recommendation. Don't turn a preference into a blocking rule. If the project uses `.vv/findings/`, clarify who may record findings and when. Review itself stays read-only.

Wait for approval of the scope before writing. Get explicit approval for new dependencies, CI or permission changes and local skill registration. A setup request alone doesn't authorize enabling services, scheduling jobs, changing user configuration or publishing. Propose changes to product interfaces, access or infrastructure separately unless explicitly in scope.

## Implement and verify

Apply only approved changes at the maintained source. Preserve unrelated edits and reuse existing guidance and tools. Offer a local skill only for a project-specific procedure that needs one or when standalone distribution is requested.

- **Guidance:** Walk a relevant change and an unrelated one from the entry point without relying on this conversation. Show when a rule matters and when it can be skipped. Point test authors and reviewers to the same verification guide.
- **Checks:** Connect approved checks to the existing runner and agreed CI gates. Run a known violation and a similar allowed case in isolation. Confirm the diagnostic and exit status distinguish them.
- **Harness:** Run the documented operation on the intended build. Inspect the result, exercise a safe failure where relevant and clean up only resources you created.

Check that repeating setup wouldn't duplicate rules, commands or skills. Report what changed, where to start, what you observed and what remains unverified. For later drift, use `vv-improve-context` if available or the project's maintenance process.
