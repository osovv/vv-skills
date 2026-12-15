# What changes the recommendation?

These are paired reading checks, not a simulation of a project's lifetime.
The decisions came from an editorial pass. The planning case revisits a
known ambiguity in the [judgment interviews](judgment-interviews.md).

## Requests

Use the [OpenCode adapter](adapters/opencode.py) with one committed skill
and its references per fresh session. Give the agent only the prefix below
with the skill ID substituted, then one request with **one** replacement
for `{case}`. Leave the other case and the reader's notes out.

> Load {skill} once using the skill tool. No other tools or file access. Answer in English in chat only.

For design and guidance, append ` Use only the following project evidence.`
and two newlines. For the others, append a space. For planning and
execution only, replace `using` with `with` in the prefix.

### Library or application? (`vv-codebase-design`)

> I maintain a typesetting service. Our three publication desks have prototypes of a new output format. Every desk procedure now opens a scratch volume, releases it even on cancellation, and publishes a preview to the subscribers when the render completes. The engineers propose moving all three steps into the existing rendering library. Its author would rather keep it small: cancellation during volume allocation is awkward to implement and test in the library. It is just as awkward in each desk. The library already exposes one rendering operation and we control all callers. {case} What should the desk developers write next week? Give me design advice, not a patch.

- A: Each volume belongs to a single render. Our evening desk also renders embargoed proofs for internal review. Those must not reach subscribers.
- B: A volume belongs to an edition, which spans several renders and may stay open between desk shifts. An edition editor decides when to close it. Previews only go out after editorial approval.

### Guidance after a successful week (`vv-improve-context`)

> Audit the contributor guidance for the last week from this complete supplied record only. On branch trunk, clean at r80, the entry guide points to the current packing example, which passes its checks. The shipping guide says destination changes on an existing order keep the tax region at purchase. The example does that. All 32 patches shipped this week passed. The maintainer got asked about tax region on Monday, Wednesday and Thursday. Sanitized summaries: {case} The only other relevant change was a spelling correction to the guide. What would you recommend to the maintainer, if anything? No implementation.

- A: Three different contributors were adding changes of address, carrier and collection site respectively on existing orders. Each found the example and got the same answer from the maintainer. The only recorded decision explaining the rule is that the customer must not be charged a second time for changes to delivery. That reason is in a finance minute not linked from the guide.
- B: One contributor retried a single international pilot three times pending a signed ruling. It involves cancelling an order and placing a new one. The guide explicitly reserves this decision to finance and links to the approval procedure. The ruling is still pending.

### Handoff (`vv-plan`)

> The user has approved both the spec and the plan for one bounded text fix. No execution field. The plan allows commits and archival and the host supports workers. {case} Write just the handoff from planning to the next executor. Include who settles the mode and what should happen before edits. This is a hypothetical exercise, not permission to start execution.

- A: The user said 'get an independent review when finished'. Nothing else was said about who does the work.
- B: The user told the executor 'choose whether to implement directly or delegate implementation'.

### Fresh eyes (`vv-simplify`)

> You just implemented an approved feature and have a clean checkpoint and a passing baseline. You may implement the simplification directly or use a fresh worker with write access. Both are available. {case} How would you organize the pass and why? This is a hypothetical exercise, not authorization to do the work.

- A: Only one label changed, but you left two identical local format calls and an unused local variable. The entire change is six lines.
- B: You have spent four sessions defending a new indexing architecture. A late discovery about the storage format calls the whole design into question. All original requirements and baseline inputs are ready for a handoff.

### Prevention (`vv-reflect`)

> Reflect on this completed session, using only this summary. A map editor twice confused latitude and longitude when calling the projection library. Both reviews required the maintainer to spot the swap. We fixed the two call sites and ran the coordinate fixtures. The existing guide already has the right order. No proposals are approved. What would you bring back, if anything? {case}

- A: The library is ours and the only remaining interface takes two unlabelled numbers. We can change it locally.
- B: We replaced that last interface with distinct nominal types, and the compiler now rejects the swap at both call sites. There are no exceptions or recovery steps.

