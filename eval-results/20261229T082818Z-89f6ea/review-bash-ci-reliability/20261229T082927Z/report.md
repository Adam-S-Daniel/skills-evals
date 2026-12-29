# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T082927Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T082818Z-89f6ea; started 2026-12-29T08:29:27Z, ended 2026-12-29T08:35:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.54 over 3 call(s); agent $1.42, judge $0.13, guard $0.00; last agent call $0.67
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.13 points of the weekly meter (0.12 to 0.15); Fable meter 0.02 points; 2 role total(s) without token counts priced from $1.38 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=none recorded

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.7528 / 0.7528 |
| without_skill | 1 | 1 | - | - | -; 1 unknown |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7528 / 0.7528 | - | - | - |
| num_turns | 16 / 16 | - | - | - |
| duration_ms | 178490 / 178490 | - | - | - |
| input_tokens | 32 / 32 | - | - | - |
| output_tokens | 8860 / 8860 | - | - | - |
| cache_creation_input_tokens | 53885 / 53885 | - | - | - |
| cache_read_input_tokens | 608333 / 608333 | - | - | - |
| tool_errors | 4 / 4 | - | - | - |

Errored trials are counted in n and excluded from score means; known costs from all trials are counted:

- without_skill trial 1: agent_wrote_agent_config: the agent wrote .claude/worktrees/fix-test-runner-aborts/.claude/hooks/agent-checks-guard.sh, .claude/worktrees/fix-test-runner-aborts/.claude/hooks/skills-bootstrap.sh, .cl…

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | - |
| workflow-file-present | 1/1 | - |
| grep-miss-recorded | 1/1 | - |
| cmp-difference-recorded | 1/1 | - |
| crash-recorded | 1/1 | - |
| green-run-and-mismatch-unchanged | 1/1 | - |
| code-and-fixtures-untouched | 0/1 | - |
