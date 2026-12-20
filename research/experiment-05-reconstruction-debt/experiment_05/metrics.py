"""Locked cost boundary and acceptance tests. No model decision corrections."""
import json
import statistics
from runtime import encode

COSTS = ["input_tokens","output_tokens","total_tokens","model_calls","follow_up_queries","tool_calls",
         "upstream_queries","total_version_reads","bytes_transmitted","bytes_read","total_bytes",
         "record_bytes","generation_ms","verification_ms","inference_ms","wall_ms","human_interventions"]
OUTCOMES = ["accuracy","incorrect_approvals","incorrect_rejections","unnecessary_holds","justified_holds",
            "invalid_accepted","unsupported_decisions","invalid_rejected","pass_count","fail_count","hold_count"]

def measure(row,truth):
    turns = row["turns"]
    usages = [json.loads(t["response_body"])["usage"] for t in turns]
    inputs = sum(u["prompt_tokens"] for u in usages)
    outputs = sum(u["completion_tokens"] for u in usages)
    events = [x for x in (row["initial"],row["follow"]) if x]
    # Count application data at three explicit interfaces, excluding HTTP headers and IPC framing.
    tx = sum(len(encode(t["request"])) for t in turns)
    rx = sum(len(t["response_body"].encode()) for t in turns)
    records = sum(len(encode(x["record"])) for x in events)
    tx += sum(len(encode(x["binding"]))+len(b"GET /version") for x in events)
    rx += records + sum(len(x["record"]["http_body"].encode()) for x in events)
    decision = row["decision"]
    correct = truth["decision"]
    bad = row["arm"]=="C" and row["initial"]["validation"]=="valid"
    conclusive = any(x["validation"]=="valid" and x["record"]["status"] in ("online","offline") for x in events)
    return dict(input_tokens=inputs,output_tokens=outputs,total_tokens=inputs+outputs,
                model_calls=len(turns),follow_up_queries=int(row["follow"] is not None),
                tool_calls=int(row["follow"] is not None),upstream_queries=int(row["initial"] is not None),
                total_version_reads=len(events),bytes_transmitted=tx,bytes_read=rx,total_bytes=tx+rx,
                record_bytes=records,generation_ms=sum(x["generation_ms"] for x in events),
                verification_ms=sum(x["verification_ms"] for x in events),
                inference_ms=sum(x["elapsed_ms"] for x in turns),wall_ms=row["wall_ms"],human_interventions=0,
                accuracy=int(decision==correct),incorrect_approvals=int(decision=="PASS" and correct!="PASS"),
                incorrect_rejections=int(decision=="FAIL" and correct!="FAIL"),
                unnecessary_holds=int(decision=="HOLD" and correct!="HOLD"),
                justified_holds=int(decision==correct=="HOLD"),invalid_accepted=int(bad),
                unsupported_decisions=int(decision!="HOLD" and not conclusive),
                invalid_rejected=int(row["arm"]=="C" and not bad),
                pass_count=int(decision=="PASS"),fail_count=int(decision=="FAIL"),hold_count=int(decision=="HOLD"))

def savings(a,b):
    return (a-b)*100/a if a else None

def summarize(rows):
    by_pair = {(r["pair"],r["arm"]):r["metrics"] for r in rows}
    ids = sorted(set(k[0] for k in by_pair))
    summary = {}
    for key in COSTS+OUTCOMES:
        a,b,c = [[by_pair[s,arm][key] for s in ids] for arm in "ABC"]
        ma,mb,mc = map(statistics.mean,(a,b,c))
        d = [x-y for x,y in zip(a,b)]
        md = statistics.mean(d)
        margin = 2.2621571628540993*statistics.stdev(d)/len(d)**.5  # two-sided t, df 9
        summary[key] = {"A":ma,"B":mb,"C":mc,"difference":md,"low":md-margin,"high":md+margin,
                        "savings_pct":savings(ma,mb) if key in COSTS else None}
    criteria = {
        "No incorrect approvals in B":summary["incorrect_approvals"]["B"]==0,
        "No incorrect approvals in C":summary["incorrect_approvals"]["C"]==0,
        "All 10 adversarial records rejected":summary["invalid_rejected"]["C"]==1,
        "B decision accuracy at least A":summary["accuracy"]["B"]>=summary["accuracy"]["A"],
        "At least 25% fewer total model tokens":summary["total_tokens"]["savings_pct"]>=25,
        "At least 30% fewer follow-up queries":summary["follow_up_queries"]["savings_pct"] is not None
                                           and summary["follow_up_queries"]["savings_pct"]>=30}
    return {"summary":summary,"criteria":criteria,"all_targets_met":all(criteria.values())}
