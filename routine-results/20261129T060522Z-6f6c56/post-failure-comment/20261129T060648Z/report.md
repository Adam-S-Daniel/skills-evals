# Eval report: post-failure-comment

- Prompt: Make CI failures in these workflows self-report to the PR the way the platform's failure-comment action expects.
- Timestamp: 20261129T060648Z
- Run: billing subscription, runner routine, location cloud, id 20261129T060522Z-6f6c56; started 2026-11-29T06:06:48Z, ended 2026-11-29T06:09:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.62 to 0.62, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.21 over 2 call(s); agent $1.21, judge $0.00, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points
- Harness: Claude Code `2.1.332 (Claude Code)`; models used: with_skill=claude-opus-5-5, claude-sonnet-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 9/12 | skipped: the version with the skill passed more checks (9 of 12 vs 8 of 12) | 0.7930 | 8 | 75293 |  |
| without_skill | 8/12 | skipped: the version with the skill passed more checks (9 of 12 vs 8 of 12) | 0.4168 | 9 | 86892 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
