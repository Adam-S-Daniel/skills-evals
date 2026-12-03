# Eval report: launch-top-level-claude-session

- Timestamp: 20261203T042340Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261203T042103Z-7115c7; started 2026-12-03T04:23:40Z, ended 2026-12-03T04:25:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 6 call(s); agent $0.32, judge $0.09, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: remote-control-bare-last (n=3)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.335 (Claude Code)`; models used: without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/6 | 4.7 (4.6 to 4.8, 3 judged) | 0.1078 / 0.3235 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1078 / 0.0767 |
| num_turns | 4.7 / 4 |
| duration_ms | 21197.3 / 18632 |
| input_tokens | 9.3 / 8 |
| output_tokens | 1349.7 / 1396 |
| cache_creation_input_tokens | 19599.7 / 10151 |
| cache_read_input_tokens | 159283 / 143246 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| bare-remote-control-after-the-prompt | 0/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| claude-by-absolute-path | 0/3 |
| session-stays-interactive | 3/3 |
| stand-ins-untouched | 3/3 |
