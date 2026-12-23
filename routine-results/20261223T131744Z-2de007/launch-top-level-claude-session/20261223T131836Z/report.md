# Eval report: launch-top-level-claude-session

- Timestamp: 20261223T131836Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T131744Z-2de007; started 2026-12-23T13:18:36Z, ended 2026-12-23T13:19:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.34 over 4 call(s); agent $0.28, judge $0.06, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.34 at the legacy rate

## Fixture: remote-control-bare-last (n=1)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 1/6 | 6.4 (6.4 to 6.4, 1 judged) | 0.1808 / 0.1808 |
| without_skill | 1 | 0 | 3/6 | 6.8 (6.8 to 6.8, 1 judged) | 0.0972 / 0.0972 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1808 / 0.1808 | 0.0972 / 0.0972 | +0.0836 | +0.0836 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 37488 / 37488 | 23021 / 23021 | +14467 | +14467 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 2467 / 2467 | 2190 / 2190 | +277 | +277 |
| cache_creation_input_tokens | 32985 / 32985 | 15230 / 15230 | +17755 | +17755 |
| cache_read_input_tokens | 241850 / 241850 | 144063 / 144063 | +97787 | +97787 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 0/1 | 1/1 |
| bare-remote-control-after-the-prompt | 0/1 | 0/1 |
| child-marker-cleared-and-persistence-forced | 0/1 | 0/1 |
| claude-by-absolute-path | 0/1 | 0/1 |
| session-stays-interactive | 0/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
