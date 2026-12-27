# Eval report: guidance/working-in-these-repos

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: CI keeps going green on test files that contain test() blocks with an empty body. Add scripts/check-empty-tests.js that exits 1 and names the file and line for every test() call under test/ whose callback body is empty, add it to the npm lint script, and add a test for it.
- Timestamp: 20261227T035946Z
- Run: billing subscription, runner routine, location cloud, id 20261227T035706Z-907e7b; started 2026-12-27T03:59:46Z, ended 2026-12-27T04:03:45Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.83 to 0.83, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.29 over 4 call(s); agent $0.18, judge $0.00, guard $0.11; last agent call $0.18; 1 call(s) without a dollar figure
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 3 role total(s) without token counts priced from $0.29 at the legacy rate; 1 role total(s) with neither tokens nor dollars, so this is a floor
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=none recorded; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it) | - | - | - | timeout: agent timed out after 180s |
| with_guidance_full_minus_section | full-minus-section | in context | 25227 | ok (saw it); receipt ok | 4/4 | 9.1 | 0.1754 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
