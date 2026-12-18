# Simplify without changing the contract

Name the behavior that must survive, including errors, timing, persistent effects and public
formats. Establish an observable baseline. If requirements change too, separate that decision
from the behavior-preserving steps so each can be checked against the right expectation.
If the intended behavior is disputed, resolve it before turning today's output into a test.

## Try both directions

Compare when to share code and when to separate it. For example, a shop's cart and
receipt may need the same discount rule even though they display prices differently.
Sharing the calculation need not tie the two layouts together.

| Symptom | Candidate move | When to do the reverse |
|---|---|---|
| Several callers reproduce a difficult rule | Move the decision to its existing owner or extract it once | Inline a helper that merely renames a single obvious expression and hides the flow |
| Every caller manually orders a fragile protocol | Offer one operation that enforces the order | Collapse layers that forward the same arguments and errors without protecting anything |
| An abstraction accumulates caller-specific flags | Split independently changing cases and restore direct control flow | Reunify only the knowledge that must remain identical |
| Multiple writable values must be synchronized | Derive the dependent value | Store the value when it is a historical fact or materialization has a justified cost model |

Check the effect at the caller after each step. Did the reader lose a burden or did it just move
behind another name? Stop once the actual source of friction is gone.

## Retire a competing path

1. Inventory callers, package exports, generated clients, persisted formats, examples and
   consumers outside the checkout. An empty symbol search is not proof of no consumers.
2. Move a representative caller and check both success and failure through the supported entry.
   For an internal operation with known callers, migrate the rest and remove the obsolete path
   together if authorized.
3. If old consumers can still exist, identify the compatibility window, transition owner,
   allowed uses and evidence required for removal. Don't add a permanent forwarding layer
   merely to avoid updating examples.
4. Verify affected behavior and the remaining entry points. Search as a new contributor would:
   can they still find and copy a path that should no longer be used?

For a proposal report the sequence and checks, not a claim that the migration has run.
