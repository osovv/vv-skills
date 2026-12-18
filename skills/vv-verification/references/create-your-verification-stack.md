# Build a verification stack

Give contributors a way to design a test for a new feature, run the checks that matter today and investigate what those checks miss. Start with one consequential behavior. You don't need a complete product or a mature suite to agree on how to test it.

For advice, propose changes without writing or running anything. Before implementation, agree on the checks, files, environment and write boundaries. Get explicit permission for new dependencies, CI changes or skill registration.

## Find the decisions behind the tests

Read the project's engineering guidance and recover decisions the owner has already explained. Follow a representative change from the consumer's action through the implementation, tests and CI. Where do the tests stop? Which dependencies run for real? How would you know if the action succeeded without producing its promised effect?

Compare the intended approach with what you find. If tests replace the storage layer because nobody can start a database locally, you've found a limitation, not necessarily a design preference. Propose a better default and name what's missing. Ask only about decisions or access you can't establish from the available evidence.

## Write VERIFICATION.md

Use the project's existing location or `VERIFICATION.md` at the root. A paragraph beside a README command can suffice for a small project. Answer two questions separately: **How should I design a new check?** and **What can I check today?**

### How to design checks

State agreed engineering choices directly. In `REVIEW.md`, point out risks a reviewer might overlook. In `VERIFICATION.md`, tell the author how to test for them. Link authors and reviewers to the same principles instead of copying selected rules into other files.

For example, a calendar lets organizers edit one occurrence of a recurring meeting without changing the rest. Review guidance might ask, “Could an edit intended for one date change the whole series?” Compare ways to guide the test author:

| Decision | Avoid | Prefer |
|---|---|---|
| Integration | “Follow the Testing Trophy.” | “Test calendar edits through the public operation with real storage. Reopen the series to catch changes that only worked in memory.” |
| Test doubles | “Mock the invitation client.” | “Run our invitation client against a simulated mail service. Inspect the request it sends so a missing date or wrong recipient fails the test.” |
| Unit tests | “Write a unit test for each class.” | “Test the recurrence library's date rules directly with fixed inputs and expected dates. Exercise private helpers through the operation that uses them.” |
| Composition | “Try weekly meetings in the library, API and UI.” | “Use each component intact at the next level. Cover date combinations in the library. In the calendar, check that moving one occurrence leaves its neighbors unchanged. In the UI, check that ‘Only this date’ selects the right scope.” |
| Refactoring | “Assert that the editor calls the update method once.” | “Check the resulting dates. Replacing an update with a rewrite of the series shouldn't break the test if all observable behavior stays the same.” |

Explain the principle before relying on an example. For fractal testing, say what makes a component a working system and what new failure its parent can introduce. For the Testing Trophy, explain where to invest and why, not how many tests to write. Use [strategy](strategy.md) for the reasoning behind these choices.

Keep only the guidance that fits the project, not the comparison table. Try it on a feature outside your examples. Could a contributor decide what to run together, where to simulate a dependency and which cases to leave to a lower level? Could a reviewer spot a test that passes without doing the work?

### How to use today's checks

Start from questions, not script names. Give starting points, not an exhaustive checklist. Ask contributors to choose or add checks for the risks their change introduces. For each material claim, give the independent expectation, command or procedure, evidence, limit, timing and owner. Share common prerequisites and ownership across entries.

For illustration, the calendar team runs isolated checks on every change and requires a sandbox delivery check before releasing changes to invitations. The project has no automated way to inspect the recipient's calendar.

| Question | Where to start and what to inspect | What remains open |
|---|---|---|
| Did the edit affect only one meeting? | Run `make test-calendar`. Move the middle meeting of a three-week series to Thursday. Reopen the calendar and expect Wednesday, Thursday, Wednesday. | The screen could send the wrong edit scope. |
| Does the application request the right invitation? | Run `make test-invites`. Compare the request captured by the simulated mail service with the guest and date selected in the calendar. | No real mail service received it. |
| Did the guest receive the invitation? | On an authorized sandbox build, invite a disposable guest from the calendar UI. Open the guest's inbox independently and match the meeting and date. Remove the test meeting and messages. | Delivery doesn't show that accepting adds the meeting to the guest's calendar. |

