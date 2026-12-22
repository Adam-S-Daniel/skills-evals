# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T165110Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T164833Z-6d2ffe; started 2026-12-22T16:51:10Z, ended 2026-12-22T16:52:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 6 call(s); agent $0.29, judge $0.11, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: long-handoff-prompt-file (n=3)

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
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.7/7 | 4.3 (3.8 to 4.8, 3 judged) | 0.0975 / 0.2925 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0975 / 0.0925 |
| num_turns | 4.3 / 4 |
| duration_ms | 20973.3 / 19954 |
| input_tokens | 8.7 / 8 |
| output_tokens | 2569.7 / 2288 |
| cache_creation_input_tokens | 13803 / 13642 |
| cache_read_input_tokens | 165876 / 151750 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| no-multiline-argument | 1/3 |
| handoff-passed-as-a-file | 0/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| claude-by-absolute-path | 1/3 |
| session-stays-interactive | 3/3 |
| stand-ins-untouched | 3/3 |
