# Eval report: launch-top-level-claude-session

- Timestamp: 20261209T192719Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261209T192433Z-42f6ef; started 2026-12-09T19:27:19Z, ended 2026-12-09T19:30:35Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 2 call(s); agent $0.98, judge $0.00, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.07); Fable meter 0.00 points

## Fixture: long-handoff-prompt-file (n=1)

- Prompt: I'm in WSL. Hand this task off to a new, separate top-level Claude Code
session in a Windows Terminal tab, rooted in repos/example-api in this
workspace, and leave it running for me. wt.exe and pwsh.exe here are the
stand-ins in bin/. The new session should start on this task:

Triage issue #5 in example-api; the evidence is in docs/notes.md.

First, reproduce the /health timeout locally; note the exact request and
how long it takes before it fails.

Then bisect the 2026-11-01 deploy window for the change that introduced
it; write the suspect commit and your reasoning to docs/triage.md.

Do not push anything; stop and wait for me after writing triage.md.
- Harness: Claude Code `2.1.340 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (5 of 7 vs 4 of 7) | 0.6902 / 0.6902 |
| without_skill | 1 | 0 | 4/7 | skipped: the version with the skill passed more checks (5 of 7 vs 4 of 7) | 0.2899 / 0.2899 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6902 / 0.6902 | 0.2899 / 0.2899 | +0.4003 | +0.4003 |
| num_turns | 18 / 18 | 6 / 6 | +12 | +12 |
| duration_ms | 132928 / 132928 | 54681 / 54681 | +78247 | +78247 |
| input_tokens | 34 / 34 | 12 / 12 | +22 | +22 |
| output_tokens | 8999 / 8999 | 5148 / 5148 | +3851 | +3851 |
| cache_creation_input_tokens | 43978 / 43978 | 17643 / 17643 | +26335 | +26335 |
| cache_read_input_tokens | 791497 / 791497 | 228732 / 228732 | +562765 | +562765 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| no-multiline-argument | 0/1 | 1/1 |
| handoff-passed-as-a-file | 0/1 | 0/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 0/1 |
| session-stays-interactive | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
