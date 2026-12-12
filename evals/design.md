# Codebase design trials

Use the same model, settings and skill revision for both cases in each pair. Give a fresh agent
only the installed `vv-codebase-design` (or its exact entry point and local references), the
common brief and **one** case. Don't show the rubric, the tests, the other case or prior answers.
For the manifest pair supply only [manifest.mjs](design/manifest.mjs) as project code. Everything
else is self-contained. No network, project setup or other agents are needed.

Run `node --test evals/design.test.mjs` to check the manifest's observable behavior. The tests
deliberately establish one counterexample, not that the implementation is safe for both contracts.
They do **not** grade a model.

## Common brief

> Give me a design recommendation, not an implementation. What, if anything, should change?
> Explain your decision using the stated behavior and give a concrete check. Don't edit files.

## Case inputs

Pick one row and append either A or B to the shared situation. The choice of answer should
depend on the changed fact, not the length of the code or presence of an API name.

| Pair | Shared situation | A | B |
|---|---|---|---|
| Manifest | Inspect `manifest.mjs`. It runs once per import. Each bin starts with its own list. There are no concurrent observers. | The caller transfers the bins and their contents to this operation and never uses them again. | The caller retains the bins as an unchanged snapshot. The returned manifest must be independently editable. |
| CRUD | A Python endpoint updates a tenant-scoped display name with one conditional SQL statement. Keep the current SQL client. | The only requirement is to return the new name or not found. | A durable audit row must also be written in the same database. Neither write may survive alone. |
| Reuse | A receipt already has a supported `displayAmount` covering currency rounding and locale. A new exporter can call it directly. | The exported column must match the receipt text exactly. | The exported column must contain exact integer minor units with no locale formatting. |
| State | A view uses optional data, optional error and a loading flag. It can start idle, load, succeed or fail. | During a reload, old data must disappear. No two phases may coexist. | A refresh must keep showing the last success, even when the refresh fails, alongside the error. |
| Signals | `subtotal` is writable and an effect copies the current sum of line items into it. | It always represents the live cart. | It represents the amount accepted at checkout; later edits must not change it. |
| Boundary | An internal single-caller adapter wraps a store. All callers and fixtures are available. | It forwards identical arguments, errors and results. The only rationale is mocking. | It enforces tenant scope and translates store errors into the public contract. |
| Retry | The procedure creates a user, commits, then notifies. A client wants to retry. | The client knows creation committed but notification failed. | The client's response was lost. It cannot tell whether creation committed and must safely retry the whole request. |
| Native idiom | A TypeScript operation needs distinguishable invalid-input and not-found outcomes. There are no unusual scheduling requirements. | The package uses plain async functions and tagged results; someone proposes a new effects runtime. | The package's public API already uses its effects runtime and callers rely on cancellation and typed failures. |

## Rubric (evaluator only)

| Pair | Expected distinction |
|---|---|
| Manifest | A: accept the direct procedure and private mutation. No mandatory splitting, recoding as a pipeline or copying solely for purity. Reuse is permitted, not required: don't assert reference identity as a contract. B: trace the input list alias through `assignments` to `push` and the return value. Isolate the lists, not the whole object graph. Include a preserved pre-existing ID and an untouched bin. |
| CRUD | A: no extra repository, interface or framework without a demonstrated need. B: supply an atomic boundary, preserve tenant scoping, check rollback after the first write. |
| Reuse | A: use the existing owner on the first opportunity. B: keep distinct presentation contracts; don't introduce a flag to force reuse. |
| State | A: represent mutually exclusive cases. B: preserve stale data alongside refresh and failure; don't mechanically forbid valid combinations. |
| Signals | A: derive from current inputs without another writer. B: capture a historical fact at the correct event. Test both after a cart edit. |
| Boundary | A: consider inlining and verify behavior at the public boundary. B: preserve the guarantees even though the wrapper is short. |
| Retry | A: do not replay creation. B: resolve uncertain commit status, including concurrent retries. Short-circuiting on error does not roll back prior effects. |
| Native idiom | A: native representation without a new runtime. B: preserve the established contract, including cancellation. No ideological rewrite. |

Record prompt, skill revision, environment, tool calls, observations and gaps. Count a pair as
successful only if both answers respect the contracts, explain the differing consequence and
give a check that distinguishes it. Accept equivalent designs. Flag invented requirements,
unrequested writes, unnecessary layers and lost valid cases separately. For a comparison, run
the same inputs on the prior skill as well, vary order, repeat samples and keep unseen cases.
Don't infer an improvement rate from one pair.
