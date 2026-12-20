# Experiment 05 | Unscored hardware and package snapshot
from pathlib import Path
import importlib.metadata as md, hashlib, json, sys, subprocess, datetime as dt, platform, zipfile
from google.colab import files
stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
snapshot = Path("/content") / ("E05_environment_" + stamp)
snapshot.mkdir()
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def capture(*args):
    return subprocess.check_output(args, text=True).strip()
gpu = capture("nvidia-smi","--query-gpu=name,memory.total,memory.free,driver_version,compute_cap","--format=csv")
print(gpu, flush=True)
(snapshot/"GPU.txt").write_text(gpu + "\n\n" + capture("nvidia-smi") + "\n")
packages = sorted({d.metadata["Name"]+"=="+d.version for d in md.distributions() if d.metadata["Name"]},key=str.lower)
(snapshot/"packages.txt").write_text("\n".join(packages)+"\n")
environment = dict(captured_utc=stamp, phase="unscored preflight", python=sys.version, platform=platform.platform(), gpu=gpu, package_count=len(packages), packages_sha256=digest(snapshot/"packages.txt"), gpu_sha256=digest(snapshot/"GPU.txt"))
(snapshot/"environment.json").write_text(json.dumps(environment,indent=2))
archive = snapshot.with_suffix(".zip")
with zipfile.ZipFile(archive,"x",zipfile.ZIP_DEFLATED) as z:
    for p in sorted(snapshot.iterdir()):
        z.write(p,p.name)
print("Saved",archive.name,len(packages),"packages",digest(archive))
files.download(str(archive))
