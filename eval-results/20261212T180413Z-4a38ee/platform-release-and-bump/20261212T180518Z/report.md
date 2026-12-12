# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261212T180518Z
- Run: billing subscription, runner routine, location cloud, id 20261212T180413Z-4a38ee; started 2026-12-12T18:05:18Z, ended 2026-12-12T18:07:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.42 over 4 call(s); agent $1.06, judge $0.36, guard $0.00; last agent call $0.46
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.04 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 8/10 | 5.1 | 0.5951 | 12 | 49861 |  |
| without_skill | 8/10 | 4.3 | 0.4640 | 11 | 52236 |  |
