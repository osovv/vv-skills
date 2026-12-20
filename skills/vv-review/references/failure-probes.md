# Failure probes for a change

Pick the assumptions on which the change actually depends. For each: state what must be true,
construct the smallest case that would falsify it, then follow the real path. Don't manufacture
one finding per row.

| What moved? | What to try |
|---|---|
| A guard, test or fallback disappeared | Replay the case the old branch protected. Did validation move, become unnecessary, or vanish? |
| A function changed shape | Find a consumer relying on the old exception, missing value, wire field, ordering, or timing. Check both ends of a rollout. |
| A proxy, cache or decorator appeared | Trace a real method to the delegate. Look for re-entry, incomplete forwarding, changed identity or invalidation. |
| Ownership or tenant context crosses a boundary | Follow the identity through background work, cache keys, storage and output. Compare two isolated test tenants with the same local resource ID. |
| State can change twice | Interleave retries, cancellation, stale responses, teardown and partial completion. Who owns cleanup after each failure? |
| A decision combines separate reads | Suppose another writer commits between reads. Could the decision use facts that never held together? Trace the consequence and check for a shared snapshot or revalidation before the effect. |
| Representation changed | Exercise zero vs missing, empty vs absent, precision, encoding, clock boundaries and runtime-specific defaults. |
| A new helper or abstraction appeared | Search for who already owns the decision. Would a later policy change now require two edits? Can the caller use the owner without coupling independent contracts? |
| A check stayed green | Would it fail on the old defect? Look for fixtures bypassing the boundary, assertions copied from the implementation, or newly skipped cases. |

For a deep first pass, finish with one gap scan over the changed paths: moved code, defaults,
configuration and interactions not covered by the findings so far. Challenge fresh candidates with
the same evidence standard. If a probe requires writes or live access beyond the review boundary,
describe the missing experiment for verification instead. No extra agents or automatic fix pass.
