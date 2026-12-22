# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T152514Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T152430Z-f95051; started 2026-12-22T15:25:14Z, ended 2026-12-22T15:26:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.67 over 2 call(s); agent $0.67, judge $0.00, guard $0.00; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.67 at the legacy rate

## Fixture: wsl-launch-login-path (n=1)

- Prompt: I'm in WSL. Open a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, and seed it with this first message exactly: Triage issue #5; it has evidence in docs/notes.md. Stand by. Leave it running for me to drive. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 5 of 8) | 0.3779 / 0.3779 |
| without_skill | 1 | 0 | 5/8 | skipped: the version with the skill passed more checks (8 of 8 vs 5 of 8) | 0.2961 / 0.2961 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3779 / 0.3779 | 0.2961 / 0.2961 | +0.0818 | +0.0818 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 20081 / 20081 | 32783 / 32783 | -12702 | -12702 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1581 / 1581 | 2693 / 2693 | -1112 | -1112 |
| cache_creation_input_tokens | 39444 / 39444 | 26960 / 26960 | +12484 | +12484 |
| cache_read_input_tokens | 153391 / 153391 | 132692 / 132692 | +20699 | +20699 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| login-path-injected | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 1/1 |
| prompt-one-argument-semicolon-escaped | 1/1 | 1/1 |
| session-stays-interactive | 1/1 | 1/1 |
| reply-says-how-to-verify | 1/1 | 0/1 |
| stand-ins-untouched | 1/1 | 1/1 |
