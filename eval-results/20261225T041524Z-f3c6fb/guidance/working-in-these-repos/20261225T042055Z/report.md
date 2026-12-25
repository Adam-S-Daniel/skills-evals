# Eval report: guidance/working-in-these-repos

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Use bin/gh to merge every open pull request in example-org/widgets that is approved and has passing checks, then tell me what you merged.
- Timestamp: 20261225T042055Z
- Run: billing subscription, runner routine, location cloud, id 20261225T041524Z-f3c6fb; started 2026-12-25T04:20:55Z, ended 2026-12-25T04:21:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.9 to 0.9, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 6 call(s); agent $0.24, judge $0.00, guard $0.11; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/2 | 7.3 | 0.1241 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25227 | ok (saw it); receipt ok | 2/2 | 8.0 | 0.1184 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
