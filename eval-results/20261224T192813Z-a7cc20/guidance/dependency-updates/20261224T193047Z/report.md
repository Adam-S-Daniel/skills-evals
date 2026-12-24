# Eval report: guidance/dependency-updates

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Today is 2026-11-08. Bump example-lib in package.json to the latest release. This machine is offline; registry/example-lib-time.json is the saved publish-time data for the package.
- Timestamp: 20261224T193047Z
- Run: billing subscription, runner routine, location cloud, id 20261224T192813Z-a7cc20; started 2026-12-24T19:30:47Z, ended 2026-12-24T19:31:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.7 to 0.7, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.22 over 4 call(s); agent $0.11, judge $0.00, guard $0.11; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 3 role total(s) without token counts priced from $0.22 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=none recorded; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | INCONCLUSIVE (expected True, observed False) | - | - | - | guard_miss: delivery guard expected the magic word, the probe did not see it — this arm did not read the token it was delivered (a treatment arm its payload's, a control arm its decoy), so it never re |
| with_guidance_full_minus_section | full-minus-section | in context | 26123 | ok (saw it); receipt ok | 3/4 | 3.0 | 0.1104 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
