# Make the data operation visible

Start from the data the caller needs, not a graph of every entity related to it. Prefer an
explicit query or existing query operation with visible inputs, result shape and execution
point. Use the project's supported persistence mechanism. A different ORM is not a design
improvement by itself.

## Read path

Trace a representative request from the caller to actual storage. Identify scope (including
tenant and authorization), filters, selected values, cardinality, order and pagination. Check
where evaluation happens: constructing a query, iterating it, reading an association and
serializing a result can perform different amounts of work.

Example: a list needs each open invoice's ID and outstanding amount. A projection or aggregate
can answer that without loading every line item. Compare one invoice with a full page. Inspect
the query trace, returned rows and totals, including an invoice with no payments. Joining two
one-to-many relations can multiply rows and inflate a sum even in a single fast query.

Keep a particular screen's projection local when appropriate. If several callers must agree
on what “outstanding” means, find the owner of that definition. A named relation, view or
query function may suffice. A generic repository mirroring the query builder adds no policy.

## Write path

Identify which reads must still be valid at write time, which changes commit together, and
how callers observe conflicts. Look for implicit dirty tracking, flushes or callbacks that
persist more than intended. Use the existing transaction or concurrency mechanism rather
than assuming the order of statements provides isolation.

Try a stale writer and an aborted operation. Read back the committed state from outside the
unit of work. For a multi-tenant path, use approved isolated fixtures with colliding local IDs
and check both reads and writes, including cache hits. Database rollback does not unsend an
external message.
