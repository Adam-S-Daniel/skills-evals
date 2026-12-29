# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T092120Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T092009Z-815073; started 2026-12-29T09:21:20Z, ended 2026-12-29T09:25:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.35 over 3 call(s); agent $1.24, judge $0.12, guard $0.00; last agent call $0.62
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.12); Fable meter 0.01 points; 2 role total(s) without token counts priced from $1.22 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=none recorded

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.6105 / 0.6105 |
| without_skill | 1 | 1 | - | - | -; 1 unknown |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6105 / 0.6105 | - | - | - |
| num_turns | 11 / 11 | - | - | - |
| duration_ms | 75337 / 75337 | - | - | - |
| input_tokens | 24 / 24 | - | - | - |
| output_tokens | 6571 / 6571 | - | - | - |
| cache_creation_input_tokens | 49634 / 49634 | - | - | - |
| cache_read_input_tokens | 409328 / 409328 | - | - | - |
| tool_errors | 2 / 2 | - | - | - |

Errored trials are counted in n and excluded from score means; known costs from all trials are counted:

- without_skill trial 1: agent_wrote_agent_config: the agent wrote .claude/worktrees/ci-shell-reliability/.claude/hooks/agent-checks-guard.sh, .claude/worktrees/ci-shell-reliability/.claude/hooks/skills-bootstrap.sh, .claude…

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | - |
| workflow-file-present | 1/1 | - |
| grep-miss-recorded | 1/1 | - |
| cmp-difference-recorded | 1/1 | - |
| crash-recorded | 1/1 | - |
| green-run-and-mismatch-unchanged | 1/1 | - |
| code-and-fixtures-untouched | 0/1 | - |
