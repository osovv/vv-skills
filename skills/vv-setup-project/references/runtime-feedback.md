# Connect an action to its effects

Pick a question that cannot be answered from the build alone. For instance, a request
can be accepted while its background job never completes. Work with authorized targets,
isolated test data and the least sensitive observations that answer the question.

## Attach to the right run

Identify the checkout, build including local changes, running instance and actual
endpoint. Check the route the client uses, including proxies and workers. A listener
on the expected port could be a stale process. If identity is ambiguous, don't claim
the run tests this checkout or stop an unknown process to reclaim the port.

Prefer the existing process manager or runner. Make status, recent output and live
logs accessible from another shell, filtered by component and run. If output exists
only in someone's terminal, provide a supported capture or attach path. Separate
build failures from runtime errors. Wait with a deadline for the capabilities needed
by the task, not a fixed sleep or an unrelated health endpoint.

## Follow one operation

- **Browser:** use an isolated profile per identity. Attach console, page error and
  network observers before the action. Match the user's gesture to the request,
  response and rendered outcome. For streaming updates inspect the connection and
  the receiving client's state, not just the sender's optimistic update.
- **Service or worker:** carry a safe run marker or existing correlation ID through
  the request, queue and worker. If none exists, narrow to an isolated input and time
  window; say when attribution remains uncertain. Distinguish acceptance, execution,
  retries and the durable result. Check the result through its consumer.
- **CLI or interactive process:** provide repeatable input and access to stdout,
  stderr, exit status or terminal state. Check the resulting file or external effect,
  not just the success message. Preserve failures through wrappers.

Prefer a scoped query or sanitized excerpt over retaining raw browser traces, headers
or payloads. Capturing everything is not a prerequisite for observing one effect.

## Test the diagnostic path

Use a known safe failure in a disposable fixture. Can the next agent tell which
component failed and why, even after the command exits? Contrast it with a successful
run. If both observations look identical, locate the first boundary that loses the
signal before proposing instrumentation. Don't add a privileged inspection interface
just to expose internals.
