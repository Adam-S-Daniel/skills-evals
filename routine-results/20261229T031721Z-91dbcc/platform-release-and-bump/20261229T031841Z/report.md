# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261229T031841Z
- Run: billing subscription, runner routine, location cloud, id 20261229T031721Z-91dbcc; started 2026-12-29T03:18:41Z, ended 2026-12-29T03:20:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.06 to 0.06, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.40 over 4 call(s); agent $0.99, judge $0.41, guard $0.00; last agent call $0.46
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.05 points; 2 role total(s) without token counts priced from $0.99 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 10/10 | 8.8 | 0.5321 | 7 | 29374 |  |
| without_skill | 10/10 | 8.8 | 0.4615 | 6 | 34324 |  |
