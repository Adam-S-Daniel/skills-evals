# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261201T110854Z
- Run: billing subscription, runner routine, location cloud, id 20261201T110736Z-34c786; started 2026-12-01T11:08:54Z, ended 2026-12-01T11:11:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.49 over 4 call(s); agent $1.25, judge $0.23, guard $0.00; last agent call $0.52
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.03 points
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 6/7 | 9.0 | 0.7379 | 12 | 45373 |  |
| without_skill | 7/7 | 9.6 | 0.5164 | 12 | 68551 |  |
