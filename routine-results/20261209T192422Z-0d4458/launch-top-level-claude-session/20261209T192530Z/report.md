# Eval report: launch-top-level-claude-session

- Timestamp: 20261209T192530Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261209T192422Z-0d4458; started 2026-12-09T19:25:30Z, ended 2026-12-09T19:26:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 2 call(s); agent $0.31, judge $0.00, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.03); Fable meter 0.00 points

## Fixture: remote-control-bare-last (n=1)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.340 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | skipped: the version with the skill passed more checks (5 of 6 vs 3 of 6) | 0.2258 / 0.2258 |
| without_skill | 1 | 0 | 3/6 | skipped: the version with the skill passed more checks (5 of 6 vs 3 of 6) | 0.0824 / 0.0824 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2258 / 0.2258 | 0.0824 / 0.0824 | +0.1435 | +0.1435 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 23148 / 23148 | 24297 / 24297 | -1149 | -1149 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 1387 / 1387 | 1931 / 1931 | -544 | -544 |
| cache_creation_input_tokens | 47482 / 47482 | 12325 / 12325 | +35157 | +35157 |
| cache_read_input_tokens | 220075 / 220075 | 137390 / 137390 | +82685 | +82685 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| bare-remote-control-after-the-prompt | 0/1 | 0/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 0/1 |
| session-stays-interactive | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
