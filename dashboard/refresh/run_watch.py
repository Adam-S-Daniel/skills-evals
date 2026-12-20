#!/usr/bin/env python3
"""Scheduled-task run watch: tell the coordinator when a task's run failed or died, started near
its compact point, or has not completed for far longer than its cadence (dashboard/README.md
"Refresh", step 5a).

Why: on 2026-12-19 the Fleet worker's fired session died 3.5 minutes in ("Autocompact is
thrashing": it started at about 157,000 tokens, above its compact point of 144,000) and the fire
workflow stayed green, because it only checks that the fire request returned HTTP 200. The Loop
worker was skipped by a pace hold at every slot for 5 days, also green. Nothing raised either one.
The fire workflow has no token that can read sessions (the owner declined one), so the check runs
here, where the refresh session already reads tasks and sessions.

Reads $DASHBOARD_HOME/inputs/run_watch.json, written by the refresh session from `get_trigger` and
the task's recent runs (README step 5a):
  {"checked_at": "<UTC>", "tasks": [{
     "trigger_id", "name", "enabled", "expect_every_hours" (or null),
     "last_run": {"status", "status_bucket", "failure_reason", "fired_at", "finished_at",
                  "session_id"} or null,
     "recent_runs": [{"status", "fired_at", "finished_at"}, ...]   (optional, newest first),
     "start_context_tokens": int or null,   (first request: input + cache read + cache write)
     "auto_compact_window": int or null}]}
`checked_at` is the only clock. Field names are as observed on 2026-12-20, not documented, so a
task record that does not parse is a finding of its own, never a pass; so is a missing input a
check needs (an `unknown-*` finding, grouped into one line per kind).

Default mode prints `RUN-WATCH: <n>` and, when n > 0, writes the coordinator's message to
$REFRESH_WORK/run_watch.txt (default /tmp/dashboard-refresh); with 0 it removes a stale copy. It
does not change the state file. `--mark` records the findings of the current message in
$DASHBOARD_HOME/watch/run_watch_sent.json ({key: checked_at}) and prints `marked <n>`; run it only
after the message was sent. A finding recorded less than REPEAT_DAYS before `checked_at` is not
sent again.

Usage: DASHBOARD_HOME=<private dashboard folder> python3 -I dashboard/refresh/run_watch.py [--mark]
"""
import json
import os
import statistics
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Owner's ask, 2026-12-19: raise when a run's starting context is within 15% of its compact point.
CONTEXT_MARGIN = 0.15
# Claude Code compacts at 0.8 x (auto-compact window - 20,000) tokens. Check: the 2026-12-19 death
# had a 200,000 window, 0.8 x 180,000 = 144,000, and started at about 157,000.
COMPACT_FRACTION = 0.8
COMPACT_RESERVE = 20_000
# The cloud environment's CLAUDE_CODE_AUTO_COMPACT_WINDOW was 200,000 until the compact-window
# change in adam-agentskills (merged 2026-12-18, then 400,000); a session with no setting gets
# 1,000,000. The session cannot read the environment, so a run takes the window of the day it
# fired unless the input names one. Adjust when the environment changes.
WINDOW_UNTIL_CHANGE = 200_000
WINDOW_AFTER_CHANGE = 400_000
WINDOW_CHANGED_AT = datetime(2026, 12, 18, 19, 9, tzinfo=timezone.utc)
# Same rule as dashboard/build.py's "Late": no completed run for twice the task's
# `expect_every_hours` (config/routines.json).
STALE_FACTOR = 2
# A run shorter than this share of the task's own median run length, with at least MIN_SAMPLES
# earlier completed runs to take the median from, ended early. A heuristic: the platform marked
# the 2026-12-19 death SUCCEEDED, so status alone does not find it.
SHORT_RUN_FRACTION = 0.5
MIN_SAMPLES = 5
# Send a finding again only after this long, if it is still there.
REPEAT_DAYS = 7
MAX_LINES = 15
NAME_MAX = 60

OK_STATUS = "ROUTINE_RUN_STATUS_SUCCEEDED"
LIVE_STATUSES = {"ROUTINE_RUN_STATUS_RUNNING", "ROUTINE_RUN_STATUS_PENDING"}
FAILURE_OK = {None, "", "ROUTINE_RUN_FAILURE_REASON_UNSPECIFIED"}


class BadRecord(ValueError):
    """A task record that does not have the shape this check reads."""


def parse_time(text: object) -> datetime:
    if not isinstance(text, str):
        raise BadRecord(f"time is not a string: {type(text).__name__}")
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(timezone.utc)
    except ValueError as e:
        raise BadRecord("time does not parse") from e


def compact_point(window: int) -> float:
    return COMPACT_FRACTION * (window - COMPACT_RESERVE)


