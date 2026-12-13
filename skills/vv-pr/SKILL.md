---
name: vv-pr
description: Write or update a pull request title and description, including GitLab merge requests. Use whenever preparing a PR for review, also as part of a larger task. Not a code review or acceptance decision.
---

# Describe a change for review

Write for someone who understands the project but wasn't present during implementation.
The diff shows what changed in each file. Explain what the reviewer would otherwise
have to reconstruct across files, commits, tickets and test results.

For a draft in chat, return text only. Don't create files, even temporarily.
Publishing, committing and pushing follow the permissions of the enclosing task.

## Establish the scope

Use the supplied material for a self-contained request. For repository work, read the
task, the full diff against the actual target branch and enough surrounding code to
understand the affected behavior. For a stacked change, distinguish what this PR
introduces from what it inherits.

Describe the net result at the revision under review. When updating a PR, replace
obsolete explanations and results rather than appending a history of attempts.
Preserve unrelated author content.

## Structure the description

Name the main effect in the title. Follow the project's naming conventions and
terminology. Put relevant ticket, design and dependency links above the first section.

Use the following `##` headings in order. Skip Demonstration if users see no change
and Review notes if empty. Translate headings consistently into the project's language.
An existing project template takes precedence.

### Why

Explain the problem and how the change addresses it in one or two sentences.
Give enough context to understand the decision without opening the ticket.

### Demonstration

Show what users get for each material change. Commands and passing checks alone
don't show the result. Choose the smallest example that makes the effect clear:

- CLI: the invocation and its actual output in a fenced block.
- UI: a screenshot or short clip of the interaction and resulting state.
- API or tool: a request and the relevant part of the response.
- Configuration: the setting and its effect.
- Bug fix: the same input before and after the fix, with both outcomes.

Prefer artifacts from the revision under review. Use only permissions already
granted to run commands or capture results. Preserve formatting, redact private
data and mark omissions. If an observation is unavailable, say so. Label any
illustration as such; never invent observed results.

### Review notes

Call out what deserves particular attention: a decision that might look accidental,
a compatibility constraint, a deliberate omission or an assumption shared across
components. Explain why it matters.

### How it works

Show the relationship that makes the change understandable. Choose the representation
according to what the reviewer needs to trace.

- Behavior: a decision table or pseudocode.
- Execution: the order of calls, state transitions or side effects.
- Architecture: where responsibilities moved and who depends on whom.
- Interfaces: the relevant part of a contract or data structure.
- UI: the component hierarchy, state ownership or visible interaction.

For changes spanning several components, include a structural view rather than
leaving the reviewer to assemble one from prose. Use a focused `diff` when comparing
an existing structure; show the resulting structure when it is mostly new.

Introduce each view with the point it illustrates. Order the explanation by how
the change works, not by file or commit order. For a straightforward change,
a sentence may suffice.

### Evidence

Connect each important outcome to an observation that distinguishes it from a
plausible failure. Prefer comparable before and after results. Refer back to
demonstrated results rather than repeating them.

Give the scenario, the observed result and a way to inspect or reproduce it.
Use screenshots for visible differences, measurements for performance claims and
named checks for behavioral guarantees. Suite totals alone don't establish the claim.

Distinguish observations from expectations. Preserve material failures, missing checks
and limits of the environment. Don't invent a baseline or present earlier results as
verification of the current revision.

Keep lengthy logs and secondary experiments behind accessible links or collapsible
sections. Keep private data out of published evidence.

### Merge danger

Always address reversibility and blast radius. Who or what could be affected if
the change goes wrong? Would reverting the code restore the previous behavior?

Identify when a two-way door becomes one-way. A deployment might be reversible
until the first write in a format older versions can't read. Name any required
rollout order or recovery steps.

For a routine change, a single sentence explaining why it's easy to undo is enough.

## Deliver

Read the description without the conversation. Can a reviewer see what users get
without checking out the branch or running anything? Can they tell what changed,
where to concentrate attention, what supports the change and what remains uncertain?
Remove material that serves none of those purposes.

Return the requested title and body. When asked to publish, confirm the published
text and return its URL. If you can't confirm publication, say so.
