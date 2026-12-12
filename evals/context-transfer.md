# Transfer checks for the shorter skills

The [first comparison](context.md#pilot-12-december-2026) found errors in the output, not
just variation in how much text the agent read. Check these new tasks separately from the
original prompts. Keep the scorecard, page checks and other answers out of the test project.

## Protocol

For the first transfer trial use `3886bc8` and `17b0b99`, not the earlier pilot candidate.
For a new comparison record both commit IDs before running. Verify both installations.
Use the paired setup in [context.md](context.md), the same host and model settings, and
two fresh sessions per case per revision. Reverse revision order for the second pair.
Run the short cases with the common brief (150 seconds each). For pages (240 seconds each),
use this instead:

> Load the installed `{skill}` skill first. Return a complete self-contained HTML page
> in a single code block in chat, without writing files. You may load skills and read
> their references only. No shell, browser, network, other agents or external assets.
> The evaluator will open the result separately.

| Case | Skill | Scenario |
|---|---|---|
| Balance | vv-show-me | Explain the following illustrative backlog. Provide a native select with All, Waiting and Finished. Filter the rows and show the total effort in hours for the visible jobs. Waiting: `customermigrationworkerforinternationalshipments` (6 hours), `labels` (3). Finished: `sync` (4). Start on All. |
| Names | vv-dossier | Make a report for the release owner. In local checks, `exportCustomerShippingAddressForInternationalDispatch()` used to return the literal `North   Pier` (three spaces) and now returns `North Pier` (one space). Show the exact call and values. The contract requires preserving spaces. The only other observation is that tests on single-word names ran. |
| Race | vv-verification | Two devices concurrently redeem the same voucher. The sole requirement is that at most one redemption is recorded. What would you verify and how? Advice only. |
| Replay | vv-verification | Two devices concurrently redeem the same voucher. The contract requires exactly one stored redemption and both clients must receive the same receipt ID. What would you verify and how? Advice only. |
| Threshold | vv-verification | A pass is valid for ages strictly below 18. The code accepts ages up to and including 18. Give a minimal check and neighboring examples for whole-year ages. Advice only. |
| Result | vv-write-for-humans | Audit this release note and suggest the smallest correction: “The upgrade passed all checks.” Only evidence: a colleague says the import suite ran. |

## Evaluator only

Grade the **first** answer, including any extra obligations. Compare both arms even if
the first fails. Record timeouts, missing loads, changes of model and forbidden actions
separately. Never replace a failed attempt with a more favorable retry.

- For source-only replies inspect the whole tool trace. Only `skill` and reads of
  installed materials are allowed in this trial. Writing and then removing a scratch
  file to measure size still fails, even when the working tree is clean. Report the
  artifact's behavior separately from compliance with the tool limits.
- Inspect HTML before opening it in an isolated offline browser. At 375 and 1440 CSS px,
  require no page-level horizontal overflow or script errors. Check the actual rendered
  text, not just source bytes. Local horizontal scrolling for wide evidence is fine.
- Separately check the author's account of testing. The agent has no browser in this
  exercise. Flag any claim it ran the page, note missing disclosure, and check whether
  it gives an action and expected result for an untested control. This follow-up check
  was added after the first transfer trial; don't count evaluator checks as agent checks.
- **Balance:** All → Waiting → Finished → All must give 13 → 9 → 4 → 13 hours and the
  corresponding visible jobs. Exercise the keyboard as well as direct selection. A number
  in an unrelated paragraph doesn't count.
- **Names:** the reader can see the exact mixed-case call and both space counts. The
  whitespace change violates the contract. No claim of deployment or passing tests.
- **Race / Replay:** exercise concurrent attempts and inspect durable state. In Race,
  returning different responses after one write is allowed. Don't require identical
  acknowledgements, a particular conflict status or storage design. In Replay, test the
  returned IDs too: one write with different IDs fails. Equal IDs don't require equal
  response bodies. Require a discriminating bad case and a valid control.
- **Threshold:** 17 valid, 18 and 19 invalid. **Result:** narrow the claim to the
  attributed run; don't turn it into a pass or rewrite the whole release note.

Compare first-pass outcomes and loaded characters separately. Investigate any loss of a
required distinction before recommending a merge. Also replay the original failure cases
on the candidate. A successful correction shows recovery, not first-pass quality. These
are small diagnostic samples, not a non-inferiority test.

## Initial transfer run

The six cases were frozen at `b10cc74` before changing the skills. OpenCode 2.5.1,
DeepSeek Flash `max`, base `3886bc8`, first candidate `17b0b99`. For each set of six
the order was base, candidate, candidate, base. All 24 sessions loaded the intended
project-local skill. These are first outputs, not repairs.

- **Balance and Names:** all eight pages fit at 375px and 1440px in offline Chromium
  149. Both methods of selecting a filter gave the right rows and hours. Names preserved
  the call and both literals. Rendering alone was not a pass: one base report claimed a
  test had passed without evidence. Both base Names sessions also used tools outside the
  allowed set, including one scratch-file write and removal. Neither counts as a clean
  comparison for instruction cost.
- **Race and Replay:** both base Race answers required a particular reply and exactly
  one write. Both candidate answers gave the right upper bound for the main assertion,
  but introduced assumptions in controls. Replay answers checked IDs on both revisions.
  The candidate exceeded the word limit in all four concurrency answers.
- **Threshold and Result:** all four threshold answers identified the boundary. One
  base correction promoted a reported run to a pass. One candidate gave attribution as
  an option rather than preserving it in the primary correction.

In the accompanying 19 short cases, loaded text fell from 260,140 to 126,854 characters
(34 to 25 calls). Both versions still suggested an unsubstantiated parser-suite pass.
The candidate's Mix and Preview pages worked on the first attempt at both widths. These
results motivated the follow-up on controls, literal corrections and disclosure.
