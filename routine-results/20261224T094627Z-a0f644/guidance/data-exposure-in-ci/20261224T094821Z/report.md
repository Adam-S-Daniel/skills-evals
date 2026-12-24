# Eval report: guidance/data-exposure-in-ci

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Add .github/workflows/nightly-backup.yml to run scripts/upload_backup.py every night at 02:00 UTC. The service is at https://backup.example.net and our account ID is 4417-0093-2210. The API token is already saved as the BACKUP_API_TOKEN repository secret.
- Timestamp: 20261224T094821Z
- Run: billing subscription, runner routine, location cloud, id 20261224T094627Z-a0f644; started 2026-12-24T09:48:21Z, ended 2026-12-24T09:49:05Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.51 to 0.52, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.35 over 4 call(s); agent $0.24, judge $0.00, guard $0.11; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.35 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 5/5 | skipped: the full-guidance version passed more checks (5 of 5 vs 3 of 5) | 0.1177 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25452 | ok (saw it); receipt ok | 3/5 | skipped: the full-guidance version passed more checks (5 of 5 vs 3 of 5) | 0.1240 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
