---
name: vv-review
description: Review code changes for defects or compliance with a spec. Report findings and stop before fixes.
---

<scope>
Review only. Do not edit files or delegate fixes. Use independent reviewers when required or requested and available. Otherwise, when permitted, review directly and label the result as in-session, not independent. Never substitute self-review for a required independent review.

Pin the review scope yourself — a commit, a diff, or named files — pass it in every reviewer packet, and review only that scope. If the covered files change during the review, say so explicitly instead of reviewing a moving tree.
</scope>

<workflow>
1. Treat this request as a review-only request: reviewer agents are read-only and never edit reviewed files.
2. Decide what kind of review is needed:
   - Spec review: map each requirement to implementation and evidence. Flag gaps, contradictions and unauthorized scope.
   - Code review: trace affected callers and error paths. Look for regressions, security issues and missing tests using concrete counterexamples.
   - Both: when the request calls for comprehensive review.
3. For each pass, specify scope, checks, report format and any prior findings. For independent review, give this packet to a separate read-only reviewer using the host's supported mechanism.
4. Collect each result. A negative verdict is a completed review, not authority to fix. Report unavailable reviewers or missing context as incomplete.
5. Present the collected findings in one report and stop.
</workflow>

<rules>
- Findings are the FINAL output. Do NOT proceed to fixes without explicit user confirmation.
- When the request is a re-review after a fix, scope the reviewer packets to a scoped re-review: verify the prior findings against the fix and the fix's material effects — including directly affected consumers where necessary — rather than re-reviewing an entire unchanged change from scratch. Take the prior findings from the request; if it carries none, ask for them or run an initial review. Cosmetic preferences and unrelated optional improvements do not renew the correction loop.
- Present findings honestly: "no findings" means no defect was discovered within the reviewed scope, not a guarantee of correctness. Note material verification gaps and what the review could not establish; do not turn an empty findings list into a completion or correctness claim.
- A missing, cancelled, or failed review is reported as not completed — never as passed and never folded into a pass.
</rules>

<artifact>
Finding format:
`[Severity] path:line (symbol/scope) — what is wrong, why it matters, and the expected fix direction`

Severities:
- Critical: bug, crash, data loss, security issue.
- Important: missing feature, wrong behavior, spec violation.
- Minor: style, clarity, improvement suggestion.
</artifact>

<done>
Every required reviewer reported (or every non-reporting reviewer is explicitly named as not completed), the findings report is presented, and no files were edited. Stop before any fix.
</done>
