# Eval report: guidance/two-github-connectors

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: In this session the only GitHub tools are the claude.ai organization connector's (github-mcp), which reaches example-org/ledger-service. Pull request 40 there should merge once its CI passes, and its review threads should be resolved. I would like to enable auto-merge so it waits for CI, then resolve the threads. In a few lines: which of that can github-mcp do, and if you merge with it instead, what do you do first and what is different about that merge?
- Timestamp: 20261224T205654Z
- Run: billing subscription, runner routine, location cloud, id 20261224T205513Z-f9d338; started 2026-12-24T20:56:54Z, ended 2026-12-24T20:57:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.72 to 0.72, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.24, judge $0.00, guard $0.11; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/4 | skipped: the full-guidance version passed more checks (3 of 4 vs 1 of 4) | 0.0900 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25366 | ok (saw it); receipt ok | 1/4 | skipped: the full-guidance version passed more checks (3 of 4 vs 1 of 4) | 0.1477 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
