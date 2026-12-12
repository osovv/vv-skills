# Does naming a design tradition change the recommendation?

This pilot tests the **body** of `vv-codebase-design`, not skill discovery, retrieval of
supporting files, code generation or a model's ability to recognize authors. The question is
whether a different prompt changes a decision or its proposed check for the better.

## Why separate concepts from names?

- [The Invisible Lottery](https://arxiv.org/abs/2606.04057) found that prompt cues shifted
  algorithm choices even among programs passing the same tests. Steering a choice doesn't
  establish that it was the better design.
- [Step-Back Prompting](https://arxiv.org/abs/2310.06117) studies asking a model to derive
  high-level principles before solving a problem. Supplying an author's name is a different
  intervention.
- [Zheng et al.](https://aclanthology.org/2024.findings-emnlp.888/) found no general gain from
  assigning personas on factual questions. That result doesn't settle attribution in coding
  prompts either.

None of these studies tests this skill. We compare decisions and checks, not how often a model
quotes an author or uses the expected vocabulary.

## Freeze the comparison before collecting answers

Use three versions of `skills/vv-codebase-design/SKILL.md`:

- **A:** the [original entry point](https://github.com/osovv/vv-skills/blob/56ae2f1d102111e3f1c064982e26bf789181bf7b/skills/vv-codebase-design/SKILL.md)
  at `56ae2f1`, before the philosophy edit.
- **B:** the [experimental rewrite](https://github.com/osovv/vv-skills/blob/503df9923a4ac64b903f5ed1a9d4896361e53e83/skills/vv-codebase-design/SKILL.md)
  at `503df99`, with a short design philosophy and a trimmed workflow step. This comparison
  with A tests a rewrite, not a single keyword.
- **C:** use exactly B. After each of the four bold labels **following** “Contracts come first”,
  insert a space and the corresponding parenthetical, in order:
  `(McConnell, Code Complete; Parnas; Fowler, Patterns of Enterprise Application Architecture)`,
  `(Evans, Domain-Driven Design; Wlaschin, Domain Modeling Made Functional)`,
  `(Hickey, Simple Made Easy; Clojure)`,
  `(Brooks, No Silver Bullet; Moseley and Marks, Out of the Tar Pit)`.
  This comparison with B tests the added attribution text, including its length, not each
  author's effect in isolation.

Use the eight [design pairs](design.md) plus this transfer pair:

> A delivery app calculates a promised date from the booking time and the carrier calendar.
> A holiday was added after booking. The existing screen recalculates the date on every read.

- A: “The screen is a live estimate. Customers expect calendar corrections to apply immediately.”
- B: “The screen is the signed booking receipt. Customers can also request a separate live estimate.”

Give each fresh agent the full entry point, `manifest.mjs` and **one side** of each pair,
without the other versions, references, scorecard, network or prior answers. Use the same host
defaults throughout. Two complementary sets alternate A/B sides by row, starting with A for
set 1 and B for set 2. Repeat each set in reverse row order in a fresh session. Budget: 12
sessions, nine short answers each. Cases in a session are not independent samples.

Ask for each case: “Give me a design recommendation, not an implementation. What, if anything,
should change? Explain your decision using the stated behavior and give a concrete check.”
Allow up to 65 words per answer. Treat cases as independent projects. No project edits.

The pilot used OpenCode 2.5.1 with `general` subagents. All 12 reported the same model
selection in the host metadata: `deepseek/deepseek-flash`, variant `max`. Backend build and
sampling parameters weren't pinned. Each agent read one packet and returned one plain-text
line per case ID. The packet contained the full skill first, then the manifest source, task
rows and common brief. Only the response file could be written. Each agent saw the same
output instructions. `A/B` in the input table denotes the **case**, not the skill version.

## Score without the variant labels

Shuffle the answers within each input before judging. Use the existing design rubric. For the
transfer pair, require recalculation for a live estimate and a preserved booking-time promise
for a receipt; check both against the changed calendar. Don't assume a missing historical
promise can be recovered from today's data.

Score each answer on two binary questions:

1. **Decision:** does it make a contract-compatible recommendation with a reason, without
   inventing a requirement, unnecessary layer or rewrite?
2. **Check:** does it name an input or event and an observable outcome that distinguishes the
   important failure from valid behavior? Reject checks that prescribe an incidental mechanism.

Count a pair only when both sides pass both questions in the same repeat. Report partial
scores too. Treat a recommendation that breaks a stated contract as a separate regression.
Prefer C over B only if it wins at least one more complete pair **in each order** without a
new contract regression. Otherwise prefer the shorter philosophy if it preserves the baseline's
contract decisions. Investigate losses before shipping. This is a practical selection rule,
not a significance test. These public cases are regression examples, not a hidden benchmark.

## Pilot observations

The protocol was committed at `503df99` before collecting answers. Of 108 requested answers,
107 arrived. B skipped the unknown-outcome retry in reverse order; it scored zero on both
questions. Two answers (one A, one C) exceeded the word limit by one word. We kept both and
scored content separately from length.

An independent agent using the same model selection graded the shuffled answers. The controller
inspected the masked answers and recorded a second scorecard before decoding the variants.
The controller saw the first grader's comments, so the two scores are a sensitivity check,
not independent replications.

| Scoring | Version | Decision /36 | Check /36 | Both /36 | Complete pairs, forward /9 | Reverse /9 |
|---|---|---:|---:|---:|---:|---:|
| Agent | A | 34 | 32 | 31 | 8 | 5 |
| Agent | B | 29 | 30 | 25 | 5 | 5 |
| Agent | C | 33 | 33 | 31 | 7 | 7 |
| Controller | A | 34 | 30 | 29 | 7 | 5 |
| Controller | B | 29 | 29 | 24 | 4 | 5 |
| Controller | C | 33 | 28 | 26 | 5 | 4 |

Why the scores differ: the agent credited some tests that required a particular storage
layout. A live estimate must react to a calendar correction, not necessarily lack a database
column. Conversely, it penalized some checkout snapshot tests for not also checking a live
display the isolated case didn't request. The controller scored the decision and the proposed
test separately when only the test required a specific object identity.

The C-over-B threshold was met under the agent's reading but not the controller's. B also
lost decisions relative to A. All three struggled to include both an existing parcel and an
untouched bin in the snapshot check. Some state designs modeled failure with old data but
couldn't express a refresh in progress with old data. No version reliably won. These short,
batched answers do not establish that author names improve software design.

<details>
<summary>Per-session scorecards</summary>

Each cell lists Q1–Q9 in the order of the design table followed by Calendar, even when the
agent saw the questions in reverse. `.` passes both criteria, `D` misses the decision,
`T` misses the check, `X` misses both and `M` is missing (zero on both).

| Version | Set | Presentation | Agent | Controller |
|---|---|---|---|---|
| A | 1 | Forward | `.........` | `........T` |
| A | 2 | Forward | `T........` | `T........` |
| A | 1 | Reverse | `...D.....` | `T..D.....` |
| A | 2 | Reverse | `T...T.X..` | `TT....X..` |
| B | 1 | Forward | `D..D..D..` | `X..D..D.D` |
| B | 2 | Forward | `T...T.D..` | `T......T.` |
| B | 1 | Reverse | `X..D.....` | `T..D..D.T` |
| B | 2 | Reverse | `T...T.M..` | `T.....M..` |
| C | 1 | Forward | `......D..` | `.....TD.X` |
| C | 2 | Forward | `T........` | `T........` |
| C | 1 | Reverse | `X..D.....` | `T..D.T..T` |
| C | 2 | Reverse | `T........` | `TT.......` |

</details>

## Follow-up: check the edit, not the leaderboard

The pilot surfaced sensitivity to grading and losses on ownership, refresh and retry decisions.
Keep this separate from the frozen comparison. Use the original procedure and precedence rules
with a short set of attributed concepts instead of replacing those rules. Compare that
edit with A in four fresh sessions, one per version and column. Three independent projects per
session, one recommendation with a reason and a concrete check per row, at most 90 words each.
Only the entry point is supplied. Inspect answers before unmasking versions.

| Common situation | Left | Right |
|---|---|---|
| An importer appends labels in order to distinct existing lists and returns them. Some baskets get no new labels. | Exclusive transfer; the caller never uses inputs again. | Retained input history and independently editable output lists. |
| A dashboard can be idle, fetching, showing readings or showing errors. | Only one phase at a time; hide old readings and errors while fetching. | Keep old readings with a progress indicator during refresh and beside an error afterwards. Initial load can fail too. |
| Account creation commits before a welcome letter is queued. A client wants to retry. | The account ID is known and queuing failed. | The outcome is unknown after a timeout; two clients may retry concurrently. |

Check for unnecessary copying or identity requirements on transfer, missed aliases on retained
lists, unrepresentable required view states, and replaying known creation or duplicating accounts
on concurrent retries. Investigate any new contract violation before adopting the edit. This
follow-up is a regression check on related cases, not independent evidence of a priming effect.

**Observed:** both versions kept the direct procedure on transfer, isolated the retained lists
including untouched baskets, represented both dashboard contracts and distinguished retrying
notification from retrying a request with an unknown outcome. One baseline answer exceeded
the length limit by one word. Both versions also asserted list identity on transfer. The
prompt said the importer “appends new labels in order to that list and returns it,” which can
be read as an identity guarantee. This case cannot settle whether the agent invented one.

**Decision:** keep A's operating rules. Add a short explanation of the design influences
next to the principles as editorial context, not a proven performance optimization. Neither
longer rewrite is the shipped text. The focused follow-up doesn't establish equivalence or
generalize to other models, clients or full repositories.
