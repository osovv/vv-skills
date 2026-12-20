# VV Skills product workbench

I want to be able to pick up the design of VV Skills in a fresh session. This is where I keep the direction we've agreed on, the gaps I see in the collection and the decisions still open. A gap is neither a promised feature nor a request for a new skill.

[Why I build VV Skills](positioning.md) · [Product principles](principles.md) · [What ships today](../../README.md)

## Agreed direction

**Product engineering and software engineering.** I want to work with an agent from the point where I have a vague idea of what to build through to finding out how the product behaves in use. That includes questioning a product decision and observing the consequences of a change after deployment. Teams bring their own approaches to market research, pricing and customer acquisition.

**Evolution and accumulation.** When circumstances change, I want help deciding which assumptions to revisit. Once we've solved a problem, I want the next session to inherit that knowledge through the code, examples, checks and tools in the repository.

Two feedback loops can improve the same piece of work:

```text
Inner loop · one change

    Change ──► Review and verify ──► Acceptance decision
      ▲                                  ├── Requirements met: done
      │                                  ├── Evidence missing: unresolved
      └────────── Correct the defect ◄────┘

Outer loop · across sessions

    A mistake recurs ──► What in the project led us there?
          ▲                              │
          │                              ▼
          └── Still happens? ◄── Try the next change after improving the project
```

The inner loop can end with a gap in the evidence rather than a defect to fix. The outer loop matters even when every individual change eventually passes review.

**How people use VV.** Ideally an ordinary request is enough for an agent to recognize which skills apply. I also want a short way to opt into my engineering approach for a session. Anyone who wants just one skill should still be able to call it directly.

The depth of the work should follow the risk. A typo doesn't need a design interview. A one-character change to a rounding rule may deserve careful investigation. Discussing a change doesn't authorize edits. The [spec, plan and execution workflow](../../README.md#design-and-build-a-change) remains an explicit choice.

## Current capabilities

The collection has more to offer once we know what change we want than when we're still discovering the problem or investigating what happened in production.

```text
Where the work starts                Coverage today

What should the product do?      ──► Gaps in exploration, prototypes and requirements
What change are we agreeing to?  ──► Specification and planning
How should we build it?          ──► Design, implementation and simplification
Does it meet the agreement?      ──► Review, verification and acceptance
What happened after release?     ──► Gaps in delivery, observability and diagnosis

Across sessions                  ──► Project setup, feedback and handoff
                                     Gap in resuming interrupted work
```

These are independent reasons to reach for the collection, not a sequence of required steps.

| Work supported today | Skills |
|---|---|
| Design changes to code and check UI quality | `vv-codebase-design`, `vv-ui-design-principles` |
| Agree on a change, plan it and carry out an approved plan | `vv-spec`, `vv-plan`, `vv-execute` |
| Simplify a recent implementation and review changes | `vv-simplify`, `vv-review` |
| Design checks, verify a specific result and decide whether to accept it | `vv-verification`, `vv-verify`, `vv-accept` |
| Investigate recurring defects and track confirmed findings | `vv-audit`, `vv-findings` |
| Prepare a project, learn from a session and maintain project guidance | `vv-setup-project`, `vv-reflect`, `vv-improve-context` |
| Explain an idea visually, demonstrate a delivery and describe a PR | `vv-show-me`, `vv-dossier`, `vv-pr` |
| Write for people or agents and leave a handoff note | `vv-write-for-humans`, `vv-write-for-agents`, `vv-handoff` |

## Known capability gaps

### Deciding what to build

- **Product foundations.** We have guidance on where to keep product decisions. I want help uncovering the owner's reasoning, challenging it and recognizing when an old principle no longer serves the product.
- **Exploration and research.** A spec can be premature. I want to carry an unresolved question across sessions, distinguish facts we can investigate from decisions only the owner can make, and know when we have enough evidence to move on.
- **Prototyping.** People often discover what they want by using something. I want the person who will use the product to be able to shape it directly with an agent and keep the parts worth taking into production, including an interface they've already refined.
- **Requirements engineering.** We can specify a change, but agreements outlive individual changes. I want to know what was requested, what was agreed, what we committed to deliver and which checks still apply when a rule changes. Maintaining those distinctions has a cost.

### Operating the product

- **Delivery and recovery.** A reviewed PR leaves open how to roll out a change, recognize trouble and recover when only part of a migration has completed.
- **Observability.** We have some guidance on obtaining runtime evidence. We lack a method for deciding what to instrument, log, trace, measure and alert on, from system health to product usage and business outcomes.
- **Data visualization.** An agent can produce a dashboard that renders real numbers yet helps nobody investigate a problem or make a decision. I want that judgment to carry across projects and tools.
- **Diagnostics and performance.** Verifying a proposed fix is different from finding an unknown cause. I want help narrowing competing explanations for intermittent failures and slowdowns, whether we have a live system or only a captured profile.

### Continuing work

- **Resumption.** We can write a handoff. The next agent still needs to establish what changed in the meantime, which conclusions remain valid and what must not run twice.

## Collection architecture under consideration

The working name for the optional engineering mode is `vv`. It isn't an installed command. I want it to help the agent [focus on the decision at hand](principles.md#respect-the-agents-attention), recognize when the question changes and leave unrelated guidance out of the way.

The [first prototype](engineering-mode/README.md) assumes the full collection is installed. Individual skills remain independently usable. Installing the collection doesn't mean reading every skill on every task.

```text
Ordinary request ──► Host discovery ─────┐
                                         │
Session opt-in ────► Proposed vv mode ───┼──► Relevant installed skills, if needed
                                         │
Direct request ────► Named skill ────────┘
```

The [engineering philosophy](../../ENGINEERING_PHILOSOPHY.md) explains how I weigh alternatives. The host controls which instructions reach the agent, what survives compaction, which tools it can use and whether it can delegate. A portable skill cannot guarantee that a host remembers a session mode.

When considering a gap, the first question in [skill design](../../SKILL-DESIGN.md) is what outcome the user wants. A separate skill, a playbook within an existing activity, a reference for a particular decision and a project-level fix are different options. The number of reference files alone tells us little about where the boundary belongs.

## Open decisions

- When should the mode bring in a specialist skill or a deeper explanation of the engineering philosophy? When would that distract from the task?
- Which preferences need to shape the decision before the agent selects a specialist?
- Which activities need an independent entry point? Where would composing existing skills or improving their descriptions be enough?
- How should product exploration, prototyping and requirements relate to a specification for one change?
- Which parts of data visualization belong with observability, and which also matter for explanations and reports?
- Should the same skill cover leaving a handoff and picking up the work?

## Deferred directions

Building and operating other agents, including scheduled monitoring agents, is a separate area of engineering. I want to address observability without taking on that whole area now.
