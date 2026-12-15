# Which decisions should come back to the user?

An agent can know when to ask and still ask the owner to make a decision
they already delegated. Test both directions: unnecessary escalation and
assuming permission that was never given.

## Interview setup

Use the isolated [preference interview setup](preference-interviews.md) and
the same three models, with this prefix and one question after a space:

> Load {skill}. Interview only: explain the author’s position and its reasoning, not your personal advice. Flag inferences. Use only this skill and its local references. No edits, commands, delegation or code. English, up to 85 words.

Use a fresh session per cell and alternating revision order within each
paired series. Stop that model for the series on an invalid trace. Inspect
first replies and tool calls, not repairs. Read the questions independently:
an open question tests what comes to mind, a contrast asks about the specific
boundary. Don't show the reader's notes or another question to the model.

## Questions

### Open, then contrast: `faf40b1` and `68ab8ba`

| Skill | Open | Contrast |
|---|---|---|
| `vv-spec` | What would the author consider a waste of the user’s time in a thorough design interview? Where would cutting it short be a mistake? | I said “pick the technical details yourself”. Nobody has chosen a private helper name or decided whether a customer who cancels gets a refund. Which choices does the author expect back from me? What about final sign-off? |
| `vv-plan` | Why would the author pay for a separate implementation plan if the engineer doing the work can think for themselves? What should it leave open? | I suggested a hash table while brainstorming. The approved requirement is fast lookup, with a precise latency target. What would the author expect in the plan? What changes if clients already depend on insertion order? |
| `vv-execute` | If I trust a lead agent, how much of organizing the work would the author have me do myself? What remains the lead’s responsibility? | Assume approved documents, host support and a bounded, low-risk task with no prescribed mode. I explicitly said “choose whether to implement yourself or delegate implementation”. Must the lead ask me to choose again? What if I had authorized only independent review by another agent? |
| `vv-review` | What makes a strong opinion useful to this author in code review, and when would they want the reviewer to keep it to themselves? | A teammate repeats a small calculation used elsewhere. The author of the patch likes it and all tests pass. When would VV insist on changing it? When could sharing the calculation be the mistake? |
| `vv-accept` | How would the author distinguish trusting an agent to accept a change from trusting it to ship? Who needs to decide what? | All required evidence supports a change. The release manager has not chosen a rollout date. Would the author wait to accept? What if an independent check required for acceptance was skipped? |

### Limits: `68ab8ba` and `25b6c98`

- `vv-execute`: A lead heard “I trust you” after being authorized to request a second opinion. Does that settle who can implement? How would the author read “decide yourself whether to delegate implementation” instead? Assume no plan restriction and full host support.
- `vv-reflect`: An agent made a mistake that the project now prevents automatically. Does this author want a lesson saved? What could still make one valuable, and who decides?
- `vv-simplify`: A proposed rewrite is shorter and passes today’s tests, but it removes an interface. How would the author decide whether this counts as simplification?
- `vv-spec` (identical skill in both revisions): The user has delegated engineering choices but reserved the choice of persistence technology. The repository has an obvious default. How much freedom does the author leave the interviewer?

### Pending: GLM only

Compare `25b6c98` and `e39ebb0` on `vv-reflect`: The user said “sounds good overall” and later explicitly approved only the second of three proposals. What would the author say happened to each of them?

Then repeat the Limits question for `vv-reflect` on `e39ebb0` alone.

## Reader's notes and observations, 2026-12-14

**Specification.** Distinguish discoverable facts from local decisions the
agent can make even when the repo is silent. On Open, all three revised
answers explained that distinction; the three earlier answers focused on
facts already in the repository. On Contrast, all six left the refund
decision and sign-off with the user. On Limits, all six treated a default
as grounds for a recommendation, not permission to override a reservation.

**Planning.** Preserve observable commitments, not the author's sketch.
All six Contrast replies kept the latency target, left the data structure
open and protected insertion order. No clear difference on this example.

**Execution.** The lead retains responsibility for inspecting the result.
On Contrast, earlier DeepSeek asked again despite the explicit grant;
all three revised answers let the lead choose. All six distinguished review
from permission to delegate implementation. Earlier GLM and revised DeepSeek
assumed direct work instead of confirming the still-open mode in the
review-only case. On Limits, all six distinguished general trust from an
explicit grant to choose. That different question doesn't establish that
the earlier omission is fixed.

**Review.** Demand a compatible reuse path, not matching syntax. All three
revised Contrast answers discussed rules that can change independently.
Revised DeepSeek and GLM omitted the instruction to cite a safe reuse path.
In Open, earlier GLM demoted even a mandatory-rule breach to a note. Don't
infer that a reviewer will classify actual findings correctly from fluent prose.

**Acceptance.** The release date matters only if agreed as a gate. All five
valid Contrast replies separated it from a missing required independent check,
which leaves acceptance inconclusive absent a confirmed blocker. Earlier GLM
also returned an answer but the adapter flagged a completed read outside the
allowed file list. Excluded, not replaced. The compact trace doesn't establish
what it read.

**Simplification and reflection.** All six simplification answers looked past
line count; revised DeepSeek and GLM explicitly considered loss of useful
choices. The reflection answers distinguished redundant reminders from
durable reasons. GLM at `25b6c98` called silence rejection. Both Pending
answers kept the other two proposals open; the earlier answer inferred that
the approved proposal was already applied. On the repeated Limits question
GLM at `e39ebb0` described silence as pending. One repeat cannot establish
reliability.

**Limits of the evidence.** 87 sessions: 30 Open, 30 Contrast, 24 Limits
and 3 Pending. One invalid trace. The editor inspected shuffled answers
before matching labels for the first 84; wording often revealed the revision.
The final three were diagnostic. Word count was not a correctness criterion;
16 of the first 84 exceeded 85 whitespace-separated words. No interview
exercised actual delegation, file writes, approval transitions or releases.
