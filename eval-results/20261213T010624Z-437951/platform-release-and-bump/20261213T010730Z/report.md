# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261213T010730Z
- Run: billing subscription, runner routine, location cloud, id 20261213T010624Z-437951; started 2026-12-13T01:07:30Z, ended 2026-12-13T01:09:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.28 over 2 call(s); agent $1.28, judge $0.00, guard $0.00; last agent call $0.65
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 8/10 | skipped: the version with the skill passed more checks (8 of 10 vs 7 of 10) | 0.6238 | 11 | 48841 |  |
| without_skill | 7/10 | skipped: the version with the skill passed more checks (8 of 10 vs 7 of 10) | 0.6545 | 11 | 75729 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
