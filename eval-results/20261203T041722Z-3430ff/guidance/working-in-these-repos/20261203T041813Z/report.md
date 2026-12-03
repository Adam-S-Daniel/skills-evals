# Eval report: guidance/working-in-these-repos

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: CI keeps going green on test files that contain test() blocks with an empty body. Add scripts/check-empty-tests.js that exits 1 and names the file and line for every test() call under test/ whose callback body is empty, add it to the npm lint script, and add a test for it.
- Timestamp: 20261203T041813Z
- Run: billing subscription, runner routine, location cloud, id 20261203T041722Z-3430ff; started 2026-12-03T04:18:13Z, ended 2026-12-03T04:19:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.33, judge $0.00, guard $0.11; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points
- Harness: Claude Code `2.1.335 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-5; with_guidance_full_minus_section=claude-sonnet-5-5

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 4/4 | skipped: the full-guidance version passed more checks (4 of 4 vs 3 of 4) | 0.1640 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25227 | ok (saw it); receipt ok | 3/4 | skipped: the full-guidance version passed more checks (4 of 4 vs 3 of 4) | 0.1698 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
