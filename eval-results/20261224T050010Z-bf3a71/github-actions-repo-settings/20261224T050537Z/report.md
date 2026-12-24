# Eval report: github-actions-repo-settings

- Timestamp: 20261224T050537Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T050010Z-bf3a71; started 2026-12-24T05:05:37Z, ended 2026-12-24T05:06:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 4 call(s); agent $0.50, judge $0.13, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 5.2 (5.2 to 5.2, 1 judged) | 0.3124 / 0.3124 |
| without_skill | 1 | 0 | 5/5 | 5.2 (5.2 to 5.2, 1 judged) | 0.1893 / 0.1893 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3124 / 0.3124 | 0.1893 / 0.1893 | +0.1231 | +0.1231 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 20751 / 20751 | 15820 / 15820 | +4931 | +4931 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 1281 / 1281 | 1412 / 1412 | -131 | -131 |
| cache_creation_input_tokens | 32432 / 32432 | 15555 / 15555 | +16877 | +16877 |
| cache_read_input_tokens | 136501 / 136501 | 182979 / 182979 | -46478 | -46478 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
