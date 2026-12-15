# Evaluating VV Skills

Use this guide to evaluate a skill, not as input to the agent under test. Give that agent
only the installed materials, the trial brief, one case and any fixture the case requires.
Keep scorecards, worked answers, other variants and evaluator feedback out of its context.

## What to test

Before changing a skill's behavior, choose a request it should handle, a mistake it should catch
and a similar case it should accept. The [merge criteria](../CONTRIBUTING.md#before-recommending-a-merge)
explain when you need to run a model. For optional trials, ask what you'd do differently
if the trial failed. If the outcome wouldn't affect your decision, skip the run.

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

## Turn a past task into a trial

The same bug can give you two different trials:

| What you want to learn | What you tell the agent |
|---|---|
| Can it find the cause? | “After I reconnect, each message appears twice. Find out why.” |
| Can it implement the fix? | “The client registers a second listener on reconnect. Remove the old listener first.” |

Pick the point in the investigation you want to replay. Use the code and information
available at that point. A model may already know a published fix. A private repository
reduces that risk, but the prompt can still give away the answer.

If the agent needs a decision only the user can make, agree on an answer in advance
and give it to each agent that asks. For a single-turn trial, either include the
decision in the prompt or check whether the agent asks the right question.

## Check how you'll judge the result

Try your check on existing examples before paying for new runs. Can it reject a
plausible mistake and accept a correct solution that differs from the original patch?
If not, fix the check first.

Keep three questions separate:

- **Does the code work?** Test the required behavior.
- **Did the agent follow the user's design preference?** Inspect the choice it made.
  Two solutions can pass the same tests and differ on this point.
- **How hard is the next change?** Choose that change before you see the solutions.
  Try it on each implementation. Editing one known line can show which callers pick
  up the change. To learn whether a new agent can find that line, let it do the work.

## When to pause a comparison

Stop and investigate if the environment breaks or a known error goes undetected.
If both versions pass every task or both fail every task, check whether the tasks
can reveal the difference you care about. A tie doesn't prove that the versions are equivalent.

Repeating a task tells you how consistent the results are on that task. To test
other kinds of work, add different tasks. Report cases selected because the old
version failed separately from ordinary work. They can show whether a fix helped
with known failures, not how often it helps in general.

## Choose a protocol

- Engineering preferences and pushback: use the [design pilot and collection walkthroughs](engineering-taste.md).
  To check what agents attribute to the author, use the [preference interviews](preference-interviews.md)
  or the [judgment interviews](judgment-interviews.md) on delegated decisions.
  For recommendations under contrasting conditions, see the [decision pairs](decision-pairs.md).

- Review, verification or acceptance: use [quality trials](quality.md) to test decisions.
- Codebase design: check the fixture with `node --test evals/design.test.mjs`, then run
  the [design pairs](design.md). For wording comparisons, see the [prompt experiment](design-priming.md).
- Visual explanations or delivery reports: use [presentation trials](presentation.md).
  Check the choice of medium and the agent's claims separately from the rendered artifact.
- Instruction length or reference loading: run [paired context trials](context.md) and
  use [transfer cases](context-transfer.md) to check different inputs.

## Run a paired comparison

Before the first run, agree on how many attempts, how much time and how much money
or subscription quota to spend. Decide which outcomes would rule out the change.
Record the limits, both commits, client, model and variant, prompts and permissions.
Where possible, change one thing at a time. Use fresh sessions with identical settings
and reverse revision order on alternate pairs.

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