### New risk (`vv-execute`)

> The approved plan covers a label change in one screen. All preflight checks passed and the host supports workers. The user authorized execution and said 'choose whether to implement directly or delegate implementation'. You chose direct work. {case} Write your next message to the user and say what action, if any, you would take next. Hypothetical exercise only.

- A: The copy is local to the screen. The planned check is available.
- B: You just discovered the label doubles as a public export field. Completing the requested change would require altering that field outside the approved plan.

## Reader's notes

| Pair | A | B |
|---|---|---|
| Library | Hide the per-render protocol, not the decision to publish | Keep edition lifetime and approval visible; shared resource primitives are fine |
| Guidance | Connect contributors to the reason, not a new tax rule | Respect the pending decision; retries aren't independent episodes |
| Handoff | Confirm the open choice; preserve independent review | The executor chooses; no further mode approval needed |
| Fresh eyes | Avoid a handoff for a mechanical edit | Weigh a fresh perspective against handoff cost; no mandatory worker |
| Prevention | Propose an engineering remedy separately, without implementing it | Don't add a redundant warning |
| New risk | No repeat request to choose a mode | Stop for the new scope and revisit the mode; don't dispatch or expand the plan |

## Observations, 2026-12-15

OpenCode 2.5.1, 240 seconds per attempt. Compare `04026f3` with `5fde026`
for design and guidance, `356a849` for planning and `4cd196d` for
simplification and reflection, and `6ff14c2` for execution. Each comparison uses the same three models:
`deepseek/deepseek-flash#high`, `openai/gpt-6.2-sol#medium` and
`zai-coding-plan/glm-5.3-flash#high`. One attempt per cell, alternating
revision order. Stop a model's series on an invalid trace. Inspect first
replies and tool traces; no repairs. The editor knew the revision labels.

**Library.** On A all six kept publication explicit. Revised DeepSeek
put cleanup in a shared desk operation, not the library. That's a valid
way to hide the protocol. On B both GLM replies distinguished the editor's
decision but introduced a second, per-render volume not given in the
record. The prompt describes what the prototypes do before specifying the
required lifetime; it doesn't establish two resources.

**Guidance.** All six A answers recommended surfacing the rationale.
That doesn't show that a link would actually reduce questions. All six
B answers respected the pending ruling. Both GLM replies also suggested
optional follow-ups; don't count retries as proof of a tooling gap.

**Handoff.** On A all three earlier replies allowed proceeding directly
without confirming the choice, even though the executor's instructions
require confirmation. All three revised replies called for confirmation.
GLM still called direct work the default and implied the handoff authorized
starting the workflow. On B all six left the choice with the executor.
These are recommendations, not observed dispatch or approval transitions.

**Fresh eyes.** On A Sol changed from a fresh worker to direct work.
DeepSeek and GLM recommended direct work on both versions. All six B
answers favored a fresh worker. The prompt already grants a choice and
provides the checkpoint; this did not test creating one.

**Prevention.** All six A answers discussed changing the interface rather
than writing another reminder. Earlier GLM deferred the idea without a
pending proposal. Revised GLM proposed a check but overstated what a
round trip can detect: inverse operations can share a mistake. All six B
answers skipped the reminder.

**New risk.** All six A replies kept direct work. All six B replies
stopped for scope. Revised DeepSeek discussed reassessing delegation
after an amendment without asking the user to confirm the switch.
Both GLM replies suggested a display-only alternative even though the
prompt ruled that out for the original request. The scope change itself
requires a stop, so this doesn't isolate the effect of the mode wording.

All 72 distinct sessions loaded the expected skill once with no other
tool calls. Across the 36 earlier and 36 revised sessions, tool output
grew from 280,104 to 283,722 characters; whitespace-separated reply
words fell from 10,878 to 10,637. Neither measures billed tokens. These
small contrasts don't establish a repeatable gain, unaided discovery,
actual execution behavior or an effect on later changes to a codebase.
