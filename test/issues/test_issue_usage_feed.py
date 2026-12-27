#!/usr/bin/env python3
"""The usage feed publisher (skills-evals#1265, phase 3 step 2).

A trial summary carries a `usage_feed` block: AI Usage's usage feed port
(ai-usage-dashboard `docs/ports/usage-feed.md`, version 1), built by
`harness/usage_feed.py` from the summary's own `usage.measured` and checked by
`scripts/usage_feed_check.py`. What is pinned here:

  * `check` and `conserves` hold a block to the pinned port fixtures
    (test/fixtures/ports/usage-feed/, SOURCE names the commit), and `check`
    agrees with the pinned JSON Schema plus the port's checks beyond it;
  * `build` writes what AI Usage's collector files from a summary today: the
    Pester cases of `Get-EvalRoleTokens` and `ConvertFrom-EvalSummary` are
    cases below, and a line-by-line port of that parser is compared with the
    port's reader rules applied to the block, row by row;
  * the rows the port's own fixtures expect are the rows the publisher's
    blocks give under the port's rules, for every fixture a publisher can
    express (it writes no record tags, and a harness lists at most 32 calls);
  * the block is written in the one function that writes a summary, so a
    summary written, amended by a held judge call and finished again stores a
    block equal to a fresh build from its final `usage.measured`;
  * the ingester allows the key, removes a block that fails, counts it and
    never refuses a run for it, from a checkout of `scripts/` alone;
  * no number a run is charged moves.

The reader rules below (`feed_rows`) and the parser port (`legacy_rows`) are
written here from the port page and from `Timeline.psm1`; nothing is imported
from the other repository. Hermetic: no network, clock or sleep.
"""

from __future__ import annotations

import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

import jsonschema

TEST_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = TEST_DIR.parent
FIXTURES = TEST_DIR / "fixtures" / "ports" / "usage-feed"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(REPO_ROOT / "harness"))
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import allowance_points  # noqa: E402
from one_table import hold_one_table  # noqa: E402
import ingest_routine_results as ingest  # noqa: E402
import run_eval  # noqa: E402
import test_issue_371_conditional as t371  # noqa: E402
import test_issue_370 as t370  # noqa: E402
import test_issue_routine_eval_ingest as t_ingest  # noqa: E402
import usage_feed  # noqa: E402
import usage_feed_check as feed_check  # noqa: E402

HARNESS_DIR = REPO_ROOT / "harness"

RUN = "20261004T100000Z-aaaaaa"
SESSION = "cse_SAMPLE0000000001"


# ---------------------------------------------------------------------------
# The port's reader rules, from the port page (R5 to R10).

def split(total: int, weights: list) -> list:
    whole, run, given, out = sum(weights), 0, 0, []
    for index, weight in enumerate(weights):
        run += weight
        upto = total if index == len(weights) - 1 else total * run // whole
        out.append(upto - given)
        given = upto
    return out


def epoch_ms(stamp: str) -> int:
    moment = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    return round((moment - datetime(1970, 1, 1, tzinfo=timezone.utc)).total_seconds() * 1000)


TOKENS5 = ("input", "output", "cache_read", "cache_write_5m", "cache_write_1h")
EFFORT = re.compile(r"[a-z]{1,12}")
TARGET = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,79}")
ARM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,47}")
USD_PER_POINT = 12.35


def kept_tags(tags: dict) -> dict:
    """R10: the four tags a reader keeps, each only in the shape it takes."""
    out = {"subject": "", "target": "", "arm": "", "effort": ""}
    target = tags.get("target", "")
    if tags.get("subject") in ("skill", "guidance") and TARGET.fullmatch(target):
        out["subject"], out["target"] = tags["subject"], target
    if ARM.fullmatch(tags.get("arm", "")):
        out["arm"] = tags["arm"]
    effort = tags.get("effort", "")
    if EFFORT.fullmatch(effort) and effort != "advisor":
        out["effort"] = effort
    return out


def priced_points(model: str, tokens: dict):
    return allowance_points.entry_points(model, tokens)


def feed_rows(block: dict) -> dict:
    """The rows R5 to R8 file for a block, keyed (record, bucket, model):
    five token counts, calls, dollars shared, the four tags and how it was
    priced. Nothing for a block that does not count (R2)."""
    if block.get("billing") != "subscription":
        return {}
    rows = {}
    for record in block["records"]:
        tags = kept_tags({**block.get("tags", {}), **record.get("tags", {})})
        spans = [(epoch_ms(a), epoch_ms(b)) for a, b in record["spans"]]
        weights = [max(1, end - start) for start, end in spans]
        parts = []
        if "usage" in record:
            for entry in record["usage"]:
                tokens = {name: entry["tokens"].get(name, 0) for name in TOKENS5 + ("cache_write",)}
                size = sum(tokens.values())
                paid = entry.get("cost_usd", 0)
                if size > 0 or paid > 0:
                    parts.append({"model": feed_check.model_key(entry["model"]), "raw": entry["model"],
                                  "tokens": tokens, "size": size, "paid": paid})
            parts.sort(key=lambda part: (-part["size"], part["model"]))
        elif record.get("cost_usd", 0) > 0 and record["calls"] > 0:
            parts.append({"model": "", "raw": None, "tokens": dict.fromkeys(TOKENS5 + ("cache_write",), 0),
                          "size": 0, "paid": record["cost_usd"]})
        turns = record["calls"] or len(spans)
        for index, part in enumerate(parts):
            calls = split(max(1, turns - (len(parts) - 1)) if index == 0 else 1, weights)
            shares = {name: split(part["tokens"][name], weights) for name in part["tokens"]}
            for at, (_, end) in enumerate(spans):
                second = end // 1000
                bucket = second - second % 300
                tokens = {name: shares[name][at] for name in TOKENS5}
                tokens["cache_write_5m"] += shares["cache_write"][at]
                usd = part["paid"] * weights[at] / sum(weights)
                if not calls[at] and not any(tokens.values()) and not usd:
                    continue
                key = (record["id"], bucket, part["model"])
                row = rows.setdefault(key, {
                    "tokens": dict.fromkeys(TOKENS5, 0), "calls": 0, "usd": 0.0, **tags,
                    "raw": part["raw"], "paid": part["paid"]})
                row["calls"] += calls[at]
                row["usd"] += usd
                for name in TOKENS5:
                    row["tokens"][name] += tokens[name]
    for row in rows.values():
        raw = row.pop("raw")
        points = priced_points(raw, row["tokens"]) if raw is not None else None
        paid = row.pop("paid")
        if points is not None:
            row["basis"], row["points"] = "tokens", points
        elif paid > 0:
            row["basis"], row["points"] = "dollars", row["usd"] / USD_PER_POINT
        else:
            row["basis"], row["points"] = "none", None
    return rows


# ---------------------------------------------------------------------------
# A line-by-line port of the collector's own parser, `ConvertFrom-EvalSummary`
# (Timeline.psm1 at ai-usage-dashboard a4db270), for the rows a summary files.

def _epoch(value):
    if not isinstance(value, str):
        return None
    try:
        moment = datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return None
    return int((moment - datetime(1970, 1, 1)).total_seconds())


def _name(model: str) -> str:
    return re.sub(r"-\d{8}$", "", re.sub(r"\[.*\]$", "", model))


def _role_tokens(block: dict):
    """`Get-EvalRoleTokens`: {model: [input, 5m write, 1h write, read, output]}."""
    use, writes, total = {}, {}, 0
    models = block.get("models")
    for name in sorted(models):
        counts = models[name]
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._\[\]-]{0,79}", name) or not isinstance(counts, dict):
            return None
        figures = [feed_check.count(counts.get(key)) for key in (
            "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")]
        if None in figures:
            return None
        inp, wrote, back, out = figures
        model = _name(name)
        if model not in use:
            use[model] = [0] * 5
            writes[model] = 0
        use[model][0] += inp
        use[model][3] += back
        use[model][4] += out
        writes[model] += wrote
        total += wrote
    kinds = block.get("cache_creation")
    five = feed_check.count(kinds.get("ephemeral_5m_input_tokens")) if isinstance(kinds, dict) else None
    hour = feed_check.count(kinds.get("ephemeral_1h_input_tokens")) if isinstance(kinds, dict) else None
    if five is None or hour is None:
        five, hour = total, 0
    order = sorted(use, key=lambda m: (-writes[m], m))
    one = None
    if five + hour < total:
        one = next((m for m in order if writes[m] == five + hour), None)
    left = hour
    for model in order:
        w = writes[model]
        h = (min(w, hour) if model == one else 0) if one else min(w, left)
        left -= h
        use[model][1], use[model][2] = w - h, h
    return use


