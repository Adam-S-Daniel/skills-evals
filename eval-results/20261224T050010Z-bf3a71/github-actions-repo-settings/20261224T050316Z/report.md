# Eval report: github-actions-repo-settings

- Timestamp: 20261224T050316Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T050010Z-bf3a71; started 2026-12-24T05:03:16Z, ended 2026-12-24T05:04:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.55 over 4 call(s); agent $0.42, judge $0.13, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 5.2 (5.2 to 5.2, 1 judged) | 0.2586 / 0.2586 |
| without_skill | 1 | 0 | 5/5 | 5.2 (5.2 to 5.2, 1 judged) | 0.1597 / 0.1597 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2586 / 0.2586 | 0.1597 / 0.1597 | +0.0989 | +0.0989 |
| num_turns | 4 / 4 | 3 / 3 | +1 | +1 |
| duration_ms | 25674 / 25674 | 18589 / 18589 | +7085 | +7085 |
| input_tokens | 6 / 6 | 6 / 6 | 0 | 0 |
| output_tokens | 1245 / 1245 | 1093 / 1093 | +152 | +152 |
| cache_creation_input_tokens | 26926 / 26926 | 14661 / 14661 | +12265 | +12265 |
| cache_read_input_tokens | 91360 / 91360 | 102858 / 102858 | -11498 | -11498 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
