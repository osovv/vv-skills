---
name: vv-codebase-design
description: Use before choosing data models, APIs, state ownership, queries, effects or module boundaries, including while implementing features, fixes and migrations. Design or simplify code from the caller's perspective. Skip for mechanical edits. For a separate cleanup of finished work use vv-simplify.
---

# Design for the next change

Write the example you want the next contributor to copy. Make the intended operation
easy to find, easy to follow and hard to misuse.
Return a proposal unless implementation is explicitly authorized. Keep the caller's scope:
design advice is not permission to refactor, introduce dependencies or change public contracts.

## Design philosophy

Preserve agreed behavior, safety invariants and adopted project decisions. A common pattern
is evidence of use, not a rule. Check contracts and callers; ask the owner about unresolved
business decisions. Challenge a proposal, even from the user or lead agent, when you can
show the cost to a caller and a better local choice. Respect the owner's decision within
those constraints. Taste isn't a review blocker.

- Start with a direct procedure. Keep the sequence and early exits together. Extract a
  decision or protocol the caller can then forget, not a class per step.
- Model decisions as functions of values. Derive live relationships instead of synchronizing
  copies with effects. Use the language's idioms rather than importing a runtime to imitate another.
- Prefer explicit queries and writes over Active Record for domain logic. A property read
  can fetch new facts; saving can trigger unrelated work. Keep both visible. Use the existing
  ORM where it fits. A different persistence layer needs a better reason than taste.

What complexity belongs to the problem, and what did the implementation add?
That question from *No Silver Bullet* and *Out of the Tar Pit* guides three choices:

- **Information hiding** (Parnas, McConnell's *Code Complete*): keep the business sequence
  visible and hide the decisions callers can forget. Inlining and extraction are both
  refactorings (Fowler).
- **Domain modeling:** establish what terms mean in this bounded context (Evans). In a
  functional model (Wlaschin), algebraic data types can express exclusive alternatives
  while independent facts coexist.
- **Values and time** (Hickey, Clojure): distinguish an identity from a snapshot. A live
  estimate can follow new inputs; an agreed price is a historical fact.

## Work from a change, not a target architecture

1. Pick the requested operation and a nearby case that might need a different answer. Trace
   both from a caller's vocabulary to the code, data and tests. Identify the rule that must
   hold, who owns it and which effects are visible. For new work, label proposed behavior.
   When adding a runtime boundary or stateful workflow, ask how the next agent can
   exercise it, observe the outcome and reproduce a failure without the author's session.
   Skip infrastructure questions for local code with a direct check.
2. Read the simplest version in execution order. Keep a coherent procedure intact. Local
   mutation beats repeated copying when nobody observes intermediate state. Check aliases, shared
   writers and hidden I/O before calling it local. Separate a decision from its effects when
   doing so removes a real burden, not to manufacture layers.
3. Before creating a second path, search for the responsibility under other names. Check
   what the platform already handles. When replacing a known predecessor, inspect the
   relevant operation there before assuming you need to rebuild it. If a
   supported operation already fits the same contract and boundary, reuse it **on the first
   opportunity**. Extend its owner for a shared invariant. Keep independently changing concepts
   separate even if their current implementations look identical.
4. Compare the direct path (including doing nothing) with the closest viable alternative.
   Suppose your assumption is wrong. Can one caller change its mind, or must every caller
   migrate together? Count the commitments others will build on, not just the cost of a rewrite.

For example, guessing the wrong sort order for a local view costs a small edit.
Promise that order to API clients and changing it may mean supporting two versions.
If clients need the guarantee, make it explicit. Otherwise keep the choice local.

Compare what application authors have to write, not just how simple the library is.
It's worth building complex machinery once if it frees callers from a difficult
protocol or lets them combine operations in useful ways. A transaction can handle
rollback; the application still says which writes belong together. Try one operation
that breaks the pattern. Can you express it directly? Enforce a common shape when
variation itself would violate a contract.

For the first example others will copy, sketch a second operation with one different
constraint. What must its author remember? If the same field is required for one operation
and forbidden for another, try separate inputs before adding guards to every handler.
Keep shared checks at the boundary that can enforce them. Don't build the second operation
or a framework just to prove the point.

After a correction, look for the same mistaken assumption elsewhere in the current change.
Check a case where the original choice still makes sense before generalizing the fix.

## Go deeper only at the relevant decision

Start with the single closest guide if needed. Open another only for a specific question the
first leaves unanswered. Don't walk the table as a checklist or delegate a pass per row.

| Question | Guide |
|---|---|
| What makes this operation hard to understand or change? | [Complexity](references/complexity.md) |
| Which facts coexist, which states exclude each other, and who defines them? | [Domain modeling](references/domain-modeling.md) |
| Is mutation private? Can a snapshot go stale? | [State and time](references/state-and-time.md) |
| Where do decisions, effects, failure and retries meet? | [Procedures and effects](references/procedures-and-effects.md) |
| Should a caller reuse, extend, separate or remove an interface? | [Modules and boundaries](references/modules-and-boundaries.md) |
| What query runs, and what commits together? | [Data access](references/data-access.md) |
| Is this a derived value, editable state, event or effect? | [Reactive dataflow](references/reactive-dataflow.md) |
| How can we simplify or retire a path without changing behavior? | [Refactoring](references/refactoring.md) |
| Can the next contributor find the supported path and diagnose its effects? | [Designing for agents](references/agent-friendly-design.md) |

For rationale and influences, see [design notes](references/sources.md). No external reading
is needed to use the skill.

## Show the decision

Name the owner and recommendation, including **keep as is** when justified. Show the real
caller or a small example, what the alternative costs and what evidence would reverse the
choice. Walk both cases: reject the mistake, preserve the valid neighbor. Test what the contract
**requires**, not one implementation it permits. Would the check also pass on another correct
implementation? For a migration, include consumers, compatibility and exit criteria. Keep the
answer proportional to the change.

If implementing, exercise the affected behavior and report actual observations separately from
predictions and remaining gaps. Don't declare a design proven by a sketch or a passing build.
