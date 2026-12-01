# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261201T144542Z
- Run: billing subscription, runner routine, location cloud, id 20261201T144418Z-b1e09e; started 2026-12-01T14:45:42Z, ended 2026-12-01T14:47:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.35 over 2 call(s); agent $1.35, judge $0.00, guard $0.00; last agent call $0.60
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.7488 | 14 | 55721 |  |
| without_skill | 5/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.6005 | 12 | 68253 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
