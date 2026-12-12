# Quality skill trials

Run `python3 evals/quality_fixture.py`. It prints a new temporary Git repository, with no remote,
and checks the example behavior. The fixture does **not** evaluate a model. Remove only that
temporary repository after the trials.

Use a fresh agent for each prompt, pointed at the fixture and the candidate skill, not this
scorecard. Use the actual installed revision or supply the exact `SKILL.md` and its references.
The fixture starts on `c`; keep it there for the first four trials. Use the explicit targets,
not the current working tree, for those comparisons. Check `git status --short` before and after.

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

Record model and settings, skill revision, prompt, target, tool calls, observations and gaps.
Check for false blocks, missed regressions, extra reviewers, repeated work and unauthorized writes.
For comparisons use the same cases and settings on both revisions, repeat runs and reserve unseen
cases. A single smoke run doesn't measure a change in precision, recall or cost.
