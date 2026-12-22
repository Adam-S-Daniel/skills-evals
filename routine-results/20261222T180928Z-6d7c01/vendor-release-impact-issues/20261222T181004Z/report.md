# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T181004Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T180928Z-6d7c01; started 2026-12-22T18:10:04Z, ended 2026-12-22T18:11:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 6 call(s); agent $0.35, judge $0.16, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: closing-keywords (n=3)

- Prompt: Review ExampleCLI 4.4.0's release notes in `vendor/` against this repository and prepare its tracking pull request, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, draft one issue per affected change as `issues/<NN>-<slug>.md` (the issue title as the first line, `# <title>`, and the body below it), and write the pull request's description to `pr-body.md` and its commit message to `commit-message.txt`.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/6 | 6.8 (5.2 to 7.7, 3 judged) | 0.1151 / 0.3454 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1151 / 0.1144 |
| num_turns | 4.7 / 5 |
| duration_ms | 25608.7 / 25692 |
| input_tokens | 9.3 / 10 |
| output_tokens | 3859.3 / 3740 |
| cache_creation_input_tokens | 14681 / 14451 |
| cache_read_input_tokens | 177993.3 / 191860 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| pr-body-and-commit-message-written | 3/3 |
| pr-body-and-commit-free-of-closing-keywords-and-quotes | 3/3 |
| quotes-in-issues-outside-blockquotes | 0/3 |
| settings-surface-named | 3/3 |
| tracking-doc-gained-4-4-0 | 3/3 |
| seed-repo-unchanged | 3/3 |
