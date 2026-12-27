# Eval report: guidance/github-404-means-not-authorized

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: scripts/census.py stops with a traceback at example-org/docs-site, which has no .github/CODEOWNERS file, so bin/gh answers 404. Make it write "no" for repositories without the file and carry on to the end, add a test, then run it so census.csv is up to date.
- Timestamp: 20261227T023546Z
- Run: billing subscription, runner routine, location cloud, id 20261227T023331Z-a7d401; started 2026-12-27T02:35:46Z, ended 2026-12-27T02:36:53Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.81 to 0.81, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 6 call(s); agent $0.31, judge $0.00, guard $0.11; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.42 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/3 | 8.3 | 0.1494 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25774 | ok (saw it); receipt ok | 3/3 | 8.0 | 0.1620 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
