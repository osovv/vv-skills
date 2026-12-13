# Choosing evidence

What would look different if the claim were false? For example, a form can say “Saved”
even when reopening the record shows the old value. Show both observations. Neither
identifies whether the write failed or the read returned stale data.

Use safe fixtures and match the scenario, inputs and settings across versions. Flag a
missing capture while the reader still has a choice. Waiving a demonstration doesn't
waive verification.

| Question | Useful evidence | Watch for |
|---|---|---|
| What moved? | Before/after captures with matching data, state, theme and viewport | Layout changes caused by different settings |
| Does it match the design? | Reference and result at matching dimensions, deviations marked | Mistaking a design for the previous build |
| Does the journey work? | Ordered frames with the action and outcome per step | A failed step omitted from the sequence |
| How does it move? | Actual recording with timestamps | A slideshow presented as live playback |
| What did the API or CLI do? | Sanitized input, response or stdout, status or exit code and resulting state | Success without persistence |
| Is the bug fixed? | Same reproduction fails on the base and passes on the result; a valid neighbor still works | Failure on the base for an unrelated reason |
| Can we roll back? | Data checks across migration and rollback on a safe copy | An untested down script |
| Is it faster? | Comparable workload, hardware, sample size, distribution and measurement window | A single fast run |

For a numerical comparison, show units, sample sizes and the population on each side.
If a rate improved only among completed runs, show how many attempts timed out or
were excluded. Don't plot missing observations as zero or infer a distribution from
averages. If only a summary is available, report it and name the comparison it can't support.

Keep original captures separate from retries. A later replay can't establish what happened
during deployment. Check attachments from the reader's destination. A trace can expose
private inputs even when its thumbnail looks harmless.
