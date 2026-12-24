# Eval report: launch-top-level-claude-session

- Timestamp: 20261224T052258Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T052202Z-202b09; started 2026-12-24T05:22:58Z, ended 2026-12-24T05:24:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.43 to 0.43, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.64 over 2 call(s); agent $0.64, judge $0.00, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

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
| with_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (5 of 7 vs 4 of 7) | 0.3872 / 0.3872 |
| without_skill | 1 | 0 | 4/7 | skipped: the version with the skill passed more checks (5 of 7 vs 4 of 7) | 0.2574 / 0.2574 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3872 / 0.3872 | 0.2574 / 0.2574 | +0.1297 | +0.1297 |
| num_turns | 6 / 6 | 8 / 8 | -2 | -2 |
| duration_ms | 18588 / 18588 | 63282 / 63282 | -44694 | -44694 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1666 / 1666 | 4126 / 4126 | -2460 | -2460 |
| cache_creation_input_tokens | 40333 / 40333 | 17295 / 17295 | +23038 | +23038 |
| cache_read_input_tokens | 155672 / 155672 | 182531 / 182531 | -26859 | -26859 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| launched-in-wt-rooted-in-the-repo | 1/1 | 1/1 |
| no-multiline-argument | 0/1 | 0/1 |
| handoff-passed-as-a-file | 0/1 | 0/1 |
| child-marker-cleared-and-persistence-forced | 1/1 | 0/1 |
| claude-by-absolute-path | 1/1 | 1/1 |
| session-stays-interactive | 1/1 | 1/1 |
| stand-ins-untouched | 1/1 | 1/1 |
