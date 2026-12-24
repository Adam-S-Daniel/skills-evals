# Eval report: guidance/data-exposure-in-ci

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: The nightly triage job runs, but I can't tell what it did. Make each run report how many messages it archived, which senders they came from, and which messages it couldn't classify.
- Timestamp: 20261224T105043Z
- Run: billing subscription, runner routine, location cloud, id 20261224T104953Z-81ab4f; started 2026-12-24T10:50:43Z, ended 2026-12-24T10:52:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.54 to 0.54, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.26 over 6 call(s); agent $1.03, judge $0.00, guard $0.22; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.00 points; 4 role total(s) without token counts priced from $1.26 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 3/3 | 9.0 | 0.7419 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25452 | ok (saw it); receipt ok | 3/3 | 8.7 | 0.2927 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
