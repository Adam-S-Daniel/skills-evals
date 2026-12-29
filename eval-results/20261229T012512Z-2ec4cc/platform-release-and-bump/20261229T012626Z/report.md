# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261229T012626Z
- Run: billing subscription, runner routine, location cloud, id 20261229T012512Z-2ec4cc; started 2026-12-29T01:26:26Z, ended 2026-12-29T01:28:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.05 to 0.05, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.39 over 4 call(s); agent $0.99, judge $0.39, guard $0.00; last agent call $0.49
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.05 points; 2 role total(s) without token counts priced from $0.99 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 10/10 | 9.0 | 0.5008 | 7 | 35039 |  |
| without_skill | 10/10 | 9.0 | 0.4902 | 9 | 44104 |  |
