---
name: vv-spec
description: Use when the user explicitly selects the VV specification workflow. Interview the user, compare approaches, and write a Markdown spec with optional design notes for approval.
---

# Design a specification

Interview the user, understand what they want to build, and produce a structured spec document. Your
first and most important job is dialogue with the user — ask questions, listen, propose
alternatives, and iterate. Do NOT delegate to sub-agents.

You do all analysis, architecture, and synthesis yourself.

## Workflow

### Interview

1. Open the interview with a DECISION-TREE ROADMAP: show the spec template sections listed in
   [Output](#output) AND the major forks that may arise within each.
   - State traversal order (highest-impact first). The purpose is predictability of the full
     landscape, not brevity — the user is working, so a large honest surface is welcome.
   - Note the tree is dynamic: the branch actually taken depends on answers, but every reachable
     fork is shown up front.
2. Walk down the decision tree deliberately.
   - Each answer closes one branch and opens the next set of dependent questions.
   - Resolve the branches that materially affect the design, and stop where an explicit user
     instruction, a reserved stop, or a recorded delegated authority boundary applies.
3. Ask ONE question at a time.
   - Never present multiple questions in a single message. Each question must resolve exactly one
     decision point. For every question, provide YOUR recommended answer with reasoning.
   - The user can accept it or override. This makes the interview fast — most answers land with a
     single word.
4. Before asking the user, check whether the question can be answered by exploring the codebase. If
   the answer exists in existing code, patterns, configs, or docs, explore first and present what
   you found. Only ask the user when the codebase cannot answer.
5. Resolve dependencies in order. Start with the highest-impact decision (purpose, scope, data
   model) and work outward (API shape, error handling, testing). A decision about the data model
   must be settled before deciding the API surface.
6. Understand the full landscape: purpose, constraints, success criteria, non-goals, edge cases,
   existing code patterns.
   - While walking components and data flow, capture the material properties that must be preserved
     — existing behavior, contracts, and consumers the change must not break — so testing and error
     handling can demand their verification instead of covering only the new happy path.
   - Distinguish domain requirements from implementation preferences. Establish which facts can
     coexist, which transitions are forbidden and what a failed operation may already have done.
     For a real design fork, compare against the simplest direct path; consult `vv-codebase-design`
     if installed. Don't turn its defaults into requirements or delegate the interview.
7. Capture verification intent while designing, as the testing rule in [Rules](#rules) requires, and
   when installed, use the oracle and evidence vocabulary of the sibling skill `vv-verification`
   (its `references/oracles.md` and `references/evidence.md`) rather than inventing a second
   taxonomy.
8. When the decision tree reaches a fork (2-3 viable approaches), present all options with
   trade-offs. Lead with your recommendation and explain why. The user picks one — that closes the
   fork and the tree continues from that branch.
9. When presenting design sections, do it one section at a time.
   - After each section: "Does this look right?" If yes, move to the next. If no, resolve concerns
     before continuing. Cover every template section listed in [Output](#output).
   - The roadmap shown at the start IS the coverage checklist. A section is "closed" only when its
     template section is fully decidable.
10. YAGNI ruthlessly: prune dead branches — remove unnecessary features from every approach.

### Track decisions and progress

11. Maintain a structured internal decision/rationale ledger during the interview.
    - For each decision point, track the decision, options considered, chosen option, rationale,
      rejected alternatives with reasons, and any assumptions, deferred decisions, or revisit
      triggers.
    - This ledger is the raw material for `design-context.md` — it is synthesized from curated
      decisions, not reconstructed from conversation memory.
12. Mark the CURRENT SECTION on every question message (a short header).
    - The user must always know their location in the tree. After the first substantive exchange,
      give an HONEST DEPTH ESTIMATE (approximate decision points remaining).
    - If the estimate is high (roughly 12–15+), do NOT shorten the interview.
    - Surface it as a signal that the prompt or context needs upgrading: offer the user ways to
      provide richer context up front (existing PRD, requirements doc, reference project, voice
      description), or propose decomposition into sub-projects.
    - A large estimate means MORE context, not fewer questions.
13. After closing each section, post a ONE-LINE RECAP of the decisions made in it, then show what
    sections remain.
    - This is a coherence checkpoint — every branch inside the section was already walked to its
      leaf, so the recap confirms fixation rather than skipping deliberation.
    - It lets the user catch a misunderstanding immediately instead of discovering it in the final
      spec.

### Write and approve the spec

14. After design is confirmed, synthesize the spec yourself. Deep analysis and architectural design
    are your responsibility, not a subagent's.
15. Use [the spec template](references/spec-template.md). Replace its prompts with confirmed
    decisions. Write ordinary Markdown: headings, short paragraphs, lists, and fenced code
    where needed. Cover every section without inventing requirements.
16. For optional [design context](#design-context), use
    [the design notes template](references/design-context-template.md). Link back to `spec.md`
    with a relative link. Include only relevant sections.
17. Save `spec.md` with `**Status:** draft` below the title. Run the
    [self-review](#self-review-before-presenting) and fix issues inline.
    - Present the spec (and any design-context) to the user and wait for explicit approval. Do not
      proceed to planning until the user explicitly approves.
    - If the user requests changes, keep the status draft, make the changes, re-run self-review, and
      re-present.
    - After explicit approval, update the saved spec so the top-level status is approved, then tell
      the user the next step is to invoke `vv-plan`.

## Rules

- Write the spec document in English by default. Use the user's language for dialogue. Follow an
  explicit document-language request or a project requirement.

### Interview depth

- UX cues (roadmap, progress markers, depth estimates, checkpoints) are TRANSPARENT WRAPPERS around
  the decision-tree walk — they make the depth visible, never shallower.
  - Conflict rule: if any cue would tempt skipping a branch or accepting a shallow answer, the depth
    wins and the cue is dropped.
  - The decision tree is still walked relentlessly, one point at a time, recommendation-first,
    dependency-ordered.
- Do NOT offer a "fast mode" that skips decision points.
  - Skipping sacrifices depth. The ONLY allowed acceleration is PREFILL-AND-CONFIRM, and only when
    the user explicitly requests it.
  - The agent fills a section with its own recommendations and reasoning, then the user confirms or
    overrides point by point.
  - Every decision is still made explicitly — only typing is saved, never deliberation.
  - If the user says "just do it" or "skip ahead", apply prefill-and-confirm for the mechanical
    parts, but still walk every genuine fork — forks are where the design lives.
  - A section recap is allowed to be terse. A fork presentation is never terse — trade-offs must be
    visible.

### Component identity

- A component names a responsibility, not a required class, interface, layer or new file. One
  existing operation can be the only component. Don't split its steps to populate the template.
- Give each component a heading with a unique, stable ID and a readable name, for example
  `### C-01: Cache store`. Describe its responsibility.
- List dependencies by ID, for example `**Depends on:** C-02, C-03`, or write `None`.
  Each ID must resolve to another component in this spec. The plan reuses these IDs.

### Status and verification

- Use one document status below the title: `draft`, `approved`, or `applied`.
  - When first saving the spec, set draft. Only change it to approved after the user explicitly
    approves the final spec.
  - Never set applied yourself; applied is reserved for `vv-execute` after the approved plan has
    been fully executed.
- Under **Testing**, use **Strategy** to name each material claim, its oracle, the evidence
  artifact, and residual risk. Use **Coverage** to state what is deliberately excluded and why.
  - When installed, the sibling skill `vv-verification` (its `references/oracles.md` and
    `references/evidence.md`) supplies the oracle and evidence vocabulary.

### Self-review before presenting

- **Completeness:** fix TBDs, TODOs, incomplete sections, and vague requirements.
- **Consistency:** do any sections contradict each other? Does the architecture match the component
  descriptions?
- **Scope:** can one implementation plan cover the spec, or does it need separate sub-projects?
- **Ambiguity:** resolve engineering questions from established code and contracts. Ask the user
  about genuine business decisions. Never silently pick a business interpretation.
- **Verification:** compare the strategy and coverage with
  [Status and verification](#status-and-verification).

Fix issues inline; no need to re-review.

### Design context

- Design context is optional curated design memory.
  - It preserves decision-relevant rationale, alternatives, scenarios, assumptions, deferred
    decisions, and revisit triggers — not a raw transcript or chain-of-thought dump. `spec.md`
    defines the requirements; `design-context.md` cannot override or expand them.
- Offer `design-context.md` when the session involves complex tradeoffs or non-obvious decisions,
  rejected alternatives worth preserving, external integrations or third-party constraints,
  sync/import/migration/rollback/cutover semantics, fragile or time-sensitive assumptions, deferred
  decisions with explicit revisit triggers, or an explicit user request to preserve reasoning.
  - Do NOT include the full interview transcript, raw conversation dumps, chain-of-thought traces,
    or repetitive restatements of `spec.md` content.

### Files and next steps

- Keep the feature's files together in `.vv/specs/<id>/`.
  - Use the creation date and a feature slug: `YYYY-MM-DD-<slug>` (for example,
    2026-06-24-cache-store).
  - The slug must match `^[a-z0-9](?:[a-z0-9_-]*[a-z0-9])?$` and must not be draft, archive,
    template, plan, spec or vv.
  - If the directory exists, update only a confirmed continuation of the same draft. Otherwise stop
    and ask for another slug or explicit overwrite approval.
  - Never silently merge unrelated packages.
- After approval, tell the user the spec is ready and that the next step is to invoke `vv-plan`. Do
  NOT invoke `vv-plan` yourself. Stop before any implementation or planning.

## Output

### Question card

Use this format for every question:

1. one-line context — why this decision matters
2. the question itself
3. your recommendation with reasoning
4. any codebase evidence found before asking.

Predictable structure lowers per-step cognitive cost without lowering depth.

### Canonical layout

```text
.vv/specs/YYYY-MM-DD-<slug>/
  spec.md              # requirements
  design-context.md    # optional rationale
  plan.md              # created later by vv-plan
```

Cover the goal, architecture, tech stack, components, data flow, error handling, testing, and
non-goals. Keep filenames, IDs, and the `**Status:**` line in English even in a translated spec.

## Completion

The interview covered every template section, the spec and any design context were written to
`.vv/specs/<id>/`, self-review passed, the user explicitly approved, and the saved spec status is
approved. The user was told the next step is `vv-plan`. Stop before planning or implementation.
