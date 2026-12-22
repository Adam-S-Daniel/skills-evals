# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T200451Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T200227Z-457158; started 2026-12-22T20:04:51Z, ended 2026-12-22T20:06:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 6 call(s); agent $0.27, judge $0.09, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: remote-control-bare-last (n=3)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.3/6 | 5.5 (4.8 to 6.0, 3 judged) | 0.0885 / 0.2655 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0885 / 0.0814 |
| num_turns | 5 / 4 |
| duration_ms | 19517.3 / 14150 |
| input_tokens | 9.3 / 8 |
| output_tokens | 1897 / 1572 |
| cache_creation_input_tokens | 12909.7 / 12642 |
| cache_read_input_tokens | 178856.3 / 150806 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| bare-remote-control-after-the-prompt | 1/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| claude-by-absolute-path | 0/3 |
| session-stays-interactive | 3/3 |
| stand-ins-untouched | 3/3 |
