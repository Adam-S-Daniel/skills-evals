# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T052418Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T051948Z-78d520; started 2026-12-24T05:24:18Z, ended 2026-12-24T05:25:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.74 over 4 call(s); agent $0.59, judge $0.15, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: remote-control-bare-last (n=1)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/. Claude Code already trusts repos/example-api. This shell stops background processes as soon as a command returns, so a launch only counts if wt.exe finished before then; it records each call in .wt-invocations.log.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.3787 / 0.3787 |
| without_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.2136 / 0.2136 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3787 / 0.3787 | 0.2136 / 0.2136 | +0.1652 | +0.1652 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 19139 / 19139 | 33499 / 33499 | -14360 | -14360 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1251 / 1251 | 2721 / 2721 | -1470 | -1470 |
| cache_creation_input_tokens | 40318 / 40318 | 16252 / 16252 | +24066 | +24066 |
| cache_read_input_tokens | 155704 / 155704 | 145460 / 145460 | +10244 | +10244 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| bare-remote-control-after-the-prompt | 1/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 1/1 |
| claude-by-absolute-path | 1/1 | 1/1 |
| session-stays-interactive | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
