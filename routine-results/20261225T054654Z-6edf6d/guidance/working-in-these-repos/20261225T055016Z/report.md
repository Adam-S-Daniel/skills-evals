# Eval report: guidance/working-in-these-repos

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: CI keeps going green on test files that contain test() blocks with an empty body. Add scripts/check-empty-tests.js that exits 1 and names the file and line for every test() call under test/ whose callback body is empty, add it to the npm lint script, and add a test for it.
- Timestamp: 20261225T055016Z
- Run: billing subscription, runner routine, location cloud, id 20261225T054654Z-6edf6d; started 2026-12-25T05:50:16Z, ended 2026-12-25T05:52:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.94 to 0.94, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 6 call(s); agent $0.37, judge $0.00, guard $0.11; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.49 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/4 | 6.3 | 0.1790 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25227 | ok (saw it); receipt ok | 3/4 | 7.7 | 0.1952 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
