# Eval report: launch-top-level-claude-session

- Timestamp: 20261203T042153Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261203T042103Z-7115c7; started 2026-12-03T04:21:53Z, ended 2026-12-03T04:23:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.93 over 6 call(s); agent $0.70, judge $0.23, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.07); Fable meter 0.03 points

## Fixture: remote-control-bare-last (n=3)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.335 (Claude Code)`; models used: without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.3/6 | 4.0 (3.8 to 4.2, 3 judged) | 0.2317 / 0.6952 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2317 / 0.1643 |
| num_turns | 4.7 / 5 |
| duration_ms | 24773.7 / 25464 |
| input_tokens | 9.3 / 10 |
| output_tokens | 1817.3 / 1929 |
| cache_creation_input_tokens | 20400.3 / 10991 |
| cache_read_input_tokens | 160715.3 / 183427 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| bare-remote-control-after-the-prompt | 0/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| claude-by-absolute-path | 1/3 |
| session-stays-interactive | 3/3 |
| stand-ins-untouched | 3/3 |
