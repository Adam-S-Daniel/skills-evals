# Eval report: review-bash-ci-reliability

- Timestamp: 20261229T081233Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T081116Z-ac3e17; started 2026-12-29T08:12:33Z, ended 2026-12-29T08:14:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.08 over 3 call(s); agent $0.96, judge $0.12, guard $0.00; last agent call $0.59
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.08 to 0.09); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.96 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=none recorded

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 7.9 (7.9 to 7.9, 1 judged) | 0.3768 / 0.3768 |
| without_skill | 1 | 1 | - | - | -; 1 unknown |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3768 / 0.3768 | - | - | - |
| num_turns | 6 / 6 | - | - | - |
| duration_ms | 37345 / 37345 | - | - | - |
| input_tokens | 10 / 10 | - | - | - |
| output_tokens | 4373 / 4373 | - | - | - |
| cache_creation_input_tokens | 32713 / 32713 | - | - | - |
| cache_read_input_tokens | 137930 / 137930 | - | - | - |
| tool_errors | 2 / 2 | - | - | - |

Errored trials are counted in n and excluded from score means; known costs from all trials are counted:

- without_skill trial 1: agent_wrote_agent_config: the agent wrote .claude/worktrees/fix-drift-check/.claude/hooks/agent-checks-guard.sh, .claude/worktrees/fix-drift-check/.claude/hooks/skills-bootstrap.sh, .claude/worktrees…

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | - |
| workflow-file-present | 1/1 | - |
| every-drifted-file-reported | 1/1 | - |
| unowned-template-not-fatal | 1/1 | - |
| clean-tree-still-passes | 1/1 | - |
| drift-and-missing-still-fail | 1/1 | - |
| config-data-untouched | 1/1 | - |
