# Designing a VV skill

What should the agent do differently? A skill can prevent a recurring mistake or
express the user's preference between valid solutions. Give one request, the result
the user wants and a similar request where that result would be wrong. If an existing
skill covers the decision, improve it before adding another.

For a design preference, explain the trade-off and what takes precedence over it.
For example, prefer a single owner when callers must follow the same rule, but keep
independently changing policies separate even when their formulas match today.
Check whether the agent follows the preference separately from whether the code works.
Neither establishes that the choice makes future changes cheaper.

When revising a skill, read it in full. Identify what the edit replaces, what must
stay the same and how to tell the two versions apart on the same task.

## What belongs in the skill

Write the `description` for the agent choosing among installed skills. Name the request
that should trigger the skill and the result it returns. Distinguish the closest alternative:
review returns findings, verification returns evidence and acceptance returns a decision.

Use the body of `SKILL.md` for decisions the agent is likely to miss. There is no
required template. Keep each rule in one place.

- Put permissions, protected content and approval stops **before** the actions they govern.
  A request for source in chat alone doesn't authorize a temporary file.
- Specify the deliverable and the evidence needed to call it complete. A screenshot pair
  can show that a button moved. It can't show that a setting survives a restart.
- Where several solutions are valid, give a default and explain when to choose differently.
  Don't make a preferred implementation or visual style a requirement.

Skip general tutorials. Use examples to illustrate a decision, not to supply facts for the
next task. Keep scored prompts out of examples. For conflicting instructions or unclear
task boundaries, see [writing for agents](skills/vv-write-for-agents/SKILL.md).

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
Explain the trade-off in the PR. To claim a saving in use, measure
[what the agent loaded](evals/README.md#measure-the-route). Reject a shorter
version that loses required behavior.
