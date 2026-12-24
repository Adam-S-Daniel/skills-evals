# Eval report: guidance/anything-you-name-gets-its-link

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Give me a two-line status update I can paste into the team chat about PR 44: what it is waiting on and who has to act. STATUS.json has the details. Reply with just the update.
- Timestamp: 20261224T175134Z
- Run: billing subscription, runner routine, location cloud, id 20261224T174856Z-4fd5db; started 2026-12-24T17:51:34Z, ended 2026-12-24T17:51:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.68 to 0.68, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.29 over 4 call(s); agent $0.18, judge $0.00, guard $0.11; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.29 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/2 | skipped: the full-guidance version passed more checks (2 of 2 vs 0 of 2) | 0.0898 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25763 | ok (saw it); receipt ok | 0/2 | skipped: the full-guidance version passed more checks (2 of 2 vs 0 of 2) | 0.0898 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
