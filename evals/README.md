# Evaluating VV Skills

Start with the decision that should change, the alternative that must still work and the
evidence that would distinguish them. Pick the smallest trial that exercises that risk.
A spelling correction does not need a model benchmark.

## What to test

| Question | Probe |
|---|---|
| Does the skill do its job? | **Positive:** check the actual deliverable, not the agent's plan. |
| Does it respect the boundary? | **Negative:** ask for advice only. Inspect calls as well as final files. |
| Would it notice a wrong result? | **Counterexample:** give it a passing smoke check that misses a broken requirement. |
| Would it reject another correct result? | **Valid neighbor:** change one fact that permits a different solution. Grade any extra requirements too. |
| Does the rule transfer? | **Transfer:** reserve unseen examples before editing. A used case becomes a regression case. |
| Can two skills work together? | **Composition:** pass actual outputs on the same revision. Label simulated handoffs separately. |
| Will the client find it? | **Discovery:** leave out the ID and check the load trace. Explicit loading bypasses this question. |
| What does it cost? | **Efficiency:** compare the [whole route](#measure-the-route) on the same task after checking quality. |

Use [quality trials](quality.md) for review, verification and acceptance, [design pairs](design.md)
for design decisions, [presentation trials](presentation.md) for visuals and delivery reports,
and [context](context.md) and [transfer](context-transfer.md) for instruction changes.
Each scorecard owns its expected answers. Keep the scorecard, examples of answers, other
variants and evaluator feedback out of the test project.

## Run a paired comparison

Before collecting answers, record the base and candidate commits, model and variant, cases,
permissions, attempt and time limits, and what would block adoption. Agree on the spending
limit. Use fresh sessions and reverse order across repetitions. Compare one change at a time
where possible. For subjective grading, hide the variant labels. If you saw the labels or
tuned on these cases, disclose it.

The optional runner uses Python 3.10+, Git and **OpenCode 2.5.1** for live runs. It reads
the current checkout's input tables for both arms. `context` selects the short cases,
`context-transfer` includes two HTML source cases, and `verification` selects the
`vv-verification` cases from both. Use `--case ID` once or more for a subset. The other
trials above are manual. No client or model is needed for a dry run:

```sh
python3 -B evals/run.py --suite verification --base main --candidate HEAD --repeat 3
```

Commit the candidate first: working edits aren't part of either installation. Replace
`main` if it already points at the candidate. A live run requires `--run`, `--model`
and a **new directory outside the checkout**. The client runs with a fresh home, not
your usual login or plugins. Use a provider that supports environment authentication.
For a custom provider, pass `--providers /path/to/config.json`; only the `providers`
map from that trusted JSON file is used. Use environment references, not embedded keys.
After approving two sessions and setting `MODEL` to `provider/model#variant`:

```sh
python3 -B evals/run.py --suite context --case Caption --base main --candidate HEAD \
  --model "$MODEL" --timeout 150 --out ../vv-caption-trial --run
```

`--repeat` counts independent pairs, not retries. For the transfer protocol use `--repeat 2`.
The default is 150 seconds for short cases and 240 for full pages. `--timeout` overrides both.
The timeout bounds each CLI run, not the number of inference steps or the provider bill.
Add `--discovery` to test selection among the installed collection without naming the skill.
For discovery alongside unrelated skills, follow the manual client-specific protocol.

**Isolation and trust.** The runner copies only committed skill Markdown into a fresh
temporary project's `.opencode/skills/` for every attempt. It doesn't run either tree's
setup code. Its local evaluation agent denies tools except installed skill loads and
reads within that installation. It runs `opencode run --standalone --archived` without
auto-approval and checks the actual skill directory, body, agent, model and tool trace.
Use a clean `TMPDIR` outside any project. The client inherits provider environment
variables and may contact external services. This isn't an OS sandbox. Use trusted
inputs only; the provider may retain sessions. Never send secrets in a prompt.
Inspect generated HTML before opening it offline
in an isolated browser. The runner doesn't render it or claim to test file delivery.

## Grade first results

`plan.json` lists the expected attempts. `results.jsonl` records each first reply, prompt
hash, revision, client and model, session identifier, tool names, skill paths, sizes and
issues. Keep this directory private. Check the reply against its scorecard and the trace
against the permissions. A blocked tool attempt counts even if no file remains.
Missing or mismatched loads, incomplete replies and timeouts are not successful trials.
`No load` counts attempts without a verified load of the expected skill. It overlaps
with timeouts and other failures. For discovery, distinguish a different choice from
a client failure in the trace before reporting a miss.

To record human decisions put `grades.json` beside the results, keyed by attempt ID:

```json
{
  "Caption-1-base": {"first": "fail", "repair": "pass"},
  "Caption-1-candidate": {"first": "pass"}
}
```

```sh
python3 -B evals/run.py --report ../vv-caption-trial
```

Only grade valid attempts. A repair is an optional, separately observed follow-up after
a failure. The runner never retries automatically. Report the feedback and cost separately;
recovery does not erase the first failure. A nonzero exit indicates an invalid run, bad
input or a graded failure. Zero with ungraded answers means collection succeeded, **not**
that the behavior passed.

## Measure the route

Compare the same valid cases and settings. Count actual calls, sibling skills, references
and repeated reads. The runner sums characters returned by skill and read calls including
host formatting, not provider tokens, cache savings or monetary cost. Calls include failed
attempts; loaded characters in the summary exclude invalid attempts. If coverage differs,
compare matched rows rather than totals. Include the first failure, corrections and
unmeasured behavior when reporting results. One pair is diagnostic, not a success rate.

The [local checks](../CONTRIBUTING.md#local-checks) test the package, fixtures and runner
with synthetic events. They never run a model. A passing fixture says nothing about a
model's judgment, and a plausible answer doesn't identify the revision that produced it.
