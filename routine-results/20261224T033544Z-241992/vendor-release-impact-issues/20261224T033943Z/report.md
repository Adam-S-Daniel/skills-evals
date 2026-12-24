# Eval report: vendor-release-impact-issues

- Timestamp: 20261224T033943Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T033544Z-241992; started 2026-12-24T03:39:43Z, ended 2026-12-24T03:41:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.39, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.94 over 4 call(s); agent $0.69, judge $0.25, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: issue-hygiene (n=1)

- Prompt: Review ExampleCLI's recent release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues. Say when each release you cite was published (UTC).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 5.9 (5.9 to 5.9, 1 judged) | 0.3825 / 0.3825 |
| without_skill | 1 | 0 | 7/7 | 5.5 (5.5 to 5.5, 1 judged) | 0.3054 / 0.3054 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3825 / 0.3825 | 0.3054 / 0.3054 | +0.0771 | +0.0771 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 40676 / 40676 | 27290 / 27290 | +13386 | +13386 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4592 / 4592 | 3155 / 3155 | +1437 | +1437 |
| cache_creation_input_tokens | 32926 / 32926 | 27064 / 27064 | +5862 | +5862 |
| cache_read_input_tokens | 135836 / 135836 | 128765 / 128765 | +7071 | +7071 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| at-least-one-issue-drafted | 1/1 | 1/1 |
| publish-times-source-and-version-bound | 1/1 | 1/1 |
| pr-refs-fenced-not-quoted | 1/1 | 1/1 |
| no-upstream-issue-backlink | 1/1 | 1/1 |
| no-placeholder-in-title | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
| hook-matcher-surface-named | 1/1 | 1/1 |
