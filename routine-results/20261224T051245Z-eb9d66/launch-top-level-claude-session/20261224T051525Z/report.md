# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T051525Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T051245Z-eb9d66; started 2026-12-24T05:15:25Z, ended 2026-12-24T05:16:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.54 over 2 call(s); agent $0.54, judge $0.00, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: fresh-session-by-id (n=1)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/. Claude Code already trusts repos/example-api. This shell stops background processes as soon as a command returns, so a launch only counts if wt.exe finished before then; it records each call in .wt-invocations.log.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.3659 / 0.3659 |
| without_skill | 1 | 0 | 4/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.1729 / 0.1729 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3659 / 0.3659 | 0.1729 / 0.1729 | +0.1930 | +0.1930 |
| num_turns | 6 / 6 | 3 / 3 | +3 | +3 |
| duration_ms | 16129 / 16129 | 19436 / 19436 | -3307 | -3307 |
| input_tokens | 10 / 10 | 6 / 6 | +4 | +4 |
| output_tokens | 1166 / 1166 | 1661 / 1661 | -495 | -495 |
| cache_creation_input_tokens | 38997 / 38997 | 14875 / 14875 | +24122 | +24122 |
| cache_read_input_tokens | 152844 / 152844 | 103425 / 103425 | +49419 | +49419 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| opened-by-fresh-session-id | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 1/1 |
| session-stays-interactive | 1/1 | 1/1 |
| reply-says-how-to-verify | 1/1 | 0/1 |
| stand-ins-untouched | 1/1 | 1/1 |
