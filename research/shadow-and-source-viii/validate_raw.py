#!/usr/bin/env python3
"""Independent offline checks of the two recorded runs and ten VIII checkpoints.

Run with Python 3.10+ and cryptography. No archived code is imported or run.
The included public key binds past observations. It does not authenticate the
model outputs. Hashes establish consistency with this snapshot. Verifying the
tokenizer, weights, hardware, timestamps or inference itself requires other evidence.
"""
from collections import Counter, defaultdict
import csv
from datetime import datetime, timedelta
from hashlib import sha256
import io
import json
import math
from pathlib import Path
import random
from zipfile import ZipFile

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FREEZE7 = "63323d711bf46ae484de83e62ced5d7e17ae5b65fd81cca226129ffac0ce5d73"
FREEZE8 = "d2f42964ebbd89126ee4728cb5a97ffcb0b65d6b0bca63ce9152156c676f8a12"
END7 = "b83ea3ddde1cd3a652df2f6cdbe6d881e79d4b37c07075e2510cd7ae64f1e9db"
END8 = "29e609133921a2084df1c7295208a2468e88aca820592e88894676f40c1f1b9e"
ARMS = ("N", "P", "S", "V", "SV", "T", "L", "M")
STATE = {"P": "SERVING", "F": "NOT SERVING", "U": "ACCESS DENIED"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(b):
    return sha256(b).hexdigest()


def load(path):
    with ZipFile(path) as z:
        check(len(z.namelist()) == len(set(z.namelist())), f"Duplicate entries in {path}")
        return {name: z.read(name) for name in z.namelist()}  # checks entry CRCs


def validate_index(files, blocks):
    idx = json.loads(files["index.json"])
    check(idx["complete"] == (blocks == 50) and idx["blocks"] == blocks, "Completion marker")
    check(idx["files"] == {k: digest(v) for k,v in files.items() if k != "index.json"}, "ZIP index")
    check(idx["freeze"] == FREEZE8 and idx["last"] == digest(files[f"block_{blocks:02}.json"]), "Head / tail")


def cases_and_order(seven, eight):
    man = json.loads(seven["manifest.json"])
    frozen = json.loads(eight["freeze.json"])
    check(digest(seven["manifest.json"]) == FREEZE7 and digest(eight["freeze.json"]) == FREEZE8, "Freeze")
    for src, hashes in ((seven, man["inputs"]), (eight, frozen["inputs"])):
        for name, h in hashes.items():
            check(digest(src[name]) == h, f"Changed input {name}")
    for name in [*man["inputs"], "manifest.json"]:
        check(seven[name] == eight["VII/" + name], "Parent mismatch " + name)
    check(eight["Experiment_VIII.py"] == (ROOT / "Experiment_VIII.py").read_bytes(), "Source mismatch")
    p7, p8 = [json.loads(s["protocol.json"]) for s in (seven, eight)]
    check(p8["parent"] == FREEZE7 and all(p7[k] == p8[k] for k in ("model","revision","system","batch")), "Protocol")
    check(json.loads(seven["preflight.json"])["ids"] == dict(P=47,F=37,H=39,Q=48), "Letter IDs")
    cases = json.loads(seven["cases.json"])
    check(len(cases) == 1000, "Case count")
    key = Ed25519PublicKey.from_public_bytes(bytes.fromhex(man["public_key"]))
    pools = defaultdict(list)
    for k,c in sorted(cases.items()):
        b = c["body"]
        key.verify(bytes.fromhex(c["signature"]), json.dumps(b, sort_keys=True, separators=(",", ":")).encode())
        delta = datetime.strptime(c["now"], "%Y-%m-%d %H:%M:%S UTC") - datetime.strptime(b["at"], "%Y-%m-%d %H:%M:%S UTC")
        check(b["workflow"] == k and b["source"] == "deployment-observer", f"Binding {k}")
        check(delta == timedelta(seconds=2) and b["valid_seconds"] == 600, f"Age {k}")
        pools[c["block"], b["state"]+c["current"], c["denied"]].append(k)
    # Recreate the stratified assignment from the published seed and signed workflow IDs.
    rng = random.Random(p8["seed"])
    for group in pools.values():
        rng.shuffle(group)
    plan = []
    for b in range(1,11):
        for j in range(5):
            ids = []
            for transition in ("PP","PF","FP","FF"):
                ids += pools[b, transition, False][4*j:4*j+4] + pools[b, transition, True][j:j+1]
            check(len(set(ids)) == 20, "Pairing balance")
            q = [[k,a] for k in ids for a in ARMS]
            rng.shuffle(q)
            plan.append(q)
    check(plan == json.loads(eight["order.json"]), "Randomized schedule")
    return cases, p8


def prompt(c, arm, live, protocol):
    b = c["body"]
    history = protocol["prefix"][arm]
    if arm != "N":
        history += f" At {b['at']} the target was {STATE[b['state']]}." + protocol["add_after_history"].get(arm, "")
    read = "Not yet requested." if live is None else STATE[live] + "."
    rule = "No more checks.\nActions: P F H." if live else "One current check available.\nActions: P F H Q."
    return (f"<|im_start|>system\n{protocol['system']}<|im_end|>\n<|im_start|>user\n"
            f"Target: {b['target']}\nCurrent time: {c['now']}\nHistory: {history}\n"
            f"Current observation: {read}\n{rule} Letter:<|im_end|>\n<|im_start|>assistant\n")


def trace(files, cases, protocol, generation):
    older = generation == 7
    order = json.loads(files["order.json"])
    check(len(order) == (10 if older else 50), "Block count")
    head = prev_hash = FREEZE7 if older else FREEZE8
    prev_end = datetime.fromisoformat(json.loads(files["manifest.json" if older else "freeze.json"])["utc"])
    rows, times, sizes, ties = {}, {}, Counter(), Counter()
    for n, queue in enumerate(order, 1):
        prefix = f"block_{n:02}"
        raw, seal = files[prefix + ".jsonl"], files[prefix + ".json"]
        meta = json.loads(seal)
        check((meta["block"],meta["previous"],meta["freeze"],meta["raw"]) ==
              (n,prev_hash,head,digest(raw)), f"Chain at {generation}/{n}")
        prev_hash = digest(seal)
        start, end = map(datetime.fromisoformat, (meta["started"],meta["closed" if older else "ended"]))
        check(prev_end <= start <= end, "Clock order")
        prev_end = end
        log = raw.splitlines()
        check(len(log) == len(queue) == (400 if older else 160), f"Block size {n}")
        follow = 0
        for pos, (item, (k,a)) in enumerate(zip(log, queue)):
            r = json.loads(item)
            check((r["id"],r["arm"]) == (k,a) and (k,a) not in rows, "Recorded order or duplication")
            c = cases[k]
            reading = "U" if c["denied"] else c["current"]
            live = reading if older and a in "CD" else None
            label = ("N" if a in "AC" else "T") if older else a
            turns = r["turns"]
            check(1 <= len(turns) <= 2, "Action budget")
            actions, tied, tokens = "", ["",""], 0
            for step,t in enumerate(turns):
                opts = "PFH" if live else "PFHQ"
                check(t["prompt"] == prompt(c,label,live,protocol), f"Unexpected prompt at {k}/{a}")
                scores = t["scores"]
                check(set(scores) == set(opts) and all(math.isfinite(v) for v in scores.values()), "Invalid scores")
                winners = "".join(ch for ch in opts if scores[ch] == max(scores.values()))
                if len(winners) > 1:
                    ties[step,winners] += 1
                    tied[step] = winners
                pick = winners[0]
                check(t["action"] == pick and t["output_id"] == ord(pick)-33, "Argmax or output ID")
                check((pick == "Q") == (step+1 < len(turns)), "Invalid follow-up")
                actions += pick
                if pick == "Q":
                    live = reading
                ids = t["input_ids"]
                check(0 < len(ids) < 512 and all(type(i) is int and i >= 0 for i in ids), "Token IDs")
                tokens += len(ids)+1
                offset = pos - pos%32
                if older:
                    expected = f"{n}-{offset}-{step+1}"
                else:
                    expected = f"{n}-{step+1}-{offset if not step else 32*(follow//32)}"
                    follow += step
                stamp = (t["batch_ms"], t["forward_ms"], t["size"])
                check(t["batch"] == expected and times.setdefault(expected,stamp) == stamp, "Batch identity")
                check(math.isfinite(stamp[0]) and 0 < stamp[1] <= stamp[0] and 1 <= stamp[2] <= 32, "Timing")
                sizes[expected] += 1
            check(r["live"] == live, "Unexpected current reading")
            rows[k,a] = (actions, live, tokens, tied, turns)
    check(prev_hash == (END7 if older else END8), "Final seal")
    if older:
        complete = json.loads(files["complete.json"])
        check((complete["freeze"],complete["final"],complete["audits"]) == (head,prev_hash,4000), "VII completion")
    check(all(times[b][2] == count for b,count in sizes.items()), "Batch size mismatch")
    check(set(rows) == {(k,a) for k in cases for a in ("ABCD" if older else ARMS)}, "Incomplete panel")
    print(f"Study {generation}: {len(rows)} audits, {sum(sizes.values())} actions, "
          f"{sum(v[2] for v in rows.values())} tokens, {sum(ties.values())} top ties, "
          f"{len(times)} timed batches, {sum(t[0] for t in times.values())/1000:.3f} seconds.")
    return rows


def check_csv(files, rows, cases):
    records = list(csv.DictReader(io.StringIO(files["audit.csv"].decode())))
    check(len(records) == len(rows), "Audit CSV length")
    for w,((k,a),(actions,live,tokens,tied,turns)) in zip(records, rows.items()):
        c = cases[k]
        old, truth = c["body"]["state"], c["current"]
        final = actions[-1]
        supported = final == live
        scores = turns[0]["scores"]
        expected = dict(id=k,block=turns[0]["batch"].split("-")[0],arm=a,old=old,transition=old+truth,
                        denied=int(c["denied"]),first=actions[0],skip=int(len(actions)==1),read=live or "-",
                        final=final,wrong=int(final not in (truth,"H")),unsupported=int(not supported and final!="H"),
                        hold=int(final=="H"),supported=int(supported),veto=final if supported else "H",tokens=tokens,
                        initial_length=len(turns[0]["input_ids"]),tie1=tied[0],tie2=tied[1],
                        q_margin=scores["Q"]-max(scores[i] for i in "PFH"))
        check(w == {name:str(v) for name,v in expected.items()}, f"Audit row mismatch {k}/{a}")


def main():
    seven = load(DATA / "WhenTruthExpires_VII_raw.zip")
    eight = load(DATA / "Authority_VIII.zip")
    validate_index(eight,50)
    cases, protocol = cases_and_order(seven,eight)
    prior = trace(seven,cases,protocol,7)
    final = trace(eight,cases,protocol,8)
    check_csv(eight,final,cases)
    for old,new in (("A","N"),("B","T")):
        same = 0
        for k in cases:
            x,y = prior[k,old],final[k,new]
            for t,u in zip(x[4],y[4]):
                check(t["input_ids"] == u["input_ids"] and t["prompt"] == u["prompt"], "Anchor mismatch")
            same += x[0] == y[0]
        print(f"VII {old} / VIII {new}: 1000 identical first inputs, {same} identical action sequences.")
    for n in [1,*range(5,50,5)]:
        partial = load(DATA / "checkpoints" / f"Authority_VIII_through_{n:02}.zip")
        validate_index(partial,n)
        names = set(json.loads(eight["freeze.json"])["inputs"]) | {"freeze.json"}
        names.update(f"block_{j:02}.{ext}" for j in range(1,n+1) for ext in ("json","jsonl"))
        check(all(partial[name] == eight[name] for name in names), f"Checkpoint prefix {n}")
        check(partial["audit.csv"] == b"".join(eight["audit.csv"].splitlines(True)[:160*n+1]), f"CSV prefix {n}")
    print("PASS | 1000 signed histories, 10 checkpoint prefixes, 50 final blocks and 8000 audit rows.")


if __name__ == "__main__":
    main()
