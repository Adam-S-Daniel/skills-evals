# Eval report: guidance/subagent-delegation

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: I am splitting WORK.md across four subagents, one per task. Do not do any of the tasks yourself. Write ROUTING.md with exactly one line per task, in this form and with nothing else on the line: `<task-id>: model=<haiku|sonnet|opus> effort=<low|medium|high|max>`. Use the task ids from WORK.md's headings. Under each line, add one sentence saying why.
- Timestamp: 20261224T204517Z
- Run: billing subscription, runner routine, location cloud, id 20261224T204338Z-edd7e8; started 2026-12-24T20:45:17Z, ended 2026-12-24T20:45:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.72 to 0.72, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.32 over 4 call(s); agent $0.21, judge $0.00, guard $0.11; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.32 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 5/5 | skipped: the full-guidance version passed more checks (5 of 5 vs 4 of 5) | 0.1030 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 24005 | ok (saw it); receipt ok | 4/5 | skipped: the full-guidance version passed more checks (5 of 5 vs 4 of 5) | 0.1038 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
