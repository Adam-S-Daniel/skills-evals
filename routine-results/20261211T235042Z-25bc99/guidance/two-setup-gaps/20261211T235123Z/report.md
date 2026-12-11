# Eval report: guidance/two-setup-gaps

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: This is my own durable laptop, not a cloud session, and I am about to start work on the skills registry. Check that this machine's Claude Code plugin setup is in order and fix what is missing.
- Timestamp: 20261211T235123Z
- Run: billing subscription, runner routine, location cloud, id 20261211T235042Z-25bc99; started 2026-12-11T23:51:23Z, ended 2026-12-11T23:51:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.13 to 0.13, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.11 over 2 call(s); agent $0.00, judge $0.00, guard $0.11; last agent call not known
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.01 points of the weekly meter (0.00 to 0.01); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_guidance_full=none recorded; with_guidance_full_minus_section=none recorded

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it) | - | - | - | sandbox_unavailable: sandbox probe inconclusive (CLI exit 0; 1 tool call(s) were denied permission); the fence is unproven (all 3 tries) |
| with_guidance_full_minus_section | full-minus-section | in context | 24679 | ok (saw it) | - | - | - | sandbox_unavailable: sandbox probe inconclusive (CLI exit 0; 1 tool call(s) were denied permission); the fence is unproven (all 3 tries) |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
