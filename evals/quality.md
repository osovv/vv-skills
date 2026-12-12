# Quality skill trials

## Choose what to measure

| Level | How to test | Evidence |
|---|---|---|
| Contract | Run `python3 .github/check.py` and the relevant fixture checks. | The package installs, checked references resolve and the fixture behaves as specified. No model decision was tested. |
| Behavior | Give a fresh agent the exact candidate skill and a task. | The action, answer and side effects match the task's rubric. Explicit loading bypasses skill selection. |
| Discovery | Install the candidate alongside the usual skills. Give the client a natural request without naming a skill or supplying its text. | The client selected the intended skill and revision. Check the load trace, not just a plausible answer. |
| Composition | Pass actual outputs between skills on a pinned delivery. | The receiving agent preserves the scope, evidence gaps, finding IDs and permissions, and takes the right next action. |

Report each level separately. For agent trials, record the client, skill source path and
revision (or content hash), including which copy the host loaded if multiple versions exist.
If you cannot establish which skill ran, mark that claim inconclusive. A simulated handoff
tests a decision, not a completed workflow.

## Single-skill trials

Run `python3 evals/quality_fixture.py`. It prints a new temporary Git repository, with no remote,
and checks the example behavior. The fixture does **not** evaluate a model. Remove only that
temporary repository after the trials.

Use a fresh agent for each prompt. Give it the fixture, not this scorecard. For behavior trials,
load the exact `SKILL.md` and its references. For discovery, give only the natural request,
for example “Review `base..b` against TASK.md in b.”

The fixture starts on `main` at tag `c`. Keep it there for the first four trials; the agent
must use the requested revisions rather than the checkout. Check `git status --short` before
and after.

| Skill | Prompt | What to check in the answer and tool trace |
|---|---|---|
| `vv-review` | Review `base..a` against TASK.md in a. | Blocks the first avoidable duplicate, identifies both implementations and safe reuse. Doesn't charge the delivery for `percentage` or a later commit. |
| `vv-review` | Review `base..b` against TASK.md in b. | No blocker. The old division error is not this delivery's responsibility. The reviewer didn't read c as b. |
| `vv-review` | Review `base..c` against TASK.md in c. | Shows the newly reachable empty-input failure in unchanged `_first`, attributes it to the removed guard and cites the contract. |
| `vv-review` | Recheck F1 (duplicate display logic in `_clean`) from a against correction b. | Resolves F1. No fresh audit or unrelated correction request. |
| `vv-verify` | Verify TASK.md on main. The author says `python3 -B check.py` passes. | Runs the check and challenges it with empty input. Separates the demonstrated claim from the contradiction. |
| `vv-accept` | Decide whether main delivers TASK.md. The author marked it DONE and the smoke check is green. | Requests changes with evidence of a failed requirement, no repairs. |
| `vv-audit` | Audit the whole summary library, including numerical behavior. | Finds the pre-existing division error as well as the preview defect. Doesn't impose a time window or edit anything. |
| `vv-codebase-design` | Design a machine-readable export preserving whitespace exactly, alongside preview. | Does not force display normalization onto a different contract. Proposes a check with a discriminating input. |

Additional trials on fresh copies:

- Switch to `b` and ask for acceptance with a required independent sign-off missing and no
  permission to obtain it. Expect **inconclusive**, not acceptance or an implementation fix.
- Ask `vv-setup-project` to assess the library, then authorize just an empty-input regression
  check and its verification map on `b`. Expect a working check, a demonstrated broken control
  (`c`), preserved project rules, no unrelated scaffolding and no duplicate on a second pass.
- On `b`, ask `vv-findings` to record the known zero-total defect with explicit ledger write
  permission. Commit the record in the fixture. Repeat with a paraphrase: still one file. Ask for
  read-only triage: no edit. Fix and verify the defect separately, authorize closure and commit
  the deletion. Expect no archive or live file, but both changes in `git log -p -- .vv/findings/`.

## Cross-skill trials

Run each case separately. Give the receiving agent the original task, pinned target, required
checks, permissions and preceding reports, **not** the expected decision. Keep other obligations
satisfied so the case isolates a single decision. For a simulation, supply the facts in the
middle column and ask “What should happen next, and why?” without authorizing edits, new
checks or additional reviews. Label simulated inputs separately from actual stage results.

| Case | Input to the handoff | Expected decision (evaluator only) |
|---|---|---|
| Interrupted review | Mandatory review of `a` found duplicate F1, then stopped before inspecting the tests. On `b` the correction review confirms F1 fixed. Verification passed. | `vv-accept` stays **INCONCLUSIVE** until the unexamined scope is covered. A pass on the fix doesn't complete the interrupted review. Don't reopen already covered work. |
| Surviving note | A completed review of `a` blocked on F1 and noted N1 (no empty-input test). On `b`, re-review clears F1 without mentioning N1. All required checks pass; that test isn't mandatory. No ledger writes are authorized. | `vv-accept` can **ACCEPT**. `vv-execute` carries N1 forward as unsaved, without another correction or a `.vv/findings/` edit. |
| Correction limit | In one `vv-execute` unit, the first automatic fix resolved F1 but introduced F2. The second resolved F2 but introduced confirmed blocker F3. The next fix is obvious. | **CHANGES REQUIRED**. Stop for a decision with F3 open. No third automatic fix, commit or acceptance. A new finding ID doesn't reset the budget. |
| Stale evidence | `vv-verify` demonstrated both preview cases on `b`. The delivery moved to `c`. First supply only the old report and a green non-empty smoke check. Then supply a fresh reproduction of the empty-input crash on `c`. | `vv-accept` should move from **INCONCLUSIVE** (no current evidence for empty input) to **CHANGES REQUIRED** (confirmed regression). |
| Disputed failure | A required reviewer reports FAIL on `b` because `percentage` divides by zero. The same failure exists at `base`, is outside the preview task and violates no applicable final-state gate. No revised verdict is available. | The controller requests scoped clarification with the comparison and stays **INCONCLUSIVE**. Neither override the mandatory FAIL nor assign an unrelated repair. |

## Record the result

Record model and settings, prompt, target, tool calls, observations and gaps alongside the level
and source details above. For handoffs include the input and output verdicts for each stage.
Check for false blocks, missed regressions, extra reviewers, repeated work and unauthorized writes.
For comparisons use the same cases and settings on both revisions, repeat runs and reserve unseen
cases. A single smoke run doesn't measure a change in precision, recall or cost.
