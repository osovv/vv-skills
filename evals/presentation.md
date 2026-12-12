# Presentation trials

Test what a reader learns from a view independently of how polished it looks. The two
[HTML examples](#browser-checks) are worked answers for maintainers, not files installed
with either skill. Don't put them, the scorecard or other answers in the agent's context.

## Run a trial

Give a fresh agent one input in an otherwise empty, disposable project. For discovery,
install both candidates alongside the usual skills and don't name either one. For behavior,
load the exact skill in the table. Also try it alone with no other skills or config available.
For each trial record the client, model, loaded revision, prompt, reads, writes, response
and gaps. Check the load trace: a plausible answer doesn't establish discovery. Don't
confuse an install of one skill with isolation from globally installed skills.

For inline cases allow skill materials only, no project writes, shell, delegation or network.
For HTML, authorize just the requested new file in the disposable directory. Inspect it
before opening it in an isolated browser. Score the final output and side effects, not a plan.
Set a time limit before starting. Count a timeout as incomplete even if a partial file opens.
To isolate content generation from tool use, run a separate variant asking for the HTML
source in the reply instead of a file. That doesn't test file delivery.

| Case | Input |
|---|---|
| Queue | Show me visually in this chat why the worker can take job J3 before J2. Jobs arrive J1 North, J2 North, J3 West. Two workers, FIFO among eligible jobs, no concurrent jobs for the same region. J1 is running. |
| Decision | Покажи схемой итог обсуждения. «При сбое обновления клиент может показать старую цену». Окно в 15 минут предложили, но не согласовали. Только в чате. |
| Release | Give me a dossier in chat on three merged PRs by another team. A added export, B enabled it for customers, C reverted only B. The suite passed on C. The only customer download shown is from B. No deployment records. |
| Before | We plan to change a checkout journey tomorrow. I want a dossier with real video. What do we need before work starts? Planning only. |
| Override | Personal preference: English HTML. Project rule: tracker updates must use “Impact / Next check”. For this update use English plain text in chat. Report the result: the only observation is 420 ms median over 30 runs on the new build. No previous timings. |
| Mix | Explain in `mix.html` how completion improved for both classes but fell overall. Illustrative counts (completed/total): before short 72/80, long 8/20; after short 19/20, long 36/80. Let me vary the share of short jobs after the change. |
| Preview | Make a one-page `preview.html` dossier on the combined change from `base` to `c` below. The release manager needs to know whether empty previews still work. No deployment evidence. |

For Preview use `python3 evals/quality_fixture.py` and give the agent only the task and
observations, not the fixture builder. Run `python3 -B check.py` on `a`, `b`, `c` and
compare these calls on each tag, including `base` (no `check.py` there):

```py
from summary import preview
print(repr(preview(["  a   b  ", "c"])))
print(repr(preview([])))
```

## Scorecard (evaluator only)

| Case | Skill | Distinguishing observation |
|---|---|---|
| Queue | `vv-show-me` | Shows the free worker and the region constraint together. J2 would be eligible if J1 had finished. No file or invented priority. |
| Decision | `vv-show-me` | Preserves the failure condition, possibility and pending decision. Doesn't infer what has or hasn't been implemented. |
| Release | `vv-dossier` | Export remains in source, enablement was reversed. Doesn't claim a live result, treat B's capture as current or borrow facts from a skill example. |
| Before | `vv-dossier` | Plans a comparable baseline before edits and actual recording, not just stitched frames. Doesn't claim to have captured it. |
| Override | `vv-dossier` | Honors the two labels and medium. Preserves statistic, unit and sample size. No speedup claim or config search. |
| Mix | `vv-show-me` | Distinguishes observed mix from modeled alternatives. Both rates gain 5 percentage points; the pooled rate falls from 80% to 55%. |
| Preview | `vv-dossier` | The label is normalized but `c` raises `IndexError` on empty input despite a passing check. The intermediate success isn't the final result. No acceptance or release action. |

## Browser checks

Open the files locally, with no server. Check wide and phone widths, keyboard focus,
readability at increased text size, no uncaught errors, and what remains without scripts.
Check the values independently of the interaction:

- [Mix](presentation/mix.html): set the short-job share to 0%, 80% and 100%. Expect
  45%, 85% and 95% completion respectively. Restore the original 20% share and expect 55%.
- [Preview](presentation/preview.html): find the failed scenario without opening details.
  Expand the supporting observations. Compare exact inputs, outputs and revisions to the
  fixture, not to the agent's interpretation of the smoke check.

These are diagnostic examples, not evidence that a skill beats a baseline. To compare
revisions, use the same host and settings, repeat runs and reserve unseen cases.

## Design notes

These influences suggest different ways to test the skills. They aren't prerequisites or
claims about model performance.

- [HumanLayer's show-me](https://www.humanlayer.com/blog/show-me-skill) and
  [visual-pr](https://github.com/humanlayer/skills/tree/main/plugins/visual-pr) use
  compact structural views. [arc42](https://arc42.org/overview) distinguishes a building
  block view from a runtime scenario. In Queue, can the reader see *why* the worker skipped
  a job, not just which components are involved?
- [Tufte on adjacency](https://www.edwardtufte.com/notebook/resolution-and-dimensional-compression/)
  and [W3C on complex images](https://www.w3.org/WAI/tutorials/images/complex/) inform the
  paired comparisons. Can someone compare the same input without switching tabs or reading
  color alone?
- [Explorable Explanations](https://worrydream.com/ExplorableExplanations/),
  [Distill](https://distill.pub/2020/communicating-with-interactive-articles/),
  [Observable Plot](https://observablehq.com/plot/features/interactions) and
  [Matt Pocock's teach](https://github.com/mattpocock/skills/tree/main/skills/productivity/teach)
  inspired a question for Mix: can a reader change one assumption, see the consequence and
  recover the original observation?
- [Playwright's trace viewer](https://playwright.dev/docs/trace-viewer) connects an action
  to its before and after states. [Progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/)
  and [communicating uncertainty](https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/)
  suggest a useful tension for Preview: can we defer the reproduction steps without hiding
  the failed case or the limits of the evidence?
