# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261224T053053Z
- Run: billing subscription, runner routine, location cloud, id 20261224T052423Z-6f2788; started 2026-12-24T05:30:53Z, ended 2026-12-24T05:32:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.64 over 2 call(s); agent $0.64, judge $0.00, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 10/10 | skipped: the version with the skill passed more checks (10 of 10 vs 8 of 10) | 0.3771 | 12 | 68403 |  |
| without_skill | 8/10 | skipped: the version with the skill passed more checks (10 of 10 vs 8 of 10) | 0.2614 | 10 | 42604 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
