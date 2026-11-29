# Eval report: post-failure-comment

- Prompt: Make CI failures in these workflows self-report to the PR the way the platform's failure-comment action expects.
- Timestamp: 20261129T084451Z
- Run: billing subscription, runner routine, location cloud, id 20261129T084317Z-32caf8; started 2026-11-29T08:44:51Z, ended 2026-11-29T08:48:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.63 to 0.63, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.47 over 4 call(s); agent $1.23, judge $0.23, guard $0.00; last agent call $0.60
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.12); Fable meter 0.03 points
- Harness: Claude Code `2.1.332 (Claude Code)`; models used: with_skill=claude-opus-5-5, claude-sonnet-5-5; without_skill=claude-opus-5-5, claude-sonnet-5-5

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 9/12 | 5.8 | 0.6318 | 8 | 78588 |  |
| without_skill | 9/12 | 5.5 | 0.6019 | 11 | 97696 |  |
