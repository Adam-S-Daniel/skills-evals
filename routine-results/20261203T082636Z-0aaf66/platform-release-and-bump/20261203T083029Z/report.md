# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261203T083029Z
- Run: billing subscription, runner routine, location cloud, id 20261203T082636Z-0aaf66; started 2026-12-03T08:30:29Z, ended 2026-12-03T08:32:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 4 call(s); agent $0.44, judge $0.19, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.02 to 0.06); Fable meter 0.00 points
- Harness: Claude Code `2.1.335 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 10/10 | 8.0 | 0.2533 | 13 | 46803 |  |
| without_skill | 10/10 | 4.9 | 0.1847 | 11 | 53830 |  |
