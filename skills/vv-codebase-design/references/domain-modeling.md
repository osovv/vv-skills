# Model valid cases before choosing types

Use the domain's words. Ask for examples of a valid case, a forbidden case and the nearest
exception. Who can decide which is which? If the answer changes across contexts, model that
difference before trying to share a type. A customer in support need not carry the same facts
as a customer in accounting.

## Distinguish alternatives from independent facts

Consider a screen that can show previous data during a reload. `loading: boolean`, optional
`data` and optional `error` leave every reader to interpret combinations. But a simple
`loading | success | failure` would erase a valid combination too.

Suppose a failed refresh must keep showing the previous data. One possible representation:

```ts
type View<T> =
  | { kind: "idle" }
  | { kind: "loading" }
  | { kind: "unavailable"; error: Error }
  | { kind: "ready"; data: T; refresh: Refresh }

type Refresh = { kind: "idle" } | { kind: "pending" } | { kind: "failed"; error: Error }
```

Walk an initial failure and a refresh failure. Only the latter has data. If selection and
sorting can vary independently, keep them as separate fields rather than multiplying variants.
Use a sum (one of) for exclusive cases and a product (together) for independent dimensions.
Use native records, enums, tagged values or validated constructors. Don't import a type
framework just to reproduce the notation.

## Check transitions and boundaries

- Write the consequential transition as **current facts + event → next facts or rejection**.
  A type describing legal snapshots does not by itself prevent an illegal transition.
- Validate external inputs at the boundary. An annotation is not runtime validation. Check
  old stored representations and unknown variants before changing an exposed format.
- Model domain failures the caller can act on. Keep the project's established error channel
  if it already preserves those distinctions. Don't create a new class for each noun.
- Test both a prohibited transition and an allowed neighbor through the real operation.
  If a business distinction is missing, ask for that distinction, not a preferred type syntax.
