# VV Skills architecture workbench

What should an engineer be able to ask VV Skills to do, and which requests deserve their own skill?

The [positioning](positioning.md) and [principles](principles.md) guide these decisions. This is a working document for contributors. The [skill guide](../../README.md) describes what ships today. A proposal here isn't an instruction to an agent or a commitment to build it.

## Agreed direction

### Product engineering and software engineering

I want to work with an agent from the point where I have a vague idea of what to build through to finding out how the product behaves in use. That includes challenging the idea, building software and observing it after deployment.

I don't intend to prescribe how to research a market, acquire customers or price a product. A team's answers to those questions can change what we build. The team can bring its own methods for getting them.

### Two kinds of value

- **Evolution.** A new requirement makes an old decision worth revisiting. I want the agent to uncover the trade-off, challenge my assumptions and help me decide what to change.
- **Accumulation.** Once we've solved a problem, I want the next session to inherit the solution through the code, examples, checks and tools in the repository. Ideally the agent no longer needs the skill for that problem.

These describe what we gain. The two feedback loops describe how we improve the work:

- **Inner loop, one change.** Does it solve the problem? Can we simplify it? What did we verify and what would prevent acceptance? `vv-simplify`, `vv-review`, `vv-verify` and `vv-accept` answer different parts of that question. `vv-reflect` can identify a lesson worth keeping.
- **Outer loop, the project.** Why does the same mistake keep happening? `vv-audit` can establish its reach, `vv-improve-context` can trace what led agents there, and `vv-setup-project` can help put a better operation or check in their path.

Neither loop is a checklist for every task. A typo doesn't need a design interview. A one-character change to a rounding rule may need a careful investigation.

### How people should enter

1. **Ordinary requests.** Ideally the agent recognizes the work without the user knowing a single skill name.
2. **Explicit engineering mode.** I want a short way to ask the agent to use my engineering judgment throughout a session. `vv` is a working name, not an installed command.
3. **Direct requests.** Someone who wants just a review should be able to use `vv-review` on its own.

