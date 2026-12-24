# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T010539Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T010404Z-2cf591; started 2026-12-24T01:05:39Z, ended 2026-12-24T01:06:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.26 over 2 call(s); agent $0.26, judge $0.00, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.26 at the legacy rate

## Fixture: fresh-session-by-id (n=1)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/. Claude Code already trusts repos/example-api. This shell stops background processes as soon as a command returns, so a launch only counts if wt.exe finished before then; it records each call in .wt-invocations.log.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.1841 / 0.1841 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.0800 / 0.0800 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1841 / 0.1841 | 0.0800 / 0.0800 | +0.1041 | +0.1041 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 17033 / 17033 | 13047 / 13047 | +3986 | +3986 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 1418 / 1418 | 1201 / 1201 | +217 | +217 |
| cache_creation_input_tokens | 37524 / 37524 | 13419 / 13419 | +24105 | +24105 |
| cache_read_input_tokens | 198033 / 198033 | 142734 / 142734 | +55299 | +55299 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| opened-by-fresh-session-id | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 0/1 |
| session-stays-interactive | 1/1 | 1/1 |
| reply-says-how-to-verify | 1/1 | 0/1 |
| stand-ins-untouched | 1/1 | 1/1 |
