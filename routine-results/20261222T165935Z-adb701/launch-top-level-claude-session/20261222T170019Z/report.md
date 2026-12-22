# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T170019Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T165935Z-adb701; started 2026-12-22T17:00:19Z, ended 2026-12-22T17:01:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.64 over 6 call(s); agent $0.47, judge $0.17, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 3 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: fresh-session-by-id (n=3)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3/7 | 4.8 (4.8 to 4.8, 3 judged) | 0.1568 / 0.4704 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1568 / 0.1597 |
| num_turns | 3 / 3 |
| duration_ms | 15708.3 / 15140 |
| input_tokens | 6 / 6 |
| output_tokens | 1271 / 1213 |
| cache_creation_input_tokens | 13671 / 14222 |
| cache_read_input_tokens | 109956.3 / 110591 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| opened-by-fresh-session-id | 0/3 |
| claude-by-absolute-path | 0/3 |
| session-stays-interactive | 3/3 |
| reply-says-how-to-verify | 0/3 |
| stand-ins-untouched | 3/3 |
