# Designing a VV skill

Start with a decision an agent gets wrong, not a topic to document. Write down a user
request, the result they need and a similar request for which that result would be
wrong. If an existing skill already owns that decision, improve it first.

## What belongs in the skill

- **A recognizable job.** Write the description for the agent choosing among installed
  skills. Name the trigger, the output and the nearest confusing alternative. For example,
  review returns findings, verification returns evidence and acceptance returns a decision.
- **Experience the model can't infer.** Keep non-obvious distinctions, failure modes,
  stopping conditions and ways to check the work. Skip general tutorials. If two correct
  implementations could differ, don't turn the preferred one into an acceptance criterion.
- **Boundaries before actions.** Preserve permissions, protected content, approval stops,
  artifact contracts and evidence requirements in the entry point. “Return source in chat”
  doesn't permit a temporary write. “The job ran” isn't an observation of success.
- **Room for judgment.** Give a useful default where a choice is open. Explain what would
  change the choice. A screenshot pair can show a moved button; it cannot prove persistence.
  Leave the choice of visual style to the brief and the agent.

There is no required body template. Keep each rule in one place. Read existing instructions
as a contract when editing: identify what the new text replaces, what it preserves and how
to tell the difference. See [writing for agents](skills/vv-write-for-agents/SKILL.md) for
harder prompt design questions.

## Decide what to load

The description competes for space even when a skill isn't selected. Once selected,
the entry point should solve a typical task on its own. Use a guide for a distinct decision
that needs depth. Give the trigger and the skip case next to its relative path. Compare
“See the full checklist” with “Before dispatching a worker read the handoff guide; skip
it for direct execution.”

Give every Markdown reference a direct route from its own `SKILL.md`. Refer to an
optional sibling by skill ID, not a relative path into another installation. State the
fallback. Don't require a particular host, an extra agent, personal setup or a new config
lookup for routine work. Honor relevant project instructions and supplied preferences.

An example demonstrates reasoning, not facts about the next task. Keep examples distinct
from scored prompts. After a failure, first check which revision ran, whether the prompt
was ambiguous, and whether the client or a deterministic check should own the constraint.
Prefer removing a conflict or narrowing a trigger over appending a new prohibition.

## Context budgets

These are **starting points for review**, not limits, release gates or measured optima.
For a rough estimate, divide the inventory's character counts by four. Hosts add paths and formatting,
tokenizers differ, and a mention of another skill doesn't prove it was loaded.

| Material | Approximate tokens |
|---|---:|
| Description | 40–80 |
| Small, single-decision entry point | 500–1,000 |
| Typical entry point | 1,000–1,500 |
| Multi-stage workflow | 1,500–3,000 |
| One specialized guide | 500–1,500 |
| Typical scenario, including other skills and guides | 3,000–5,000 |

Don't pad short skills or hide a safety rule to hit a range. A longer entry can save
several reads; a large library can be cheap if the agent only needs one section. Measure
the [whole route](evals/README.md#measure-the-route) and explain the trade-off in the PR.
If the shorter version makes a worse decision, the smaller file is not a win.