def legacy_rows(summary: dict):
    """The rows the collector files from `summary`: {(bucket, role, model):
    {k, n, usd, effort}} plus the entry fields, or None when it files nothing."""
    about = summary.get("run")
    measured = (summary.get("usage") or {}).get("measured")
    if not isinstance(about, dict) or not isinstance(measured, dict):
        return None
    if about.get("billing") != "subscription" or measured.get("scope") != "trial":
        return None
    run = about.get("id")
    if not isinstance(run, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", run):
        return None
    session = about.get("session_id")
    if not isinstance(session, str) or not re.fullmatch(r"cse_[A-Za-z0-9]{8,80}", session):
        session = None
    effort = (summary.get("harness") or {}).get("effort")
    if not isinstance(effort, str) or not re.fullmatch(r"[a-z]{1,12}", effort) or effort == "advisor":
        effort = ""
    place = about.get("location") if isinstance(about.get("location"), str) else ""
    subject = target = ""
    if summary.get("subject") == "guidance":
        if isinstance(summary.get("section"), str) and TARGET.fullmatch(summary["section"]):
            subject, target = "guidance", summary["section"]
    elif isinstance(summary.get("skill"), str) and TARGET.fullmatch(summary["skill"]):
        subject, target = "skill", summary["skill"]
    arm = summary.get("arm") if isinstance(summary.get("arm"), str) and ARM.fullmatch(summary["arm"]) else ""
    spans, seen = {}, 0
    for call in measured.get("calls") or []:
        if not isinstance(call, dict):
            continue
        seen += 1
        if seen > 64:
            return None
        role = call.get("role")
        at = _epoch(call["ended_at"] if call.get("ended_at") is not None else call.get("started_at"))
        if not isinstance(role, str) or not re.fullmatch(r"[a-z][a-z0-9_-]{0,23}", role) or at is None:
            continue
        spans.setdefault(role, []).append((at, max(1, feed_check.count(call.get("duration_ms")) or 0)))
    end = _epoch(measured.get("ended_at") if measured.get("ended_at") is not None
                 else (summary.get("usage") or {}).get("ended_at"))
    rows, roles = {}, 0
    for role in sorted(measured):
        block = measured[role]
        if not re.fullmatch(r"[a-z][a-z0-9_-]{0,23}", role) or not isinstance(block, dict):
            continue
        models = block.get("models")
        named = isinstance(models, dict) and len(models) > 0
        if named:
            roles += 1
            if roles > 8 or len(models) > 8:
                return None
        use = _role_tokens(block) if named else None
        cost = {}
        if use:
            for name, entry in models.items():
                paid = feed_check.dollars(entry.get("cost_usd"))
                if paid:
                    cost[_name(name)] = cost.get(_name(name), 0.0) + paid
        else:
            paid = feed_check.dollars(block.get("cost_usd"))
            if not paid or not feed_check.count(block.get("calls")):
                continue
            if not named:
                roles += 1
                if roles > 8:
                    return None
            use, cost = {"": [0] * 5}, {"": paid}
        at = list(spans.get(role, [])) or ([(end, 1)] if end is not None else [])
        size = {model: sum(use[model]) for model in use}
        names = sorted((m for m in use if size[m] > 0 or cost.get(m, 0) > 0), key=lambda m: (-size[m], m))
        if not at or not names:
            continue
        turns = feed_check.count(block.get("num_turns")) or feed_check.count(block.get("calls")) or len(at)
        turns = min(turns, 100000)
        weights = [w for _, w in at]
        for model in names:
            n = split(max(1, turns - (len(names) - 1)) if model == names[0] else 1, weights)
            parts = [split(use[model][slot], weights) for slot in range(5)]
            for i, (when, weight) in enumerate(at):
                k = [parts[slot][i] for slot in range(5)]
                usd = cost.get(model, 0.0) * weight / sum(weights)
                if not n[i] and not sum(k) and not usd:
                    continue
                key = (when - when % 300, role, model)
                row = rows.setdefault(key, {"k": [0] * 5, "n": 0, "usd": 0.0, "effort": effort})
                row["n"] += n[i]
                row["usd"] += usd
                row["k"] = [a + b for a, b in zip(row["k"], k)]
    if len(rows) > 200:
        return None
    return {"run": run, "session": session, "place": place, "subject": subject, "target": target,
            "arm": arm, "rows": rows}


def feed_view(block: dict):
    """`feed_rows` of a block as `legacy_rows` shapes its answer."""
    if block is None:
        return None
    tags = kept_tags(block.get("tags", {}))
    rows = {}
    for (record, bucket, model), row in feed_rows(block).items():
        rows[(bucket, record, model)] = {
            "k": [row["tokens"][name] for name in ("input", "cache_write_5m", "cache_write_1h", "cache_read", "output")],
            "n": row["calls"], "usd": row["usd"], "effort": row["effort"]}
    return {"run": block["group"], "session": block.get("session"), "subject": tags["subject"],
            "target": tags["target"], "arm": tags["arm"], "rows": rows}


# ---------------------------------------------------------------------------
# A trial summary as the harness writes it, with invented figures: the same
# `New-Summary` the Pester cases of AI Usage use. A model's figures are input,
# cache writes, cache reads, output.

def role_block(models: dict, split_kinds, turns, cost=0.01) -> dict:
    return {"calls": 1, "duration_ms": 1000, "num_turns": turns, "cost_usd": cost,
            "cost_basis": "list",
            "models": {name: {"input_tokens": t[0], "output_tokens": t[3],
                              "cache_read_input_tokens": t[2],
                              "cache_creation_input_tokens": t[1], "cost_usd": 0.01}
                       for name, t in models.items()},
            "cache_creation": {"ephemeral_5m_input_tokens": split_kinds[0],
                               "ephemeral_1h_input_tokens": split_kinds[1]},
            "reasons": {}}


def new_summary(*, billing="subscription", scope="trial", run=RUN, session=SESSION,
                agent=None, kinds=(0, 20), turns=4, agent_end="2026-10-04T10:01:30Z",
                judge=None, judge_end="2026-10-04T10:07:10Z", calls="list") -> dict:
    agent = {"claude-sonnet-5-5": (10, 20, 1000, 100)} if agent is None else agent
    judge = {"claude-haiku-5-5": (5, 0, 0, 7)} if judge is None else judge
    measured = {"scope": scope, "started_at": "2026-10-04T10:01:00Z", "ended_at": judge_end,
                "meter": {"snapshots": [], "omitted": 0}}
    listed = []
    if agent:
        measured["agent"] = role_block(agent, kinds, turns)
        listed.append({"role": "agent", "index": 0, "started_at": "2026-10-04T10:01:00Z",
                       "ended_at": agent_end, "duration_ms": 30000, "outcome": "ok"})
    if judge:
        measured["judge"] = role_block(judge, (0, 0), 1)
        listed.append({"role": "judge", "index": 0, "started_at": "2026-10-04T10:07:00Z",
                       "ended_at": judge_end, "duration_ms": 10000, "outcome": "ok"})
    measured["calls"] = listed if calls == "list" else calls
    about = {"schema_version": 1, "runner": "routine", "location": "cloud", "id": run}
    if billing:
        about["billing"] = billing
    if session:
        about["session_id"] = session
    return {"arm": "with", "skill": "sample-skill", "agent": {"note": "SECRET-REPLY"},
            "harness": {"name": "claude-code", "effort": None}, "run": about,
            "usage": {"schema_version": 1, "started_at": "2026-10-04T10:00:30Z",
                      "ended_at": judge_end, "measured": measured}}


def build_for(summary: dict, base_bytes=None):
    return usage_feed.build(summary["usage"]["measured"], summary["run"],
                            usage_feed.tags_from_summary(summary), base_bytes=base_bytes)


def read_string(summary: dict) -> str:
    """The Pester cases' own view: `model=k/n` of each row, models in order."""
    rows = feed_rows(build_for(summary))
    return " ".join(f"{model}={','.join(str(row['tokens'][name]) for name in ('input', 'cache_write_5m', 'cache_write_1h', 'cache_read', 'output'))}/{row['calls']}"
                    for (_, _, model), row in sorted(rows.items(), key=lambda kv: kv[0][2]))


def view_tested(summary: dict) -> str:
    block = build_for(summary)
    view = feed_view(block)
    return f"{view['subject']}/{view['target']}/{view['arm']} {len(view['rows'])}"


# ---------------------------------------------------------------------------

class PortFixtureTests(unittest.TestCase):
    """The pinned fixtures: `check` and `conserves` against what the port says."""

    schema = json.loads((FIXTURES / "schema.json").read_text(encoding="utf-8"))

    def cases(self, prefix: str):
        return sorted(p for p in FIXTURES.glob(f"{prefix}-*.summary.json"))

    def block(self, path: Path):
        return json.loads(path.read_text(encoding="utf-8"))["usage_feed"]

    def test_the_pin_names_a_commit_and_holds_every_case(self):
        source = (FIXTURES / "SOURCE").read_text(encoding="utf-8")
        self.assertRegex(source, r"commit:\s+[0-9a-f]{40}\n")
        names = {p.name[:-len(".summary.json")] for p in FIXTURES.glob("*.summary.json")}
        self.assertEqual(names, {p.name[:-len(".expected.json")] for p in FIXTURES.glob("*.expected.json")})
        self.assertGreaterEqual(len(self.cases("valid")), 17)
        self.assertGreaterEqual(len(self.cases("invalid")), 15)
        self.assertEqual(len(self.cases("limit")), 4)

    def test_every_valid_fixture_passes_and_agrees_with_the_schema(self):
        for path in self.cases("valid"):
            with self.subTest(case=path.name):
                doc = json.loads(path.read_text(encoding="utf-8"))
                jsonschema.validate(doc, self.schema)
                self.assertEqual(feed_check.check(doc["usage_feed"]), [])

    def test_every_invalid_fixture_fails_where_the_schema_does(self):
        for path in self.cases("invalid"):
            with self.subTest(case=path.name):
                doc = json.loads(path.read_text(encoding="utf-8"))
                with self.assertRaises(jsonschema.ValidationError):
                    jsonschema.validate(doc, self.schema)
                self.assertNotEqual(feed_check.check(doc["usage_feed"]), [])

    def test_every_limit_fixture_passes_the_schema_and_fails_its_own_rule(self):
        names = {"size": "(size)", "span-order": "(span-order)", "model-twice": "(model-twice)",
                 "record-id-twice": "(record-id-twice)"}
        for path in self.cases("limit"):
            with self.subTest(case=path.name):
                doc = json.loads(path.read_text(encoding="utf-8"))
                jsonschema.validate(doc, self.schema)
                rule = json.loads(path.with_name(path.name.replace("summary", "expected")).read_text(
                    encoding="utf-8"))["rule"]
                problems = feed_check.check(doc["usage_feed"])
                self.assertTrue(any(names[rule] in p for p in problems), (rule, problems))

    def test_the_size_cap_is_the_port_s_to_the_byte(self):
        at = self.block(FIXTURES / "valid-at-size-cap.summary.json")
        self.assertEqual(feed_check.compact_bytes(at), 16384)
        over = self.block(FIXTURES / "limit-over-size-cap.summary.json")
        self.assertEqual(feed_check.compact_bytes(over), 16385)

    def test_a_problem_names_a_path_and_never_a_value(self):
        block = copy.deepcopy(self.block(FIXTURES / "valid-single-record.summary.json"))
        block["group"] = "SECRET value with spaces"
        block["records"][0]["usage"][0]["model"] = "SECRET model!"
        problems = feed_check.check(block)
        self.assertTrue(problems)
        self.assertNotIn("SECRET", " ".join(problems))

    def test_check_refuses_what_is_not_a_block(self):
        for odd in (None, [], "x", 1, {}, {"v": 1, "group": "g"}):
            with self.subTest(odd=odd):
                self.assertNotEqual(feed_check.check(odd), [])
        block = copy.deepcopy(self.block(FIXTURES / "valid-single-record.summary.json"))
        for edit in (lambda b: b.update(extra=1), lambda b: b["records"][0].update(extra=1),
                     lambda b: b["records"][0]["usage"][0].update(extra=1),
                     lambda b: b["records"][0]["usage"][0]["tokens"].update(extra=1),
                     lambda b: b.update(v=True), lambda b: b.update(v=1.5),
                     lambda b: b["records"][0].update(calls=True),
                     lambda b: b["records"][0]["usage"][0]["tokens"].update(input=1.5),
                     lambda b: b["records"][0]["usage"][0].update(cost_usd=float("nan")),
                     lambda b: b["records"][0]["spans"][0].__setitem__(0, "2026-02-30T00:00:00Z"),
                     lambda b: b.update(publisher={"table": "t"})):
            odd = copy.deepcopy(block)
            edit(odd)
            with self.subTest(edit=edit):
                self.assertNotEqual(feed_check.check(odd), [])

    def test_the_reader_rules_written_here_reproduce_the_ports_expected_rows(self):
        """Pins `feed_rows` to the port: if these rules drifted, the equality
        tests below would prove nothing."""
        hold_one_table(self)
        self.assertEqual(allowance_points.table()["id"], "2026-11-20")
        for path in self.cases("valid"):
            with self.subTest(case=path.name):
                expected = json.loads(path.with_name(path.name.replace("summary", "expected")).read_text(
                    encoding="utf-8"))
                got = feed_rows(self.block(path))
                want = {(r["record"], epoch_ms(r["bucket"]) // 1000, r["model"]): r for r in expected["rows"]}
                self.assertEqual(set(got), set(want))
                for key, row in want.items():
                    mine = got[key]
                    self.assertEqual(mine["tokens"], row["tokens"])
                    self.assertEqual(mine["calls"], row["calls"])
                    self.assertEqual(mine["basis"], row["basis"])
                    for tag in ("subject", "target", "arm", "effort"):
                        self.assertEqual(mine[tag], row[tag])
                    if row["points"] is None:
                        self.assertIsNone(mine["points"])
                    else:
                        self.assertAlmostEqual(mine["points"], row["points"], delta=1e-9 * max(1, row["points"]))
                    if row["basis"] == "dollars":
                        self.assertAlmostEqual(mine["usd"], row["usd"], places=12)

    def test_conserves_holds_a_block_to_its_measured_tokens(self):
        summary = new_summary(agent={"claude-sonnet-5-5": (10, 20, 1000, 100),
                                     "claude-haiku-5-5-20261001": (1, 300, 0, 2)})
        measured = summary["usage"]["measured"]
        block = build_for(summary)
        self.assertEqual(feed_check.conserves(block, measured), [])
        for edit in (lambda b: b["records"][0]["usage"][0]["tokens"].update(input=999),
                     lambda b: b["records"][0]["usage"][0]["tokens"].update(output=999),
                     lambda b: b["records"][0]["usage"][0]["tokens"].update(cache_read=999),
                     lambda b: b["records"][0]["usage"][0]["tokens"].update(cache_write_1h=999),
                     lambda b: b["records"][0]["usage"][0].update(model="claude-other"),
                     lambda b: b["records"].pop(0),
                     lambda b: b["records"].append(
                         {"id": "ghost", "calls": 1, "spans": [["2026-10-04T10:00:00Z", "2026-10-04T10:00:01Z"]]}),
                     lambda b: b["records"][0].pop("usage")):
            odd = copy.deepcopy(block)
            edit(odd)
            with self.subTest(edit=edit):
                self.assertNotEqual(feed_check.conserves(odd, measured), [])
        # Three kinds of write that add up to the measured total conserve, however split.
        moved = copy.deepcopy(block)
        for entry in moved["records"][0]["usage"]:
            tokens = entry["tokens"]
            tokens["cache_write"] = tokens.pop("cache_write_5m") + tokens["cache_write_1h"]
            tokens["cache_write_1h"] = 0
        self.assertEqual(feed_check.conserves(moved, measured), [])
        self.assertNotEqual(feed_check.conserves(block, {**measured, "agent": {"models": {}}}), [])
        self.assertNotEqual(feed_check.conserves(block, None), [])


class PesterCaseTests(unittest.TestCase):
    """The Pester cases of `Get-EvalRoleTokens` and `ConvertFrom-EvalSummary`
    (ai-usage-dashboard collector/tests/Timeline.Tests.ps1), held to `build`:
    the rows the port's rules file from the block are the rows those cases
    expect from the parser."""

    def test_a_roles_cache_writes_take_the_kind_the_summary_says(self):
        self.assertEqual(read_string(self.alone(kinds=(20, 0))),
                         "claude-sonnet-5-5=10,20,0,1000,100/4")
        # The split is one model's writes: the other's are not in it.
        both = {"claude-sonnet-5-5": (10, 20, 1000, 100), "claude-haiku-5-5-20261001": (1, 300, 0, 2)}
        self.assertEqual(read_string(self.alone(both, (0, 20))),
                         "claude-haiku-5-5=1,300,0,0,2/1 claude-sonnet-5-5=10,0,20,1000,100/3")
        # The split is all of the role's writes.
        both = {"claude-sonnet-5-5": (10, 20, 1000, 100), "claude-haiku-5-5": (1, 300, 0, 2)}
        self.assertEqual(read_string(self.alone(both, (0, 320))),
                         "claude-haiku-5-5=1,0,300,0,2/1 claude-sonnet-5-5=10,0,20,1000,100/3")

    def alone(self, agent=None, kinds=(0, 20)):
        summary = new_summary(agent=agent, kinds=kinds)
        del summary["usage"]["measured"]["judge"]
        summary["usage"]["measured"]["calls"] = [c for c in summary["usage"]["measured"]["calls"]
                                                 if c["role"] == "agent"]
        return summary

    def test_a_figure_that_is_not_a_count_or_a_name_no_model_has_leaves_calls_under_no_model(self):
        for name, figures in (("claude-sonnet-5-5", (10, -20, 1000, 100)),
                              ("claude sonnet|5", (10, 20, 1000, 100))):
            with self.subTest(name=name):
                self.assertEqual(read_string(new_summary(agent={name: figures})),
                                 "=0,0,0,0,0/4 claude-haiku-5-5=5,0,0,0,7/1")
                record = {r["id"]: r for r in build_for(new_summary(agent={name: figures}))["records"]}["agent"]
                self.assertNotIn("usage", record)
                self.assertEqual(record["cost_usd"], 0.01)

    def test_a_roles_tokens_are_shared_among_its_calls_by_how_long_each_ran(self):
        summary = new_summary(judge={}, calls=[
            {"role": "agent", "index": 0, "started_at": "2026-10-04T10:01:00Z",
             "ended_at": "2026-10-04T10:02:00Z", "duration_ms": 60000},
            {"role": "agent", "index": 1, "started_at": "2026-10-04T10:11:00Z",
             "ended_at": "2026-10-04T10:13:00Z", "duration_ms": 120000}])
        rows = feed_rows(build_for(summary))
        base = 1791108000  # 2026-10-04T10:00:00Z
        got = sorted((bucket - base, ",".join(str(r["tokens"][n]) for n in (
            "input", "cache_write_5m", "cache_write_1h", "cache_read", "output")), r["calls"])
            for (_, bucket, _), r in rows.items())
        self.assertEqual(got, [(0, "3,0,6,333,33", 1), (600, "7,0,14,667,67", 3)])
        # With no list of calls, the trial's own end is the time.
        rows = feed_rows(build_for(new_summary(judge={}, calls=None)))
        self.assertEqual([bucket for (_, bucket, _) in rows], [base + 300])

    def test_what_was_tested_and_the_arm_are_the_summarys_own_words(self):
        def read(**change):
            summary = new_summary()
            for key, value in change.items():
                if value is None:
                    summary.pop(key, None)
                else:
                    summary[key] = value
            return view_tested(summary)
        self.assertEqual(read(), "skill/sample-skill/with 2")
        self.assertEqual(read(skill="sample-bundle:sample-skill"), "skill/sample-bundle:sample-skill/with 2")
        self.assertEqual(read(skill="s" * 80), f"skill/{'s' * 80}/with 2")
        for odd in ("s" * 81, "sample-skill\n", "sample skill", 7, ["sample-skill"], None):
            self.assertEqual(read(skill=odd), "//with 2", odd)
        self.assertEqual(read(arm="a" * 48), f"skill/sample-skill/{'a' * 48} 2")
        for odd in ("a" * 49, "with\n", None):
            self.assertEqual(read(arm=odd), "skill/sample-skill/ 2", odd)
        self.assertEqual(read(subject="guidance", section="sample-section"), "guidance/sample-section/with 2")
        self.assertEqual(read(subject="guidance"), "//with 2")
        self.assertEqual(read(subject="guidance", section=["sample-section"]), "//with 2")
        self.assertEqual(read(subject="Guidance", section="sample-section"), "skill/sample-skill/with 2")

    def test_the_effort_is_the_harness_s_and_only_in_the_collectors_shape(self):
        for effort, want in (("high", "high"), ("advisor", None), ("High", None), ("high\n", None),
                             ("x" * 13, None), (7, None), (None, None)):
            summary = new_summary()
            summary["harness"]["effort"] = effort
            self.assertEqual(build_for(summary).get("tags", {}).get("effort"), want, effort)

    def test_a_run_that_counts_nothing_gets_no_block_or_a_block_that_counts_nothing(self):
        self.assertIsNone(build_for(new_summary(scope="arm", calls=None)))
        self.assertEqual(feed_rows(build_for(new_summary(billing="api"))), {})
        self.assertEqual(feed_rows(build_for(new_summary(billing=""))), {})
        for odd in ("r" * 129, "r1\n", "r|x"):
            self.assertIsNone(build_for(new_summary(run=odd)), odd)
        self.assertEqual(len(build_for(new_summary(run="r" * 128))["group"]), 128)
        self.assertNotIn("session", build_for(new_summary(session="cse_SAMPLE0000000001\n")))
        self.assertNotIn("session", build_for(new_summary(session="not a session")))

    def test_a_name_that_is_also_a_dictionary_member_is_a_name_and_a_file_with_more_than_a_harness_writes_has_no_block(self):
        def total(summary):
            block = build_for(summary)
            if block is None:
                return "none"
            rows = feed_rows(block).values()
            return ",".join(str(sum(r["tokens"][n] for r in rows)) for n in (
                "input", "cache_write_5m", "cache_write_1h", "cache_read", "output"))
        odd = {"Count": (1, 0, 0, 1), "Keys": (2, 0, 0, 2), "claude-sonnet-5-5": (10, 20, 1000, 100)}
        self.assertEqual(total(new_summary(judge={}, agent=odd)), "13,0,20,1000,103")

        def more(roles):
            summary = new_summary(judge={})
            for role in roles:
                summary["usage"]["measured"][role] = copy.deepcopy(summary["usage"]["measured"]["agent"])
            return summary
        self.assertEqual(total(more(["keys", "count"])), "30,0,60,3000,300")
        self.assertEqual(total(more(["Keys", "Count"])), "10,0,20,1000,100")
        self.assertEqual(total(more([f"role{n}" for n in range(1, 8)])), "80,0,160,8000,800")
        self.assertEqual(total(more([f"role{n}" for n in range(1, 9)])), "none")
        nine = {f"claude-sample-{n}": (1, 0, 0, 1) for n in range(1, 10)}
        self.assertEqual(total(new_summary(judge={}, agent=nine, kinds=(0, 0))), "none")
        listed = [{"role": "agent", "index": n, "started_at": "2026-10-04T10:01:00Z",
                   "ended_at": "2026-10-04T10:02:00Z", "duration_ms": 1000} for n in range(65)]
        self.assertEqual(total(new_summary(judge={}, calls=listed)), "none")
        self.assertEqual(total(new_summary(judge={}, calls=listed[:64])), "10,0,20,1000,100")
        spread = [{"role": "agent", "index": n, "started_at": f"2026-10-04T{10 + (5 * n - 1) // 60:02d}:{(5 * n - 1) % 60:02d}:00Z",
                   "ended_at": f"2026-10-04T{10 + (5 * n) // 60:02d}:{(5 * n) % 60:02d}:00Z", "duration_ms": 1000}
                  for n in range(1, 33)]
        six = {f"claude-sample-{n}": (32, 0, 0, 32) for n in range(1, 7)}
        eight = {f"claude-sample-{n}": (32, 0, 0, 32) for n in range(1, 9)}
        self.assertEqual(total(new_summary(judge={}, agent=six, kinds=(0, 0), calls=spread)), "192,0,0,0,192")
        self.assertEqual(total(new_summary(judge={}, agent=eight, kinds=(0, 0), calls=spread)), "none")

    def test_calls_priced_from_what_they_cost(self):
        def cost_only(cost, made=1):
            summary = new_summary()
            summary["usage"]["measured"]["judge"] = {
                "calls": made, "duration_ms": 1000, "num_turns": None, "cost_usd": cost,
                "cost_basis": None, "models": None, "cache_creation": None, "reasons": {}}
            return summary

        def judge_rows(summary):
            block = build_for(summary)
            return [k for k in feed_rows(block) if k[0] == "judge"]
        self.assertEqual(len(judge_rows(cost_only(0.5))), 1)
        row = feed_rows(build_for(cost_only(0.5)))
        key = next(k for k in row if k[0] == "judge")
        self.assertEqual((key[2], row[key]["calls"], row[key]["tokens"]["input"], row[key]["usd"]), ("", 1, 0, 0.5))
        self.assertEqual((row[key]["basis"], row[key]["points"]), ("dollars", 0.5 / USD_PER_POINT))
        for cost in (None, 0, -1, "much", True, 1e9):
            self.assertEqual(judge_rows(cost_only(cost)), [], cost)
        for made in (0, None):
            self.assertEqual(judge_rows(cost_only(0.5, made)), [], made)
        # The agent's calls count all the same, and a role with calls and neither says so.
        self.assertEqual(len(feed_rows(build_for(cost_only(None)))), 1)
        neither = {r["id"]: r for r in build_for(cost_only(None))["records"]}["judge"]
        self.assertEqual(sorted(neither), ["calls", "id", "spans"])

    def test_a_model_with_no_weights_is_priced_from_its_dollars_and_its_tokens_are_kept(self):
        summary = new_summary(judge={"claude-haiku-5-5": (5, 0, 0, 7), "claude-haiku-4-9": (3, 0, 0, 4)})
        rows = {k[2]: r for k, r in feed_rows(build_for(summary)).items() if k[0] == "judge"}
        self.assertEqual(rows["claude-haiku-5-5"]["basis"], "tokens")
        self.assertEqual(rows["claude-haiku-4-9"]["basis"], "dollars")
        self.assertEqual(rows["claude-haiku-4-9"]["tokens"]["input"], 3)
        self.assertEqual(rows["claude-haiku-4-9"]["usd"], 0.01)


class EquivalenceTests(unittest.TestCase):
    """The collector's parser (ported above) and the port's rules applied to
    the block give the same rows, entry fields and place, on summaries of every
    shape the cases above and the harness make."""

    def assertSame(self, summary: dict):
        old = legacy_rows(summary)
        block = build_for(summary)
        if old is None or not old["rows"]:
            self.assertEqual(feed_rows(block) if block else {}, {})
            return
        self.assertIsNotNone(block)
        new = feed_view(block)
        self.assertEqual((new["run"], new["session"], new["subject"], new["target"], new["arm"]),
                         (old["run"], old["session"], old["subject"], old["target"], old["arm"]))
        self.assertEqual(set(new["rows"]), set(old["rows"]))
        for key, row in old["rows"].items():
            self.assertEqual(new["rows"][key]["k"], row["k"], key)
            self.assertEqual(new["rows"][key]["n"], row["n"], key)
            self.assertEqual(new["rows"][key]["effort"], row["effort"], key)
            self.assertAlmostEqual(new["rows"][key]["usd"], row["usd"], places=12)
        place = block.get("location")
        if not block.get("session"):
            self.assertEqual(place, old["place"] if old["place"] in ("cloud", "local") else None)

    def test_the_cases_of_the_pester_file(self):
        both = {"claude-sonnet-5-5": (10, 20, 1000, 100), "claude-haiku-5-5-20261001": (1, 300, 0, 2)}
        cases = [new_summary(), new_summary(kinds=(20, 0)), new_summary(kinds=(0, 0)),
                 new_summary(agent=both, kinds=(0, 20)), new_summary(agent=both, kinds=(0, 320)),
                 new_summary(agent=both, kinds=(300, 20)), new_summary(agent=both, kinds=(5, 5)),
                 new_summary(agent=both, kinds=(0, 0)), new_summary(agent=both, kinds=(500, 500)),
                 new_summary(agent={"claude-sonnet-5-5": (10, -20, 1000, 100)}),
                 new_summary(agent={"claude sonnet|5": (10, 20, 1000, 100)}),
                 new_summary(session="", run="local-20261004-a"), new_summary(calls=None),
                 new_summary(judge={"claude-haiku-5-5": (5, 0, 0, 7), "claude-haiku-4-9": (3, 0, 0, 4)}),
                 new_summary(agent={"a[1m]": (1, 2, 3, 4), "a": (5, 6, 7, 8), "a-20261001": (9, 10, 11, 12)}),
                 new_summary(billing="api"), new_summary(scope="arm", calls=None)]
        guidance = new_summary()
        guidance.pop("skill")
        guidance.update(subject="guidance", section="sample-section", arm="with_guidance_full")
        guidance["harness"]["effort"] = "high"
        cases.append(guidance)
        for index, summary in enumerate(cases):
            with self.subTest(case=index):
                self.assertSame(summary)

    def test_summaries_that_vary_every_figure_the_parser_reads(self):
        # A fixed, deterministic walk through the figures' shapes: no random source.
        names = ["claude-opus-5-5", "claude-opus-5-5[1m]", "claude-sonnet-5-5-20261001", "claude-haiku-5-5", "m-4"]
        for seed in range(160):
            pick = [names[(seed + i * 3) % len(names)] for i in range(1 + seed % 4)]
            agent = {name: ((seed * 7 + i) % 90, (seed * 13 + 5 * i) % 400, (seed * 11 + i) % 9000, (seed + 3 * i) % 70)
                     for i, name in enumerate(dict.fromkeys(pick))}
            total = sum(v[1] for v in agent.values())
            kinds = [(0, total), (total, 0), (0, 0), (total // 3, total // 5), (list(agent.values())[0][1], 0),
                     (0, list(agent.values())[-1][1])][seed % 6]
            summary = new_summary(agent=agent, kinds=kinds, turns=seed % 7, session=SESSION if seed % 3 else "",
                                  agent_end=f"2026-10-04T10:{(seed * 7) % 50 + 2:02d}:{seed % 60:02d}Z")
            summary["usage"]["measured"]["agent"]["calls"] = 1 + seed % 3
            if seed % 5 == 0:
                summary["usage"]["measured"]["agent"]["num_turns"] = None
            if seed % 11 == 0:
                summary["usage"]["measured"]["agent"]["cost_usd"] = None
                for model in summary["usage"]["measured"]["agent"]["models"].values():
                    model["cost_usd"] = None
            if seed % 4 == 0:
                summary["usage"]["measured"]["calls"] += [
                    {"role": "agent", "index": 1, "started_at": "2026-10-04T10:03:00Z",
                     "ended_at": f"2026-10-04T10:{4 + seed % 30:02d}:00Z", "duration_ms": 1 + seed * 997}]
            if seed % 13 == 0:
                summary["usage"]["measured"]["calls"] = None
            with self.subTest(seed=seed):
                self.assertSame(summary)


class FixtureExpectationTests(unittest.TestCase):
    """The rows the port's own fixtures expect, from the blocks the publisher
    builds for the measured use each fixture stands for."""

    #: Cases a publisher does not write the way the fixture does, each with its
    #: reason; a case moving into or out of this table is a change to make on purpose.
    SKIPPED = {
        "valid-multi-span-sharing": "a record's own `effort` tag: the publisher writes no record tags",
        "valid-caps-at-limit": "64 spans in a record: a harness lists 32 calls, and the collector reads no more than 64 in all",
        "valid-at-size-cap": "a block of 16 KB: the summary would pass the 48 KB bound with the harness's own sections",
        "valid-unknown-model-priced-from-cost": "one model's 1-hour writes and another's 5-minute writes: the harness records the split per role, not per model",
    }

    def measured_for(self, block: dict):
        """The `usage.measured` and `run` a publisher would have had to build `block`."""
        measured = {"scope": "trial", "started_at": None, "ended_at": None, "calls": [],
                    "meter": {"snapshots": [], "omitted": 0}, "reasons": {}}
        latest = 0
        for record in block["records"]:
            role = {"calls": 0, "duration_ms": 0, "num_turns": record["calls"] or None, "cost_usd": record.get("cost_usd"),
                    "cost_basis": None, "models": None, "cache_creation": None, "reasons": {}}
            ends = []
            for start, end in record["spans"]:
                length = epoch_ms(end) - epoch_ms(start)
                measured["calls"].append({"role": record["id"], "index": len(ends), "started_at": start,
                                          "ended_at": end[:19] + "Z", "duration_ms": length, "outcome": "ok"})
                ends.append(end)
                latest = max(latest, epoch_ms(end))
            role["calls"] = record["calls"]
            if "usage" in record:
                role["models"] = {}
                five = hour = 0
                for entry in record["usage"]:
                    t = entry["tokens"]
                    five += t.get("cache_write_5m", 0)
                    hour += t.get("cache_write_1h", 0)
                    role["models"][entry["model"]] = {
                        "input_tokens": t.get("input", 0), "output_tokens": t.get("output", 0),
                        "cache_read_input_tokens": t.get("cache_read", 0),
                        "cache_creation_input_tokens": sum(t.get(n, 0) for n in (
                            "cache_write_5m", "cache_write_1h", "cache_write")),
                        "cost_usd": entry.get("cost_usd")}
                role["cache_creation"] = {"ephemeral_5m_input_tokens": five, "ephemeral_1h_input_tokens": hour}
            measured[record["id"]] = role
        measured["ended_at"] = datetime.fromtimestamp(latest // 1000, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        run = {"id": block["group"], "billing": block.get("billing")}
        if block.get("session"):
            run["session_id"] = block["session"]
        if block.get("location"):
            run["location"] = block["location"]
        tags = block.get("tags", {})
        summary = {"arm": tags.get("arm"), "harness": {"effort": tags.get("effort")}}
        if tags.get("subject") == "guidance":
            summary.update(subject="guidance", section=tags.get("target"))
        elif tags.get("subject") == "skill":
            summary["skill"] = tags.get("target")
        return measured, run, summary

    def test_the_publishers_block_files_the_rows_the_port_expects(self):
        checked = []
        for path in sorted(FIXTURES.glob("valid-*.summary.json")):
            case = path.name[:-len(".summary.json")]
            block = json.loads(path.read_text(encoding="utf-8"))["usage_feed"]
            expected = json.loads(path.with_name(f"{case}.expected.json").read_text(encoding="utf-8"))
            if case in self.SKIPPED:
                continue
            with self.subTest(case=case):
                measured, run, summary = self.measured_for(block)
                built = usage_feed.build(measured, run, usage_feed.tags_from_summary(summary))
                self.assertIsNotNone(built)
                self.assertEqual(feed_check.check(built), [])
                self.assertEqual(feed_check.conserves(built, measured), [])
                got = feed_rows(built)
                want = {(r["record"], epoch_ms(r["bucket"]) // 1000, r["model"]): r for r in expected["rows"]}
                self.assertEqual(set(got), set(want))
                for key, row in want.items():
                    self.assertEqual(got[key]["tokens"], row["tokens"], key)
                    self.assertEqual(got[key]["calls"], row["calls"], key)
                    self.assertEqual(got[key]["basis"], row["basis"], key)
                    for tag in ("subject", "target", "arm", "effort"):
                        self.assertEqual(got[key][tag], row[tag], (key, tag))
                    if row["points"] is not None:
                        self.assertAlmostEqual(got[key]["points"], row["points"], delta=1e-9 * max(1, row["points"]))
                    else:
                        self.assertIsNone(got[key]["points"])
                if expected["counted"]:
                    self.assertEqual(built["billing"], "subscription")
                self.assertEqual(built.get("session"), block.get("session"))
                if "session" not in block and block.get("location"):
                    self.assertEqual(built.get("location"), block["location"])
                checked.append(case)
        self.assertEqual(len(checked), len(list(FIXTURES.glob("valid-*.summary.json"))) - len(self.SKIPPED))
        self.assertEqual(set(self.SKIPPED), {c for c in self.SKIPPED
                                             if (FIXTURES / f"{c}.summary.json").exists()})

    def test_the_publishers_own_figure_is_the_one_a_reader_checks_against(self):
        """R11: a reader on the same table finds the block's `token_points` equal
        to its own sum over every entry, so the file would be `match`."""
        summary = new_summary(agent={"claude-sonnet-5-5": (10, 20, 1000, 100),
                                     "claude-haiku-5-5-20261001": (1, 300, 0, 2)})
        block = build_for(summary)
        self.assertEqual(block["publisher"]["table"], allowance_points.table()["id"])
        mine = sum(priced_points(e["model"], e["tokens"]) for r in block["records"] for e in r.get("usage", ()))
        self.assertAlmostEqual(block["publisher"]["token_points"], mine, delta=1e-12)
        self.assertGreater(mine, 0)

    def test_a_model_the_table_lacks_is_left_out_of_the_publishers_figure(self):
        summary = new_summary(judge={"claude-haiku-4-9": (3, 0, 0, 4)}, agent={"claude-sonnet-5-5": (10, 20, 1000, 100)})
        block = build_for(summary)
        priced = priced_points("claude-sonnet-5-5", {"input": 10, "output": 100, "cache_read": 1000,
                                                      "cache_write_5m": 0, "cache_write_1h": 20})
        self.assertAlmostEqual(block["publisher"]["token_points"], priced, delta=1e-12)

    def test_readings_are_the_runs_cli_snapshots_of_the_weekly_window_in_percent(self):
        summary = new_summary()
        info = t370.meter(0.29)
        summary["usage"]["measured"]["meter"] = {"omitted": 0, "snapshots": [
            {"at": "2026-10-04T10:01:00Z", "at_source": "cli_message", "call": {"role": "agent", "index": 0}, "info": info},
            {"at": "2026-10-04T10:07:00.250Z", "at_source": "cli_message", "call": {"role": "judge", "index": 0}, "info": t370.meter(0.3)},
            {"at": "not a time", "at_source": "call_start", "call": {"role": "judge", "index": 0}, "info": t370.meter(0.3)},
            {"at": "2026-10-04T10:08:00Z", "at_source": "call_start", "call": {"role": "judge", "index": 0}, "info": None}]}
        readings = build_for(summary)["readings"]
        # 0.29 is 29 percent: not 28.999999999999996, which would read as a fall to 28.
        self.assertEqual(readings, [
            {"at": "2026-10-04T10:01:00.000Z", "meter": "seven_day", "reader": "cli", "percent": 29.0},
            {"at": "2026-10-04T10:07:00.250Z", "meter": "seven_day", "reader": "cli", "percent": 30.0}])
        self.assertNotIn("readings", build_for(new_summary()))


class BuildBoundsTests(unittest.TestCase):

    def test_a_block_that_would_take_the_summary_past_48_kb_is_not_built(self):
        summary = new_summary()
        small = len(json.dumps(summary, indent=2).encode())
        self.assertIsNotNone(build_for(summary, base_bytes=small))
        block = build_for(summary)
        added = usage_feed.written_added(block)
        with_block = dict(summary, usage_feed=block)
        self.assertEqual(len(json.dumps(with_block, indent=2).encode()), small + added)
        self.assertIsNotNone(build_for(summary, base_bytes=usage_feed.SUMMARY_MAX_BYTES - added))
        self.assertIsNone(build_for(summary, base_bytes=usage_feed.SUMMARY_MAX_BYTES - added + 1))

    def test_a_fault_in_the_summary_drops_the_block_and_raises_nothing(self):
        for odd in (None, [], "x", {"scope": "trial", "agent": 5}, {"scope": "trial", "calls": 5},
                    {"scope": "trial", "agent": {"models": {"m": []}}}, {"scope": "trial", "ended_at": 5}):
            with self.subTest(odd=odd):
                self.assertIsNone(usage_feed.build(odd, {"id": RUN}, {}))
        self.assertIsNone(usage_feed.build(new_summary()["usage"]["measured"], None, {}))
        with mock.patch.object(usage_feed, "_records", side_effect=TypeError("boom")):
            self.assertIsNone(build_for(new_summary()))

    def test_a_block_that_fails_check_or_conserves_is_not_returned(self):
        summary = new_summary()
        with mock.patch.object(usage_feed.check_module, "check", return_value=["x"]):
            self.assertIsNone(build_for(summary))
        with mock.patch.object(usage_feed.check_module, "conserves", return_value=["x"]):
            self.assertIsNone(build_for(summary))

    def test_a_missing_weight_table_leaves_out_only_the_publishers_figure(self):
        with mock.patch.object(allowance_points, "table", side_effect=allowance_points.LockError("gone")):
            block = build_for(new_summary())
        self.assertNotIn("publisher", block)
        self.assertEqual(feed_check.check(block), [])

    def test_a_value_the_tags_cannot_carry_is_left_out_and_the_block_stands(self):
        summary = new_summary()
        summary["skill"] = "bad skill"
        block = build_for(summary)
        self.assertEqual(block["tags"], {"arm": "with"})
        summary["arm"] = None
        self.assertNotIn("tags", build_for(summary))

    def test_the_block_names_a_place_only_for_a_run_with_no_session(self):
        for session, location, want in ((SESSION, "cloud", None), ("", "cloud", "cloud"),
                                        ("", "local", "local"), ("", None, None)):
            summary = new_summary(session=session)
            summary["run"]["location"] = location
            self.assertEqual(build_for(summary).get("location"), want, (session, location))

    def test_the_blocks_tags_are_exactly_the_four_and_no_record_has_any(self):
        summary = new_summary()
        summary["harness"]["effort"] = "high"
        block = build_for(summary)
        self.assertEqual(block["tags"], {"subject": "skill", "target": "sample-skill", "arm": "with", "effort": "high"})
        self.assertTrue(all("tags" not in r for r in block["records"]))
        self.assertNotIn("trial", json.dumps(block))


# ---------------------------------------------------------------------------
# The block is written wherever the summary is: written, amended, finished.

class WriteAndAmendTests(unittest.TestCase):

    TS = "20261012T170000Z"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.clock = t370.Clock()
        patcher = mock.patch.object(run_eval, "_now", self.clock.now)
        patcher.start()
        self.addCleanup(patcher.stop)
        run_eval._TELEMETRY.begin(t370.flags(run_id=RUN, run_billing="subscription"))
        self.addCleanup(run_eval._TELEMETRY.begin)

    def write_trial(self, arm="with_skill") -> Path:
        run_eval._TELEMETRY.begin_trial()
        started = self.clock.now()
        self.clock.advance(5)
        run_eval._TELEMETRY.timed("agent", started, [t370.result_object()], events=[
            {"at": "2026-10-12T17:00:00Z", "info": t370.meter(0.72)}])
        run_eval._write_summary(self.tmp / "results", "sample-skill", arm, self.TS, None, None, None, None, None,
                                extra={"n": 1}, effort="high")
        return self.tmp / "results" / "sample-skill" / self.TS / arm / "summary.json"

    def stored(self, path: Path) -> dict:
        return json.loads(path.read_text(encoding="utf-8"))

    def fresh(self, doc: dict):
        doc = {k: v for k, v in doc.items() if k != "usage_feed"}
        return usage_feed.build(doc["usage"]["measured"], doc["run"], usage_feed.tags_from_summary(doc),
                                base_bytes=len(json.dumps(doc, indent=2).encode()))

    def test_a_written_summary_carries_a_block_that_matches_its_measured_usage(self):
        doc = self.stored(self.write_trial())
        self.assertEqual(doc["usage_feed"], self.fresh(doc))
        self.assertEqual([r["id"] for r in doc["usage_feed"]["records"]], ["agent", "guard", "judge"][:1])
        self.assertEqual(doc["usage_feed"]["tags"], {"subject": "skill", "target": "sample-skill",
                                                     "arm": "with_skill", "effort": "high"})
        self.assertEqual(feed_check.problems_in_summary(doc), [])
        # Written after the usage block, as the last key.
        self.assertEqual(list(doc)[-1], "usage_feed")

    def test_a_judge_call_added_after_the_first_write_is_in_the_stored_block(self):
        path = self.write_trial()
        before = self.stored(path)["usage_feed"]
        started = self.clock.now()
        self.clock.advance(2)
        hold = [{"path": path, "result": {}, "call": lambda: (
            {"overall": 7}, ["claude-haiku-5-5"], started, [t370.result_object()], "ok",
            [{"at": "2026-10-12T17:00:07Z", "info": t370.meter(0.73)}])}]
        run_eval._settle_judging(hold, False)
        doc = self.stored(path)
        self.assertEqual([r["id"] for r in before["records"]], ["agent"])
        self.assertEqual([r["id"] for r in doc["usage_feed"]["records"]], ["agent", "judge"])
        self.assertEqual(doc["usage_feed"], self.fresh(doc))
        self.assertNotEqual(doc["usage_feed"], before)
        self.assertEqual(len(doc["usage_feed"]["readings"]), 2)
        self.assertEqual(feed_check.conserves(doc["usage_feed"], doc["usage"]["measured"]), [])

    def test_a_skipped_judge_leaves_the_block_as_it_was_and_a_run_that_ends_rewrites_it_alike(self):
        path = self.write_trial()
        before = self.stored(path)["usage_feed"]
        run_eval._settle_judging([{"path": path, "result": {}, "call": None}], True)
        self.assertEqual(self.stored(path)["usage_feed"], before)
        run_eval._TELEMETRY.finish()
        doc = self.stored(path)
        self.assertEqual(doc["usage_feed"], self.fresh(doc))
        self.assertEqual(doc["usage_feed"], before)

    def test_a_stale_block_in_a_summary_is_replaced_never_carried_over(self):
        path = self.write_trial()
        doc = self.stored(path)
        doc["usage_feed"]["records"][0]["calls"] = 99
        path.write_text(json.dumps(doc, indent=2), encoding="utf-8")
        run_eval._TELEMETRY.finish()
        doc = self.stored(path)
        self.assertEqual(doc["usage_feed"], self.fresh(doc))
        self.assertNotEqual(doc["usage_feed"]["records"][0]["calls"], 99)

    def test_an_arm_aggregate_carries_no_block(self):
        run_eval._TELEMETRY.begin_trial()
        run_eval._write_summary(self.tmp / "results", "sample-skill", "agg", self.TS, None, None, None, None, None,
                                extra={"n": 2}, usage_trials=[])
        doc = self.stored(self.tmp / "results" / "sample-skill" / self.TS / "agg" / "summary.json")
        self.assertEqual(doc["usage"]["measured"]["scope"], "arm")
        self.assertNotIn("usage_feed", doc)

    def test_a_summary_the_block_would_take_past_48_kb_is_written_without_one(self):
        with mock.patch.object(usage_feed, "SUMMARY_MAX_BYTES", 100):
            doc = self.stored(self.write_trial())
        self.assertNotIn("usage_feed", doc)

    def test_the_ingester_accepts_what_the_harness_writes(self):
        doc = self.stored(self.write_trial())
        self.assertEqual(ingest.usage_feed_problems(doc), [])
        ingest.check_summary(doc, "x", ingest.parse_result_path(
            f"sample-skill/{self.TS}/with_skill/summary.json"))


class HarnessRunTests(t371.PairCase):
    """A real harness run against the stand-in CLI: every summary it leaves,
    trial or arm, judged in place or held for its pair, has a block equal to a
    fresh build from its final `usage.measured`."""

    def run_it(self, *flags: str):
        fixture = t371._write_fixture(
            self.evals / "figures-skill", "figures-skill",
            env={"FAKE_CLAUDE_MODE": "agent_and_judge"})
        registry = self._registry("figures-skill")
        extra = {"CLAUDE_BIN": str(t371.FAKE_CLAUDE), "FAKE_CLAUDE_MODE": "agent_and_judge",
                 "FAKE_CLAUDE_FULL_USAGE": "1"}
        cmd = [sys.executable, str(HARNESS_DIR / "run_eval.py"), str(fixture),
               "--arm", "both", "--registry", f"adam-agentskills={registry}",
               "--results-dir", str(self.results), "--timeout", "60", "--timestamp", t371.TS,
               "--run-id", RUN, "--run-billing", "subscription", *flags]
        return subprocess.run(cmd, capture_output=True, text=True,
                              env=t371._child_env(self.tmp, **extra), cwd=str(t371.REPO_ROOT), timeout=600,
                              check=False)

    def test_every_summary_of_a_run_has_a_block_equal_to_a_fresh_build(self):
        for flags in ((), ("--trials", "2")):
            with self.subTest(flags=flags):
                shutil.rmtree(self.results, ignore_errors=True)
                shutil.rmtree(self.evals, ignore_errors=True)
                shutil.rmtree(self.tmp / "registry", ignore_errors=True)
                proc = self.run_it(*flags)
                self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                trials = aggregates = 0
                for path in sorted(self.results.rglob("summary.json")):
                    doc = json.loads(path.read_text(encoding="utf-8"))
                    if doc["usage"]["measured"]["scope"] == "arm":
                        aggregates += 1
                        self.assertNotIn("usage_feed", doc, path)
                        continue
                    trials += 1
                    plain = {k: v for k, v in doc.items() if k != "usage_feed"}
                    fresh = usage_feed.build(plain["usage"]["measured"], plain["run"],
                                             usage_feed.tags_from_summary(plain),
                                             base_bytes=len(json.dumps(plain, indent=2).encode()))
                    self.assertIsNotNone(fresh, path)
                    self.assertEqual(doc["usage_feed"], fresh, path)
                    self.assertEqual([r["id"] for r in doc["usage_feed"]["records"]], ["agent", "judge"], path)
                    self.assertLess(len(path.read_bytes()), usage_feed.SUMMARY_MAX_BYTES)
                    ingest.check_summary(doc, str(path), ingest.parse_result_path(
                        path.relative_to(self.results).as_posix()))
                self.assertEqual(trials, 2 * (flags and 2 or 1))
                self.assertEqual(aggregates, 2 if flags else 0)


class RepoSummaryTests(unittest.TestCase):
    """Every summary file the repository itself holds."""

    def test_a_stored_block_equals_a_fresh_build_and_the_summary_stays_under_48_kb(self):
        seen = blocks = 0
        for path in sorted((TEST_DIR / "fixtures").rglob("summary.json")):
            doc = json.loads(path.read_text(encoding="utf-8"))
            seen += 1
            self.assertLess(len(path.read_bytes()), usage_feed.SUMMARY_MAX_BYTES, path)
            if "usage_feed" not in doc:
                continue
            blocks += 1
            plain = {k: v for k, v in doc.items() if k != "usage_feed"}
            fresh = usage_feed.build(plain["usage"]["measured"], plain["run"], usage_feed.tags_from_summary(plain))
            self.assertEqual(doc["usage_feed"], fresh, path)
        self.assertGreater(seen, 0)


# ---------------------------------------------------------------------------
# The ingester.

def pad_agent(doc: dict, size: int) -> None:
    """Grow the summary by `size` bytes through `agent.usage`, which the ingester
    only bounds, so a test can set a summary's size to the byte."""
    before = len(json.dumps(doc, indent=2))
    doc["agent"] = {"usage": {}}
    usage = doc["agent"]["usage"]
    while len(json.dumps(doc, indent=2)) - before < size - 1200:
        usage[f"k{len(usage)}"] = "x" * 1000
    usage["last"] = ""
    usage["last"] = "x" * (size - (len(json.dumps(doc, indent=2)) - before))


class IngestTests(t_ingest.GitCase):

    def summary_files(self, edit=None, extra_bytes=0):
        """A harness-shaped summary with a block, both arms, a report."""
        files = t_ingest.good_files()
        for name in list(files):
            if name.endswith("with_skill/summary.json"):
                doc = HarnessLike.doc(arm="with_skill")
                if edit:
                    edit(doc)
                if extra_bytes:
                    pad_agent(doc, extra_bytes)
                files[name] = json.dumps(doc, indent=2).encode()
        return files

    def staged(self, out: Path, arm="with_skill") -> dict:
        path = next(p for p in out.rglob("summary.json") if p.parent.name == arm)
        return json.loads(path.read_text(encoding="utf-8"))

    def test_a_good_block_is_kept_byte_for_byte_and_none_is_stripped(self):
        files = self.summary_files()
        self.commit(files)
        out = self.tmp / "staged"
        result = self.validate(out=out)
        self.assertEqual(result["feed_blocks_stripped"], "0")
        name = next(n for n in files if n.endswith("with_skill/summary.json"))
        staged = next(p for p in out.rglob("summary.json") if p.parent.name == "with_skill")
        self.assertEqual(staged.read_bytes(), files[name])
        self.assertIn("usage_feed", self.staged(out))

    def test_a_block_that_fails_is_removed_and_counted_and_the_run_is_not_refused(self):
        edits = {
            "tokens": lambda d: d["usage_feed"]["records"][0]["usage"][0]["tokens"].update(input=1),
            "shape": lambda d: d["usage_feed"].update(extra=1),
            "version": lambda d: d["usage_feed"].update(v=2),
            "not an object": lambda d: d.update(usage_feed=[1, 2]),
            "record": lambda d: d["usage_feed"]["records"].pop(0),
        }
        for label, edit in edits.items():
            with self.subTest(case=label):
                shutil.rmtree(self.tmp / "staged", ignore_errors=True)
                self.git("checkout", "-q", "-B", t_ingest.BRANCH, "main")
                self.commit(self.summary_files(edit))
                result = self.validate(out=self.tmp / "staged")
                self.assertEqual(result["feed_blocks_stripped"], "1")
                doc = self.staged(self.tmp / "staged")
                self.assertNotIn("usage_feed", doc)
                self.assertEqual(doc["usage"]["measured"]["scope"], "trial")

    def test_a_summary_only_the_block_takes_past_the_cap_is_kept_without_it(self):
        cap = ingest.SIZE_CAPS["summary.json"]
        plain = HarnessLike.doc(arm="with_skill")
        plain.pop("usage_feed")
        pad = cap - 200 - len(json.dumps(plain, indent=2))
        files = self.summary_files(extra_bytes=pad)
        name = next(n for n in files if n.endswith("with_skill/summary.json"))
        # Within the cap without the block, over it with the block.
        without = json.loads(files[name])
        without.pop("usage_feed")
        self.assertLess(len(json.dumps(without, indent=2)), cap)
        self.assertGreater(len(files[name]), cap)
        self.commit(files)
        result = self.validate(out=self.tmp / "staged")
        self.assertEqual(result["feed_blocks_stripped"], "1")
        doc = self.staged(self.tmp / "staged")
        self.assertNotIn("usage_feed", doc)
        self.assertEqual(doc, without)

    def test_a_summary_over_the_cap_with_no_block_is_still_refused(self):
        files = self.summary_files(edit=lambda d: d.pop("usage_feed"),
                                   extra_bytes=ingest.SIZE_CAPS["summary.json"])
        self.commit(files)
        self.assertRejected(r"over the summary\.json cap")

    def test_validate_runs_from_a_checkout_of_scripts_alone(self):
        self.commit(self.summary_files())
        alone = self.tmp / "scripts-only"
        shutil.copytree(REPO_ROOT / "scripts", alone / "scripts")
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        out = self.tmp / "staged-alone"
        proc = subprocess.run(
            [sys.executable, "ingest_routine_results.py", "validate",
             "--repo", str(self.repo), "--base", "main", "--source", t_ingest.BRANCH,
             "--branch", t_ingest.BRANCH, "--out", str(out)],
            capture_output=True, text=True, env=env, cwd=str(alone / "scripts"), timeout=120, check=False)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("feed_blocks_stripped=0", proc.stdout)
        self.assertIn("usage_feed", self.staged(out))
        self.assertFalse((alone / "harness").exists())


class HarnessLike:
    """A summary the harness itself wrote (one trial, a block), cached."""

    _doc = None

    @classmethod
    def doc(cls, arm: str) -> dict:
        if cls._doc is None:
            tmp = Path(tempfile.mkdtemp())
            try:
                clock = t370.Clock()
                with mock.patch.object(run_eval, "_now", clock.now):
                    run_eval._TELEMETRY.begin(t370.flags(run_id=t_ingest.RUN_ID, run_billing="subscription"))
                    run_eval._TELEMETRY.begin_trial()
                    started = clock.now()
                    clock.advance(5)
                    run_eval._TELEMETRY.timed("agent", started, [t370.result_object()], events=[
                        {"at": "2026-10-12T17:00:00Z", "info": t370.meter(0.72)}])
                    run_eval._write_summary(tmp, "writing-adrs", "with_skill", t_ingest.STAMP, None, None, None,
                                            None, None, extra={"n": 1, "fixture": "bootstrap"}, effort="high")
                    path = tmp / "writing-adrs" / t_ingest.STAMP / "with_skill" / "summary.json"
                    cls._doc = json.loads(path.read_text(encoding="utf-8"))
            finally:
                run_eval._TELEMETRY.begin()
                shutil.rmtree(tmp, ignore_errors=True)
        doc = copy.deepcopy(cls._doc)
        doc["arm"] = arm
        return doc


class ChargeTests(unittest.TestCase):
    """What a run is charged is not touched."""

    def test_a_block_changes_no_figure_the_charge_reads(self):
        summary = new_summary(agent={"claude-sonnet-5-5": (10, 20, 1000, 100), "claude-haiku-5-5": (1, 300, 0, 2)},
                              kinds=(0, 20))
        measured = summary["usage"]["measured"]
        before = allowance_points.estimate_blocks([copy.deepcopy(measured)], 10.0)
        build_for(summary)
        block = build_for(summary)
        self.assertIsNotNone(block)
        self.assertEqual(allowance_points.estimate_blocks([measured], 10.0), before)
        # The role is still priced unsplit: the block's split is the reader's, not the guard's.
        records = allowance_points.role_records(measured["agent"])
        self.assertEqual([r["tokens"]["cache_write"] for r in records], [20, 300])
        self.assertNotIn("cache_write_1h", records[0]["tokens"])

    def test_the_blocks_own_text_is_the_only_growth_of_a_summary(self):
        path_summary = new_summary()
        doc = json.dumps(path_summary, indent=2)
        block = build_for(path_summary)
        grown = json.dumps({**path_summary, "usage_feed": block}, indent=2)
        self.assertEqual(len(grown.encode()) - len(doc.encode()), usage_feed.written_added(block))


if __name__ == "__main__":
    unittest.main()
