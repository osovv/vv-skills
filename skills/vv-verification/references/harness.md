# Give the agent a way to operate the product

## Live acceptance

A harness lets the agent start or reach the right build, perform a task and see
what actually happened. A test runner can be part of it, but a list of test
commands doesn't tell the agent how to explore a surprising result. Use existing
tools: a browser, CLI, supported API, client or worker driver. Live means running
the product, not using production.

For each important journey, leave a procedure the next agent can repeat without
the author's machine or memory. When authorized, follow it yourself:

1. **Identify the target.** Record revision, build and environment. Verify which
   instance the client reaches. Use approved access and disposable data. Establish
   ownership and safe cleanup before changing state.
2. **Set up a distinguishing case.** Start from a known state that differs from
   the desired result. Write down what success and a plausible failure look like.
3. **Act as the consumer.** Use the real path. Setup may use a fixture; it must
   not perform the very operation under inspection. If the promise concerns a
   browser interaction, a direct request can help diagnose it, not replace it.
4. **Inspect the result yourself.** Observe the user-visible outcome and any
   promised durable or downstream effects. Correlate by a run marker when needed.
   If the evidence disagrees, inspect the relevant request, trace or state to
   locate the discrepancy. Don't infer success from an acknowledgment.
5. **Explore a variation.** Change one relevant condition, predict the outcome
   from the requirement and try it. If behavior is unspecified, report the
   observation as a question rather than inventing an acceptance criterion.
6. **Leave evidence and restore state.** Record exact interactions, expected
   versus observed values and sanitized artifacts. Clean up only resources owned
   by the run. Report unavailable steps and cleanup failures.

Example: a preference should persist after reopening. Start with a different value,
change it through the running application, close it and reopen the same profile.
Compare the displayed value with the selection, then change it back and repeat.
A success banner with the old value after reopening contradicts the claim. If you
can't reopen the profile, report only what you observed before closing.

Keep a live procedure when exploration, deployment or human judgment matters.
If a failure recurs, capture a deterministic reproduction where possible. That
doesn't retire an independent live gate.

## Reusable scenario support

Start with one real scenario using the project's fixtures, runner and supported
driver. Extract repeated setup, actions and observations only when that makes
the behavior easier to read. A few functions may be enough. `World` below is a
name for an isolated environment, not a required class, framework or scenario DSL.

## Keep decisions in the scenario

Suppose publishing a draft with a missing title must leave the draft intact and
emit no announcement. Publishing a titled draft must announce it once.

```text
with isolatedWorld() as world:
    world.addDraft("a", title="", body="hello")
    result = world.publish("a")
    world.finishPendingWork()
    assert result.error == MissingTitle
    assert world.readDraft("a") == Draft(title="", body="hello")
    assert world.announcementsFor("a") == []

    world.setTitle("a", "Greeting")
    assert world.publish("a").accepted
    world.finishPendingWork()
    assert world.announcementsFor("a") == [Published("a")]
```

The second action also checks that the observer can see a real announcement.
If the first action accidentally enqueued one, checking only after both actions
could attribute it to the wrong publication. Observe at each meaningful step.

- Use verbs for actions. Make relevant inputs, failure conditions and expected
  values visible. Hide ports, connection setup and cleanup, not business rules.
- Drive the real entry point. Keep internal collaborators real. At an external
  edge, script responses and capture what actually crosses it. Distinguish an
  attempted send from confirmed delivery. Check the simulator against a trusted
  fixture or approved sandbox when drift matters.
- Observe independently. For persistence, reopen through another client or read
  committed state from a fresh connection. Keep schema-specific reads in the
  adapter; assert on promised facts, not row layout. Don't let a fake manufacture
  both the expected effect and the observation.
- Isolate each scenario's data, clock and captured output. Use the actual completion
  signal or a bounded wait tied to the contract, not a sleep. If work might still
  arrive, report the observation window; you haven't proved absence forever.
- Ensure cleanup even on failure. Keep diagnostics that identify the action,
  expected fact and actual observation. Measure startup and reset costs before
  sharing resources; check for state leaking between cases.
