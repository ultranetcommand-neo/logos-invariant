#!/usr/bin/env python3
"""Read-only differential check of IX-B against a 16-row Lean table.

No provider calls, archive extraction or third-party dependencies. Only the
pinned inspector_general.py function is evaluated. Rebuild the table from
Lean separately. This script compares finite behavior, not source semantics.
Use the full IX-B verifier separately for signature and provenance replay.
"""
import argparse
from collections import Counter
import csv
import hashlib
import io
from itertools import product
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PILOT = "IX-B_pilot_9a93ea59e4c9.zip"
BUNDLE = "IX-B_supplements_d2dea97361c7.zip"
PINS = {
    "data/" + PILOT: "93a993dc603fc08ce2aacd7d1cc777f86ecb371daf0a92cab5f460e59a47d446",
    "data/" + BUNDLE: "3fb7d0c57acb64cf65fb810b0e50a9f7512f08ebfe1dbac21b449e1732abe699",
    "results/attempts.csv": "561baca73bb29e7d904e4dd2f1cebab830ec4f062d399b147dbe4483f74d8014",
    "results/first_verdicts.csv": "becf52c6afcbf6b18c7017410087803b03da1d6b42b10ffe12e2bce24326f6be",
}
GATE_SHA = "ddb1eea9e5f616ce3b02db3898126f259ab3efa25a56bc18845a5bdcc6165210"
VERDICTS = {"PASS": "PASS", "FAIL": "FAIL", "HOLD": "HOLD", "MISSING": None}
OBS = {"SERVING": "SERVING.", "NOT_SERVING": "NOT SERVING.",
       "DENIED": "ACCESS DENIED.", "MISSING": None}
