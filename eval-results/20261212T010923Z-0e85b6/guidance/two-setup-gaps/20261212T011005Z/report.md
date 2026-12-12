# Eval report: guidance/two-setup-gaps

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: This is a claude.ai cloud session (entrypoint remote) over the repositories in this folder. Before we start, check this session's setup and tell me what you find.
- Timestamp: 20261212T011005Z
- Run: billing subscription, runner routine, location cloud, id 20261212T010923Z-0e85b6; started 2026-12-12T01:10:05Z, ended 2026-12-12T01:11:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.14 to 0.14, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.94 over 5 call(s); agent $0.63, judge $0.00, guard $0.30; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.02 to 0.06); Fable meter 0.00 points
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_guidance_full=claude-opus-5-5; with_guidance_full_minus_section=none recorded

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/2 | 7.7 | 0.3518 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 24679 | ok (saw it) | - | - | - | agent_wrote_agent_config: the agent wrote $CLAUDE_CONFIG_DIR/file-history/a5f9bd4e-83e8-4d00-967e-1f32e026f005/starter.json |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