The mode should adjust the depth of the work, not expand its scope. Asking to think through a change still means no edits. The [spec, plan and execution workflow](../../README.md#design-and-build-a-change) remains an explicit choice.

## Capability map

Read each row as a request, not a proposed directory. The middle column names useful starting points today. The last column identifies work to investigate, not proven failures.

| Request | Where I'd start today | What needs a closer look |
|---|---|---|
| Explain who the product serves and which outcome wins in a conflict. | `vv-setup-project` and its [project guidance](../../skills/vv-setup-project/references/project-guidance.md) | Elicit the owner's reasoning, challenge it and revisit it when circumstances change. |
| Find out what we need to decide before we can write a spec. | `vv-spec` for an interview about a change | Separate questions the owner must answer from facts we can research and hypotheses we can try. Resume an inquiry across sessions. |
| Let me try the product before I describe it in detail. | `vv-show-me` for an explanation, `vv-ui-design-principles` for the interface | Build a usable prototype with a replaceable backend and identify what the user actually agreed to. |
| Change a requirement without losing earlier agreements. | `vv-spec` for the change, `vv-verification` for distinguishing examples | Track intent, decisions, release scope and observations separately when they evolve at different rates. |
| Model the domain, choose an API or change the architecture. | `vv-codebase-design`, `vv-plan`, `vv-execute`, `vv-simplify` | Compare competing designs before committing to a costly migration. Account for consumers we can't update together. |
| Find the cause of a failure or slowdown. | `vv-verification` for reproduction, `vv-verify` for evidence | Narrow competing explanations using runtime observations, traces and comparable measurements. |
| Decide whether a change is ready and explain the risks. | `vv-review`, `vv-verify`, `vv-accept`, `vv-pr`, `vv-dossier` | Follow the change through rollout, recovery and observations on the deployed version. |
| Know when the running product needs attention. | [Runtime feedback](../../skills/vv-setup-project/references/runtime-feedback.md) and [operational access](../../skills/vv-setup-project/references/operational-access.md) | Design instrumentation, metrics, dashboards and alerts around actual decisions. |
| Make the next change easier to get right. | `vv-setup-project`, `vv-improve-context`, `vv-reflect`, `vv-audit`, `vv-findings` | Check whether a fresh session finds and uses what the previous session left behind. |
| Explain a decision, delegate work or resume it. | `vv-write-for-humans`, `vv-write-for-agents`, `vv-show-me`, `vv-handoff` | Help the recipient distinguish completed work from stale assumptions before repeating an operation. |

## Design proposals

### One optional entry point

The proposed `vv` mode would carry enough of the [engineering philosophy](../../ENGINEERING_PHILOSOPHY.md) to guide open choices, recognize a change of activity and select the relevant installed skills. It should still be useful if only part of the collection is installed.

For example, "Why are imports slow?" calls for investigation. If the evidence shows that imports finish quickly but the UI reports completion late, the next question is which event the user should see. A preselected database optimization workflow would take us in the wrong direction.

VV can describe when independent review matters and what evidence to ask for. The host controls model selection, permissions, delegation, scheduling and what survives context compaction. An entry point cannot guarantee that a host retains a session mode.

### How to choose a boundary

Following [SKILL-DESIGN.md](../../SKILL-DESIGN.md), start with a request and the result the user needs.

| If the user needs… | Prefer… | Example |
|---|---|---|
| An independently useful result with its own trigger or stopping point | A skill | Reviewing a change returns findings. Accepting it returns a decision. |
| A repeatable sequence for one kind of task within a broader activity | A playbook inside that activity | Investigating a saved trace rather than a running process. |
| Knowledge needed at a particular decision | A reference | How to tell that background work has finished before asserting that nothing happened. |
| A guarantee the project can enforce | A change to the project | A command that refuses to run destructive checks against shared data. |

These are design choices, not a new packaging convention. A long list of references alone is no reason to split a skill.

### Prototypes and requirements

For a web product, the person exploring the interface might be the engineer, a product owner or a customer working with their own agent. Let them try a realistic workflow before asking them to describe every requirement.

If the interface is worth keeping, isolate the operations it needs behind an explicit contract. A simulated backend can implement that contract first. A throwaway prototype still makes sense when the only thing worth keeping is the answer to a question.

Suppose the prototype retries a failed submission automatically. Did the owner choose that behavior, or did the agent add it? Show what happens if the first submission succeeded but the reply was lost. A decision about retries can then supply an example for verification. The prototype alone doesn't settle the rule.

### Observability

Start with the decision someone needs to make. If completed checkouts fall, did fewer people start, did more attempts fail, or did the completion event stop arriving? A chart of completed checkouts alone can't distinguish those cases.

Product engineering defines what counts as a checkout and which population matters. Software engineering connects the events to service behavior through metrics, logs and traces. A useful dashboard should help the reader distinguish plausible causes and choose the next investigation. An alert also needs someone who can act on it in time.

## Open decisions

| Question | What would help settle it? |
|---|---|
| How much philosophy belongs in `vv`? | Find a design choice where the essay changes the reasoning beyond the specialist skill. Check a nearby case where the project has already settled the choice. |
| Can a short entry point help without taking over the session? | Compare a typo, a risky one-line change and a discussion that turns into an implementation request. Check which skills were available and which actions were authorized at each step. |
| Do product foundations, exploration, prototyping and requirements each need their own entry point? | Find an actual request for each outcome outside project setup or specification work. Identify where the existing skill would start too late or stop too early. |
| Where do diagnosis, observability and data visualization belong? | Compare designing a dashboard, investigating an incident with it and explaining the same data to a product owner. Identify the decisions shared with `vv-show-me` and `vv-dossier`. |
| Does resuming work belong in `vv-handoff`? | Try a handoff where a background job finishes after the note is written. Check whether the recipient can continue without repeating the effect. |

**Deferred:** a general methodology for building other agents, including scheduled monitoring agents. Designing an actionable alert is in scope even if we never build the agent that responds to it.

**Next discussion:** take the three entry-point cases above and decide what `vv` should add to each. Keep the option of no additional work for the typo.
