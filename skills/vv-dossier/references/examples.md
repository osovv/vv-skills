# What belongs in the foreground?

Illustrative cases, not a report format. Adapt the emphasis to the decision.

## A save button and a storage change

Evidence: matching captures show a new **Save** button. The response was `202`. Reloading
the page brought back the old name. The component tests passed.

> **The new name doesn't survive reload in the staging check.** The form showed “Saved”
> after `202`, but reopening the record showed the original name. Component tests passed.
> We haven't established whether the write failed or the read returned old data.

Place the captures and the reload observation together. A screenshot of the success message
alone would tell the opposite story. Don't assign a backend cause from this evidence.

## A release assembled by several teams

Suppose PR 1 adds CSV export, PR 2 enables it for everyone and PR 3 rolls back only the
flag. A current deployed-build check succeeds for staff and returns `403` for a customer.
The release manager still needs to approve a wider rollout.

> **CSV export is live for staff only.** In the release check, staff downloaded a CSV;
> the customer request returned `403`. The general rollout was reverted. The release manager
> still needs to decide whether to re-enable it.

Link the final flag change and the two observations. Omit the play-by-play. Without that
deployed-build check, report the flag change in source, not a claim about live access.

## A missed baseline

The only surviving timing is a 420 ms median from 30 runs on the candidate. A teammate
remembers the previous build taking “about a second”.

> **Current median: 420 ms over 30 runs.** There's no comparable baseline. To measure
> improvement, repeat this workload on both builds in the same environment.

Don't draw a two-bar chart from memory. If the reader asked for a performance decision,
keep the missing comparison in the summary, even in a one-line tracker update.
