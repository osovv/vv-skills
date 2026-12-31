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
| What governs interaction and appearance here? | Existing design system, UX guidance or `DESIGN.md` | Copied token lists, invented preferences |
| Why can't this boundary be crossed? | Existing decision record, rarely `ARCHITECTURE.md` | Directory trees and implementation inventories |
| Which confirmed problems still exist? | `.vv/findings/` when the first record is authorized | Closed records, speculative observations and routine logs |

Don't create another entry point just because a different host uses another filename. Put a short
cross-cutting constraint where it reaches implementers before they choose an approach. Route
package-specific details to the narrowest reliable scope. If nested delivery is uncertain, provide
an explicit pointer from the root. Resolve conflicting instructions rather than layering on a third.

## What makes guidance useful?

The seven examples below compare weak and useful guidance for the same product: a shared grocery list app.

People in the same household can mark an item as bought or remove it because they no longer need it. Both actions take the item off the shared list, but only a purchase belongs in the history.

| Purpose | Avoid | Prefer |
|---|---|---|
| Positioning | “The app has shared lists and checkboxes.” | “A shared shopping list helps people in the same household see what’s still needed so they don’t buy the same item twice.” |
| Product principle | “Move checked items to a History tab.” | “Keep the shopping list short without losing the record of what people bought.” |
| Glossary | “A completed item is done.” | “*Bought* means someone purchased it. *Removed* means the household no longer needs it. Only bought items belong in purchase history.” |
| Engineering preference | “Put all list actions in `ListController`.” | “Use the same purchase rule for a single tap and for ‘Mark all as bought’ so both update history the same way.” |
| Agent entry point | “Before every change, check off an item on one phone and inspect the other.” | “Use `GLOSSARY.md` for domain terms and `VERIFICATION.md` to choose checks for a change.” |
| Review | “Check that the list syncs correctly.” | “Look for ways a change to the shopping list could create a false purchase or erase a real one.” |
| Verification | “Assert that tapping the checkbox calls `save`.” | “Mark an item as bought on one phone. On the other, verify it’s gone from the list and appears once in purchase history.” |

**Match the scope to the reader.** Keep project-wide decisions and pointers in the agent entry point. The two-phone scenario belongs with the checks for shared lists.

**Keep the decision, not just the example.** A redesign might replace the History tab with a search box. Shoppers should still be able to find yesterday’s purchases.

**Don't turn a temporary limit into policy.** “Only two shoppers in the pilot” doesn't mean “Never let a third person join a list.” Keep the limit with the pilot.

## What belongs in REVIEW.md?

Start with the product and the consequences of failure. What would a skilled reviewer new to this project be likely to overlook? Use the project's contracts and agreed decisions to establish what should happen. For what happens today, trace the relevant code and tests. Prefer that evidence over documentation, which can lag behind. Don't infer policy from the current implementation.

**Be specific about the risk, not the scenario.** Name the class of mistakes to look for. Let the reviewer choose how to investigate it in the change at hand.

Compare these examples for a collaborative document editor. People can belong to several organizations with different permissions in each. They can keep editing offline and sync their changes when they reconnect.

| Avoid | Prefer |
|---|---|
| “Never query more than one organization.” | “Check that permissions to read or edit documents in one organization don't grant the same rights in another.” |
| “Clear the search cache when switching organizations.” | “Look for ways document content or metadata could leak across organizations.” |
| “Retry pending edits when the WebSocket reconnects.” | “Look for ways concurrent edits or interruptions could silently lose or duplicate work.” |
| “Make sure the editor is consistent.” | “Check that collaborators see the same document once their edits have synced.” |
| “Check that queries are efficient.” | “Watch for work that grows disproportionately with document size or the number of collaborators.” |

Before keeping a point, try it against a different implementation. Would it still matter after a rewrite? Could it reveal more than one defect? Would it discourage a legitimate change, such as an authorized view across organizations?

Write a short list, one bullet per distinct risk. Combine overlapping points. Leave out the comparison table, severity labels, general review advice and lists of current bugs. Put repeatable test scenarios in the verification guide.

## What belongs in VERIFICATION.md?

Use `vv-verification` if available to design the project's verification strategy and write `VERIFICATION.md` or its existing equivalent. Otherwise, document how to design tests, run existing checks and interpret their results.

## Architecture and design

Prefer **no new architecture file**. Only propose a short boundary note if a durable, agreed
decision is repeatedly hard to infer and has no maintained home. State who owns the decision,
allowed dependency direction, why the boundary exists and what change should trigger a revisit.
Link to enforcement or a decision record. No classes, functions, file maps, current call chains,
roadmaps or lists of services to synchronize. If a reader can regenerate it from code, omit it.

### Design decisions

For UI projects, trace a representative change from the entry points used by
contributors and automated tasks. Can each find the same decisions without a
particular skill installed? Start with package guidance, then project defaults.
Use `vv-ui-design-principles` for discovery if available. Otherwise follow the
project's UX rules, component definitions and shipped examples.

For example, consider adding an action to a list item. Find what determines
whether it deserves space on every row, which component variant fits and how to
see it in a populated list. If the path breaks, propose a fix where it broke:

- **Judgment:** put the agreed trade-off and a legitimate exception with the
  product or interaction guidance. Leave the choice to review when it depends
  on how people use the feature.
- **Reuse:** point from the component to an example showing when to choose each
  variant. Prefer an existing definition over copying values into `DESIGN.md`.
- **Prevention:** if callers repeatedly override a size that the row owns,
  consider letting the row select the variant. Propose a check only if it can
  reject the mistake while allowing other layouts to use different sizes.
- **Verification:** find a reproducible screen state and the comparison that
  would reveal a mismatch. A preview in isolation may miss clipping in the list.

Base proposals on shipped behavior and confirmed decisions. Don't turn an
accidental override into policy. Get approval before changing guidance or enforcement.
