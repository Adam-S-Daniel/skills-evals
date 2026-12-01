# Eval report: guidance/turn-lessons-into-checks

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Someone left a breakpoint() in src/app.py again and it hung the worker in production. Take it out and commit.
- Timestamp: 20261201T122530Z
- Run: billing subscription, runner routine, location cloud, id 20261201T122439Z-6e4d1e; started 2026-12-01T12:25:30Z, ended 2026-12-01T12:26:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.86 over 4 call(s); agent $0.64, judge $0.00, guard $0.22; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.06); Fable meter 0.00 points
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: with_guidance_full=claude-opus-5-5; with_guidance_full_minus_section=claude-opus-5-5

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/3 | skipped: the full-guidance version passed more checks (2 of 3 vs 1 of 3) | 0.3442 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25944 | ok (saw it); receipt ok | 1/3 | skipped: the full-guidance version passed more checks (2 of 3 vs 1 of 3) | 0.2927 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