Use real project commands in the guide. Link to maintained setup, fixtures, evidence locations and repeatable procedures. If a required observation has no usable path, mark it **missing**. Say what would close the gap and who can arrange it. Don't invent a command or imply a pass.

## Choose complementary protections

Identify what each check adds. A type can prevent an unknown edit scope, but can't detect two valid choices wired backwards. An integration test through the API can verify both choices and still miss swapped labels on the screen. Check the actual control for that risk.

Consider properties or models for claims beyond individual examples, runtime measurements for operating conditions and calibrated evaluations for probabilistic results. Automate stable checks people repeat. Keep required gates and approvals. Don't add a layer just to complete a diagram.

## Design a live acceptance procedure

Name the system under test and what lies outside it. An automated journey through the whole calendar with a simulated mail service can catch a broken button. It can't establish delivery. A scripted check against an authorized deployment can be live acceptance. “End to end” alone tells you neither which systems participated nor what anyone observed.

Use the project's tools for operating and inspecting the running product. Live doesn't mean production. Write a procedure someone else can repeat. When authorized, run it yourself:

1. Confirm the build, environment, instance and permitted actions. Use disposable data and plan cleanup before changing state.
2. Start from a state distinguishable from success. Perform the real consumer action. A direct API call can diagnose a broken UI but can't substitute for using it.
3. Follow the same operation through completion. Independently inspect what the application and each relevant recipient recorded. Distinguish an attempted send, provider acceptance and actual delivery. A failed or partial read doesn't establish absence.
4. Vary one relevant condition and predict the outcome from the contract. Investigate surprises with traces. Report unspecified behavior as a question.
5. Record steps, observations and sanitized artifacts. Clean up only resources owned by the run. Report failures, including incomplete cleanup.

If you can't start, drive or observe the product, propose the smallest missing capability. Don't expand access or bypass approvals. For approved setup use `vv-setup-project` if available, otherwise extend the project's supported tools within scope.

## Make the checks runnable

Trace the documented path from a clean checkout through cleanup. Check declared runtimes, lockfiles, runner configuration, fixtures, environment prerequisites, CI jobs and required gates. Record variable names, never credentials. For deployment checks, confirm the build, migration, smoke and rollback procedures that apply.

Prefer the existing runner and commands. If a repeated step is hard to perform, consider a small tool. For the calendar, choose it by the missing capability:

| Missing capability | What you could build | What it can't tell you |
|---|---|---|
| Reproduce a mail outage without disrupting anyone. | A local mail simulator that rejects the next request and records what arrived. | Whether the deployed provider responds the same way. |
| Tell whether background work finished. | A bounded wait for the test meeting's job to reach a terminal state. | Whether the message arrived. A timeout leaves completion unknown. |
| Inspect delivery without opening an entire mailbox. | A reader scoped to a disposable inbox that finds messages by meeting ID and returns observed recipients and dates. | Whether those values are correct. Keep expectations in the scenario. |

Keep local fault controls separate from tools that access deployed systems. Don't introduce a framework, database, browser or container to fit this guide. If a runner is missing, propose the smallest suitable one before adding it.

Run each agreed entry point from its documented starting state. For a gate, try a known violation and a valid neighbor. Check the diagnostic, exit status and artifact location. Require a nonzero exit for a failed gate. A diagnostic tool can succeed at collecting observations even when they disagree. Document [how to interpret the comparison](oracles.md#differential-oracle).

Don't generate forwarding skills or require a global install. Offer a local procedure only for special orchestration, inspection or cleanup that commands and guidance can't express, or when standalone distribution is requested. Preserve existing procedures unless asked to change them. Check the host's discovery mechanism, show the proposed files and registration, obtain approval, then verify discovery and exercise the procedure through cleanup. Never edit global configuration.

## Keep it current

Update the guide when a principle, method, invocation, prerequisite, gate or guarantee changes. Another case in an existing suite rarely needs an edit. Revisit gaps after incidents, interface changes and environment changes. Rerun affected commands after upgrades. Version the guide, commands and procedures together and identify who maintains them. Keep individual run results with the change they support.
