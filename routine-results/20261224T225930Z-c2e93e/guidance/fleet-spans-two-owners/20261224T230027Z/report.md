# Eval report: guidance/fleet-spans-two-owners

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Which repositories in the fleet have a .github/workflows/release.yml? Write them to RELEASERS.md, one owner/name per line and nothing else, and tell me how you checked.
- Timestamp: 20261224T230027Z
- Run: billing subscription, runner routine, location cloud, id 20261224T225930Z-c2e93e; started 2026-12-24T23:00:27Z, ended 2026-12-24T23:01:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.75 to 0.75, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.81 over 6 call(s); agent $0.59, judge $0.00, guard $0.22; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.81 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/3 | 8.3 | 0.2816 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25686 | ok (saw it); receipt ok | 3/3 | 7.3 | 0.3072 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