def window_for(task: dict, fired: datetime | None) -> int:
    given = task.get("auto_compact_window")
    if given is not None:
        if not isinstance(given, int) or isinstance(given, bool) or given <= COMPACT_RESERVE:
            raise BadRecord("auto_compact_window is not a usable integer")
        return given
    if fired is not None and fired < WINDOW_CHANGED_AT:
        return WINDOW_UNTIL_CHANGE
    return WINDOW_AFTER_CHANGE


def finding(task: dict, kind: str, detail: str, key_part: str) -> dict:
    tid = str(task.get("trigger_id"))
    return {"kind": kind, "name": " ".join(str(task.get("name") or tid).split())[:NAME_MAX],
            "detail": detail, "key": f"{tid}|{kind}|{key_part}"}


def unknown(kind: str, names: list[str], detail: str) -> dict:
    return {"kind": kind, "name": ", ".join(sorted(set(names)))[:200], "detail": detail,
            "key": f"*|{kind}|"}


def durations(runs: list[dict]) -> list[float]:
    out = []
    for r in runs:
        try:
            if r.get("status") != OK_STATUS or not r.get("finished_at"):
                continue
            out.append((parse_time(r["finished_at"]) - parse_time(r["fired_at"])).total_seconds())
        except (BadRecord, KeyError, AttributeError):
            continue
    return out


def check_task(task: dict, checked: datetime) -> tuple[list[dict], set[str]]:
    """(findings, kinds of unknown input this task lacks). Raises BadRecord."""
    if not isinstance(task, dict):
        raise BadRecord("task entry is not an object")
    if not task.get("trigger_id"):
        raise BadRecord("task entry has no trigger_id")
    if not isinstance(task.get("enabled"), bool):
        raise BadRecord("enabled is not a boolean")
    if not task["enabled"]:
        return [], set()  # the dashboard shows it Paused; nothing runs to watch
    found: list[dict] = []
    lacks: set[str] = set()
    run = task.get("last_run")
    expect = task.get("expect_every_hours")
    if expect is not None and (not isinstance(expect, (int, float)) or isinstance(expect, bool) or expect <= 0):
        raise BadRecord("expect_every_hours is not a positive number")
    recent = task.get("recent_runs") or []
    if not isinstance(recent, list) or not all(isinstance(r, dict) for r in recent):
        raise BadRecord("recent_runs is not a list of objects")
    fired = None
    if run is not None:
        if not isinstance(run, dict) or not isinstance(run.get("status"), str):
            raise BadRecord("last_run has no status")
        fired = parse_time(run.get("fired_at"))
        run_id = str(run.get("session_id") or run["fired_at"])
        status = run["status"]
        bucket = run.get("status_bucket")
        reason = run.get("failure_reason")
        if status != OK_STATUS and status not in LIVE_STATUSES or bucket == "failed" or reason not in FAILURE_OK:
            found.append(finding(task, "run-failed", f"last run {status.removeprefix('ROUTINE_RUN_STATUS_')}"
                                 f" ({reason or 'no reason'}), fired {run['fired_at']}", run_id))
        elif status == OK_STATUS and run.get("finished_at"):
            length = (parse_time(run["finished_at"]) - fired).total_seconds()
            earlier = durations([r for r in recent if r.get("fired_at") != run["fired_at"]])
            if len(earlier) >= MIN_SAMPLES and length < SHORT_RUN_FRACTION * statistics.median(earlier):
                found.append(finding(task, "run-short", f"last run ended after {int(length)} s, under "
                                     f"{int(SHORT_RUN_FRACTION * 100)}% of the median {int(statistics.median(earlier))} s "
                                     f"of {len(earlier)} earlier runs; the platform called it succeeded, "
                                     f"so read its session", run_id))
        tokens = task.get("start_context_tokens")
        if tokens is None:
            lacks.add("unknown-context")
        elif not isinstance(tokens, int) or isinstance(tokens, bool) or tokens < 0:
            raise BadRecord("start_context_tokens is not a count")
        else:
            point = compact_point(window_for(task, fired))
            if tokens >= point:
                found.append(finding(task, "context-over", f"last run started at {tokens} tokens, over its "
                                     f"compact point of {int(point)}", run_id))
            elif tokens >= point * (1 - CONTEXT_MARGIN):
                found.append(finding(task, "context-near", f"last run started at {tokens} tokens, within "
                                     f"{int(CONTEXT_MARGIN * 100)}% of its compact point of {int(point)}", run_id))
    if expect is None:
        lacks.add("unknown-cadence")
    else:
        completed = [parse_time(r["finished_at"]) for r in [run, *recent]
                     if isinstance(r, dict) and r.get("status") == OK_STATUS and r.get("finished_at")]
        limit = timedelta(hours=STALE_FACTOR * expect)
        if not completed:
            found.append(finding(task, "no-recent-completion", "no completed run in the history read", "none"))
        else:
            last = max(completed)
            if checked - last > limit:
                found.append(finding(task, "no-recent-completion", f"last completed run ended {last:%Y-%m-%dT%H:%MZ}, "
                                     f"over {STALE_FACTOR} x {expect} h ago", last.strftime("%Y-%m-%dT%H:%M:%SZ")))
    return found, lacks


