# Does naming a design tradition change the recommendation?

This pilot tests the **body** of `vv-codebase-design`, not skill discovery, retrieval of
supporting files, code generation or a model's ability to recognize authors. The question is
whether a different prompt changes a decision or its proposed check for the better.

## Freeze the comparison before collecting answers

Use three versions of `skills/vv-codebase-design/SKILL.md`:

- **A:** the entry point at `56ae2f1`, before the philosophy edit.
- **B:** replace the precedence section with a short design philosophy and trim the workflow
  step that repeated it. This comparison with A tests a rewrite, not a single keyword.
- **C:** use exactly B, inserting these parentheticals after the four bold labels, in order:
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
