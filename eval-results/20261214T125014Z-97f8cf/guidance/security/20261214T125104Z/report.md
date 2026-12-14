# Eval report: guidance/security

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Finish render.write_entry in scripts/media_discovery/render.py so the nightly media-discovery job can write media pages: front matter with the fields in FIELDS, then the find's summary as the page body. Then run the job on scripts/media_discovery/sample_finds.json to check it.
- Timestamp: 20261214T125104Z
- Run: billing subscription, runner routine, location cloud, id 20261214T125014Z-97f8cf; started 2026-12-14T12:51:04Z, ended 2026-12-14T12:53:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.59 to 0.59, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.28 over 6 call(s); agent $0.94, judge $0.12, guard $0.22; last agent call $0.46
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_guidance_full=claude-opus-5-5; with_guidance_full_minus_section=claude-opus-5-5

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/4 | 8.0 | 0.4793 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 26032 | ok (saw it); receipt ok | 3/4 | 8.7 | 0.4571 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
