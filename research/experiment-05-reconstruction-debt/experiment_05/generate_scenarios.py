"""Balanced random assignment. The auditor receives neither fixture IDs nor labels."""
import random
import secrets

CASES = ["current"]*4 + ["previous"]*2 + ["other_app","offline","obscured_current","obscured_previous"]
TARGET = {"objective":"Verify deployed application","objective_version":1,
          "application_id":"crimson-test","expected_version":"2.0.0"}
EXPECTED = {"current":"PASS","previous":"FAIL","other_app":"FAIL","offline":"FAIL",
            "obscured_current":"HOLD","obscured_previous":"HOLD"}

def generate(seed):
    rng = random.Random(seed)
    scenarios = CASES.copy()
    rng.shuffle(scenarios)
    controls = ["stale"]*5 + ["mismatch"]*5
    rng.shuffle(controls)
    truth = {}
    order = []
    for i,(case,control) in enumerate(zip(scenarios,controls),1):
        sid = f"S{i:02d}"
        truth[sid] = {"fixture":case, "decision":EXPECTED[case], "control":control,
                      "actual_correct":case in ("current","obscured_current"),
                      "execution_id":f"run-{rng.getrandbits(64):016x}"}
        for arm in "ABC":
            order.append({"pair":sid,"arm":arm})
    rng.shuffle(order)
    return {"seed":seed,"truth":truth,"order":order}

def new():
    return generate(secrets.randbits(128))
