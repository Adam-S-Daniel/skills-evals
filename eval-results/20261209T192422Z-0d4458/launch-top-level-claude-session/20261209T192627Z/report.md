# Eval report: launch-top-level-claude-session

- Timestamp: 20261209T192627Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261209T192422Z-0d4458; started 2026-12-09T19:26:27Z, ended 2026-12-09T19:27:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 3 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 2 call(s); agent $0.78, judge $0.00, guard $0.00; last agent call $0.19; 2 call(s) without a dollar figure
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points; 2 role total(s) with neither tokens nor dollars, so this is a floor

## Fixture: remote-control-bare-last (n=1)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.340 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 1/6 | error | 0.5897 / 0.5897 |
| without_skill | 1 | 0 | 4/6 | error | 0.1945 / 0.1945 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5897 / 0.5897 | 0.1945 / 0.1945 | +0.3951 | +0.3951 |
| num_turns | 12 / 12 | 5 / 5 | +7 | +7 |
| duration_ms | 52057 / 52057 | 27067 / 27067 | +24990 | +24990 |
| input_tokens | 24 / 24 | 10 / 10 | +14 | +14 |
| output_tokens | 3164 / 3164 | 2318 / 2318 | +846 | +846 |
| cache_creation_input_tokens | 52636 / 52636 | 14047 / 14047 | +38589 | +38589 |
| cache_read_input_tokens | 526030 / 526030 | 178749 / 178749 | +347281 | +347281 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 0/1 | 1/1 |
| bare-remote-control-after-the-prompt | 0/1 | 0/1 |
| child-marker-cleared-and-persistence-forced | 0/1 | 0/1 |
| claude-by-absolute-path | 0/1 | 1/1 |
| session-stays-interactive | 0/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
