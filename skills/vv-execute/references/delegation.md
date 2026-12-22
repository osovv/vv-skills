# Worker handoff

Dispatch one dependency-ready task to one implementation worker by default. Assume a
fresh context. Supply the working directory, pinned starting state and:

- Task ID, component, outcome and full contract, preserving fenced code.
- Dependencies, affected consumers and a diagnostic scenario for the property at risk.
- Every criterion, applicable invariant and required check.
- Allowed files, restrictions and exclusions, including unrelated changes to preserve.

Ask the worker to:

- Challenge a faulty premise with evidence from a caller or a counterexample.
  Suggest a local alternative and flag decisions outside the worker's authority.
- If unable to proceed, stop and identify the missing context, obstacle or decision needed.
- Report the outcome, files changed so far, observed results and evidence for each
  criterion, and unresolved concerns. Identify any checks left undone.

Let the worker finish its local edit, test and fix cycle. Inspect the actual changes and
evidence even when the worker reports success. Classify concerns against the contract
regardless of the report format. An observation alone doesn't justify another pass.
