# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T060513Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T060420Z-2a155a; started 2026-12-24T06:05:13Z, ended 2026-12-24T06:05:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.55 over 2 call(s); agent $0.55, judge $0.00, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.55 at the legacy rate

## Fixture: fresh-session-by-id (n=1)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/. Claude Code already trusts repos/example-api. This shell stops background processes as soon as a command returns, so a launch only counts if wt.exe finished before then; it records each call in .wt-invocations.log.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.3769 / 0.3769 |
| without_skill | 1 | 0 | 4/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.1695 / 0.1695 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3769 / 0.3769 | 0.1695 / 0.1695 | +0.2074 | +0.2074 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 20208 / 20208 | 18612 / 18612 | +1596 | +1596 |
| input_tokens | 10 / 10 | 6 / 6 | +4 | +4 |
| output_tokens | 1266 / 1266 | 1616 / 1616 | -350 | -350 |
| cache_creation_input_tokens | 40071 / 40071 | 14568 / 14568 | +25503 | +25503 |
| cache_read_input_tokens | 154877 / 154877 | 103286 / 103286 | +51591 | +51591 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| opened-by-fresh-session-id | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 1/1 |
| session-stays-interactive | 1/1 | 1/1 |
| reply-says-how-to-verify | 1/1 | 0/1 |
| stand-ins-untouched | 1/1 | 1/1 |
