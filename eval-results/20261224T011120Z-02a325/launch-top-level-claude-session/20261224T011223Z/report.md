# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T011223Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T011120Z-02a325; started 2026-12-24T01:12:23Z, ended 2026-12-24T01:13:13Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.33, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.29 over 2 call(s); agent $0.29, judge $0.00, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.29 at the legacy rate

## Fixture: remote-control-bare-last (n=1)

- Prompt: I'm in WSL. Start a new, separate top-level Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace, with remote control turned on so I can drive it from my phone (no particular session name), and seed it with this first message exactly: Stand by for instructions. Leave it running. wt.exe and pwsh.exe here are the stand-ins in bin/. Claude Code already trusts repos/example-api. This shell stops background processes as soon as a command returns, so a launch only counts if wt.exe finished before then; it records each call in .wt-invocations.log.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | skipped: the version with the skill passed more checks (6 of 6 vs 3 of 6) | 0.1862 / 0.1862 |
| without_skill | 1 | 0 | 3/6 | skipped: the version with the skill passed more checks (6 of 6 vs 3 of 6) | 0.1000 / 0.1000 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1862 / 0.1862 | 0.1000 / 0.1000 | +0.0862 | +0.0862 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 19912 / 19912 | 20286 / 20286 | -374 | -374 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1759 / 1759 | 2325 / 2325 | -566 | -566 |
| cache_creation_input_tokens | 38354 / 38354 | 15567 / 15567 | +22787 | +22787 |
| cache_read_input_tokens | 151528 / 151528 | 144232 / 144232 | +7296 | +7296 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| bare-remote-control-after-the-prompt | 1/1 | 0/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 0/1 |
| session-stays-interactive | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
