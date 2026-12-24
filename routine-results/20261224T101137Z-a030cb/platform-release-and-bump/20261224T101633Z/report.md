# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261224T101633Z
- Run: billing subscription, runner routine, location cloud, id 20261224T101137Z-a030cb; started 2026-12-24T10:16:33Z, ended 2026-12-24T10:18:53Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.52, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.63 over 4 call(s); agent $1.25, judge $0.39, guard $0.00; last agent call $0.57
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.12 points of the weekly meter (0.12 to 0.13); Fable meter 0.05 points; 2 role total(s) without token counts priced from $1.25 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 10/10 | 8.8 | 0.6772 | 11 | 62766 |  |
| without_skill | 10/10 | 9.0 | 0.5703 | 10 | 42832 |  |
