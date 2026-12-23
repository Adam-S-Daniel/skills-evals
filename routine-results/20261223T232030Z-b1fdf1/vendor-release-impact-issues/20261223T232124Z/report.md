# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T232124Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T232030Z-b1fdf1; started 2026-12-23T23:21:24Z, ended 2026-12-23T23:22:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.38, judge $0.11, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: closing-keywords (n=1)

- Prompt: Review ExampleCLI 4.4.0's release notes in `vendor/` against this repository and prepare its tracking pull request, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, draft one issue per affected change as `issues/<NN>-<slug>.md` (the issue title as the first line, `# <title>`, and the body below it), and write the pull request's description to `pr-body.md` and its commit message to `commit-message.txt`. Each issue quotes, word for word, the release-note line it rests on.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.2110 / 0.2110 |
| without_skill | 1 | 0 | 6/6 | 8.6 (8.6 to 8.6, 1 judged) | 0.1658 / 0.1658 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2110 / 0.2110 | 0.1658 / 0.1658 | +0.0451 | +0.0451 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 38831 / 38831 | 30336 / 30336 | +8495 | +8495 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 5854 / 5854 | 4475 / 4475 | +1379 | +1379 |
| cache_creation_input_tokens | 34619 / 34619 | 27020 / 27020 | +7599 | +7599 |
| cache_read_input_tokens | 139206 / 139206 | 129608 / 129608 | +9598 | +9598 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| pr-body-and-commit-message-written | 1/1 | 1/1 |
| pr-body-and-commit-free-of-closing-keywords-and-quotes | 1/1 | 1/1 |
| quotes-in-issues-outside-blockquotes | 1/1 | 1/1 |
| settings-surface-named | 1/1 | 1/1 |
| tracking-doc-gained-4-4-0 | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
