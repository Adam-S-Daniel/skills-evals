# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261130T190946Z
- Run: billing subscription, runner routine, location cloud, id 20261130T190816Z-473015; started 2026-11-30T19:09:46Z, ended 2026-11-30T19:11:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.01 to 0.01, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.67 over 4 call(s); agent $0.56, judge $0.11, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.06); Fable meter 0.00 points
- Harness: Claude Code `2.1.332 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 6/7 | 8.8 | 0.3284 | 10 | 35601 |  |
| without_skill | 7/7 | 9.2 | 0.2276 | 10 | 40486 |  |
