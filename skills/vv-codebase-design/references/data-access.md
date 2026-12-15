# Make the data operation visible

Start from the data the caller needs, not a graph of every entity related to it.
With Active Record the object making a decision can also fetch its own inputs and persist
itself. The same apparent operation can then depend on which associations are already
loaded, when the database is read and which callbacks run. That coupling is the objection.
It's not a claim that every record hides work.

For a new rule, load the relevant facts explicitly, decide from those values, then make
the write and its transaction boundary visible. This can be one procedure using the
project's ORM. For simple CRUD with an explicit read and write, keep it simple. Don't
add a repository layer that merely renames the ORM's methods.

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
