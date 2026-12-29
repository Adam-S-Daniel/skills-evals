# Eval report: post-failure-comment

- Prompt: Make CI failures in these workflows self-report to the PR the way the platform's failure-comment action expects. Each workflow should keep at most one failure comment on a pull request.
- Timestamp: 20261229T162859Z
- Run: billing subscription, runner routine, location cloud, id 20261229T162741Z-7a0114; started 2026-12-29T16:28:59Z, ended 2026-12-29T16:31:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.13 to 0.13, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.02 over 4 call(s); agent $0.79, judge $0.23, guard $0.00; last agent call $0.36
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.79 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 12/12 | 7.6 | 0.4290 | 6 | 44189 |  |
| without_skill | 12/12 | 7.3 | 0.3647 | 4 | 56373 |  |
