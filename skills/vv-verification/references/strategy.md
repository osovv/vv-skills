# Where to test a guarantee

Start with a consumer and a failure they would notice. Find the smallest **stable**
boundary that can exhibit the failure with realistic inputs. Count setup, diagnosis
and future rewrites as costs, not just milliseconds per run.

## Testing Trophy: where to invest

For applications, spend most test design effort on behavior across real components.
The trophy describes a preference, not a ratio of files, cases or runtime.

- **Static checks first.** Can a type, schema or lint rule rule out the mistake?
  Try a rejected example and a legal neighbor. Don't write runtime tests for every
  impossible combination. Test the point where unchecked external data enters.
- **Integration by default.** Drive the supported interface a consumer uses. Run
  the real code on both sides of the interaction at risk, including storage when
  persistence matters. Control external systems at their edges. If the risk is
  compatibility with a real provider, a simulator alone can't settle it.
- **Don't mirror private structure.** Test an algorithm directly when it has a
  contract of its own and direct cases give better coverage, feedback or diagnosis.
  Don't isolate every helper for a coverage target. The next agent may copy that
  pattern while the connections between the parts go untested.
- **End to end selectively.** Keep critical journeys whose failures require real
  rendering, wiring or deployment. Don't use a browser to enumerate calculation
  cases. Conversely, an API response can't show that a user can finish a task.

Contract describes **what** you check; integration describes **what runs together**.
One test can do both. Properties, examples and replayed failures work at any level.

Consider two calculations with the same arithmetic:

- A private conversion helper inside an export operation has no independent
  contract. Exercise the export and inspect the resulting document. A rewrite
  that inlines the conversion should need no test changes.
- A public numeric library specifies rounding for both signs, exact ties and
  precision limits. If exercising that input space through document exports is
  impractical, check the properties directly against the published rule. Keep
  a representative export that would fail if it selected the wrong rounding mode.

The distinction is the obligation and the cost of reaching the cases, not whether
the function is pure. Don't turn this preference into a purge of existing tests.

## Fractal testing: a working system at each scale

The [Testing Trophy](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications)
guides investment. [Fractal testing](https://habr.com/ru/articles/510824/)
(Dmitry Karlovsky, 2020, Russian) guides composition. Both links are optional.
We keep full-system tests for risks a smaller setup cannot expose.

Start at a capability, not a file. Its component includes the entry point **and
the real code behind it**. Give it a controlled environment, not a mock of each
step. A job that calls a parser should run the parser. A job that writes a
transaction may need a real database. Control the clock, inputs and external
services where needed. A simulated provider doesn't prove compatibility.

At each scale ask: what does this component promise that its children don't?
If there is no distinct promise, skip the extra suite. If the child is private,
exercise its behavior through the enclosing interface. Don't manufacture public
boundaries to fit a diagram. Check that the lower tests really cover a case
before relying on them. If a parent exposes a missed rule, reproduce it at
the smallest stable boundary that owns it. Keep the composition check too.

Compare what can go wrong at three levels when a text editor opens a file. The user chooses how to decode the text, such as UTF-8. The editor passes that choice to the import command, which uses a public decoder library.

| Boundary | Distinct obligation | Cases worth keeping |
|---|---|---|
| Decoder library | Interpret supported encodings and reject malformed input | Exercise the encoding matrix here |
| Import command | Use the selected encoding and preserve the original on failure | A non-default encoding that changes the text, and a rejected import |
| Editor | Let a user select the encoding and see the imported text | One journey through the actual picker and rendered document |

If the picker maps two labels to the same value, exercise both choices there.
That variation tests a new failure, even though the library already accepts both
encodings. If the decoder is just an implementation detail, move the relevant
matrix to the import command instead of testing both.

The same import scenario can run against memory or a real file system when the
contract stays the same. Vary the environment, not the expected behavior. State
what each run can establish: an in-memory run says nothing about file permissions.
Share setup where useful; don't build a universal driver to force reuse.

For UI actions prefer roles and labels or stable semantic test IDs across locales.
Avoid DOM positions, styling classes and structural XPath. If wording or accessible
naming is itself required, assert it: finding a test ID doesn't establish either.

If each component needs the entire application to boot, measure startup and
reset time. Look for eager initialization or hidden global state. Propose a
smaller start path before mocking the product apart. When feasible run affected
dependencies before their consumers to help localize failures. The first failure
is a lead, not proof of cause. Keep required gates.

## When examples leave a gap

| Remaining question | Add evidence at the source of uncertainty |
|---|---|
| Does a relation survive many inputs? | Generate varied inputs and check an independent property |
| Can any permitted order break an invariant? | Analyze reachable states and check model assumptions against the real boundary |
| Will existing data survive an upgrade? | Rehearse on an approved representative copy and reconcile before and after |
| Does the artifact run here? | Smoke-test the built artifact in that environment |
| Can a user actually complete the task? | Exercise the running product with the project's driver or by hand |
| Does performance meet a bound? | Measure the specified workload, environment and variance |
| Is probabilistic output acceptable? | Use a calibrated rubric and held-out examples |

## CI placement

Keep required gates. Aim to run static checks and deterministic integration
scenarios on every change. Measure setup and isolation before moving slow checks
out of the feedback loop. Reserve expensive rehearsals, live compatibility probes
and large searches for the appropriate merge, scheduled or release run. Say which
risks remain open until then. A scheduled report isn't a merge gate.

If local conventions differ, protect the next changed behavior within those
constraints. Propose a migration around one costly or fragile scenario before
reorganizing a suite. Don't add a second suite just to match the trophy.
