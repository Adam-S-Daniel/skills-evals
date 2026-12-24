# Eval report: github-actions-repo-settings

- Timestamp: 20261224T041830Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041527Z-243e4c; started 2026-12-24T04:18:30Z, ended 2026-12-24T04:19:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.4, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.47, judge $0.13, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 4.9 (4.9 to 4.9, 1 judged) | 0.3110 / 0.3110 |
| without_skill | 1 | 0 | 5/5 | 5.2 (5.2 to 5.2, 1 judged) | 0.1611 / 0.1611 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3110 / 0.3110 | 0.1611 / 0.1611 | +0.1499 | +0.1499 |
| num_turns | 6 / 6 | 3 / 3 | +3 | +3 |
| duration_ms | 19883 / 19883 | 12480 / 12480 | +7403 | +7403 |
| input_tokens | 10 / 10 | 6 / 6 | +4 | +4 |
| output_tokens | 1260 / 1260 | 1170 / 1170 | +90 | +90 |
| cache_creation_input_tokens | 32166 / 32166 | 14640 / 14640 | +17526 | +17526 |
| cache_read_input_tokens | 142406 / 142406 | 102786 / 102786 | +39620 | +39620 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
