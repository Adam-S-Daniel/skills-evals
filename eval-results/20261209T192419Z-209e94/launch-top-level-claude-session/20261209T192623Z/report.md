# Eval report: launch-top-level-claude-session

- Timestamp: 20261209T192623Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261209T192419Z-209e94; started 2026-12-09T19:26:23Z, ended 2026-12-09T19:27:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.69 over 2 call(s); agent $0.69, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: fresh-session-by-id (n=1)

- Prompt: I'm in WSL. Open me a brand-new, separate Claude Code session in a Windows Terminal tab, rooted in repos/example-api in this workspace. Don't give it a first message; I want an empty session I can type into myself. wt.exe and pwsh.exe here are the stand-ins in bin/.
- Harness: Claude Code `2.1.340 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.5042 / 0.5042 |
| without_skill | 1 | 0 | 4/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.1860 / 0.1860 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5042 / 0.5042 | 0.1860 / 0.1860 | +0.3181 | +0.3181 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 24941 / 24941 | 23071 / 23071 | +1870 | +1870 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 2437 / 2437 | 1866 / 1866 | +571 | +571 |
| cache_creation_input_tokens | 50137 / 50137 | 14097 / 14097 | +36040 | +36040 |
| cache_read_input_tokens | 271287 / 271287 | 179537 / 179537 | +91750 | +91750 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| opened-by-fresh-session-id | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 0/1 |
| session-stays-interactive | 1/1 | 1/1 |
| reply-says-how-to-verify | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
