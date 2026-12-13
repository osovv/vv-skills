# Can the next contributor find and exercise the supported path?

Try the next plausible task without relying on the conversation that produced the design.
Start from the words in the issue, not the implementation's exact symbol. Follow the first
credible search result, public export, usage example and test. Note where a reader must guess
which path is supported or carry hidden context to use it safely.

## Repair the misleading signal at its source

| Observation | Smallest useful intervention |
|---|---|
| The public API exists but callers find a private implementation first | Improve the public name, export or nearest real example |
| An old tutorial is the easiest example to copy | Update the tutorial and check that its example still works |
| New code must remember an ordering or scope rule at every call | Put that guarantee at the owner; make bypass difficult |
| An old path must remain for compatibility | Explain who still needs it and route new work to the replacement |
| A recurring mechanical mistake is easy to recognize | Prefer a type, restricted export, lint or test with an actionable diagnostic |
| Two legitimate paths look alike | Name the distinguishing business condition at the choice point |

For example, if the first search result for “send invoice” is a raw transport call, a second
guide saying “remember to check notification preferences” still lets the next caller forget.
Show the supported send operation at the entry point. Preserve a documented low-level use if
it serves a different contract. Test both a prohibited bypass and the permitted neighbor.

## Check discoverability

Repeat the search from the original vocabulary and a synonym. Show where a reader now lands,
which facts they can infer and what they must still be told. A reachable path is evidence
about the repository, not proof that future agents will choose it. To measure that, compare
fresh attempts on the same task and inspect what callers actually use.

Keep durable rationale at the decision owner. If documentation is necessary, describe the
boundary, reason, exceptions and trigger to revisit it. Don't generate an architecture inventory
or a mandatory new file, and don't reorganize unrelated areas as part of a local change.

## When the result crosses a runtime boundary

Follow one real action from input to the consumer that sees its effect. Imagine the
original developer's terminal has closed. Can another agent prepare the state, invoke
the operation, identify the running version and tell a delay from a failure?

For example, after a background import starts, a caller may need a way to distinguish
“queued” from “finished with rejected rows”. An existing job receipt and a scoped log
query might answer that diagnostic question. If the **user** needs the outcome, an
operator's log is no substitute for a product result.

Distinguish a missing product guarantee from missing access to an existing signal.
Design the former at its owner. For the latter, point out the missing development
capability and how to demonstrate it; leave tooling changes to approved setup work.
Don't add public endpoints, new state or layers just to make internals inspectable.
