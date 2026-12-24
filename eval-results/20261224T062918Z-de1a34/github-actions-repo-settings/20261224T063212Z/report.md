# Eval report: github-actions-repo-settings

- Timestamp: 20261224T063212Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T062918Z-de1a34; started 2026-12-24T06:32:12Z, ended 2026-12-24T06:33:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.59 over 4 call(s); agent $0.46, judge $0.13, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 4.2 (4.2 to 4.2, 1 judged) | 0.2923 / 0.2923 |
| without_skill | 1 | 0 | 5/5 | 4.5 (4.5 to 4.5, 1 judged) | 0.1702 / 0.1702 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2923 / 0.2923 | 0.1702 / 0.1702 | +0.1221 | +0.1221 |
| num_turns | 5 / 5 | 3 / 3 | +2 | +2 |
| duration_ms | 12607 / 12607 | 12169 / 12169 | +438 | +438 |
| input_tokens | 8 / 8 | 6 / 6 | +2 | +2 |
| output_tokens | 1144 / 1144 | 1160 / 1160 | -16 | -16 |
| cache_creation_input_tokens | 31255 / 31255 | 15795 / 15795 | +15460 | +15460 |
| cache_read_input_tokens | 96924 / 96924 | 103092 / 103092 | -6168 | -6168 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
