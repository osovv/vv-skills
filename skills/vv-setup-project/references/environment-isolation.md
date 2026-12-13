# Run multiple copies without interference

A worktree separates files, not processes or data. Start with the concurrency the
project needs. If a scarce resource can't be isolated safely, serialize its use and
make that limit visible. Don't require worktrees for projects that don't need them.

## Give each run an identity

Use a stable workspace identity and, where concurrent attempts can overlap, a run ID.
Branch names alone can collide across checkouts or after normalization. Don't switch
a checkout another session is using. Automate the project-specific bootstrap steps
through existing entry points. Provision configuration through approved channels;
don't clone personal credentials into every tree.

Separate resources by their behavior:

- **Endpoints:** include auxiliary listeners, development tools, mocks, callbacks and
  sockets. Prefer atomic allocation or let the process bind and report its endpoint.
  A free-port scan isn't a reservation. Propagate actual addresses to consumers and
  expose them alongside status, ownership and log locations.
- **State:** independent databases on a compatible shared server may suffice for
  divergent migrations. Separate the server if global settings or operations conflict.
  Check queue consumers, cache invalidation, storage paths, browser profiles and
  external effects. A key prefix doesn't isolate a global flush.
- **Disk:** share immutable dependencies and correctly keyed caches where supported.
  Keep mutable build output, generated configuration, reports and locks scoped to
  their actual owners. Avoid shared writable directories masquerading as caches.

## Bound the cost of parallel work

Start only the services needed. Check disk, memory and CPU under representative load,
including worker pools spawned by each runner. When concurrent builds or suites stall
the host, limit the expensive commands at their common entry point. Independent
per-checkout limits may still overload one machine.

Prefer existing runner controls. If a shared queue or semaphore is justified, check
that nested commands don't wait on themselves, cancellation releases capacity without
orphaning work, waiters can see progress and failures propagate. Check other callers
including CI before changing shared commands. Don't weaken coverage to reduce load.

## Prove independence and recovery

With permission, start two disposable runs at once. Use distinguishable inputs and
verify that each client, data read and log query resolves to its own run. Stop one
and repeat an operation in the other. Check the outcome, not just distinct port numbers.

Provide a way to list, resume and stop owned runs after an interruption. Recheck
ownership before cleanup; stale process IDs and age alone aren't proof. Separate
stopping services from deleting data or worktrees. Never discard work or shared
resources on the assumption that opening a PR ended the session.
