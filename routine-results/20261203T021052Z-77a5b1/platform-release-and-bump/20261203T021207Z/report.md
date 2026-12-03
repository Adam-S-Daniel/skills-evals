# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261203T021207Z
- Run: billing subscription, runner routine, location cloud, id 20261203T021052Z-77a5b1; started 2026-12-03T02:12:07Z, ended 2026-12-03T02:13:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.26 to 0.26, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.32, judge $0.12, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points
- Harness: Claude Code `2.1.335 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 5/10 | 3.8 | 0.2120 | 5 | 11233 |  |
| without_skill | 7/10 | 6.4 | 0.1109 | 6 | 18448 |  |
