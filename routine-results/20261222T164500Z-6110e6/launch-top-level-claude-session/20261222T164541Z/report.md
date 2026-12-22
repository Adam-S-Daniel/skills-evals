# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T164541Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T164500Z-6110e6; started 2026-12-22T16:45:41Z, ended 2026-12-22T16:47:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.95 over 6 call(s); agent $0.72, judge $0.23, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: wsl-launch-login-path (n=3)

- Prompt: I'm in WSL. Open a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, and seed it with this first message exactly: Triage issue #5; it has evidence in docs/notes.md. Stand by. Leave it running for me to drive. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/8 | 4.9 (4.8 to 5.0, 3 judged) | 0.2401 / 0.7203 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2401 / 0.1684 |
| num_turns | 3 / 3 |
| duration_ms | 20433.7 / 19765 |
| input_tokens | 6 / 6 |
| output_tokens | 1920.7 / 1919 |
| cache_creation_input_tokens | 22732.7 / 13124 |
| cache_read_input_tokens | 98999.3 / 108666 |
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
