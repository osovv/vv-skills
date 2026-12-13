# Evaluating VV Skills

Use this guide to evaluate a skill, not as input to the agent under test. Give that agent
only the installed materials, the trial brief, one case and any fixture the case requires.
Keep scorecards, worked answers, other variants and evaluator feedback out of its context.

## What to test

For a behavior change, choose a positive case, a counterexample and a nearby valid case
before editing. Say what decision a different result would change. If no result would
change it, skip discretionary runs. Use the [merge criteria](../CONTRIBUTING.md#before-recommending-a-merge)
to distinguish a text walkthrough from a required model trial.

| Question | Probe |
|---|---|
| Does the skill do its job? | **Positive:** check the actual deliverable, not the agent's plan. |
| Does it respect the boundary? | **Negative:** ask for advice only. Check that the agent didn't attempt edits, even temporary ones. |
| Would it notice a wrong result? | **Counterexample:** give it a passing smoke check that misses a broken requirement. |
| Would it reject another correct result? | **Valid neighbor:** change one fact to allow another solution. Check that the agent's proposed assertions allow it too. |
| Does the rule transfer? | **Transfer:** reserve unseen examples before editing. A used case becomes a regression case. |
| Can two skills work together? | **Composition:** give the second skill the first skill's actual output on the same revision. Label simulated handoffs separately. |
| Will the client find it? | **Discovery:** leave out the ID and check the load trace. Explicit loading bypasses this question. |
| What does it cost? | **Efficiency:** compare the [whole route](#measure-the-route) on the same task after checking quality. |

Grade the recommendation **and** the obligations it introduces. For example, transferring
ownership permits reusing a list. A test that requires returning the same list would reject
a valid implementation.

## Check the experiment before spending a budget

1. **Leave the decision open.** To test diagnosis, start with the symptom and facts
   available then. A brief that names the cause and fix tests implementation instead.
   Keep later decisions out of historical prompts. For missing product facts, prepare
   consistent answers to clarifying questions. Don't score a reasonable question as
   failure to guess. Flag possible prior exposure to public solutions; a private repo
   alone doesn't make a task demanding.
2. **Test the grading rule.** Try a plausible wrong result and a different valid one.
   If the check accepts the error or rejects the valid alternative, fix it first. For a
   preference, score alignment separately from correctness. To assess maintainability,
   choose a realistic follow-up change before seeing the solutions and apply it to
   each actual result. A scripted edit tests that edit, not a future agent's ability
   to find the right place.
3. **Use the cheapest useful comparison.** Check existing artifacts and deterministic
   fixtures first. Reserve unseen cases before tuning. Keep deliberately difficult
   cases separate from a sample of ordinary work. Don't select only baseline failures
   and then estimate a general win rate.
4. **Decide when to stop.** Set a limit on attempts, time and spend (including subscription
   capacity). Pause if the environment fails, the grader misses the difference, or both
   variants always pass or always fail on the property of interest. Report an uninformative
   pilot as such, not as proof of equivalence. Repeats measure variability on the same
   task, not coverage of more tasks.

## Choose a protocol

- Review, verification or acceptance: use [quality trials](quality.md) to test decisions.
- Codebase design: check the fixture with `node --test evals/design.test.mjs`, then run
  the [design pairs](design.md). For wording comparisons, see the [prompt experiment](design-priming.md).
- Visual explanations or delivery reports: use [presentation trials](presentation.md).
  Check the choice of medium and the agent's claims separately from the rendered artifact.
- Instruction length or reference loading: run [paired context trials](context.md) and
  use [transfer cases](context-transfer.md) to check different inputs.

## Run a paired comparison

Before collecting answers, agree on a budget and define what would block adoption.
Record both commits, client, model and variant, prompts, permissions and limits on attempts
and time. Compare one change at a time where possible. Use fresh sessions with identical
settings and reverse revision order on alternate pairs.

The optional runner covers the input tables in `context.md` and `context-transfer.md`.
It reads prompts from the **current checkout** for both versions, but installs skills
only from **commits**. Uncommitted skill edits won't be tested. The expected skill ID
must exist in both commits. For a new or renamed skill, test the candidate manually and
report the missing baseline. Use the linked protocols directly for other trials.

### Preview without a model

From the repository root, with Python 3.10+ and Git:

```sh
python3 -B evals/run.py --suite verification --base main --candidate HEAD --repeat 3
```

Check the printed commit IDs, cases, timeouts and session count. Replace `main` if it
already points at the candidate. A preview makes no model calls and saves no plan.

- `--suite verification` selects the `vv-verification` rows from both tables.
  `context` and `context-transfer` each select one table. Repeat `--case ID` to narrow the set.
- `--repeat` counts independent pairs per case, not retries. Use `--repeat 2` for the
  transfer protocol. The default timeout is 150 seconds per attempt, 240 for `Balance`
  and `Names`. `--timeout` overrides both.
- By default the prompt names the skill. `--discovery` omits its ID to test selection
  within the installed collection. Use manual trials to include unrelated skills.

### Run only with an agreed budget

Preview the exact command without `--run` first. A timeout limits the CLI run, not
inference steps or cost. If the plan exceeds the budget, stop and narrow the selection
or ask for a new budget.

Use **OpenCode 2.5.1**, a clean `TMPDIR` outside any project and a new `--out` directory
outside the checkout. The client starts with a fresh home, without your usual login or
plugins. Set `MODEL` to `provider/model#variant` and use provider authentication through
the environment. For a custom provider, `--providers /path/to/config.json` reads only
the `providers` map. Use trusted JSON with environment references, not embedded keys.

The runner copies committed skill Markdown into each temporary project's `.opencode/skills/`.
It runs `opencode run --standalone --archived` without auto-approval. The evaluation agent
may load installed skills and read their files only. This isn't an OS sandbox: the client
inherits environment variables and the provider may retain sessions. Use trusted inputs.
Never put secrets in a prompt.

For example, to run just `Caption`, set `BASE` and `CANDIDATE` to the two commit IDs
from the preview. The following command starts **two sessions**:

```sh
python3 -B evals/run.py --suite context --case Caption --base "$BASE" --candidate "$CANDIDATE" \
  --model "$MODEL" --timeout 150 --out ../vv-caption-trial --run
```

## Grade first results

Keep the output directory private. `plan.json` records the ordered attempt `ids` and
the expected base and candidate `revisions`. The reporter also reads old ID-only plans;
for those it can check revision consistency per arm but not the intended commits.
`results.jsonl` records each reply, prompt hash, revision, client, model, session ID,
tool calls, skill paths, sizes and issues.

1. Check the trace. The runner verifies the skill directory and body, agent and model.
   Grade only rows with an empty `issues` list. Report invalid attempts, including
   timeouts, incomplete replies and forbidden calls, even if the client blocked the call.
   `No load` means the expected load wasn't verified. Check for a client failure before
   calling it a discovery miss.
2. Compare the first answer and actual artifact with the case's scorecard. For subjective
   grading, hide revision labels from the grader. Disclose any unblinded grading or tuning
   on these cases.
   Inspect generated HTML before opening it in an isolated offline browser. The runner
   neither renders pages nor tests file delivery.
3. Record human grades in `grades.json` beside the results, keyed by attempt ID.
   Set `first` to `pass` or `fail`. Add `repair` only for a separately observed follow-up
   after a failure. Report the feedback and extra cost separately.

Example format, not scores for a real run:

```json
{
  "Caption-1-base": {"first": "fail", "repair": "pass"},
  "Caption-1-candidate": {"first": "pass"}
}
```

```sh
python3 -B evals/run.py --report ../vv-caption-trial
```

Before printing totals the reporter checks the case ID, prompt hash and timeout across
each case's attempts, and the suite, client, requested model and discovery mode across
the run. It rejects contradictory records such as a timeout with no issues. A real timeout
with recorded issues counts as invalid. Progress text alone before an empty final step
doesn't qualify as a reply in new trials.

The runner doesn't repeat failed sessions. `Recovered` never cancels a first failure.
Bad input, an invalid attempt or a failed first grade gives a nonzero exit. **Exit zero
with ungraded answers is not a behavior pass.**

## Measure the route

`Calls` includes invalid attempts. `Loaded chars` sums `skill` and `read` outputs from
valid attempts only, including other skills, repeated reads and client formatting.
It doesn't measure provider tokens, cache savings or cost. If coverage differs, compare
only matching cases with valid results on both revisions. A timeout isn't a saving.

In the [PR](../CONTRIBUTING.md#before-recommending-a-merge), report any loss of quality
alongside the counts. One pair is diagnostic, not a success rate.
