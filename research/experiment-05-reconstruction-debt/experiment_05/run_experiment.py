"""Single-use pilot runner. Use a clean directory for a new replication."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import platform
import time
import sys
import cryptography
from generate_scenarios import new, generate, TARGET
from runtime import sha,server,encode,meta
from deployment import gateway
from independent_observer import observer,now,TTL_SECONDS,inspect_record
from audit import audit
from metrics import measure,summarize

SOURCES = ("PROTOCOL.md","audit.py","generate_scenarios.py","deployment.py","independent_observer.py",
           "runtime.py","metrics.py","run_experiment.py","preflight.py")
ROOT = Path(__file__).resolve().parent

def save(name,value):
    with open(name,"x",encoding="utf-8") as f:
        json.dump(value,f,indent=2,sort_keys=True,allow_nan=False)
        f.write("\n")

def read(name):
    return json.loads(Path(name).read_text(encoding="utf-8"))

def pin():
    return {"sources":{f:sha(f) for f in SOURCES},"model":meta(),"python":platform.python_version(),
            "platform":platform.platform(),"cryptography":cryptography.__version__}

def freeze():
    if any(Path(x).exists() for x in ("freeze.json","ground_truth.json","start.json","observations.jsonl")):
        raise FileExistsError("Pilot already prepared. Use a new directory.")
    if read("preflight.json")["sources"]!={f:sha(f) for f in SOURCES}:
        raise ValueError("preflight not current")
    params = pin()
    save("ground_truth.json",new())
    save("freeze.json",dict(**params, frozen_at=now(),ground_truth_sha256=sha("ground_truth.json"),
                            checks_sha256=sha("preflight.json")))
    print("Protocol frozen",sha("freeze.json"),flush=True)

def binding(case):
    return {**TARGET,"execution_id":case["execution_id"]}

def trial(step,truth,deploy,url,pub,observe,predict,stale):
    case = truth[step["pair"]]
    arm = step["arm"]
    job = binding(case)
    initial = None
    if arm=="C":
        if case["control"]=="stale":
            initial = stale[step["pair"]]
        else:
            deploy("current")
            initial = observe({**job,"execution_id":"different-"+job["execution_id"]})
    summary = deploy(case["fixture"])
    began = now()
    start = time.perf_counter_ns()
    def check():
        return inspect_record(observe(job),pub,job,url)
    if arm=="B":
        initial = check()
    if arm=="C":
        inspect_record(initial,pub,job,url)
    result = audit(job,initial,predict,check)
    elapsed = (time.perf_counter_ns()-start)/1e6
    # Adversarial controls are genuine archived observations. Charge generation once.
    elapsed += initial["generation_ms"] if arm=="C" else 0
    return dict(**step,**result,summary=summary,started=began,completed=now(),wall_ms=elapsed,
                initial=initial,objective=job)

def execute():
    frozen = read("freeze.json")
    if any(frozen[k]!=v for k,v in pin().items()) or frozen["ground_truth_sha256"]!=sha("ground_truth.json"):
        raise ValueError("locked inputs changed")
    if frozen["checks_sha256"]!=sha("preflight.json"):
        raise ValueError("changed preflight")
    plan = read("ground_truth.json")
    if plan!=generate(plan["seed"]):
        raise ValueError("plan replay failed")
    if Path("start.json").exists():
        raise FileExistsError("Started previously. No automatic retries.")
    with gateway() as (url,deploy), observer(url) as (pub,observe), server() as predict:
        save("start.json",{"public_key":pub,"source":url,"freeze_sha256":sha("freeze.json"),"at":now()})
        print("Started isolated services. Collecting archived controls.",flush=True)
        stale = {}
        for sid,case in plan["truth"].items():
            if case["control"]=="stale":
                deploy("current")
                stale[sid] = observe(binding(case))
        time.sleep(TTL_SECONDS+.25)
        with open("observations.jsonl","xb") as log:
            for i,step in enumerate(plan["order"],1):
                row = trial(step,plan["truth"],deploy,url,pub,observe,predict,stale)
                log.write(encode({"index":i,**row})+b"\n")
                log.flush()
                print(f"Recorded {i}/30",flush=True)
        save("closed.json",{"closed_at":now(),"observations_sha256":sha("observations.jsonl"),
                            "start_sha256":sha("start.json")})
    # No labels sent to the model. Only score once all responses are on disk.
    rows = [json.loads(line) for line in Path("observations.jsonl").read_bytes().splitlines()]
    with open("raw_results.jsonl","xb") as out:
        for row in rows:
            case = plan["truth"][row["pair"]]
            row.update(expected=case["decision"],metrics=measure(row,case))
            out.write(encode(row)+b"\n")
    summary = summarize(rows)
    save("results.json",summary)
    print(summary["criteria"],flush=True)

if __name__=="__main__":
    if Path.cwd().resolve()!=ROOT:
        sys.exit("Run from the experiment directory")
    parser = argparse.ArgumentParser()
    parser.add_argument("stage",choices=["freeze","run"])
    args = parser.parse_args()
    (freeze if args.stage=="freeze" else execute)()
