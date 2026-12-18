# Derive relationships; write sequences as procedures

Identify what the value means before choosing a reactive primitive. Follow the language and
framework already used by the project.

Compare the values and actions on a checkout page. Editing a quantity should update the
subtotal immediately, but only pressing the order button should submit the order.

| Meaning | Starting point | Counterexample to check |
|---|---|---|
| Current fact owned by this view | Writable source with a defined lifetime | Two views must not overwrite one another's unsaved input |
| Function of current facts | Computed value or selector | Changing either input must update the result without a second writer |
| User-editable draft | Independent state with an explicit reset or merge policy | A background refresh must not silently erase edits |
| A command with ordered effects | Procedure triggered by the action | A recomputation must not submit an order twice |
| History or an ordered stream | Events with explicit delivery and disposal semantics | Two identical events may both matter even if the latest value is unchanged |

The following is pseudocode, not a required signals API.

```text
subtotal = computed(() => sum(lines()))
onSubmit():
    snapshot = capture(lines(), destination())
    return submit(snapshot)
```

Don't copy `subtotal` into another writable cell via an effect just to keep it synchronized.
Do preserve an accepted quote when the contract says it survives edits to the cart. That is
a new fact, not a derivation of the current lines.

Trace the read graph and write paths. What invalidates each derived value? Can an observer see
a partial update? When a dependency changes, can a stale request overwrite a newer result?
Who cancels or disposes of a subscription? Check a rapid A → B switch with A finishing last,
then disposal. Use the project's actual scheduling semantics, not assumptions about batching.

Use effects for necessary interaction with outside systems. Keep existing stream machinery
where ordering, cancellation, buffering or backpressure is part of the problem. Don't add a
stream library for a sequential action or convert a working stream solely to match a preference.
