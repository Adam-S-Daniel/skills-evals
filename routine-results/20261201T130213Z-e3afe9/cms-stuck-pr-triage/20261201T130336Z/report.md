# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261201T130336Z
- Run: billing subscription, runner routine, location cloud, id 20261201T130213Z-e3afe9; started 2026-12-01T13:03:36Z, ended 2026-12-01T13:06:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.53 over 4 call(s); agent $1.27, judge $0.26, guard $0.00; last agent call $0.61
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.11); Fable meter 0.03 points
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 6/7 | 9.0 | 0.6675 | 12 | 56917 |  |
| without_skill | 6/7 | 9.2 | 0.6056 | 12 | 68836 |  |
