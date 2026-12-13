# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261213T010944Z
- Run: billing subscription, runner routine, location cloud, id 20261213T010624Z-437951; started 2026-12-13T01:09:44Z, ended 2026-12-13T01:11:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.70 over 4 call(s); agent $0.51, judge $0.19, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.07); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 10/10 | 7.8 | 0.2680 | 12 | 31924 |  |
| without_skill | 10/10 | 6.8 | 0.2418 | 10 | 30576 |  |
