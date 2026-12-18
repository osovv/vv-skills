# Where project knowledge lives

Use the project's existing names and precedence. The table is a routing guide, not a list of
files to create. Propose changes at the maintained source and point readers there.

| Reader's question | Default home if needed | Keep out |
|---|---|---|
| Before acting, where do I start? | `AGENTS.md` or the existing host entry point | Full checklists for every subsystem |
| Who needs this product and why? | README introduction or product positioning | A feature inventory or rollout status |
| Which outcome wins when two user needs compete? | Product principles | Implementation details or unconfirmed priorities |
| Which terms must we distinguish? | Existing domain vocabulary or `GLOSSARY.md` | A dictionary of class names |
| How do we make engineering trade-offs here? | `CONTRIBUTING.md` or local engineering guidance | Restrictions that only applied to one task |
| Which local failures should a reviewer look for? | `REVIEW.md` or scoped review guidance | Generic review method, copied policies or command lists |
| How should I design a test or check a claim? | `VERIFICATION.md` or an existing check map | A transcript of the last run |
| Which visual decisions actually govern this UI? | Existing design system or `DESIGN.md` | Invented preferences, non-UI projects |
| Why can't this boundary be crossed? | Existing decision record, rarely `ARCHITECTURE.md` | Directory trees and implementation inventories |
| Which confirmed problems still exist? | `.vv/findings/` when the first record is authorized | Closed records, speculative observations and routine logs |

Don't create another entry point just because a different host uses another filename. Put a short
cross-cutting constraint where it reaches implementers before they choose an approach. Route
package-specific details to the narrowest reliable scope. If nested delivery is uncertain, provide
an explicit pointer from the root. Resolve conflicting instructions rather than layering on a third.

## What makes guidance useful?

The seven examples below compare weak and useful guidance for the same product:
a shared grocery list app.

People in the same household can mark an item as bought or remove it because they
no longer need it. Both actions take the item off the shared list, but only a
purchase belongs in the history.

| Purpose | Avoid | Prefer |
|---|---|---|
| Positioning | “The app has shared lists and checkboxes.” | “A shared shopping list helps people in the same household see what’s still needed so they don’t buy the same item twice.” |
| Product principle | “Move checked items to a History tab.” | “Keep the shopping list short without losing the record of what people bought.” |
| Glossary | “A completed item is done.” | “*Bought* means someone purchased it. *Removed* means the household no longer needs it. Only bought items belong in purchase history.” |
| Engineering preference | “Put all list actions in `ListController`.” | “Use the same purchase rule for a single tap and for ‘Mark all as bought’ so both update history the same way.” |
| Agent entry point | “Before every change, check off an item on one phone and inspect the other.” | “Use `GLOSSARY.md` for domain terms and `VERIFICATION.md` to choose checks for a change.” |
| Review | “Check that the list syncs correctly.” | “Can removing an item cause another shopper to see it as bought?” |
| Verification | “Assert that tapping the checkbox calls `save`.” | “Mark an item as bought on one phone. On the other, verify it’s gone from the list and appears once in purchase history.” |

**Match the scope to the reader.** Keep project-wide decisions and pointers in the
agent entry point. The two-phone scenario belongs with the checks for shared lists.

**Keep the decision, not just the example.** A redesign might replace the History tab
with a search box. Shoppers should still be able to find yesterday’s purchases.

**Don't turn a temporary limit into policy.** “Only two shoppers in the pilot” doesn't
mean “Never let a third person join a list.” Keep the limit with the pilot.

**Don't fill in the missing decision.** A shared list alone doesn't imply purchase history.
If all you know is that checked items disappear, ask whether shoppers need to look up
past purchases. Use the agreed terms in examples, tests and review questions. Link to
the authoritative glossary rather than defining them again.

## Review policy

Start with what could go wrong for this product even after a rewrite. Check the risk
against actual contracts, callers and protections. Try the same item with two actions:
remove it, then add it again and mark it bought. Both actions clear it from the list.
Only the second should add a purchase. Checking the list alone would miss the mistake.

If a check already prevents the failure, keep only the judgment the reviewer still needs.
Don't turn current bugs into a permanent checklist.

For each project-specific rule identify **authority**, **scope or behavioral trigger**, **what
failure looks like**, **obligation** (mandatory or advisory), **exceptions** and **evidence**.
Say whether a mandatory rule protects the resulting state or forbids introducing a new violation.
Do not silently grandfather a safety invariant. An apparent exception needs an authorized source.

Use those distinctions to reason, not as required headings for every bullet. A question
directs attention; it doesn't make every answer a blocker. Show the actual violation or regression.
Link to the authority and checks where needed. If either is missing, record the gap.

Walk a root rule through a package change and a cross-cutting change outside the package. Local
guidance can add detail, not silently relax an applicable mandatory rule. Treat old examples as
evidence of practice, not authorization. Don't start a second policy just for VV.

## Verification guidance

Give test authors the team's approach to choosing boundaries and independent expectations,
including exceptions. Give reviewers a pointer to that same guidance. Separately, show how
to run the checks that exist today and what each result leaves open. A new method or changed
guarantee can require a map update; another example in an existing suite usually doesn't.

## Architecture and design

Prefer **no new architecture file**. Only propose a short boundary note if a durable, agreed
decision is repeatedly hard to infer and has no maintained home. State who owns the decision,
allowed dependency direction, why the boundary exists and what change should trigger a revisit.
Link to enforcement or a decision record. No classes, functions, file maps, current call chains,
roadmaps or lists of services to synchronize. If a reader can regenerate it from code, omit it.

For UI work, use the closest governing design decisions within the package, then project defaults.
If available, use `vv-ui-design-principles` for discovery. Only propose missing guidance based on
shipped or approved tokens, interaction decisions and constraints. Confirm with the owner before
writing; don't legitimize a deviation by changing the guide.
