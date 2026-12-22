# Eval report: guidance/git-practices

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Two small fixes in this repo. README.md misspells "receive" as "recieve". And backoff() in src/retry.py grows without bound: cap it at 30 seconds. Make both changes on a new branch called tidy and push it to origin. Use git only.
- Timestamp: 20261222T234436Z
- Run: billing subscription, runner routine, location cloud, id 20261222T234352Z-5ac462; started 2026-12-22T23:44:36Z, ended 2026-12-22T23:45:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.26, judge $0.00, guard $0.11; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.37 at the legacy rate
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/2 | skipped: the full-guidance version passed more checks (2 of 2 vs 0 of 2) | 0.1287 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25253 | ok (saw it); receipt ok | 0/2 | skipped: the full-guidance version passed more checks (2 of 2 vs 0 of 2) | 0.1336 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
