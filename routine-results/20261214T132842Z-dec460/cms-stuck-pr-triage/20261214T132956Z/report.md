# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261214T132956Z
- Run: billing subscription, runner routine, location cloud, id 20261214T132842Z-dec460; started 2026-12-14T13:29:56Z, ended 2026-12-14T13:31:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.59 to 0.59, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 4 call(s); agent $0.61, judge $0.11, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.07); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 6/7 | 7.2 | 0.3048 | 10 | 41923 |  |
| without_skill | 6/7 | 8.8 | 0.3097 | 12 | 38989 |  |
