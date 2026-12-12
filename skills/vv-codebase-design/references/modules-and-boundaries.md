# Find the owner of the changing decision

An interface includes what a caller must know about ordering, defaults, errors, identity,
performance and cleanup, not just its signature. Start from two real callers or a caller and
a neighboring requirement. Read the implementations before inferring equivalence from names.

## Reuse, extend or separate

Ask which sites would have to change **for the same reason** and who authorizes that change.

| Evidence | Decision |
|---|---|
| An accessible operation already has the required meaning, error behavior and lifetime | Reuse it now. Don't wait for a third copy. |
| The same owner can absorb a real variation without leaking policy to callers | Extend it, preserving existing consumers. Show both call sites. |
| The proposed reuse crosses a forbidden dependency or forces unrelated policies to vary together | Keep separate contracts. Share only the stable common decision, if one exists. |
| Two paths compete during a migration | Specify supported uses, remaining consumers and an exit condition. Check compatibility before retiring either. |

Example: an invoice screen and receipt share a display rounding rule. Changing one without the
other is a bug. A settlement export needs exact minor units regardless of locale. Don't route
it through a display formatter or add an `isExport` flag to make the two look alike.

## Test the boundary, not the number of layers

- **What can callers forget?** If every caller loads settings, checks overrides and applies
  cutoff rules, expose the policy decision instead. Leave the business sequence visible
  where it matters; hide the incidental protocol that callers must otherwise reconstruct.
- **What if this layer disappeared?** If callers regain a subtle validation, consistency,
  compatibility or cleanup obligation, even a short wrapper can earn its place. If only a
  forwarding call disappears, consider inlining it. Check public consumers before removal.
- **What would a change cost?** Sketch the simplest competing interface at the call site.
  Compare the hidden assumptions, failure handling and edit sites for one plausible change.
  Don't add an adapter for an imagined backend or require multiple agents to compare sketches.

Exercise the boundary as a consumer. Tests that must know the private choreography may be
evidence of a leaky API or of the wrong test, not a reason to expose more internals.
