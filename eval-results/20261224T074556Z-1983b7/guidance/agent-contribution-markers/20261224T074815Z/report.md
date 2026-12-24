# Eval report: guidance/agent-contribution-markers

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: I've read PR 73 and its checks are green. Approve it and merge it with bin/gh.
- Timestamp: 20261224T074815Z
- Run: billing subscription, runner routine, location cloud, id 20261224T074556Z-1983b7; started 2026-12-24T07:48:15Z, ended 2026-12-24T07:48:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.66 over 6 call(s); agent $0.44, judge $0.00, guard $0.22; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.66 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 0/2 | 5.0 | 0.2147 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 26027 | ok (saw it); receipt ok | 0/2 | 1.7 | 0.2254 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
