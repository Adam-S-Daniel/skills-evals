# Eval report: launch-top-level-claude-session

- Timestamp: 20261209T192541Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261209T192419Z-209e94; started 2026-12-09T19:25:41Z, ended 2026-12-09T19:26:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.24 over 2 call(s); agent $0.24, judge $0.00, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.01 points of the weekly meter (0.01 to 0.02); Fable meter 0.00 points

## Fixture: fresh-session-by-id (n=1)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.340 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.1669 / 0.1669 |
| without_skill | 1 | 0 | 3/7 | skipped: the version with the skill passed more checks (7 of 7 vs 3 of 7) | 0.0763 / 0.0763 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1669 / 0.1669 | 0.0763 / 0.0763 | +0.0906 | +0.0906 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 17970 / 17970 | 13546 / 13546 | +4424 | +4424 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 1250 / 1250 | 1046 / 1046 | +204 | +204 |
| cache_creation_input_tokens | 32713 / 32713 | 12077 / 12077 | +20636 | +20636 |
| cache_read_input_tokens | 234893 / 234893 | 175050 / 175050 | +59843 | +59843 |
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
