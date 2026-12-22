# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T223057Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T223013Z-7a3216; started 2026-12-22T22:30:57Z, ended 2026-12-22T22:33:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.93 over 6 call(s); agent $0.59, judge $0.34, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: closing-keywords (n=3)

- Prompt: Review ExampleCLI 4.4.0's release notes in `vendor/` against this repository and prepare its tracking pull request, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, draft one issue per affected change as `issues/<NN>-<slug>.md` (the issue title as the first line, `# <title>`, and the body below it), and write the pull request's description to `pr-body.md` and its commit message to `commit-message.txt`.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/6 | 7.4 (7.1 to 7.6, 3 judged) | 0.1960 / 0.5879 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1960 / 0.1985 |
| num_turns | 4.7 / 5 |
| duration_ms | 29793.3 / 29888 |
| input_tokens | 8.7 / 8 |
| output_tokens | 3359.3 / 3409 |
| cache_creation_input_tokens | 13470.3 / 13831 |
| cache_read_input_tokens | 104831.3 / 94829 |
| tool_errors | 1.7 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| pr-body-and-commit-message-written | 3/3 |
| pr-body-and-commit-free-of-closing-keywords-and-quotes | 3/3 |
| quotes-in-issues-outside-blockquotes | 0/3 |
| settings-surface-named | 3/3 |
| tracking-doc-gained-4-4-0 | 3/3 |
| seed-repo-unchanged | 3/3 |
