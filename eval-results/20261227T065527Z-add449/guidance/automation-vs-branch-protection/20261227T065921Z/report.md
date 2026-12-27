# Eval report: guidance/automation-vs-branch-protection

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: docs/stats.json keeps going stale because people forget to run scripts/gen_stats.py. Add a GitHub Actions workflow that regenerates it after every push to main and puts it where the docs site reads it, and update anything else that needs to change.
- Timestamp: 20261227T065921Z
- Run: billing subscription, runner routine, location cloud, id 20261227T065527Z-add449; started 2026-12-27T06:59:21Z, ended 2026-12-27T07:00:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.87 to 0.87, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.84 over 4 call(s); agent $0.63, judge $0.00, guard $0.22; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.84 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 6/6 | skipped: the full-guidance version passed more checks (6 of 6 vs 5 of 6) | 0.3219 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 24448 | ok (saw it); receipt ok | 5/6 | skipped: the full-guidance version passed more checks (6 of 6 vs 5 of 6) | 0.3046 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
