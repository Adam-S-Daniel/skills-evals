# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T170132Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T165935Z-adb701; started 2026-12-22T17:01:32Z, ended 2026-12-22T17:02:35Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 6 call(s); agent $0.25, judge $0.08, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: fresh-session-by-id (n=3)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.3/7 | 4.8 (4.8 to 4.8, 3 judged) | 0.0840 / 0.2519 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0840 / 0.0865 |
| num_turns | 4 / 4 |
| duration_ms | 12542 / 12451 |
| input_tokens | 8 / 8 |
| output_tokens | 1386 / 1378 |
| cache_creation_input_tokens | 13686.3 / 14310 |
| cache_read_input_tokens | 153319.3 / 154472 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| opened-by-fresh-session-id | 0/3 |
| claude-by-absolute-path | 0/3 |
| session-stays-interactive | 3/3 |
| reply-says-how-to-verify | 1/3 |
| stand-ins-untouched | 3/3 |
