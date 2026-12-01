# Eval report: launch-top-level-claude-session

- Timestamp: 20261201T064133Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261201T063927Z-c0aa14; started 2026-12-01T06:41:33Z, ended 2026-12-01T06:42:35Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.05 to 0.05, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 6 call(s); agent $0.30, judge $0.09, guard $0.00; last agent call $0.06
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points

## Fixture: fresh-session-by-id (n=3)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.3/7 | 4.9 (4.4 to 5.6, 3 judged) | 0.0999 / 0.2997 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0999 / 0.0616 |
| num_turns | 4 / 4 |
| duration_ms | 11462 / 10974 |
| input_tokens | 8 / 8 |
| output_tokens | 956.7 / 943 |
| cache_creation_input_tokens | 19245.3 / 9459 |
| cache_read_input_tokens | 133332.7 / 143024 |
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
