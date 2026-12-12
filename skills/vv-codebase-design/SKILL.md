---
name: vv-codebase-design
description: Design or simplify code around a real change. Use for domain models, state ownership, procedures and effects, queries, reactive dataflow, module boundaries, API reuse and migrations. Not visual design or a PR verdict.
---

# Design for the next change

Make the intended operation easy to follow, hard to misuse and easy to find next time.
Return a proposal unless implementation is explicitly authorized. Keep the caller's scope:
design advice is not permission to refactor, introduce dependencies or change public contracts.

## Design philosophy

**Contracts come first.** Preserve agreed behavior, safety invariants and project rules.
Check the contract and real callers before treating a repeated pattern as policy. Ask the
owner about unresolved business decisions. These defaults guide open choices; a concrete
trade-off can outweigh them. They're not review gates. Prefer the project's idioms over
importing a new runtime or DSL.

**Procedure first.** Keep the business sequence visible. Use information hiding to give
callers one less decision to make. A long procedure can be simpler than a chain of wrappers.

**Functional domain modeling.** Within a bounded context, express decisions as functions
of values when useful. Algebraic data types can distinguish alternatives; independent facts
can coexist. Keep queries, effects and failure outcomes explicit.

**State and time.** Distinguish identity from a snapshot. Derive live relationships, preserve
historical facts and mutate private working data freely. Ask who can observe a write.

**Essential vs. accidental complexity.** Keep the distinctions the problem requires.
Look for coordination the implementation added. Inlining can remove as much complexity as
extracting a function.

## Work from a change, not a target architecture

1. Pick the requested operation and a nearby case that might need a different answer. Trace
   both from a caller's vocabulary to the code, data and tests. Identify the rule that must
   hold, who owns it and which effects are visible. For new work, label proposed behavior.
2. Walk the operation in execution order. Look for aliases, shared writers, hidden I/O and
   steps that can fail after a write. Identify the specific burden a new boundary would remove.
3. Before creating a second path, search for the responsibility under other names. If a
   supported operation already fits the same contract and boundary, reuse it **on the first
   opportunity**. Extend its owner for a shared invariant. Keep independently changing concepts
   separate even if their current implementations look identical.
4. Compare the direct path (including doing nothing) with the closest viable alternative.
   Simulate a real rule change. Which callers must now understand or coordinate more? Which
   mistakes become impossible? If an abstraction hides no decision, compare the caller without it.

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
| What example will the next contributor find and copy? | [Designing for agents](references/agent-friendly-design.md) |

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
