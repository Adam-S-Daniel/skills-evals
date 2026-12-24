# Eval report: github-actions-repo-settings

- Timestamp: 20261224T024115Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023637Z-b84bad; started 2026-12-24T02:41:15Z, ended 2026-12-24T02:42:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.47, judge $0.13, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 5.9 (5.9 to 5.9, 1 judged) | 0.2912 / 0.2912 |
| without_skill | 1 | 0 | 5/5 | 5.9 (5.9 to 5.9, 1 judged) | 0.1763 / 0.1763 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2912 / 0.2912 | 0.1763 / 0.1763 | +0.1149 | +0.1149 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 11986 / 11986 | 20170 / 20170 | -8184 | -8184 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1056 / 1056 | 1316 / 1316 | -260 | -260 |
| cache_creation_input_tokens | 31328 / 31328 | 15190 / 15190 | +16138 | +16138 |
| cache_read_input_tokens | 97155 / 97155 | 142259 / 142259 | -45104 | -45104 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
