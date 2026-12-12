# State, ownership and time

Distinguish a stable identity from a value observed at a particular time. For each piece of
state in question identify its authority, writers, lifetime and observers. Ask which facts
must change together and which can safely be stale.

## Local mutation is a tool

```ts
function groupByAccount(rows: readonly Row[]) {
  const groups = new Map<string, Row[]>()
  for (const row of rows) {
    const bucket = groups.get(row.account)
    if (bucket) bucket.push(row)
    else groups.set(row.account, [row])
  }
  return groups
}
```

Here each call builds a fresh map and fresh buckets. No other actor observes intermediate
steps. Returning the result transfers the containers to the caller. A chain of immutable
copies would not improve isolation just by avoiding `push`.

Exclusive ownership permits reuse; it doesn't promise object identity. Unless identity itself
is contractual, check the resulting values and independence from other operations, not whether
the implementation reused a particular container.

The **rows** are still shared. Editing a row through a bucket would edit the caller's row.
Likewise, copying a map and appending to an existing bucket mutates an array the original map
still owns. Inspect aliases, callbacks, cached references and closures, not just local variable
declarations. Copy only the parts that need independent ownership. Check two calls with different
inputs and inspect the first result and the original inputs after the second.

## Shared changes require a protocol

First try giving independent operations independent working data. If sharing is necessary, name
the writer, the atomic transition and what readers may see. A module-global scratch buffer is
shared even if it is cleared before use. A single thread can still interleave tasks across `await`.

Example: an operator approves revision 7 while another operator edits revision 8. Is approval
of 7 still valid? If not, require a write conditioned on the observed revision and handle a
conflict. A second read alone leaves a gap before the write.

For derived data, first try recomputing it. If materialization is justified, specify the source,
key, invalidation, tolerated lag and rebuild path. An invoice's agreed price at sale time is a
historical fact, not a cache of today's catalog price. Change the catalog and check both views.
