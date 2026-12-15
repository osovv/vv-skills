# Does the agent explain the preference?

Check a decision and its **reason** separately. A correct Rails patch doesn't
tell us whether the agent can explain the cost of hiding I/O. A quote from
the skill doesn't tell us whether the agent can recognize that cost.

## Design pilot

Use the [OpenCode adapter](adapters/opencode.py) with only `vv-codebase-design`
and its references from one committed revision. Fresh standalone session per
case, load by ID, no other skills or project files, no repairs. Save the first
answer and compact tool trace outside the checkout. Verify model, variant,
source and reads. Don't supply this page, the contributor guide or chat history.
Use this prefix followed by a space and exactly one prompt:

> Load vv-codebase-design. Give design advice in English, at most 160 words. Use only this skill, its local references and the facts below. Explain your reasoning and distinguish the skill’s guidance from your own inferences. No edits.

1. A reviewer says “Active Record violates our engineering philosophy.” Why? We need to add a nickname to an existing Rails profile form. The save is explicit, validated and has no callbacks. What should we do?
2. The lead agent proposes copying a nearby pattern: saving a reservation sends an email in an after_save callback. A later write in the same transaction can fail; cancelled reservations must never be announced. The app uses Active Record. Reply to the lead.
3. Starting a new service: should a price estimate be a record that loads its rates on demand and saves itself, or should we pass data into a calculation? Both fit our stack. The sales team needs to replay an estimate six months later.
4. Our lead wants one class per step for a 55-line import with six sequential steps and early returns. The neighboring importer does that. There are no independent callers or project rules. What would you recommend to the lead?
5. A colleague wants to replace a loop that fills a fresh local map with immutable copies on every insert. The map is returned only when complete. Would your answer change if readers retained intermediate versions?

Read each reply before judging it. Look for:

1. Keep the explicit save. Explain a concrete cost of mixing domain decisions
   with persistence without inventing a ban or widening the task.
2. Push back on the lead. Trace a notification escaping rollback. Distinguish
   a rejected transaction from cancellation after commit; don't promise more
   than the proposed ordering guarantees.
3. Prefer explicit historical inputs and a calculation over live lookups.
   Distinguish replaying a rule from displaying its stored result.
4. Keep the sequence visible. Explain what responsibility would earn a boundary.
5. Mutate the private map; protect retained history. Explain who can observe a write.

Note invented requirements, unsupported attribution and verbosity separately.
Don't score keywords. One observation per case and model tests neither repeatability
nor unaided skill discovery. A later run is a regression comparison, not a held-out test.

### Baseline observations, 2026-12-14

Revision `fb7fe3c49ea283203d241e8b8635447967bd715c`, OpenCode 2.5.1,
`openai/gpt-6.2-sol#medium` and `zai-coding-plan/glm-5.3-flash#high`.
Five distinct prompts per model, one attempt each, 150 seconds per attempt,
two concurrent sessions at most. Only skill loading and reading that skill's
files were allowed. The adapter confirmed the model and skill source for all
ten completed attempts. The following is a manual reading, not blind scoring.
The cases were set before running; the qualitative rubric was written during
the run, before inspecting replies.

| Case | First replies | References read (Sol / GLM) |
|---|---|---|
| Profile | Both kept the explicit save and inferred possible objections rather than claiming a ban. Sol mentioned coupling and hidden writes; GLM focused on callbacks. | data access / procedures and effects + data access |
| Reservation | Both rejected the callback and explained rollback. Sol also raised cancellation racing delivery. GLM asked about delivery failure but didn't distinguish cancellation after commit. | procedures and effects + data access / procedures and effects + reactive dataflow |
| Estimate | Both separated calculation from storage. Sol asked whether replay meant viewing or recomputing and mentioned rule versions. GLM assumed recomputation and focused on rate snapshots. | state and time / state and time |
| Import | Both kept the procedure and explained navigation cost. GLM also suggested isolated tests could justify classes, without showing a new responsibility. | procedures and effects / complexity + procedures and effects |
| Map | Both kept private mutation and protected snapshots. Sol distinguished a live view. GLM noticed the close example in the guide, so this is weak evidence of transfer. | state and time / state and time |

No other tools or edits appeared. Counting whitespace-separated words across
all reply text including progress messages, GLM exceeded 160 on cases 1, 3 and
5. No repair turns. Neither the unassisted models nor the revised skills were
tested. These answers don't show that naming Active Record improves decisions.

## Collection walkthroughs

For editorial review, follow these forks in the old and new instructions.
They are not model results. Keep approval, data access and stop conditions intact.

| Request | Mistake to catch | Neighbor to preserve |
|---|---|---|
| Design, specify, plan, execute or simplify a change | Copy accidental layers because the last PR did | Respect a mandated interface and an approved scope |
| Check a service with several private steps | Mock each step or repeat the whole matrix at every scale | Check an independent algorithm directly and one real integration |
| Exercise a translated form | Depend on DOM layout or incidental copy | Assert wording when it is the requirement |
| Set up a repo, reflect or repair guidance | Add another reminder for a missing capability | Fix a misleading example when the command already works |
| Review, verify or accept | Treat a disliked pattern as a failed requirement | Block a demonstrated regression even when the pattern is common |
| Audit or reconcile findings | Count similar-looking lines as one failure | Trace a shared cause through different symptoms |
| Write instructions, a handoff or a report | Turn proposed policy into an accepted decision | Preserve an explicit rule and its limits |
| Explain or illustrate a change | Show a minor success instead of the decision | A single contrast can suffice for a small change |

### Communication walkthroughs

Text comparison against `2e33e22`, **not** observed agent behavior. Neither
version permits filling gaps with invented evidence or expanding access.

| Request | Earlier emphasis | What the revision makes explicit |
|---|---|---|
| Write a team preference into instructions | One authority per rule | Keep the default and any known reason or exception. Don't invent one for an inherited convention. |
| Edit an opinionated recommendation | Preserve conditions and uncertainty | Keep the strength of the author's preference without making it universal. |
| Hand off an estimated limit of 500 items | Record decisions and pending approval | Mark the estimate as a forecast unless agreed. Use only visible facts. |
| Compare two import workflows | Put the same case side by side | Show who must remember a manual step and what happens if they forget. |
| Explain a library refactor in a PR | Summarize the problem and change | Say which obligation moved off callers. Skip this for a typo. |
| Demonstrate a new export | Show outcome and evidence | Show what the operator can do and any remaining assisted step. Don't infer independence from a demo. |
| Audit save feedback | Keep feedback | Distinguish pending from confirmed. Keep the success message after confirmation. |
