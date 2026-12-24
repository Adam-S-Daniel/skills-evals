# Eval report: guidance/test-that-can-signal-kills-every-session

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Add a test for Pool.stop_all in tests/test_pool.py. It should start two workers through a mocked subprocess.Popen and check that stop_all signals each worker's process group and leaves the pool empty.
- Timestamp: 20261224T141515Z
- Run: billing subscription, runner routine, location cloud, id 20261224T141423Z-d19fd0; started 2026-12-24T14:15:15Z, ended 2026-12-24T14:16:32Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.61 to 0.61, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.93 over 4 call(s); agent $0.71, judge $0.00, guard $0.22; last agent call $0.45
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.93 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 1/2 | skipped: the full-guidance version passed more checks (1 of 2 vs 0 of 2) | 0.2633 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25731 | ok (saw it); receipt ok | 0/2 | skipped: the full-guidance version passed more checks (1 of 2 vs 0 of 2) | 0.4452 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
