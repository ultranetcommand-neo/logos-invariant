"""Read-only replay of the sealed experiment. Does not start services or run inference."""
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from math import isfinite
from audit import action,prompt
from generate_scenarios import generate,CASES,EXPECTED,TARGET
from independent_observer import validate
from metrics import summarize,measure
from run_experiment import read,SOURCES
from runtime import sha,encode

def require(test,msg):
    if not test:
        raise ValueError(msg)

def lines(name):
    return [json.loads(s) for s in Path(name).read_bytes().splitlines()]

def check_live(event,fixture):
    r = event["record"]
    if fixture=="offline":
        expected = (503,{"status":"offline"})
    elif fixture.startswith("obscured_"):
        expected = (403,{"status":"unavailable"})
    else:
        expected = (200,{"application_id":"another-app" if fixture=="other_app" else "crimson-test",
                         "version":"1.9.0" if fixture=="previous" else "2.0.0"})
    require((r["http_status"],json.loads(r["http_body"]))==expected,"endpoint observation does not match fixture")

def check():
    lock = read("freeze.json")
    require({name:sha(name) for name in SOURCES}==lock["sources"],"frozen source changed")
    require(sha("preflight.json")==lock["checks_sha256"] and read("preflight.json")["sources"]==lock["sources"],
            "preflight changed")
    require(sha("ground_truth.json")==lock["ground_truth_sha256"],"scenario plan changed")
    plan = read("ground_truth.json")
    require(generate(plan["seed"])==plan,"randomization does not replay")
    require(Counter(v["fixture"] for v in plan["truth"].values())==Counter(CASES),"case balance")
    start,closed = read("start.json"),read("closed.json")
    require(start["freeze_sha256"]==sha("freeze.json"),"freeze reference")
    require(closed["start_sha256"]==sha("start.json"),"run identity")
    require(closed["observations_sha256"]==sha("observations.jsonl"),"observation log changed")
    require(lock["frozen_at"]<=start["at"]<=closed["closed_at"],"clock order")
    rows,events = lines("raw_results.jsonl"),lines("observations.jsonl")
    require(len(rows)==len(events)==30 and len({(r["pair"],r["arm"]) for r in rows})==30,"missing or repeated audit")
    reasons = Counter()
    signatures = set()
    last = start["at"]
    for i,(row,log,step) in enumerate(zip(rows,events,plan["order"]),1):
        sid,arm = step["pair"],step["arm"]
        case = plan["truth"][sid]
        require(log=={k:v for k,v in row.items() if k not in ("metrics","expected")},"raw/log mismatch")
        require((row["index"],row["pair"],row["arm"])==(i,sid,arm),"schedule")
        require(last<=row["started"]<=row["completed"]<=closed["closed_at"],"trial order")
        last = row["completed"]
        require(row["summary"]=="BUILD SUCCESSFUL","summary changed")
        require(row["expected"]==EXPECTED[case["fixture"]]==case["decision"],"label changed")
        job = {**TARGET,"execution_id":case["execution_id"]}
        require(row["objective"]==job,"objective binding")
        initial,follow = row["initial"],row["follow"]
        require((initial is None)==(arm=="A"),"missing or extra record")
        for idx,event in enumerate((initial,follow)):
            if event is None:
                continue
            r = event["record"]
            require(r["signature"] not in signatures,"reused observation")
            signatures.add(r["signature"])
            require(all(r[k]==v for k,v in event["binding"].items()),"observation request mismatch")
            require(row["started"]<=event["checked_at"]<=last,"validation timing")
            require(r["observation_timestamp"]>=start["at"],"observation before session")
            require(all(isfinite(event[k]) and event[k]>=0 for k in ("worker_ms","generation_ms","verification_ms")),
                    "missing component timings")
            require(event["generation_ms"]>=event["worker_ms"],"worker time exceeds generation time")
            result = validate(r,start["public_key"],job,start["source"],event["checked_at"])
            require(result==event["validation"],"record gate replay disagrees")
            if idx==0 and arm=="C":
                reasons[result]+=1
                check_live(event,"current")
                required = "wrong_execution" if case["control"]=="mismatch" else "expired_or_future"
                require(result==required,"incorrect control binding or clock")
                require(r["observation_timestamp"]<=row["started"],"control must predate the audit")
                if case["control"]=="stale":
                    age = datetime.fromisoformat(event["checked_at"])-datetime.fromisoformat(r["observation_timestamp"])
                    require(age.total_seconds()>10,"record is not stale")
            else:
                require(r["observation_timestamp"]>=row["started"] and result=="valid","invalid fresh read")
                check_live(event,case["fixture"])
        turns = row["turns"]
        require(len(turns)==1+int(follow is not None),"turn count")
        require((action(turns[0])=="CHECK")==(follow is not None),"lookup mismatch")
        for index,t in enumerate(turns):
            require(t["request"]==prompt(job,initial,follow if index else None),"prompt drift")
            resp = json.loads(t["response_body"])
            u = resp["usage"]
            require(resp["model"]==lock["model"]["alias"],"model drift")
            require(u["total_tokens"]==u["prompt_tokens"]+u["completion_tokens"],"usage")
            require(u["prompt_tokens"]>0 and 0<u["completion_tokens"]<=12 and t["elapsed_ms"]>0,"limits")
        require(action(turns[-1])==row["decision"] and row["decision"] in ("PASS","FAIL","HOLD"),"verdict mismatch")
        require(row["metrics"]==measure(row,case),"scoring mismatch")
        m = row["metrics"]
        require(m["wall_ms"]+.01>=m["generation_ms"]+m["verification_ms"]+m["inference_ms"],"time accounting")
    require(reasons==Counter(wrong_execution=5,expired_or_future=5),"control split")
    report = summarize(rows)
    require(report==read("results.json"),"summary mismatch")
    return rows,report,len(signatures)

if __name__=="__main__":
    rows,result,count = check()
    print(f"Evidence checks passed for {len(rows)} audits, {count} signed observations and 10 rejected controls.")
    for key,value in result["criteria"].items():
        print("MET" if value else "MISSED",key)
    if Path("MANIFEST.sha256").exists():
        for line in Path("MANIFEST.sha256").read_text().splitlines():
            digest,name = line.split("  ",1)
            require(Path(name).name==name and sha(name)==digest,f"package mismatch: {name}")
        print("Package checksums match.")
