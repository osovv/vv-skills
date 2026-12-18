# What can we stop checking by hand?

Find a mistake reviewers keep looking for. Can you remove the opportunity to make it? If not, look for a tool that can catch it. Build the missing check when it's cheaper to maintain than repeating the work. Leave decisions that need context to the reviewer.

## Look for work a tool can do

Start with the project's toolchain. If no existing rule fits, consider a small plugin, analyzer or script. Here are examples, not required dependencies:

- **Dead code:** Use a tool like Knip to flag unused files and exports. Check for dynamic or external callers before deleting anything.
- **Structural clones:** Use an existing structural clone detector or build a small one with a parser like `oxc-parser`. Let reviewers decide whether the matches should share an implementation.
- **Library wrappers:** Suppose `trackEvent()` checks the user's consent before sending analytics. Use ESLint’s `no-restricted-imports` to allow only the wrapper module to import `track` from the SDK. Point callers to `trackEvent()` in the error message.
- **Custom lint rules:** Extend the project's linter when a rule depends on code structure. Use a type-aware check when two methods share a name but only one belongs to the restricted API.
- **Small scripts:** If a few lines of code can check a project rule, write a script instead of building a plugin. For example, compare each translation file with the default language and list missing keys by file.
- **Missing files:** If Git ignores required translations, fix the ignore rule. A local pre-commit check can catch files missing from the index that remote CI will never see.

## Example: enforce dependency direction

Suppose an online store uses Python. Its web layer can depend on pricing, but not the other way around. An architecture linter like Import Linter can check this on every PR. Here `A → B` means A imports B.

- `web → pricing` passes.
- `pricing → web` fails.
- `pricing → helpers → web` also fails. The helper hides the dependency but doesn't remove it.

Reviewers can now focus on what the import graph can't show, such as pricing logic copied into the web layer.

## Decide what should fail

- **Reject** a proven violation of an agreed rule. Name the location and the supported alternative in the error.
- **Ratchet** when the team allows existing violations but forbids new ones. Compare findings against the base revision or an approved baseline. If `A, B` becomes `B, C`, reject `C` even though the count stayed at two. Never relax a rule that must hold for the entire result.
- **Report** uncertain matches, such as similar functions. Give reviewers the locations and the decision they still need to make.

## Test the guardrail itself

After approval, run the project's actual command on a known violation and a similar allowed case in an isolated fixture. Check the diagnostic and exit status. A linter that scanned no files or failed to parse them must not look like a clean run. Remove your temporary changes and rerun the normal check.
