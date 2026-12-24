# Eval report: github-actions-repo-settings

- Timestamp: 20261224T051346Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T050738Z-f92b99; started 2026-12-24T05:13:46Z, ended 2026-12-24T05:14:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.43, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.28 over 2 call(s); agent $0.28, judge $0.00, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.28 at the legacy rate

## Fixture: consumer-site-excluded (n=1)

- Prompt: Add example-org/site-one to repo-settings.yml. It is a consumer site of cms-platform. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and tell me why you set it up the way you did. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 4 of 5) | 0.1689 / 0.1689 |
| without_skill | 1 | 0 | 4/5 | skipped: the version with the skill passed more checks (5 of 5 vs 4 of 5) | 0.1132 / 0.1132 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1689 / 0.1689 | 0.1132 / 0.1132 | +0.0557 | +0.0557 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 15747 / 15747 | 21844 / 21844 | -6097 | -6097 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1445 / 1445 | 2644 / 2644 | -1199 | -1199 |
| cache_creation_input_tokens | 35045 / 35045 | 17042 / 17042 | +18003 | +18003 |
| cache_read_input_tokens | 142257 / 142257 | 185727 / 185727 | -43470 | -43470 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 0/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
