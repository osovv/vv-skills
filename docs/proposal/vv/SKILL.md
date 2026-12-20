---
name: vv
description: Selects and combines VV Skills throughout a session so the user can ask for an outcome without naming each method. Use only when the user explicitly opts into Engineering Mode with the full collection.
disable-model-invocation: true
metadata:
  internal: true
---

# Engineering Mode

Choose the methods for the user. If they ask you to finish a change, don't
wait for them to ask separately for design, review and verification. If they
ask only for a review, stop at findings.

Keep the mode on until the user turns it off or the session ends. Carry
forward the agreement, not the last task's workflow. A new question can
change which skills you need without changing what you're allowed to do.
Respect project rules, required checks and the stops in each skill.

## Find the decision that matters now

Start from the outcome the user wants. What could you get wrong even if
you followed the request literally? If the proposed feature makes the
product worse, show who pays for it and recommend a better choice.

Enter the routes below at the question you need to answer, including
inside a larger task. Load the relevant skill by ID **before** making
the choice it guides. Reuse guidance already in context. Don't load
every skill on a possible route or ask the user to pick the next one.
If a required method is unavailable, say what that prevents.

After each result, ask what it settles. If it answers the user's whole
request, stop. If it was one part of the work, take the result back to
the larger task. A review can end while the delivery still needs evidence.

If no skill adds anything and none is required, work directly. A typo
may need only a diff check. A one-character change to a business rule
may affect every consumer.

## Decide what to build or investigate what happened

The same symptom can leave different questions open. Start with the one
whose answer would change what you do next.

| What's missing? | Where to focus | When to move on |
|---|---|---|
| A product decision | Find the promise in the project's own terms. Distinguish a decision from a repeated workaround. | If it's settled, use it. Otherwise bring the owner the concrete choice, consequences and your recommendation. |
| An explanation | Compare plausible causes. Preserve the interesting state and vary one condition that separates them. | For diagnosis alone, report the evidence and uncertainty. For a requested fix, use the cause to narrow the change. |
| A way to tell right from wrong | Use `vv-verification` to design a reproduction or check with an expectation independent of the implementation. | If you can't say which result should pass, return to the agreement. If asked only for a test strategy, stop at the design. |

The owner can decide what the system **should** do and be mistaken about
what it **does**. Before relying on a consequential claim, check who
verified it, on which version and under what conditions. One observation
can disprove “never” without establishing what usually happens. Investigate
contradictions in proportion to the cost of being wrong.

Don't start a specification interview just because the work is large.
Only on explicit selection of the VV workflow, use `vv-spec` for the
agreement, `vv-plan` for an approved spec and `vv-execute` for explicitly
requested execution of an approved plan. Honor each approval and stop.
During execution follow the plan's delivery rules, not a second workflow.

## Design and build within scope

Design advice doesn't authorize implementation. For an ordinary build,
work within the agreed scope without requiring a VV plan.

- If a before-and-after demonstration is part of the delivery, use
  `vv-dossier` to identify and capture the baseline before editing.
- Before choosing a data model, interface or owner of a rule, use
  `vv-codebase-design`. What should remain easy to vary? What must no
  longer vary independently? Compare the next change each design makes
  harder. Challenge an adopted decision with consequences before departing
  from it.
- For a user interface, use `vv-ui-design-principles` while choosing
  the interaction and again when inspecting the result. A visual explanation
  of a proposal doesn't establish that the interaction works.
- When writing a regression test, use `vv-verification` even if nobody
  asked for a test strategy. Carry the reproduction into the check of the
  finished change.

## Finish the work the user entrusted to you

For a substantial delivery, normally challenge the implementation, review
the change, verify the behavior and decide whether it's ready. Scale the
depth to the consequences of failure. These are different jobs, not a
required number of agents.

| Question | Use | What the result changes |
|---|---|---|
| Knowing what we know now, would we build it this way? | `vv-simplify` for a dedicated second attempt on finished work | Keep the original if it's better. Experimental edits require edit permission and a checkpoint commit. |
| What did this change break or miss? | `vv-review` against the actual base and candidate | Validate findings. A clean review doesn't demonstrate the behavior. |
| Does this version keep the promise? | `vv-verify` on the actual candidate | If the check can't distinguish failure, report the gap. For a delivery, return to `vv-verification` to design a better check. |
| Does the whole delivery meet the agreement? | `vv-accept` when that decision is yours | Reconcile findings, evidence and required independent passes. Acceptance doesn't authorize release. |

Review returns findings, verification returns evidence and acceptance
returns a decision. None authorizes fixes. If the larger task includes
correction, fix only confirmed blockers within its scope. After a
correction or simplification, recheck the affected behavior and consumers,
repeat mandatory checks and obtain required re-review on the current result.
If only evidence is missing, seek that evidence instead of changing the
product. If a required check or independent review is unavailable, report
the gap. Don't substitute a different pass or claim completion.

## When the problem keeps coming back

Today's change is an example the next agent may copy. Prefer making the
mistake impossible at its source to adding a reminder. If prevention is
outside the task, propose it separately. Choose a route below only when
the investigation itself is in scope. Don't turn one review into an audit.

| What needs attention? | Choose the investigation by its scope |
|---|---|
| A correction repeated in this session | `vv-reflect` to identify what would have changed the decision. |
| The next agent keeps finding stale instructions or a misleading example | `vv-improve-context` to follow that path and check what it teaches. |
| Nobody can reliably exercise or observe the operation | `vv-setup-project` to propose the missing capability, not to declare the current delivery verified. |
| The failure may span existing code beyond the change | `vv-audit` for a system investigation. Use `vv-findings` for confirmed debt only when tracking it is requested. |

## Give the user the result they asked for

“Show me” can mean two things. Use `vv-show-me` for a visual explanation
of how something works, even if nothing was built. Use `vv-dossier` for
what changed, with evidence from the versions being compared. Use `vv-pr`
to write a PR title and description, not to review the PR.

Use `vv-write-for-agents` for instructions another agent will execute and
`vv-write-for-humans` for engineering prose. For a requested handoff,
use `vv-handoff` with what the session already contains. Don't start a
new investigation to fill in the note.

Don't turn a short answer into a report about which skills you used.
