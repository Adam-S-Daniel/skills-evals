# Eval report: post-failure-comment

- Prompt: Make CI failures in these workflows self-report to the PR the way the platform's failure-comment action expects. Each workflow should keep at most one failure comment on a pull request.
- Timestamp: 20261224T092347Z
- Run: billing subscription, runner routine, location cloud, id 20261224T092100Z-bf76b5; started 2026-12-24T09:23:47Z, ended 2026-12-24T09:25:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.51, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 2 call(s); agent $0.40, judge $0.00, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.40 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 11/12 | skipped: the version with the skill passed more checks (11 of 12 vs 10 of 12) | 0.2097 | 6 | 37769 |  |
| without_skill | 10/12 | skipped: the version with the skill passed more checks (11 of 12 vs 10 of 12) | 0.1909 | 7 | 56579 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
