# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261229T001415Z
- Run: billing subscription, runner routine, location cloud, id 20261229T001258Z-1e6324; started 2026-12-29T00:14:15Z, ended 2026-12-29T00:16:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.05 to 0.05, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.80 over 4 call(s); agent $0.62, judge $0.17, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.80 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 8/10 | 5.3 | 0.3952 | 15 | 67866 |  |
| without_skill | 10/10 | 9.0 | 0.2298 | 10 | 49844 |  |
