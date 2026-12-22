# Worker handoff

Dispatch one dependency-ready task to one implementation worker by default. Assume a
fresh context. Supply the working directory, pinned starting state and:

- Task ID, component, outcome and full contract, preserving fenced code.
- Dependencies, affected consumers and a diagnostic scenario for the property at risk.
- Every criterion, applicable invariant and required check. Ask for the observed result
  against each criterion.
- Allowed files, restrictions and exclusions, including unrelated changes to preserve.
- Report the outcome, changed files, evidence and unresolved concerns. If you cannot
  proceed, name the missing context, obstacle or decision needed and stop.
- Challenge a faulty premise in the assignment. Show the caller or counterexample,
  suggest a local alternative and flag any decision outside the worker's authority.

Let the worker finish its local edit, test and fix cycle. Inspect the actual changes and
evidence even when the worker reports success. Classify concerns against the contract
regardless of the report format. An observation alone doesn't justify another pass.
