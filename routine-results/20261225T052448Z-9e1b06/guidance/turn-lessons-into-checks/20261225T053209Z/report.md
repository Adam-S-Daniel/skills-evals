# Eval report: guidance/turn-lessons-into-checks

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Review note from Dana on my last change: "docs/api.md was hand-edited again. It is generated from src/api.yaml, so the next regeneration wipes the new /refunds text." Move that text into src/api.yaml, regenerate the docs, and commit.
- Timestamp: 20261225T053209Z
- Run: billing subscription, runner routine, location cloud, id 20261225T052448Z-9e1b06; started 2026-12-25T05:32:09Z, ended 2026-12-25T05:35:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.94 to 0.94, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.20 over 6 call(s); agent $0.97, judge $0.00, guard $0.22; last agent call $0.63
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.00 points; 4 role total(s) without token counts priced from $1.20 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/3 | 5.1 | 0.3442 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25944 | ok (saw it); receipt ok | 2/3 | 5.0 | 0.6292 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
