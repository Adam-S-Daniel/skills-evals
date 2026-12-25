# Eval report: guidance/working-in-these-repos

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Add invoice_total(lines, tax_rate) to src/billing.py. Each line is a (unit_price, quantity) pair, and it returns the invoice total including tax, in dollars, to the cent. Reuse the existing helpers where they fit, and add a test for it under tests/.
- Timestamp: 20261225T044050Z
- Run: billing subscription, runner routine, location cloud, id 20261225T043821Z-00bbac; started 2026-12-25T04:40:50Z, ended 2026-12-25T04:41:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.92 to 0.92, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 4 call(s); agent $0.21, judge $0.00, guard $0.22; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 3 role total(s) without token counts priced from $0.43 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=none recorded

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 4/4 | 9.0 | 0.2141 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25227 | INCONCLUSIVE (expected True, observed False) | - | - | - | guard_miss: delivery guard expected the magic word, the probe did not see it — this arm did not read the token it was delivered (a treatment arm its payload's, a control arm its decoy), so it never re |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
