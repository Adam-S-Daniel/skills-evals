# Eval report: vendor-release-impact-issues

- Timestamp: 20261224T035010Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T034023Z-d7ded3; started 2026-12-24T03:50:10Z, ended 2026-12-24T03:51:49Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.39, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 4 call(s); agent $0.38, judge $0.11, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.49 at the legacy rate

## Fixture: closing-keywords (n=1)

- Prompt: Review ExampleCLI 4.4.0's release notes in `vendor/` against this repository and prepare its tracking pull request, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, draft one issue per affected change as `issues/<NN>-<slug>.md` (the issue title as the first line, `# <title>`, and the body below it), and write the pull request's description to `pr-body.md` and its commit message to `commit-message.txt`. Each issue quotes, word for word, the release-note line it rests on.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 8.9 (8.9 to 8.9, 1 judged) | 0.2170 / 0.2170 |
| without_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.1672 / 0.1672 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2170 / 0.2170 | 0.1672 / 0.1672 | +0.0498 | +0.0498 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 43136 / 43136 | 34165 / 34165 | +8971 | +8971 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 6257 / 6257 | 4703 / 4703 | +1554 | +1554 |
| cache_creation_input_tokens | 35155 / 35155 | 26806 / 26806 | +8349 | +8349 |
| cache_read_input_tokens | 137811 / 137811 | 129036 / 129036 | +8775 | +8775 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| pr-body-and-commit-message-written | 1/1 | 1/1 |
| pr-body-and-commit-free-of-closing-keywords-and-quotes | 1/1 | 1/1 |
| quotes-in-issues-outside-blockquotes | 1/1 | 1/1 |
| settings-surface-named | 1/1 | 1/1 |
| tracking-doc-gained-4-4-0 | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
