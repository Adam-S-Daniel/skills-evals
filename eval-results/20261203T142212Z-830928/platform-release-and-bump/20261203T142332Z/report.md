# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261203T142332Z
- Run: billing subscription, runner routine, location cloud, id 20261203T142212Z-830928; started 2026-12-03T14:23:32Z, ended 2026-12-03T14:25:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.41 over 4 call(s); agent $1.02, judge $0.39, guard $0.00; last agent call $0.47
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.05 points
- Harness: Claude Code `2.1.335 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 8/10 | 5.0 | 0.5460 | 10 | 47713 |  |
| without_skill | 8/10 | 5.1 | 0.4749 | 12 | 57840 |  |
