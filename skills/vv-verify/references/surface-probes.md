# Choose a probe at the user's boundary

Pick a plausible wrong result that would still pass the obvious smoke check. Use only
approved environments and disposable test data. Follow the actual client to the intended
build. Don't create tooling, disrupt shared services or widen access to obtain proof.
If you cannot reach the relevant boundary, say which narrower claim you can test.

| What changed? | Try a distinguishing interaction |
|---|---|
| CLI flag or configuration | Compare omitted, empty and repeated values when their meanings differ. Combine sources to test precedence. Check exit status, output streams and the resulting artifact. |
| API input or error handling | Try an adjacent invalid input and a valid neighbor. If refusal order matters, combine two faults in one request. Check that a rejected operation left no unintended effect. |
| Browser action | Observe console errors and network traffic from before the gesture. Check what the user sees after the response. For persistence, reopen through a fresh read rather than trusting optimistic UI. |
| Interactive terminal | Resize, paste or interrupt an isolated operation. Check partial output, restored input handling and whether work continued unexpectedly. |
| Multiple clients | Separate identities in independent contexts. Observe the receiving side after an update, disconnect or reconnect. Check that a control client outside the intended audience remains unaffected. |
| Background processing | Match the submitted operation to the worker and final state. Acknowledgment isn't completion. Bound the wait and distinguish a pending result from a failed one. |
| Stored state | Repeat with existing or stale state. Read back through the normal consumer after reopening. Check whether a retry duplicates an effect. |

Locate UI actions by role and name or a stable test ID across translations, not
by layout. Check wording or accessibility independently when promised.

Use the contract to decide what should happen. Don't invent requirements for unspecified
inputs. A surprising adjacent observation is a lead, not automatically a regression.

If the outcome is unclear, align the action with the relevant request, logs or trace
and downstream result using a run marker or other reliable correlation. Don't attribute
another session's error to this test. A truncated log or a screenshot of a control
can't establish absence of failures. Report what the evidence actually distinguishes;
keep secrets and raw private data out of the report.
