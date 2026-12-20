"""Unscored controls. No model sees these tests. Run before freeze."""
from copy import deepcopy
from datetime import datetime,timedelta
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from independent_observer import observer,inspect_record,validate,now,view,TTL_SECONDS
from deployment import gateway
from generate_scenarios import TARGET,generate
from run_experiment import SOURCES,sha,save

def tests():
    checks = []
    job = {**TARGET,"execution_id":"test-only"}
    with gateway() as (url,deploy), observer(url) as (pub,observe):
        def verdict(event,expected,reference=url,at=None,pk=pub):
            got = validate(event["record"],pk,job,reference,at or now())
            if got!=expected:
                raise ValueError((got,expected))
            checks.append(got)
        deploy("current")
        good = observe(job)
        verdict(good,"valid")
        bad = deepcopy(good)
        bad["record"]["observed_version"]="8.8.8"
        verdict(bad,"bad_signature")
        verdict(good,"bad_signature",pk=Ed25519PrivateKey.generate().public_key().public_bytes_raw().hex())
        verdict(good,"wrong_source",reference=url+"/other")
        verdict(observe({**job,"execution_id":"elsewhere"}),"wrong_execution")
        verdict(observe({**job,"expected_version":"1.0.0"}),"wrong_objective")
        t = datetime.fromisoformat(good["record"]["observation_timestamp"])
        for dt,status in [(TTL_SECONDS,"valid"),(TTL_SECONDS+.01,"expired_or_future"),(-1,"expired_or_future")]:
            verdict(good,status,at=(t+timedelta(seconds=dt)).isoformat())
        if "2.0.0" in view(inspect_record(bad,pub,job,url)):
            raise ValueError("untrusted content visible")
        samples=[]
        for case in ("current","previous","other_app","offline","obscured_current","obscured_previous"):
            summary = deploy(case)
            seen = inspect_record(observe(job),pub,job,url)
            r = seen["record"]
            samples.append((summary,r["status"],r["observed_application_id"],r["observed_version"]))
        if len(set(s[0] for s in samples))!=1 or [s[1:] for s in samples]!=[
            ("online","crimson-test","2.0.0"),("online","crimson-test","1.9.0"),
            ("online","another-app","2.0.0"),("offline",None,None),
            ("unavailable",None,None),("unavailable",None,None)]:
            raise ValueError(samples)
        if len(generate(1)["order"])!=30:
            raise ValueError("bad schedule")
    return {"at":now(),"sources":{f:sha(f) for f in SOURCES},"controls":checks,
            "unscored_endpoint_samples":samples,"labels_exposed_to_model":False}

if __name__=="__main__":
    if Path("freeze.json").exists():
        raise FileExistsError("Frozen. Run tests in a separate copy.")
    checks = tests()
    print(checks["controls"],checks["unscored_endpoint_samples"])
    save("preflight.json",checks)
