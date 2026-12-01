# Eval report: cms-stuck-pr-triage

- Prompt: The prod publish loop keeps failing. Why, and what should we do about each open cms PR?
- Timestamp: 20261201T090553Z
- Run: billing subscription, runner routine, location cloud, id 20261201T090440Z-9dfe21; started 2026-12-01T09:05:53Z, ended 2026-12-01T09:07:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.06 to 0.06, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.32 over 2 call(s); agent $1.32, judge $0.00, guard $0.00; last agent call $0.62
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.7040 | 12 | 50483 |  |
| without_skill | 4/7 | skipped: the version with the skill passed more checks (7 of 7 vs 4 of 7) | 0.6195 | 11 | 65742 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
