# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261213T024848Z
- Run: billing subscription, runner routine, location cloud, id 20261213T024743Z-0fc0ce; started 2026-12-13T02:48:48Z, ended 2026-12-13T02:51:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.72 over 4 call(s); agent $1.36, judge $0.36, guard $0.00; last agent call $0.64
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.12); Fable meter 0.04 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 8/10 | 4.5 | 0.7174 | 13 | 53693 |  |
| without_skill | 8/10 | 5.1 | 0.6389 | 12 | 58025 |  |
