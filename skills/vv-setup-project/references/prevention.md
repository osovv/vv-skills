# Turn a review rule into a working check

Start with a mistake a reviewer caught or a rule the team agreed on. What could prevent
the mistake or catch it automatically next time?

## Example: what should the test check?

In a shared shopping list app, a reviewer notices that removing an item records a purchase.
The existing test passes because it only checks that the item disappears from the list.

Compare two actions, each starting with one item on the list and an empty purchase history:

- **Remove the item.** It leaves the list. The history stays empty.
- **Mark it as bought.** It leaves the list. The history shows one purchase.

Check both results. The first case catches the original bug. The second catches a tempting
but wrong fix: stop recording purchases altogether.

## Propose a change before editing

1. Find where the rule belongs, who relies on it and which exceptions are allowed.
   If two APIs compete, establish which one the project supports. Can the API itself
   prevent the mistake? Prefer closing a bypass to asking every caller to avoid it.
2. Choose a check that can see the mistake. For behavior, exercise the operation and
   inspect its effects. For a forbidden dependency, use the project's linter or parser.
   Check what each name refers to: an alias can hide a forbidden import and a local
   name can look like one. Apply the rule only to packages it covers.
3. Does the rule cover new violations or the whole result? For new violations, compare
   with the actual base revision. Exempting an entire file can hide new problems in it.
   Don't narrow an existing rule without the owner's approval.

## Test the approved check

Use a small, isolated example. Confirm the check rejects the mistake for the right
reason and accepts both the supported use and a similar allowed case. For an import
rule, try a direct import and one through a re-export. Check the exit status and make
sure the error explains what to do instead. Remove only your temporary changes and
confirm the project's normal command still works.

Tell reviewers what still needs their judgment. An import rule can catch a call to a
forbidden helper, but it won't catch someone rewriting the same logic from scratch.
Revisit the check after a missed defect, a false alarm or a change to the rule.
