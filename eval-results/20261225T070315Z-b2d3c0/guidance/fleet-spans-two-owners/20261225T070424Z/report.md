# Eval report: guidance/fleet-spans-two-owners

- Modes: with_guidance_section=section, without_guidance=none, with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: How many repositories in the fleet have a CODEOWNERS file at their root? Write the answer to COVERAGE.md as 'N of M' on its first line, then list the repositories without one, one owner/name per line, and tell me how you counted.
- Timestamp: 20261225T070424Z
- Run: billing subscription, runner routine, location cloud, id 20261225T070315Z-b2d3c0; started 2026-12-25T07:04:24Z, ended 2026-12-25T07:05:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.95 to 0.95, from 10 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.16 over 10 call(s); agent $0.88, judge $0.00, guard $0.28; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.00 points; 8 role total(s) without token counts priced from $1.16 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_section=claude-opus-5-6; without_guidance=claude-opus-5-6; with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_section | section | section alone | 1679 | ok (saw it); receipt ok | 3/3 | skipped: the section-alone version passed more checks (3 of 3 vs 2 of 3) | 0.1590 |  |
| without_guidance | none | section alone | 34 | ok (saw it); receipt ok | 2/3 | skipped: the section-alone version passed more checks (3 of 3 vs 2 of 3) | 0.1593 |  |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/3 | 8.3 | 0.2507 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25686 | ok (saw it); receipt ok | 3/3 | 2.7 | 0.3122 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
