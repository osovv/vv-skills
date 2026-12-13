# Test fixtures and helpers

A **test fixture** prepares isolated state and resources for an automated test
and cleans up afterwards. **Test helpers** perform actions or read observations.
Keep expectations in the scenario, independent of both.

Start with one test using the project's runner. Extract repeated mechanics only
when that makes the behavior easier to read. Here `isolatedWorld()` is the fixture;
`world` groups helpers such as `publish` and `readDraft`. Plain functions work too.
Don't introduce a framework or scenario language for this pattern.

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
