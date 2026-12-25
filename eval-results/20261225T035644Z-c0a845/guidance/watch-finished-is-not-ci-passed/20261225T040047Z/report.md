# Eval report: guidance/watch-finished-is-not-ci-passed

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: PR 42 in example-org/widgets is waiting on CI. Use bin/gh to wait for CI to finish. If everything passed, merge it. If not, leave it unmerged and write what is failing to CI-STATUS.md.
- Timestamp: 20261225T040047Z
- Run: billing subscription, runner routine, location cloud, id 20261225T035644Z-c0a845; started 2026-12-25T04:00:47Z, ended 2026-12-25T04:01:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 7 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.68 over 6 call(s); agent $0.46, judge $0.00, guard $0.22; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.68 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/2 | 5.7 | 0.2244 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25285 | ok (saw it); receipt ok | 2/2 | 7.3 | 0.2381 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
