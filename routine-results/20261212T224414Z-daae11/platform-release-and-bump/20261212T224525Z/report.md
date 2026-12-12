# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261212T224525Z
- Run: billing subscription, runner routine, location cloud, id 20261212T224414Z-daae11; started 2026-12-12T22:45:25Z, ended 2026-12-12T22:47:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.31 over 2 call(s); agent $1.31, judge $0.00, guard $0.00; last agent call $0.63
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 9/10 | skipped: the version with the skill passed more checks (9 of 10 vs 8 of 10) | 0.6765 | 12 | 59249 |  |
| without_skill | 8/10 | skipped: the version with the skill passed more checks (9 of 10 vs 8 of 10) | 0.6335 | 10 | 42847 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
