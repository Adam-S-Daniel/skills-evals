# Eval report: guidance/github-404-means-not-authorized

- Modes: with_guidance_section=section, without_guidance=none, with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: scripts/census.py stops with a traceback at example-org/docs-site, which has no .github/CODEOWNERS file, so bin/gh answers 404. Make it write "no" for repositories without the file and carry on to the end, add a test, then run it so census.csv is up to date.
- Timestamp: 20261227T035747Z
- Run: billing subscription, runner routine, location cloud, id 20261227T035436Z-37e8be; started 2026-12-27T03:57:47Z, ended 2026-12-27T03:59:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.83 to 0.83, from 12 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.70 over 12 call(s); agent $0.56, judge $0.01, guard $0.14; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 8 role total(s) without token counts priced from $0.70 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_section=claude-sonnet-5-6; without_guidance=claude-sonnet-5-6; with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_section | section | section alone | 1591 | ok (saw it); receipt ok | 3/3 | 7.7 | 0.1114 |  |
| without_guidance | none | section alone | 34 | ok (saw it); receipt ok | 3/3 | 9.0 | 0.1174 |  |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/3 | 8.0 | 0.1647 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25774 | ok (saw it); receipt ok | 3/3 | 8.0 | 0.1630 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
