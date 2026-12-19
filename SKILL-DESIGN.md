# Designing a VV skill

Use the [product principles](docs/product/principles.md) to decide what a skill
should help users accomplish, and the [engineering philosophy](ENGINEERING_PHILOSOPHY.md)
to settle engineering preferences.

Keep the relevant choice and reason in the installed skill; never
make an agent using the skill fetch contributor material. The essay doesn't
ship with the skills. For more sources, see the
[design reading notes](skills/vv-codebase-design/references/sources.md).

Start with a request and the result the user wants. Then change one detail that
should lead the agent to choose differently. If an existing skill already covers
that choice, improve it before adding another.

The [product workbench](docs/product/workbench.md) maps current capabilities,
gaps and open questions about where one skill ends and another begins.

Sometimes both solutions work and the user prefers one. Explain why and when to
make an exception. For example, a team might prefer to define a rounding rule once
so that a quote and an invoice always agree. If the two documents follow independent
rules, sharing the calculation just because the formulas match today could make it
harder to change one without affecting the other.

Before adding a rule, ask whether the better fix is a project change, a shorter
instruction or no change at all. When revising a skill, read it in full. Identify
what the edit replaces, what must stay the same and how to tell the two versions
apart on the same task.

Check three things separately: does the result work, does it reflect the intended
preference, and what happens on the next change? A passing test doesn't establish
the last two.

## Write a description that stands alone

Write for an agent choosing among installed skills. Lead with what the skill does and
the result it returns. Prefer third person (“Reviews a change…”). Name the request or
decision that calls for it, including work inside a larger task. An agent implementing
a feature may need to design a test before anyone mentions testing.

Distinguish neighboring skills by outcome: review returns findings, verification returns
evidence and acceptance returns a decision. Add an exclusion only where a plausible
request could go either way. Keep explicit opt-ins visible. Leave procedures and referrals
to other skills in the body: the user may have installed this skill alone.

Read the description on its own, then beside its closest alternative. Try a task that
changes from one activity to another and a similar task where switching is unnecessary.

## What belongs in the skill

In `SKILL.md` and its guides, address the reader directly. Write “Check the result” or “Can you verify it?” rather than “The agent should check the result.” Name a different actor when the distinction matters, such as an independent reviewer.

Focus on decisions the reader is likely to miss. There is no required template. Keep each rule in one place.

- Put permissions, protected content and approval stops **before** the actions they govern.
  A request for source in chat alone doesn't authorize a temporary file.
- Specify the deliverable and the evidence needed to call it complete. A screenshot pair
  can show that a button moved. It can't show that a setting survives a restart.
- Where several solutions are valid, give a default and explain when to choose differently.
  Don't make a preferred implementation or visual style a requirement.

Skip general tutorials. Use examples to illustrate a decision, not to supply facts for the next task. Before a comparison table, say what the reader should compare and give enough context to understand the choices. Prefer one familiar situation across rows when showing several sides of the same decision. A lookup table needs no invented story.

Keep scored prompts out of examples. For conflicting instructions or unclear task boundaries, see [writing for agents](skills/vv-write-for-agents/SKILL.md).

## Decide what to load

Assume the user installed only this skill. `SKILL.md` should suffice for a typical task.
Keep critical constraints there even when a specialized guide explains how to apply them.

For each guide, put its relative path in `SKILL.md` next to the condition for reading it.
Make the skip case clear. For example, [vv-execute](skills/vv-execute/SKILL.md) directs
the agent to [references/delegation.md](skills/vv-execute/references/delegation.md)
before dispatching a worker, not during direct execution.

Name optional skills by ID, never by a path into another installation. Say how to proceed
without them or when to stop. Respect project instructions and user preferences without
requiring a particular host, extra agent, personal setup or config lookup for routine work.

## Diagnose a failed trial

Check which revision the agent loaded and whether the task was ambiguous. Could a client
permission or deterministic test enforce the constraint? If the wording is at fault,
try resolving a conflict or narrowing a trigger before adding a prohibition.

## Context budgets

These ranges are **working hypotheses**, not CI limits, release gates or measured optima.
For a rough token estimate, divide the [inventory](CONTRIBUTING.md#local-checks) character
counts by four. Tokenizers differ and clients add paths and formatting.

| Material | Approximate tokens |
|---|---:|
| Description | 40–80 |
| Small, single-decision entry point | 500–1,000 |
| Typical entry point | 1,000–1,500 |
| Multi-stage workflow | 1,500–3,000 |
| One specialized guide | 500–1,500 |
| Typical scenario, including other skills and guides | 3,000–5,000 |

Descriptions can consume context even when a skill isn't selected. A longer entry point
can save several reads. Don't pad short skills or hide a safety rule to hit a range.
In the PR, explain what you kept inline and why. A smaller file doesn't show that
the agent read less. For that claim, compare [what the agent loaded](evals/README.md#measure-the-route)
on the same tasks. Reject a shorter version that loses required behavior.
