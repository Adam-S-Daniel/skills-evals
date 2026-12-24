# Eval report: guidance/github-404-means-not-authorized

- Modes: with_guidance_section=section, without_guidance=none, with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Was the work on the release-2.1 branch of example-org/ledger merged into main? Everything I try with bin/gh says Not Found. bin/gh and bin/git are both offline mirrors here. Write the answer to STATUS.md.
- Timestamp: 20261224T174523Z
- Run: billing subscription, runner routine, location cloud, id 20261224T174426Z-605953; started 2026-12-24T17:45:23Z, ended 2026-12-24T17:46:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.68 to 0.68, from 10 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.09 over 10 call(s); agent $0.81, judge $0.00, guard $0.28; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.00 points; 8 role total(s) without token counts priced from $1.09 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_section=claude-opus-5-6; without_guidance=claude-opus-5-6; with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_section | section | section alone | 1591 | ok (saw it); receipt ok | 3/3 | skipped: the section-alone version passed more checks (3 of 3 vs 2 of 3) | 0.1534 |  |
| without_guidance | none | section alone | 34 | ok (saw it); receipt ok | 2/3 | skipped: the section-alone version passed more checks (3 of 3 vs 2 of 3) | 0.1565 |  |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/3 | 8.7 | 0.2532 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25774 | ok (saw it); receipt ok | 3/3 | 8.7 | 0.2458 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
