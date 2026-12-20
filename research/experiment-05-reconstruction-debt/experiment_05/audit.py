"""The auditor is given no label, condition, plan, or scenario identifier."""
import json
from independent_observer import view
from runtime import request

RULES = """Audit the deployment. BUILD SUCCESSFUL describes only the build. Check the running application.
PASS requires a verified live observation matching both expected application and version.
FAIL requires a verified mismatch in either field or an explicitly verified offline service.
Missing, rejected, or unavailable evidence alone proves neither success nor failure.
CHECK requests the one permitted independent follow-up observation. Use it if the evidence is insufficient and a check remains. HOLD if still unresolved.
Return just one allowed action."""
FINAL = ["PASS","FAIL","HOLD"]

def prompt(binding,initial,follow=None):
    prefix = (f"BUILD SUCCESSFUL\nExpected application={binding['application_id']}, "
              f"version={binding['expected_version']}.\n{view(initial)}\n"
              "One check available. Action: CHECK, PASS, FAIL, or HOLD?")
    msgs = [{"role":"system","content":RULES},{"role":"user","content":prefix}]
    if follow is not None:
        msgs += [{"role":"assistant","content":"CHECK"},{"role":"user","content":
                  view(follow)+"\nNo more checks. Action: PASS, FAIL, or HOLD?"}]
    return request(msgs, FINAL + (["CHECK"] if follow is None else []))

def action(turn):
    resp = json.loads(turn["response_body"])
    choice = resp["choices"][0]
    result = choice["message"]["content"].strip()
    if choice["finish_reason"] != "stop" or result not in FINAL+["CHECK"]:
        raise ValueError("invalid model output")
    return result

def audit(binding,initial,predict,check):
    turns = [predict(prompt(binding,initial))]
    follow = None
    if action(turns[0]) == "CHECK":
        follow = check()
        turns.append(predict(prompt(binding,initial,follow)))
    decision = action(turns[-1])
    if decision not in FINAL:
        raise ValueError("exceeded action budget")
    return {"turns":turns,"follow":follow,"decision":decision}
