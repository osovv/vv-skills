---
name: vv-spec
description: Use only when the user explicitly selects the VV specification workflow, not for ordinary design discussions. Interview the user, compare approaches and draft a Markdown spec with optional design notes. Stop for approval. Do not plan or implement.
---

# Design a specification

Conduct the interview, analysis, architecture and synthesis yourself. Do not delegate.
Use the user's language in dialogue. Write documents in English unless the project or
user specifies otherwise. Keep filenames, IDs and the `**Status:**` line in English.

## Interview

1. Open with a decision-tree roadmap. Show all the sections and the major reachable
   forks within each: goal, architecture, tech stack, components, data flow, error
   handling, testing and non-goals. Explain that answers change the tree. Give the
   traversal order, highest impact first: purpose and scope before data model, data
   model before API, then dependent decisions.
2. Check contracts, code and adopted decisions before asking. Silence in the repository
   doesn't make every implementation detail a question for the user. Settle local,
   reversible engineering choices within your remit. Ask when the answer changes the
   promise to a consumer, scope, material risk or authority and the decision isn't yours.
   Honor explicit stops and reserved decisions even when the answer seems obvious.
3. Ask **one question about one decision per message**. If two parts can be answered
   independently, ask only the first and wait. Mark the current section, explain why
   the choice matters and give relevant repository evidence. Recommend an answer and say why.
   If the proposed solution works against the goal, show where and offer a simpler
   option. Give the other viable options and trade-offs. Let the user choose.
4. After the first substantive exchange estimate the remaining decisions. At roughly
   12–15 or more, offer richer inputs (requirements, reference project, voice notes) or
   decomposition. Don't turn the roadmap into a quota of questions. If asked to prefill
   decisions that belong to the user, present proposals for point-by-point confirmation.
   Silence isn't agreement. Never skip a real fork, even for “just do it”.
5. Present one design section at a time. Ask “Does this look right?” Resolve concerns
   before moving on. Close a section only when every applicable branch is settled.
   Recap it in one line and show what remains. Use the roadmap to check coverage.

Throughout, track the alternatives, decisions, reasons, assumptions and conditions for
revisiting them. Prune unnecessary features, not questions needed to establish scope.

## What the design must settle

- **Behavior:** purpose, success criteria, constraints, exclusions, edge cases, existing
  contracts and affected consumers. Establish which facts can coexist, forbidden transitions
  and what may already have happened when an operation fails.
- **Design:** separate domain requirements from implementation preferences. Compare a
  consequential choice with the simplest direct path. Consult `vv-codebase-design` if
  available for unresolved trade-offs; its defaults aren't requirements.
- **Components:** name responsibilities, not mandatory layers. A single existing operation
  can suffice. Give each a unique, stable heading such as `### C-01: Cache store` and
  describe its responsibility. Use `**Depends on:** C-02, C-03` or `None`. Dependencies
  must resolve to other components. The plan reuses these IDs and names.
- **Testing:** capture verification intent during design. Under **Strategy**, pair each
  material claim with an independent expectation (oracle), evidence artifact and residual
  risk. Under **Coverage**, state exclusions and why. Use `vv-verification` terminology;
  consult its oracle or evidence guide if installed and the choice is unclear.

## Save the draft

After design confirmation, use [the spec template](references/spec-template.md). Replace
prompts with confirmed decisions in ordinary Markdown. Don't invent requirements.

Keep the files in `.vv/specs/YYYY-MM-DD-<slug>/` using the creation date. The feature
slug must match `^[a-z0-9](?:[a-z0-9_-]*[a-z0-9])?$` and cannot be `draft`, `archive`,
`template`, `plan`, `spec` or `vv`. For an existing directory only continue the same
confirmed draft; otherwise stop for another slug or explicit overwrite permission.

- `spec.md` alone defines requirements. Save one `**Status:** draft` below its title.
- Offer `design-context.md` for non-obvious decisions, rejected options, external constraints,
  sync, migration or rollback choices, fragile assumptions, deferred decisions or a request
  for rationale. Use [the design notes template](references/design-context-template.md)
  only for these notes. Link back to `spec.md` with a relative link. Include relevant
  rationale and revisit triggers, not a transcript or a second set of requirements.

## Review and stop

Check all sections for placeholders, contradictions, ambiguous requirements and missing
verification. Check that components match the architecture and one plan can cover the
scope. Fix engineering issues inline; ask about unresolved business decisions.

Present the spec and any notes for **explicit user approval**. For revisions keep draft
status, recheck and present again. Only after approval change the saved status to
`**Status:** approved`. Only `vv-execute` can set `applied` after execution. Tell the
user `vv-plan` is next. Stop without invoking it, planning or implementing.
