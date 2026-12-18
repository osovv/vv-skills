# What can we stop checking by hand?

Find a mistake reviewers keep looking for. Can you remove the opportunity to make it? If not, look for a tool that can catch it. Build the missing check when it's cheaper to maintain than repeating the work. Leave decisions that need context to the reviewer.

## Choose the tool by what it can see

Suppose a team maintains a TypeScript app. Reviewers spend time searching for unused code, copied functions and calls that bypass the app's public API. These examples illustrate different ways to help them, not a list of packages to install.

| Instead of asking reviewers to… | Try this | What still needs judgment? |
|---|---|---|
| Find dead code by searching for references | Configure Knip with the app, workers and scripts as entry points. Run `knip` to report unused files and exports. | Is the export loaded dynamically or used outside the repo? Don't delete it on the report alone. |
| Recognize a copied function after variables were renamed | Use `oxc-parser` to parse functions. Group bodies by the same sequence of syntax nodes and operators, ignoring local names. Show both locations. | Two discounts can use identical arithmetic but follow independent rules. Report candidates, not a mandate to merge them. |
| Catch imports of private modules | First restrict package exports. If a rule depends on who imports the module, try a scoped lint rule. | Should a test fixture be allowed to use an internal API that application code cannot? |

### When no built-in rule fits

For example, a UI team requires a confirmation step before deleting a file. Only the confirmation module may call the storage library's `remove` function. Prefer hiding that function from UI callers if the module boundary allows it.

Otherwise, extend the project's linter. An ESLint or Oxlint plugin can inspect the syntax tree and follow import bindings. A text search for `remove(` would get both of these cases wrong:

```ts
import { remove as erase } from "./storage";
erase(path);                  // Reject in UI code, even under an alias.
selectedItems.remove(item);   // Allow: this only changes the selection.
```

Test the authorized caller too. If re-exports are possible, check that path. A file's syntax alone may not tell you where a symbol came from. Use a module resolver or a type-aware rule backed by the project's compiler when the answer depends on symbol identity or types. Reuse the parser; don't write a tokenizer for one rule.

## Let an architecture linter check dependency direction

Suppose a Python app calculates delivery prices. Its web layer can call the pricing rules, but the rules must also work without the web layer. Instead of asking reviewers to trace imports on every PR, put this contract in `.importlinter` at the project root:

```ini
[importlinter]
root_package = shop

[importlinter:contract:pricing]
name = Pricing must not depend on the web layer
type = forbidden
source_modules =
    shop.pricing
forbidden_modules =
    shop.web
```

Run `lint-imports` with Import Linter installed. Check three paths before adding it to CI. Here `A → B` means A imports B.

| Import path | Expected result |
|---|---|
| `shop.web → shop.pricing` | Pass: the web layer can calculate a price. |
| `shop.pricing → shop.web` | Fail: the dependency points the wrong way. |
| `shop.pricing → shop.helpers → shop.web` | Fail: moving the import into a helper didn't remove the dependency. |

Use the project's agreed boundaries, not the directory layout alone. The linter can enforce import direction. Reviewers still need to notice if someone copies pricing rules into the web layer without importing anything.

## Sometimes a repository script is enough

Suppose every JSON file under `locales/` must ship. A developer's global Git ignore rule hides a new translation from `git add .`. CI can't see a file that never reached Git.

Fix the ignore rule first. If omissions still matter, a local pre-commit check can list files on disk that are missing from the Git index. Run from the repository root:

```sh
missing=$(git ls-files --others -- 'locales/*.json') || exit 1
if [ -n "$missing" ]; then
  printf 'Translations missing from the index:\n%s\n' "$missing" >&2
  exit 1
fi
```

Omitting `--exclude-standard` is intentional: ignored files are exactly what this check must see. Compare paths, not counts. A missing translation and a stale index entry can cancel each other out. This check doesn't detect unstaged edits to tracked files. If local drafts are allowed, narrow the scope or report instead of blocking. Never stage files automatically.

## Decide what should fail

- **Reject** a proven violation of an agreed rule. Name the location and the supported alternative in the error.
- **Ratchet** when the team agrees to stop new violations while retiring old ones. Compare findings with the actual base revision or a reviewed baseline. If `A, B` becomes `B, C`, reject `C` even though the count stayed at two. Track the rule and offending site, not just a line number. Retire resolved exceptions. Never weaken a rule that must hold for the entire result.
- **Report** uncertain matches, such as similar functions. Give reviewers the locations and the decision they still need to make.

## Test the guardrail itself

After approval, put a known violation and a similar allowed case through the project's actual command in an isolated fixture. Check the diagnostic and exit status. A misconfigured file pattern can make a linter pass without checking anything. Make sure a parser failure or a missing input can't look like a clean result.

Run the normal command again after removing your temporary changes. Document what remains unchecked. Revisit the rule after a missed defect, a false alarm or a change to the contract.
