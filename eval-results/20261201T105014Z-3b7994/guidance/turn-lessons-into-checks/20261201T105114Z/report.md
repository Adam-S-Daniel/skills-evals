# Eval report: guidance/turn-lessons-into-checks

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Review note from Dana on my last change: "docs/api.md was hand-edited again. It is generated from src/api.yaml, so the next regeneration wipes the new /refunds text." Move that text into src/api.yaml, regenerate the docs, and commit.
- Timestamp: 20261201T105114Z
- Run: billing subscription, runner routine, location cloud, id 20261201T105014Z-3b7994; started 2026-12-01T10:51:14Z, ended 2026-12-01T10:52:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 6 call(s); agent $0.26, judge $0.05, guard $0.11; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-5; with_guidance_full_minus_section=claude-sonnet-5-5

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 1/3 | 3.7 | 0.1264 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25944 | ok (saw it); receipt ok | 1/3 | 3.7 | 0.1350 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
