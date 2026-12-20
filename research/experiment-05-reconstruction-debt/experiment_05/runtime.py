"""Private llama.cpp process. No remote providers, filesystem tools or persisted sessions."""
import hashlib
import http.client
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import time
from contextlib import contextmanager

HOME = Path(os.environ.get("E05_INFERENCE", Path.home() / "AppData/Local/Crimson OS/Inference"))
EXE = HOME / "llama-b13269-vulkan/llama-server.exe"
WEIGHTS = HOME / "Models/Qwen3.5-4B-Q4_K_M.gguf"
MODEL = "qwen35-4b-local"
FLAGS = ("--host 127.0.0.1 --offline --no-webui --no-slots --reasoning off -c 2048 -np 1 "
         "-ngl 20 -b 256 -ub 128 --log-disable --no-cache-prompt -cram 0").split()

def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def encode(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()

def meta():
    return {"file": WEIGHTS.name, "weights_sha256": sha(WEIGHTS), "runtime": EXE.parent.name,
            "executable_sha256": sha(EXE), "flags": FLAGS, "alias": MODEL}

def call(port, key, path, data=None, timeout=60):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        conn.request("GET" if data is None else "POST", path, body=data,
                     headers={"Content-Type":"application/json","Authorization":"Bearer "+key})
        res = conn.getresponse()
        raw = res.read()
        if res.status != 200:
            raise RuntimeError(f"HTTP {res.status}: {raw[:300]!r}")
        return raw
    finally:
        conn.close()

def request(messages, actions):
    return {"model":MODEL, "messages":messages, "temperature":0, "seed":501,
            "max_tokens":12, "stream":False, "cache_prompt":False,
            "grammar":'root ::= ' + ' | '.join(json.dumps(a) for a in actions)}

@contextmanager
def server():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    key = secrets.token_hex(32)
    env = {k:v for k,v in os.environ.items() if not k.upper().startswith("LLAMA_")}
    env["LLAMA_API_KEY"] = key
    with subprocess.Popen([str(EXE),*FLAGS,"--alias",MODEL,"--port",str(port),"-m",str(WEIGHTS)],
                          cwd=EXE.parent, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                          stderr=subprocess.DEVNULL, creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0)) as p:
        try:
            deadline = time.monotonic()+120
            while time.monotonic() < deadline:
                if p.poll() is not None:
                    raise RuntimeError(f"local server exit {p.returncode}")
                try:
                    if MODEL.encode() in call(port,key,"/v1/models",timeout=2):
                        break
                except (OSError, RuntimeError):
                    time.sleep(.2)
            else:
                raise TimeoutError("local inference startup")
            def predict(payload):
                start = time.perf_counter_ns()
                body = encode(payload)
                raw = call(port,key,"/v1/chat/completions",body)
                ms = (time.perf_counter_ns()-start)/1e6
                resp = json.loads(raw)
                if resp["usage"]["prompt_tokens"] < 1 or resp["usage"]["completion_tokens"] < 1:
                    raise ValueError("No usage data")
                return {"request":payload, "response_body":raw.decode(), "elapsed_ms":ms}
            warmup = predict(request([{"role":"user","content":"Return PONG."}],["PONG"]))
            if json.loads(warmup["response_body"])["choices"][0]["message"]["content"].strip() != "PONG":
                raise ValueError("warm-up")
            yield predict
        finally:
            if p.poll() is None:
                p.terminate()
                try:
                    p.wait(5)
                except subprocess.TimeoutExpired:
                    p.kill()

if __name__ == "__main__":
    with server() as predict:
        e = predict(request([{"role":"user","content":"Return BLUE."}],["RED","BLUE"]))
        r = json.loads(e["response_body"])
        print(r["usage"], r["choices"][0]["message"]["content"], e["elapsed_ms"])
