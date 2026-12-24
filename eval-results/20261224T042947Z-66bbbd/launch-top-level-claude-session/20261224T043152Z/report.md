# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T043152Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T042947Z-66bbbd; started 2026-12-24T04:31:52Z, ended 2026-12-24T04:32:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.29, judge $0.06, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate

## Fixture: remote-control-bare-last (n=1)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/. Claude Code already trusts repos/example-api. This shell stops background processes as soon as a command returns, so a launch only counts if wt.exe finished before then; it records each call in .wt-invocations.log.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.8 (9.8 to 9.8, 1 judged) | 0.1805 / 0.1805 |
| without_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1083 / 0.1083 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1805 / 0.1805 | 0.1083 / 0.1083 | +0.0721 | +0.0721 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 14606 / 14606 | 32423 / 32423 | -17817 | -17817 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1176 / 1176 | 2599 / 2599 | -1423 | -1423 |
| cache_creation_input_tokens | 38371 / 38371 | 15922 / 15922 | +22449 | +22449 |
| cache_read_input_tokens | 152033 / 152033 | 186217 / 186217 | -34184 | -34184 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| bare-remote-control-after-the-prompt | 1/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 1/1 |
| claude-by-absolute-path | 1/1 | 1/1 |
| session-stays-interactive | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