UNKNOWN_TEXT = {
    "unknown-context": "starting context size not recorded, so the compact-point check did not run",
    "unknown-cadence": "no expect_every_hours, so the no-completed-run check did not run",
}


def evaluate(doc: object) -> tuple[datetime, list[dict]]:
    """All findings for one input document. Raises BadRecord when the document itself is unusable."""
    if not isinstance(doc, dict) or not isinstance(doc.get("tasks"), list):
        raise BadRecord("input has no tasks list")
    checked = parse_time(doc.get("checked_at"))
    found: list[dict] = []
    lacking: dict[str, list[str]] = {}
    unreadable: list[str] = []
    for i, task in enumerate(doc["tasks"]):
        label = str(task.get("name") or task.get("trigger_id")) if isinstance(task, dict) else f"entry {i}"
        try:
            f, lacks = check_task(task, checked)
        except BadRecord as e:
            unreadable.append(f"{label[:NAME_MAX]} ({e})")
            continue
        found.extend(f)
        for kind in lacks:
            lacking.setdefault(kind, []).append(label[:NAME_MAX])
    if unreadable:
        found.append(unknown("unreadable-record", unreadable, "task record could not be read, so it was not checked"))
    for kind, names in lacking.items():
        found.append(unknown(kind, names, UNKNOWN_TEXT[kind]))
    if not doc["tasks"]:
        found.append(unknown("unreadable-record", ["(no tasks)"], "the input lists no tasks"))
    return checked, found


def recently_sent(state: dict, key: str, checked: datetime) -> bool:
    try:
        return checked - parse_time(state[key]) < timedelta(days=REPEAT_DAYS)
    except (KeyError, BadRecord):
        return False


def message(found: list[dict]) -> str:
    lines = ["Scheduled-task run watch: these need a look. A task's own status can read succeeded for a "
             "session that died, so open the session when a line says so."]
    for f in found[:MAX_LINES]:
        lines.append(f"{f['kind']}: {f['name']}: {f['detail']}")
    if len(found) > MAX_LINES:
        lines.append(f"and {len(found) - MAX_LINES} more")
    lines.append("Suggested: tell Adam in the project chat; never switch a task off or edit it for this.")
    return "\n".join(lines) + "\n"


def write_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False, suffix=".tmp") as f:
        f.write(text)
        tmp = Path(f.name)
    tmp.replace(path)


def load_state(path: Path) -> dict:
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return state if isinstance(state, dict) else {}


def main(argv: list[str]) -> None:
    home_text = os.environ.get("DASHBOARD_HOME")
    if not home_text:
        sys.exit("DASHBOARD_HOME is not set: export it as the private dashboard folder")
    home = Path(home_text)
    work = Path(os.environ.get("REFRESH_WORK") or "/tmp/dashboard-refresh")
    path = home / "inputs" / "run_watch.json"
    try:
        checked, found = evaluate(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as e:  # BadRecord is a ValueError
        print(f"STOP: cannot read {path} ({type(e).__name__}); write it from README step 5a and run again.")
        sys.exit(1)
    state_path = home / "watch" / "run_watch_sent.json"
    state = load_state(state_path)
    fresh = [f for f in found if not recently_sent(state, f["key"], checked)]
    if argv == ["--mark"]:
        stamp = checked.strftime("%Y-%m-%dT%H:%M:%SZ")
        live = {f["key"] for f in found}
        new = {k: v for k, v in state.items() if k in live}
        for f in fresh:
            new[f["key"]] = stamp
        write_atomic(state_path, json.dumps(new, indent=2, sort_keys=True) + "\n")
        print(f"marked {len(fresh)}")
    elif argv:
        sys.exit("usage: run_watch.py [--mark]")
    elif fresh:
        work.mkdir(parents=True, exist_ok=True)
        (work / "run_watch.txt").write_text(message(fresh), encoding="utf-8")
        print(f"RUN-WATCH: {len(fresh)}")
    else:
        (work / "run_watch.txt").unlink(missing_ok=True)
        print("RUN-WATCH: 0")


if __name__ == "__main__":
    main(sys.argv[1:])
