# Keep the business sequence readable

Read the operation as a story: what comes in, what must happen in order, what can fail,
what has already taken effect, and what the caller can safely do next. If that story fits a
straight-line procedure with early returns, start there. Don't turn each verb into a layer.

## Separate a decision when it earns its place

Suppose preview and execution must agree about cancellation eligibility. A procedure can own
the I/O while a function decides from a snapshot and an explicit time. Schematically:

```text
cancel(id, reason):
    order = orders.read(id)
    if missing(order): return NotFound
    decision = decideCancellation(order, reason, clock.now())
    if denied(decision): return decision
    return orders.saveIfVersionMatches(decision.next, order.version)
```

The caller can distinguish denial from a conflict. An optimistic write protects the order
version, not a changing clock or a rule in another store. If eligibility must hold at commit
time, enforce that condition there. For a single obvious check used once, keeping it inline
may be clearer. A separate function need not imply another file, interface or framework.

In a language with callable objects, stable collaborators can belong to the instance while
request data belongs to the call. A closure or plain function may express the same contract.
Neither shape makes a database write pure.

## Trace the last successful effect

For each material failure, name what has committed, what remains uncertain and what a retry
would repeat. In `validate → persist → notify`, stopping on the first failure does not undo
an earlier write. If notification fails, distinguish “not created” from “created, notification
pending.” If the response was lost, even the caller's knowledge of creation may be uncertain.

Use the project's error idiom. Add a transaction, deduplication key or durable handoff only
for a demonstrated guarantee. Test the failure **after** persistence and retry through the
public entry point. Check persisted state and delivery attempts, not just the returned error.
