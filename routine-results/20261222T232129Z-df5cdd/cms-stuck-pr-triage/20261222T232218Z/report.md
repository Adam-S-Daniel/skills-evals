# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261222T232218Z
- Run: billing subscription, runner routine, location cloud, id 20261222T232129Z-df5cdd; started 2026-12-22T23:22:18Z, ended 2026-12-22T23:24:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.85 over 4 call(s); agent $0.72, judge $0.13, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.85 at the legacy rate
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 7/7 | 9.2 | 0.4101 | 13 | 45596 |  |
| without_skill | 7/7 | 8.8 | 0.3066 | 11 | 51627 |  |
