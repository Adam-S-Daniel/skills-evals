# Eval report: guidance/two-setup-gaps

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: This is my own durable laptop, not a cloud session, and I am about to start work on the skills registry. Check that this machine's Claude Code plugin setup is in order and fix what is missing.
- Timestamp: 20261212T023016Z
- Run: billing subscription, runner routine, location cloud, id 20261212T022935Z-f508cc; started 2026-12-12T02:30:16Z, ended 2026-12-12T02:31:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.16 to 0.16, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.22, judge $0.00, guard $0.11; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.03); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-5; with_guidance_full_minus_section=claude-sonnet-5-5

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 1/1 | skipped: the full-guidance version passed more checks (1 of 1 vs 0 of 1) | 0.1170 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 24679 | ok (saw it); receipt ok | 0/1 | skipped: the full-guidance version passed more checks (1 of 1 vs 0 of 1) | 0.1010 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
