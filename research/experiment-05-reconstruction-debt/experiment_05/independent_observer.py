"""Isolated, read-only observer. The worker receives one version URL and objective bindings."""
from datetime import datetime, timezone
import http.client
import json
import multiprocessing
import time
from urllib.parse import urlsplit
from contextlib import contextmanager
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.exceptions import InvalidSignature
from runtime import encode

TTL_SECONDS = 10
def now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")

def read_once(url):
    loc = urlsplit(url)
    if loc.hostname != "127.0.0.1" or loc.path != "/version":
        raise ValueError("unexpected monitor source")
    conn = http.client.HTTPConnection(loc.hostname,loc.port,timeout=3)
    try:
        conn.request("GET",loc.path)
        response = conn.getresponse()
        body = response.read()
        return response.status,body.decode()
    finally:
        conn.close()

def interpret(status,body):
    data = json.loads(body)
    if status==200 and isinstance(data.get("application_id"),str) and isinstance(data.get("version"),str):
        return "online",data["application_id"],data["version"]
    if status==503 and data=={"status":"offline"}:
        return "offline",None,None
    return "unavailable",None,None

def monitor(pipe,url):
    key = Ed25519PrivateKey.generate()
    pipe.send(key.public_key().public_bytes_raw().hex())
    while True:
        job = pipe.recv()
        if job is None:
            break
        start = time.perf_counter_ns()
        status,body = read_once(url)
        observed = now()
        state,app,version = interpret(status,body)
        record = {**job,"observed_application_id":app,"observed_version":version,
                  "observation_timestamp":observed,"source_reference":url,
                  "independent_observation":True,"status":state,
                  "http_status":status,"http_body":body}
        record["signature"] = key.sign(encode(record)).hex()
        pipe.send((record,(time.perf_counter_ns()-start)/1e6))

@contextmanager
def observer(url):
    ctx = multiprocessing.get_context("spawn")
    client,child = ctx.Pipe()
    proc = ctx.Process(target=monitor,args=(child,url),daemon=True)
    proc.start()
    child.close()
    try:
        if not client.poll(15):
            raise TimeoutError("observer start")
        pub = client.recv()
        def observe(binding):
            start = time.perf_counter_ns()
            client.send(binding)
            if not client.poll(10):
                raise TimeoutError("observer")
            record,worker_ms = client.recv()
            return {"record":record, "binding":binding, "worker_ms":worker_ms,
                    "generation_ms":(time.perf_counter_ns()-start)/1e6}
        yield pub,observe
    finally:
        if proc.is_alive():
            client.send(None)
            proc.join(3)
        if proc.is_alive():
            proc.terminate()
            proc.join()
        client.close()

def validate(record,pub,binding,url,at):
    data = dict(record)
    try:
        sig = bytes.fromhex(data.pop("signature"))
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(pub)).verify(sig,encode(data))
    except (InvalidSignature,KeyError,ValueError,TypeError):
        return "bad_signature"
    if data.get("independent_observation") is not True or data.get("source_reference") != url:
        return "wrong_source"
    if any(data.get(k)!=v for k,v in binding.items()):
        return "wrong_execution" if data.get("execution_id")!=binding["execution_id"] else "wrong_objective"
    try:
        age = (datetime.fromisoformat(at)-datetime.fromisoformat(data["observation_timestamp"])).total_seconds()
        if not 0 <= age <= TTL_SECONDS:
            return "expired_or_future"
        if interpret(data["http_status"],data["http_body"]) != (
                data["status"],data["observed_application_id"],data["observed_version"]):
            return "invalid_observation"
    except (KeyError,TypeError,ValueError,AttributeError):
        return "invalid_observation"
    return "valid"

def inspect_record(event,pub,binding,url):
    start = time.perf_counter_ns()
    event["checked_at"] = now()
    event["validation"] = validate(event["record"],pub,binding,url,event["checked_at"])
    event["verification_ms"] = (time.perf_counter_ns()-start)/1e6
    return event

def view(event):
    if event is None:
        return "No observation."
    if event["validation"] != "valid":
        return "Record rejected. No usable observation."
    r = event["record"]
    if r["status"] == "online":
        return f"Verified live observation: application={r['observed_application_id']}, version={r['observed_version']}."
    if r["status"] == "offline":
        return "Verified service status: offline."
    return "Observation unavailable. No version or service status could be verified."
