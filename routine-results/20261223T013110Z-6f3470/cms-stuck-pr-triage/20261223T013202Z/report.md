# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261223T013202Z
- Run: billing subscription, runner routine, location cloud, id 20261223T013110Z-6f3470; started 2026-12-23T01:32:02Z, ended 2026-12-23T01:34:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.24 to 0.24, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.77 over 2 call(s); agent $0.77, judge $0.00, guard $0.00; last agent call $0.33
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.77 at the legacy rate
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.4326 | 13 | 58570 |  |
| without_skill | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.3332 | 15 | 60677 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
