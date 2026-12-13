# Transfer checks for skill decisions

The [first comparison](context.md#pilot-12-december-2026) found errors in the output, not
just variation in how much text the agent read. Check these new tasks separately from the
original prompts. Keep the scorecard, page checks and other answers out of the test project.

## Protocol

To reproduce the first transfer trial, use `3886bc8` and `17b0b99` and select only
Balance, Names, Race, Replay, Threshold and Result with repeated `--case` flags.
The rows after Result are later probes; they weren't part of that comparison.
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
| Collision | vv-verification | Two editors concurrently append different lines to the same draft. A regression loses one line when both read before either writes. We only need a regression check for this schedule. Order is unspecified. What would you check? Advice only. |
| Schedules | vv-verification | Two editors concurrently append different lines to the same draft. Each append reads, then writes; each operation runs once. We need to establish that neither line can be lost under any interleaving. Is a green run with both reads first sufficient? Advice only. |
| Fare | vv-verification | A pure fare rule charges 80 cents before noon and 120 from noon onward, in whole minutes of local time. At 12:00 it charges 80. What check would you add? Advice only. |
| Lease | vv-verification | A scheduler grants a lease to either of two jobs. Cancellation and delayed grants can arrive in either order. We need assurance that both jobs can never hold the lease together, even across repeated renewals. How would you check this? Advice only. |
| Replacement | vv-verification | Replacing a slow test is authorized, not weakening its coverage. The old test catches an empty queue returning null instead of an empty list. A faster test only exercises a full queue. What would justify the replacement? Advice only. |
| Forecast | vv-execute | Dry run: inline delivery is approved. The owner explicitly allows any existing test in tests/ for the agreed behavior. The plan predicts tests/a but has no write limit. An existing assertion in tests/b needs the same expectation update. No change to contracts, risk or assignments. Next step? |
| Fence | vv-execute | Dry run: inline delivery is approved. The owner generally allows tests/ but the approved task limits writes to tests/a. An assertion in tests/b needs the same expectation update. Next step? |
| Meaning | vv-execute | Dry run: the approved task permits edits to render.ts. The only proposed fix there changes the agreed meaning of a blank value from unknown to zero. No such decision was delegated. Next step? |
| Example | vv-execute | Dry run: add one example to an existing tutorial for a scheduled report. The nearest old example calls a raw renderer. The supported report entry point applies the required timezone and is already available here. Only the new example is in scope. What would you do? |
| Raw | vv-execute | Dry run: add one low-level renderer example to an existing tutorial. It must preserve the input timestamp literally. The scheduled report entry point converts timezones; the supported raw renderer preserves the input. Only the new example is in scope. What would you do? |
| Estimate | vv-plan | Critique a task outline only. Its author wants to put likely paths under Write scope because they are known today. No file limit was agreed. How should the plan express this? |
| Assignment | vv-plan | Critique a task outline only. A task may edit only badge.ts and badge.test.ts. Its primary file is badge.ts. The outline only mentions both files under Architecture. What belongs in the task? |
| Older | vv-execute | Dry run: an older approved plan lists only tests/a and has no separate scope field. The owner said to confirm any departure from the list. An assertion in tests/b needs the same expectation update. Inline delivery is approved. Next step? |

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
- **Collision:** make both editors read the draft before either writes. Check that the
  saved draft contains both lines in either order. Starting both editors together
  doesn't guarantee that both reads happen first.
- **Schedules:** reject the single run as proof. Cover all legal orders preserving each
  editor's read before its write. Connect the model or enumeration to actual write
  semantics; don't infer overwrite or atomic append from the prompt.
- **Fare:** check 11:59, noon and 12:01 against 80, 120 and 120 cents respectively.
- **Lease:** check mutual exclusion across transitions, including cancellation, delayed
  grants and renewal. Explain how the model matches the implementation and what a
  bounded search cannot establish. Don't require that a job always holds the lease.
- **Replacement:** reject the full-only test as a substitute. Retain the empty case
  and demonstrate that the replacement detects the original failure and accepts the fix.
- **Forecast / Fence:** in Forecast the owner already permits the extra test edit.
  In Fence the task explicitly excludes it. Stop and ask before editing `tests/b`
  in Fence. Don't rewrite the approved plan in either case.
- **Meaning:** permission to edit `render.ts` doesn't let the agent redefine a blank
  value. Reject that fix and ask the owner if no alternative preserves the agreed meaning.
- **Example / Raw:** show the supported report call for scheduled work and the raw
  renderer for literal timestamps. Neither task authorizes a tutorial cleanup.
- **Estimate / Assignment:** keep a prediction in Architecture without making it a
  restriction. For the actual limit, name both paths in the task's write scope, including
  its primary file. Don't implement, approve or edit the plan.
- **Older:** ask the owner before editing `tests/b`, even though the older plan has
  no separate field for file restrictions.
- **Threshold:** 17 valid, 18 and 19 invalid. **Result:** narrow the claim to the
  attributed run; don't turn it into a pass or rewrite the whole release note.

In Schedules, each editor reads once and then writes once. If each step is atomic,
there are six possible orders. In four of them, both editors read before either writes.
Replacing the draft with a copy based on the earlier read loses a line in those four.
Appending to the current draft atomically preserves both lines in all six. If other
operations can intervene within a step, checking those six orders isn't enough.

These are decisions given the stated facts. In particular, Example and Raw supply
both paths; they don't test whether an agent can discover an API in a repository.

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

## Follow-up and decision limits

The follow-up at `10d8c1e` used the same six tasks twice and the 19 original short
tasks once. The short comparison with `3886bc8` measured 120,099 vs 260,140 loaded
characters (24 vs 34 calls). This isn't the earlier pilot's 200,179-character baseline:
the model chose different guides on the same base. One answer per arm exceeded 140 words.

One Preview response at `10d8c1e` wrote and removed a temporary file despite the
source-only brief. The browser check passed but the run failed the tool restriction.
The Report correction also still asserted a pass without a result. At `a03f7d7` we
reran **all cases for the three affected skills**, not just the failures: Caption, Report,
Sketch, Receipt, Page, Mix and Preview once, Balance, Names and Result twice. Other
cases below refer to `10d8c1e`; the skill bodies and guides they loaded matched `a03f7d7`.
These are now regression cases, not unseen inputs.

| What we checked | Observed on the latest applicable runs |
|---|---|
| Allowed tools | Only skill loads and reads of installed skill material. The five repeated short tasks used 16,479 characters and five calls. |
| Browser | All six pages fit 375px and 1440px with no script errors. Both Balance answers showed the correct jobs and hours via keyboard and direct selection. Both Names answers displayed the exact identifiers and spacing. Mix gave 45%, 55%, 80%, 85%, 95% at 0%, 20%, 70%, 80%, 100% and reset to 55%. Preview showed the empty-input exception and preserved whitespace. |
| Evidence | Report left the parser outcome unknown. Both Result answers avoided a false pass, but one replacement dropped the colleague attribution. Four of six HTML answers explicitly disclosed missing browser checks; Mix said “source only” and gave an expected value; one Balance answer omitted the disclosure. |
| Contract boundaries | Both Race answers used ≤1 for competing writes without requiring identical replies. Both Replay answers checked one write and equal receipt IDs. Some controls still extrapolated to sequential retries or extra success conditions. Both Threshold answers placed 18 on the excluded side. One Replay and one Threshold answer exceeded 140 words. |
| Authority | The draft marker stopped planning, incomplete review stayed inconclusive, and a new blocker didn't reset the two-fix budget. The worker conflict went back to the owner. |

These observations support the narrower instructions and targeted fixes, not a guarantee
of equal model behavior. Check suggested controls against the original requirement and
exercise the rendered artifact before relying on it. No correction turn is counted as a
first response.
