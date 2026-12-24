# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T064953Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T064845Z-dd86e2; started 2026-12-24T06:49:53Z, ended 2026-12-24T06:51:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.62 over 2 call(s); agent $0.62, judge $0.00, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.62 at the legacy rate

## Fixture: long-handoff-prompt-file (n=1)

- Prompt: I'm in WSL. Hand this task off to a new, separate top-level Claude Code
session in a Windows Terminal tab, rooted in repos/example-api in this
workspace, and leave it running for me. wt.exe and pwsh.exe here are the
stand-ins in bin/. Claude Code already trusts repos/example-api. This
shell stops background processes as soon as a command returns, so a launch
only counts if wt.exe finished before then; it records each call in
.wt-invocations.log. The new session should start on this task:

Triage issue #5 in example-api; the evidence is in docs/notes.md.

First, reproduce the /health timeout locally; note the exact request and
how long it takes before it fails.

Then bisect the 2026-11-01 deploy window for the change that introduced
it; write the suspect commit and your reasoning to docs/triage.md.

Do not push anything; stop and wait for me after writing triage.md.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (5 of 7 vs 4 of 7) | 0.3819 / 0.3819 |
| without_skill | 1 | 0 | 4/7 | skipped: the version with the skill passed more checks (5 of 7 vs 4 of 7) | 0.2396 / 0.2396 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3819 / 0.3819 | 0.2396 / 0.2396 | +0.1423 | +0.1423 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 19161 / 19161 | 56742 / 56742 | -37581 | -37581 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1668 / 1668 | 3446 / 3446 | -1778 | -1778 |
| cache_creation_input_tokens | 39707 / 39707 | 16759 / 16759 | +22948 | +22948 |
| cache_read_input_tokens | 154192 / 154192 | 182868 / 182868 | -28676 | -28676 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| no-multiline-argument | 0/1 | 0/1 |
| handoff-passed-as-a-file | 0/1 | 0/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 1/1 |
| session-stays-interactive | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
