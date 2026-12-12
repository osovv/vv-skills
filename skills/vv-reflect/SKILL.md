---
name: vv-reflect
description: Reflect on a development session and propose durable lessons, runbooks or improvements to project instructions. Apply only individually approved proposals.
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
   gaps. Check existing guidance before proposing additions.
3. For each candidate, identify the evidence, consequence, smallest preventive change and a future
   task where it matters. Drop unsupported claims and duplicates. If nothing qualifies, say so and
   stop.
4. Present proposals ordered by severity, one item per proposal.
5. Then wait for explicit per-entry approve, edit, or reject instructions. Treat silence or general
   agreement without clear approval as not yet approved for writing.
6. Apply only approved entries, preserving local format, keeping writes idempotent, and never
   silently overwriting an existing entry or user-owned file.
7. Report what was applied, what was proposed but deferred, and what was skipped.

## Rules

- Keep private inputs and transcripts out of proposals and files. Do not add automation or modify
  runtime behavior.
- Prefer the smallest change that removes the friction. Removal and consolidation are valid
  improvements: a stale, duplicated, or no-op instruction is deleted, not layered over with an
  exception.

### Classification

- A lesson preserves generalized knowledge that future agents should remember: a caveat, invariant,
  recurring trap, non-obvious repository behavior, decision heuristic, or mistake to avoid. A lesson
  is not a transcript, changelog item, bug report, or solved-task summary.
- A runbook preserves what future agents should do: an ordered debugging, fix, ops, or investigation
  procedure.
- If the durable value includes both memory and procedure, propose linked lesson and runbook entries
  unless the steps are the main value, in which case propose a runbook.

### Synthesis

- Treat observations as evidence, then generalize each into a change that helps in a
  similar-but-not-identical future task. Reject anything that merely retells what happened in this
  session.
- Treat explicit user explanations as first-class evidence.
  - Include durable user-provided knowledge when the user explained business context, domain
    semantics, product intent, repository policy, terminology, constraints, or rationale that is not
    already visible in repository files and should affect future work.
- Prefer lessons that change future behavior: what to inspect first, what assumption to avoid, which
  repository convention dominates, which abstraction boundary matters, or which verification
  evidence is required.
- Do not preserve arbitrary user chatter, temporary preferences, or private/personal details unless
  they materially affect the repository, product behavior, domain interpretation, or future
  engineering decisions.
- Prefer runbooks when the reusable value is an ordered procedure with a clear trigger, evidence to
  collect, stopping condition, and common traps.
- If the best candidate title would be "what we fixed today" or "the problem in this session", it is
  probably not a durable lesson: apply the recap rule in Write rules.
- If generalization would remove the only useful content, report that nothing durable should be
  written.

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
- Do not modify user-owned configuration or runtime source behavior. Route a change that needs
  runtime code or an architectural decision to `vv-spec` or `vv-plan` instead.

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

### Lesson

```markdown
# What the next contributor should remember

State the lesson in one sentence. Explain why it matters and what to do differently.

## When it applies

Describe the signals that make this lesson relevant and the assumptions to avoid.

## Evidence

Give brief context and cite the files, checks, or observations that support the lesson.
```

### Runbook

```markdown
# Procedure name

Describe the goal and when to use this procedure.

## Before you start

List the evidence to collect before changing anything.

## Steps

1. Describe the first action and the result to look for.
2. Explain how that result determines the next action and when to stop.

## Common traps

Describe misleading signals and link related lessons if useful.
```

### Indexes

Use one bullet per entry. Give the reader enough context to decide whether to open it.
For example, in `.vv/lessons/index.md`:

```markdown
# Lessons

- [Check both cache keys](lesson-cache-rename.md) — When testing a rename, check that the
  old key disappears as well as checking that the new key works.
```

## Completion

Every reflected proposal is presented, and each one is approved and applied, rejected, or deferred
with a stated reason.

Stop when the proposal list has been handled; do not expand into unrelated improvements or a general
repository audit. When blocked, report the missing evidence or decision, what was gathered, and the
smallest next action.
