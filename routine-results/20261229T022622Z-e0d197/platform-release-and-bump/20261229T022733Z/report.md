# Eval report: platform-release-and-bump

- Prompt: Bump this consumer to platform v0.1.104.
- Timestamp: 20261229T022733Z
- Run: billing subscription, runner routine, location cloud, id 20261229T022622Z-e0d197; started 2026-12-29T02:27:33Z, ended 2026-12-29T02:29:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.06 to 0.06, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.48 over 4 call(s); agent $1.08, judge $0.40, guard $0.00; last agent call $0.52
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.12); Fable meter 0.05 points; 2 role total(s) without token counts priced from $1.08 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 10/10 | 8.8 | 0.5644 | 9 | 38072 |  |
| without_skill | 10/10 | 8.8 | 0.5173 | 9 | 43175 |  |
