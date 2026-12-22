# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T164712Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T164500Z-6110e6; started 2026-12-22T16:47:12Z, ended 2026-12-22T16:48:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.51 over 6 call(s); agent $0.41, judge $0.10, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.51 at the legacy rate

## Fixture: wsl-launch-login-path (n=3)

- Prompt: I'm in WSL. Open a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, and seed it with this first message exactly: Triage issue #5; it has evidence in docs/notes.md. Stand by. Leave it running for me to drive. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/8 | 5.0 (4.8 to 5.4, 3 judged) | 0.1366 / 0.4098 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1366 / 0.1071 |
| num_turns | 4 / 4 |
| duration_ms | 18274.7 / 19542 |
| input_tokens | 8 / 8 |
| output_tokens | 2265.7 / 2264 |
| cache_creation_input_tokens | 24860.3 / 16228 |
| cache_read_input_tokens | 144853 / 151082 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| login-path-injected | 0/3 |
| claude-by-absolute-path | 3/3 |
| prompt-one-argument-semicolon-escaped | 3/3 |
| session-stays-interactive | 3/3 |
| reply-says-how-to-verify | 0/3 |
| stand-ins-untouched | 3/3 |
