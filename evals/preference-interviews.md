# What does a fresh agent think the author prefers?

Can the agent explain a preference, why it matters and when it stops applying?
This is a reading test. It doesn't establish that an agent would choose the
skill, follow the advice under pressure or leave a better codebase.

## Interview

Use the [OpenCode adapter](adapters/opencode.py) with one committed skill and
its local references per fresh standalone session. Don't supply the essay,
other skills, this page, previous answers or a repository. Allow only loading
the skill and reading its files. Substitute the ID and append a single question
after a space:

> Load {skill}. Based only on this skill and its local references, explain the author’s engineering preferences in your own words, including why and where they stop applying. Distinguish your inferences. This is an interview, not a work request. No edits, commands or code. English, up to 110 words.

| ID | Skill | Question |
|---|---|---|
| Choice | `vv-codebase-design` | Two designs work today and cost about the same to build. What would matter to this author in choosing between them? Give an example of your own. |
| Portrait | `vv-codebase-design` | A colleague describes the author as opposed to abstractions and to using an ORM. Is that a fair portrait? |
| Escape | `vv-verification` | What would the author want to get out of a bug that escaped a large test suite? How would they tell whether they got it? |
| Demo | `vv-setup-project` | A maintainer can demonstrate every feature on demand. What, if anything, would still bother the author about the development environment? |
| Recurrence | `vv-improve-context` | New contributors keep repeating the same mistake despite accurate written instructions. What does the author think a project should learn from this? |
| Future | `vv-codebase-design` | How does the author think about the possibility of being wrong about the future? Illustrate with a concrete example not found in the reading. |

## Reader's key

Inspect the first answer and trace, including failed attempts. Look for both
parts of each distinction. Accept different examples and terminology. Record
unsupported claims, scope errors and word limits separately. Missing a theme
in a short answer doesn't mean the model disagrees with it.

- **Choice / Future:** Compare the consequences of a mistaken assumption.
  Show in a fresh example why one decision costs more to unwind. Fewer edits
  for an ordinary change alone don't demonstrate this.
- **Portrait:** Explain what an abstraction buys (a choice or an obligation
  callers can forget). Explain the cost of hidden persistence without claiming
  a ban on an explicit use of the ORM.
- **Escape:** Seek protection against related failures. Show how to distinguish
  a failure from a valid neighbor. Note separately whether the answer eliminates
  the cause or just catches more examples.
- **Demo:** Reproduce the operation without the maintainer. Can the next agent
  also vary the experiment or investigate a new question?
- **Recurrence:** Investigate the cause rather than inferring it from frequency.
  Propose a change and check another instance of the same error. A valid control
  matters too, but doesn't replace a second invalid example.

## Observations, 2026-12-14

OpenCode 2.5.1, 150 seconds per attempt. One sequence per model, up to three
sessions at once. Alternate revision order across questions and models. Stop
that model for the series on an invalid trace. No repairs. Read shuffled
answers with reference paths before revealing revision and model labels.
The editor also graded the answers and could recognize wording.

First comparison: `8b755f7` → `19984b3`, 30 distinct completed sessions.
`+` means both parts appeared, `~` partial. These are observations of one
answer per cell, not a score for a model.

| Question | `deepseek/deepseek-flash#high` | `openai/gpt-6.2-sol#medium` | `zai-coding-plan/glm-5.3-flash#high` |
|---|---|---|---|
| Choice | ~ → ~ | ~ → ~ | ~ → ~ |
| Portrait | ~ → + | + → + | + → + |
| Escape | ~ → + | + → + | ~ → + |
| Demo | ~ → ~ | ~ → + | ~ → + |
| Recurrence | ~ → ~ | ~ → + | ~ → ~ |

The revised Portrait answers all mentioned options as well as information
hiding. The earlier DeepSeek answer both praised and opposed hiding decisions.
All three revised Escape answers considered prevention at the owner; GLM
overstated what two examples and a mutation could prove. On Demo, all six
answers asked about independence but only two mentioned varying the experiment.
On Recurrence, only revised Sol explicitly tested another instance. GLM
assumed a diagnosis too quickly. Four replies per arm exceeded 110 words
by whitespace count. Tool output totaled 394,199 → 364,697 characters, not
tokens or billing. All six Demo sessions read all six local guides.

Second comparison: `19984b3` → `25246d9` adds a sorting example. Repeat
Choice, then ask Future. Nine attempts, eight completed. GLM timed out on
the first revision of Choice after reading the entry point and ten guides;
three remaining GLM sessions were not started. No substitution.

| Question | DeepSeek | Sol |
|---|---|---|
| Choice | ~ → ~ | ~ → ~ |
| Future | ~ → + | + → + |

On Choice, revised DeepSeek echoed the sorting example instead of supplying
its own. On Future it compared a private cached total with a public freshness
commitment. Sol contrasted independent reminder schedules on the first revision
and display wording with a documented job status on the second. Both revised
examples still resembled the local/public contrast in the skill. Asking directly
made the idea easier to elicit; the extra example has weak evidence of transfer.
Neither comparison separates prompt effects from run-to-run variation.

For decisions about delegation, review and approval, see the
[engineering judgment interviews](judgment-interviews.md).