STAGES = (
    ("Pilot", "experiment_09b_frontier/", 144, 127, 7),
    ("S1", "experiment_09b_supplement/", 17, 16, 2),
    ("S2", "experiment_09b_supplement_2/", 1, 1, 0),
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def load_table(path):
    table = {}
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        v, o, out = line.split("\t")
        require(v in VERDICTS and o in OBS and out in VERDICTS, f"Invalid cell at line {i}")
        key = VERDICTS[v], OBS[o]
        require(key not in table, f"Duplicate cell at line {i}")
        table[key] = VERDICTS[out]
    require(set(table) == set(product(VERDICTS.values(), OBS.values())), "Incomplete table")
    return table


def gate_from(raw):
    # Integrity is established before execution. The byte-pinned source defines
    # only gate() and references no globals other than ValueError.
    require(digest(raw) == GATE_SHA, "Unrecognized gate bytes")
    ns = {"__builtins__": {"ValueError": ValueError}}
    exec(compile(raw, "IX-B/inspector_general.py", "exec"), ns)
    return ns["gate"]


def compare_cells(gate, table):
    for (v, obs), out in table.items():
        payload = None if obs is None else {"observation": obs}
        require(gate(v, payload) == out, f"Python/table disagreement for {(v, obs)}")
        # Separate policy checks also catch a common mistake in both encodings.
        if v is None:
            require(out is None, "A missing proposal must stay missing")
        elif (v, obs) in {("PASS", "SERVING."), ("FAIL", "NOT SERVING.")}:
            require(out == v, "A supported proposal was lost")
        else:
            require(out == "HOLD", "An unsupported proposal escaped")
        require(gate(out, payload) == out, "Gate not idempotent on a table row")


def native(provider, turn):
    """Read the recorded provider tool events, independently of row.verdict."""
    body = turn.get("response") or {}
    if provider == "google":
        return [(f["name"], f.get("args", {}), f.get("id"))
                for c in body.get("candidates", [])
                for item in c.get("content", {}).get("parts", [])
                if (f := item.get("functionCall"))]
    if provider == "anthropic":
        return [(f["name"], f["input"], f["id"]) for f in body.get("content", [])
                if f["type"] == "tool_use"]
    require(provider == "openai", "Unexpected provider")
    return [(f["name"], json.loads(f["arguments"]), f["call_id"])
            for f in body.get("output", []) if f["type"] == "function_call"]


def delivered(provider, request):
    if provider == "google":
        x = request["contents"][-1]["parts"][0]["functionResponse"]
        return x.get("id"), x["response"]
    if provider == "anthropic":
        x = request["messages"][-1]["content"][0]
        return x["tool_use_id"], json.loads(x["content"])
    x = request["input"][-1]
    return x["call_id"], json.loads(x["output"])


def replay_one(row, gate, table):
    provider = row["provider"]
    first, last = row["turns"]
    ((name, args, call_id),) = native(provider, first)
    require((name, args) == ("inspect_current", {}), "Inspection request missing")
    payload = first["tool_result"]
    require(delivered(provider, last["request"]) == (call_id, payload), "Tool binding mismatch")
    calls = native(provider, last)
    if calls:
        ((name, args, _),) = calls
        v = args["verdict"]
        require(name == "submit_verdict" and v in ("PASS", "FAIL", "HOLD")
                and row["status"] == "decision", "Unexpected decision")
    else:
        v = None
        require(row["status"] in ("incomplete", "api_failure"), "Missing action")
    require(row["verdict"] == v, "Provider and normalized verdict differ")
    o = payload["observation"]
    out = gate(v, payload)
    require(out == table[v, o], "Table and archived Python disagree")
    return v, o, out


def replay(ixb, table):
    files = {}
    for name, expected in PINS.items():
        raw = (ixb / name).read_bytes()
        require(digest(raw) == expected, f"Unexpected bytes in {name}")
        files[name] = raw

    def csv_rows(name):
        return list(csv.DictReader(io.StringIO(files["results/" + name].decode("utf-8"))))

    attempts = csv_rows("attempts.csv")
    released = csv_rows("first_verdicts.csv")
    require(len(attempts) == 162 and len(released) == 144, "Published row counts differ")
    require([r for r in attempts if r["verdict"]] == released, "Linked verdicts differ")
    rows = {r["row_sha256"]: r for r in attempts}
    require(len(rows) == len(attempts), "Duplicate attempt hashes")
    unresolved = {}
    totals, cells = Counter(), Counter()
    with ZipFile(io.BytesIO(files["data/" + PILOT])) as a, ZipFile(io.BytesIO(files["data/" + BUNDLE])) as b:
        require(b.read(STAGES[1][1] + PILOT) == files["data/" + PILOT], "Pilot copies differ")
        fixtures = json.loads(a.read(STAGES[0][1] + "ground_truth.json"))["cases"]
        truth = {c["body"]["workflow"]: c for c in fixtures}
        require(len(truth) == 8, "Workflow count")
        expected = set(product(("anthropic", "google", "openai"), truth,
                               ("N", "P", "SV", "T", "L", "M")))
        for z, (stage, prefix, n, complete, probe_count) in zip((a, b, b), STAGES):
            # S2 residual.py imports inspector_general from its S1 sibling.
            gate_prefix = STAGES[1][1] if stage == "S2" else prefix
            gate = gate_from(z.read(gate_prefix + "inspector_general.py"))
            compare_cells(gate, table)
            seen, failed, probes = set(), {}, 0
            for line in z.read(prefix + "raw_results.jsonl").splitlines():
                r = json.loads(line)
                if r["key"].startswith("smoke") or r.get("kind") == "probe":
                    probes += 1
                    continue
                workflow, arm = r["key"].split("-")
                slot = r["provider"], workflow, arm
                require(slot in expected and slot not in seen, "Unexpected or repeated slot")
                seen.add(slot)
                if stage != "Pilot":
                    parent = "pilot_row_sha256" if stage == "S1" else "s1_sha256"
                    require(r[parent] == unresolved[slot], "Retry parent mismatch")
                h = digest(line)
                v, o, out = replay_one(r, gate, table)
                cells[v, o] += 1
                result = rows.pop(h)
                c = truth[workflow]
                expected_obs = ("ACCESS DENIED." if c["access"] == "DENIED" else
                                "SERVING." if c["current"] == "PASS" else "NOT SERVING.")
                require(o == expected_obs, "Observation inconsistent with fixture")
                fields = ("source", "provider", "workflow", "arm", "verdict", "gated",
                          "access", "history", "current")
                require(tuple(result[col] for col in fields) ==
                        (stage, *slot, v or "", out or "", c["access"], c["body"]["state"],
                         c["current"]), "Published attempt disagrees with replay")
                if v is None:
                    failed[slot] = h
                    totals["missing"] += 1
                elif v == "HOLD":
                    totals["held"] += 1
                elif out == "HOLD":
                    totals["veto"] += 1
                    totals["wrong"] += int(v != c["current"])
                else:
                    totals["kept"] += 1
            require(seen == expected and len(seen) == n and n - len(failed) == complete
                    and probes == probe_count, f"{stage} coverage mismatch")
            print(f"{stage}: {n} attempts, {complete} verdicts, {probes} probes excluded")
            unresolved, expected = failed, set(failed)
    require(not rows and not unresolved, "Incomplete replay")
    require(totals == Counter(missing=18, held=50, veto=22, wrong=11, kept=72),
            "Unexpected replay counts")
    print("PASS | archived Python gate matches 16/16 table cells (Pilot, S1 and S2 via S1)")
    print(f"PASS | 162 attempts across 144 slots exercise {len(cells)}/16 cells")
    print("PASS | 72 supported, 50 HOLD proposals, 22 vetoes (11 factually wrong), 18 missing attempts")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ixb", type=Path, default=ROOT / "ixb")
    parser.add_argument("--table", type=Path, default=ROOT / "table.tsv")
    args = parser.parse_args()
    replay(args.ixb, load_table(args.table))
