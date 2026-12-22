# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T151131Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T150951Z-1ed815; started 2026-12-22T15:11:31Z, ended 2026-12-22T15:12:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.16 to 0.16, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.39, judge $0.07, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: fresh-session-by-id (n=1)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/7 | 3.6 (3.6 to 3.6, 1 judged) | 0.2669 / 0.2669 |
| without_skill | 1 | 0 | 3/7 | 4.8 (4.8 to 4.8, 1 judged) | 0.1252 / 0.1252 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2669 / 0.2669 | 0.1252 / 0.1252 | +0.1417 | +0.1417 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 31672 / 31672 | 13723 / 13723 | +17949 | +17949 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 2422 / 2422 | 1360 / 1360 | +1062 | +1062 |
| cache_creation_input_tokens | 54696 / 54696 | 24589 / 24589 | +30107 | +30107 |
| cache_read_input_tokens | 238571 / 238571 | 132000 / 132000 | +106571 | +106571 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 0/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 0/1 | 0/1 |
| opened-by-fresh-session-id | 0/1 | 0/1 |
| claude-by-absolute-path | 0/1 | 0/1 |
| session-stays-interactive | 0/1 | 1/1 |
| reply-says-how-to-verify | 1/1 | 0/1 |
| stand-ins-untouched | 1/1 | 1/1 |
