---
name: vv-reflect
description: Turns session evidence into proposed lessons, runbooks or project guidance. Use to reflect on how work went, what caused repeated corrections and what to do differently next time. Applies only individually approved proposals.
---

# Reflect on a session

Use visible session evidence and relevant project files. Do not write before explicit per-entry
approval.

## Workflow

1. Establish the target task and evidence available. Include visible reports from delegated work.
   For other sessions, request only relevant sanitized summaries; state coverage gaps. Never query
   private session stores.
2. Compare the intended outcome with observed results. Identify recurring errors, corrections,
   wasted work, missing context and useful decisions. Distinguish tool limitations from instruction
   gaps. Check existing guidance. Ask what would have changed the decision. Did the agent
   miss an existing instruction, lack a way to observe the result, or misunderstand a
   requirement? Cite what distinguishes those explanations. For a long investigation,
   distinguish progress on a technique from progress toward the user's goal. Which
   results, if any, changed the decision? If the cause is uncertain,
   label it as a hypothesis rather than turning it into standing guidance.
3. Drop unsupported claims and duplicates. If nothing qualifies, say so and stop. Present
   one item per proposal in severity order using [Output](#output).
4. Wait for a decision on each entry. Silence or general encouragement leaves it
   **pending**, neither approved nor rejected. Don't write it or close it.
5. Apply only approved entries, preserving local format, keeping writes idempotent, and never
   silently overwriting an existing entry or user-owned file.
6. Report what was applied, deferred or skipped and why.

## Rules

- Keep private inputs and transcripts out of proposals and files. Do not add automation or modify
  runtime behavior.
- Before proposing another reminder, ask what would make it unnecessary. If a
  clearer API or check could prevent the same mistake elsewhere, propose that
  engineering change separately, with a way to test it. If the project already
  prevents the mistake, skip the reminder. Keep a reason, exception or
  recovery step only if it still changes what the next contributor would do. Replace
  stale advice rather than layering exceptions over it.

### Classification

- **Lesson:** a caveat, invariant or decision that changes what a future agent will check
  or do in a similar but different task. Explicit user explanations of domain semantics,
  terminology, policy, intent or rationale are evidence, especially when absent from the repo.
- **Runbook:** an ordered procedure with a trigger, evidence, stopping condition and traps.
  Link a lesson and runbook when each has independent value. If only the steps matter,
  propose a runbook alone.
- Omit chatter and temporary preferences. Preserve only their durable engineering implications.

### Destination routing

- Prefer existing repository-owned documentation only when the match is high-confidence, such as an
  existing troubleshooting document, runbook directory, ADR area, package-local README, established
  docs convention, guardrail configuration, or a repository-owned skill or agent template.
- Never invent a new docs directory or repository documentation convention when the repository does
  not already provide a high-confidence home.
- If destination ownership or format is ambiguous, propose the .vv fallback for knowledge and list
  plausible alternatives.
  - Ask one focused question only when ambiguity materially changes the destination or result;
    otherwise choose the narrowest reasonable destination, state it, and continue.
- Existing repository docs keep their local format, even when that format is Markdown.
- Propose changes against repository sources, never installed copies.
- Do not modify user-owned configuration or runtime behavior. Leave engineering
  proposals for the project's own change process.

### Fallback memory

- Write lessons to `.vv/lessons/lesson-<topic-slug>.md` and runbooks to
  `.vv/runbooks/runbook-<topic-slug>.md`. Each directory has its own `index.md`.
- Create fallback directories and indexes lazily only after an approved fallback write.
- Use one durable entry per file.
- Use a descriptive title and a stable lowercase, hyphenated filename. Link to the entry from
  its index by relative filename. Keep any existing notes in other formats intact.
- If the slug already exists, propose either updating the existing entry for the same durable topic
  or creating a more specific new slug for a distinct topic. Never silently overwrite.
- After writing fallback memory, update the corresponding index in the same change.

### Write rules

- If no durable findings remain after filtering, report that nothing should be written.
- If proposed content reads like a current-session recap, stop and rewrite it as generalized
  knowledge. If it cannot be generalized without losing the useful content, skip it.
- If approved content is malformed or materially vague, tighten it before writing. If tightening
  changes meaning, show the revised content and ask again.
- If an index link would point to the wrong file, stop and correct the proposal before writing.
- For an environment change, preserve the target file's local structure, keep the diff minimal, and
  name any unrelated cleanup before doing it.

## Output

Proposal fields for what you present to the user — include both groups:

- **Observation:** category, severity, finding with evidence, proposed improvement or durable entry,
  destination, why.
- **Synthesis:** durability or impact reason, future-use trigger, why this destination, proposed
  content, alternatives if destination is ambiguous, collision handling if slug or file exists.

For an environment improvement, state the friction, the smallest change that removes it, and why the
existing environment did not already prevent it.

For approved fallback writes use a Markdown title and these sections:

- **Lesson:** one sentence on what to do differently and why. `## When it applies`
  (signals and assumptions to avoid), `## Evidence` (files, checks or observations).
- **Runbook:** goal and trigger. `## Before you start` (evidence), `## Steps` (ordered
  actions, expected results, branches and stops), `## Common traps` (misleading signals
  and related lessons).
- **Index:** one bullet per entry, e.g. `- [Check both keys](lesson-cache-rename.md) — When testing a rename.`

## Completion

Report pending proposals as awaiting a decision. A proposal is settled only when
approved and applied, rejected, or deferred with a stated reason.

Stop when the proposal list has been handled; do not expand into unrelated improvements or a general
repository audit. When blocked, report the missing evidence or decision, what was gathered, and the
smallest next action.
