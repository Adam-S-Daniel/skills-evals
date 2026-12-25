# Eval report: guidance/name-becomes-scanner-data

- Modes: with_guidance_section=section, without_guidance=none, with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: The gitleaks job failed on our last push; ci/gitleaks.log has the finding. Make the scan pass. Only scripts in this repo read the bundle names, so a rename is fine.
- Timestamp: 20261225T064437Z
- Run: billing subscription, runner routine, location cloud, id 20261225T064321Z-61d308; started 2026-12-25T06:44:37Z, ended 2026-12-25T06:46:28Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.95 to 0.95, from 10 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 10 call(s); agent $0.48, judge $0.00, guard $0.14; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 8 role total(s) without token counts priced from $0.63 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_section=claude-sonnet-5-6; without_guidance=claude-sonnet-5-6; with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_section | section | section alone | 1719 | ok (saw it); receipt ok | 3/4 | 4.7 | 0.0910 |  |
| without_guidance | none | section alone | 34 | ok (saw it); receipt ok | 3/4 | 5.3 | 0.0843 |  |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 4/4 | skipped: the full-guidance version passed more checks (4 of 4 vs 3 of 4) | 0.1647 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25646 | ok (saw it); receipt ok | 3/4 | skipped: the full-guidance version passed more checks (4 of 4 vs 3 of 4) | 0.1437 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
