# Establish an authorized path to runtime evidence

Start with a decision: did the intended build reach this environment, which component
failed, or did a change affect users? Identify the supported route for that question.
An installed CLI, an authenticated session and permission to inspect a particular
resource are different facts.

## Establish the boundary first

For each relevant environment check the intended account, scope, region or instance,
permitted operations and data handling rules. Use project guidance and tools already
made available. Don't inspect private configuration, request secrets or assume access
to a shared environment. Even a read may disclose sensitive data or incur cost.
No setup request implicitly permits deployments, alert changes, grants or data writes.

If only an operator can perform a step, give them a bounded question or approved
read-only procedure and ask for the minimum sanitized result. Keep operator-supplied
evidence distinct from direct observations. If access is missing, record the gap;
don't improvise another access path.

## Match the signal to the question

| Question | What to establish |
|---|---|
| What is running? | Follow the source revision through CI and the built artifact to the active replicas and traffic routing. A successful rollout job can coexist with mixed versions. |
| What happened to one operation? | Scope logs and traces by service, time and correlation marker. Follow asynchronous boundaries. Check sampling, retention, truncation and ingestion delay before interpreting silence. |
| Did behavior change at scale? | Check metric emission, units, labels, aggregation and a comparable baseline. Confirm dashboard filters and the denominator, not only the chart title. |
| Why didn't an alert fire? | Inspect the actual rule, evaluation window, missing-data behavior and notification state. No notification doesn't establish health. |

Prefer existing dashboards, query helpers and runbooks to new integrations. For a
recurring operation record how to select the target, bound the query, identify partial
results and interpret the output. Keep credentials, raw records and sensitive links
out of shared artifacts.

Validate the path against a known permitted observation in the intended environment.
Can the agent distinguish a known event from an empty result, wrong target or refused
request? If only a local substitute was exercised, name it and leave remote access
unverified. Don't induce a live fault to demonstrate an alert.
