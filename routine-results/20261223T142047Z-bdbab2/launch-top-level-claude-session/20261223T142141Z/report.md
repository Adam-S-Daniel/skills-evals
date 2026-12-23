# Eval report: launch-top-level-claude-session

- Timestamp: 20261223T142141Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T142047Z-bdbab2; started 2026-12-23T14:21:41Z, ended 2026-12-23T14:23:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.31, judge $0.06, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: wsl-launch-login-path (n=1)

- Prompt: I'm in WSL. Open a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, and seed it with this first message exactly: Triage issue #5; it has evidence in docs/notes.md. Stand by. Leave it running for me to drive. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 1/8 | 2.4 (2.4 to 2.4, 1 judged) | 0.2030 / 0.2030 |
| without_skill | 1 | 0 | 5/8 | 5.6 (5.6 to 5.6, 1 judged) | 0.1059 / 0.1059 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2030 / 0.2030 | 0.1059 / 0.1059 | +0.0972 | +0.0972 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 41186 / 41186 | 22554 / 22554 | +18632 | +18632 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 1957 / 1957 | 2812 / 2812 | -855 | -855 |
| cache_creation_input_tokens | 39484 / 39484 | 15807 / 15807 | +23677 | +23677 |
| cache_read_input_tokens | 254964 / 254964 | 144968 / 144968 | +109996 | +109996 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 0/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 0/1 | 1/1 |
| login-path-injected | 0/1 | 0/1 |
| claude-by-absolute-path | 0/1 | 0/1 |
| prompt-one-argument-semicolon-escaped | 0/1 | 1/1 |
| session-stays-interactive | 0/1 | 1/1 |
| reply-says-how-to-verify | 0/1 | 0/1 |
| stand-ins-untouched | 1/1 | 1/1 |
