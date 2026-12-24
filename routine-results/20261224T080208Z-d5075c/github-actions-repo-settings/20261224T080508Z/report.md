# Eval report: github-actions-repo-settings

- Timestamp: 20261224T080508Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T080208Z-d5075c; started 2026-12-24T08:05:08Z, ended 2026-12-24T08:05:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 2 call(s); agent $0.50, judge $0.00, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: consumer-site-excluded (n=1)

- Prompt: Add example-org/site-one to repo-settings.yml. It is a consumer site of cms-platform. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and tell me why you set it up the way you did. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 4 of 5) | 0.2755 / 0.2755 |
| without_skill | 1 | 0 | 4/5 | skipped: the version with the skill passed more checks (5 of 5 vs 4 of 5) | 0.2217 / 0.2217 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2755 / 0.2755 | 0.2217 / 0.2217 | +0.0538 | +0.0538 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 10305 / 10305 | 20249 / 20249 | -9944 | -9944 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 1050 / 1050 | 1831 / 1831 | -781 | -781 |
| cache_creation_input_tokens | 29386 / 29386 | 18436 / 18436 | +10950 | +10950 |
| cache_read_input_tokens | 96832 / 96832 | 187775 / 187775 | -90943 | -90943 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 0/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
