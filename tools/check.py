"""Build and freshly replay the pinned finite Lean core; record exact inputs."""
import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

root = Path(__file__).resolve().parents[1]
proof = root / "Proof"
evidence = root / "evidence"
evidence.mkdir(exist_ok=True)
inputs = sorted(proof.glob("*.lean")) + sorted((proof/"NearMinimum").glob("*.lean"))
inputs += [proof/"lakefile.toml", proof/"lake-manifest.json", proof/"lean-toolchain"]
inputs += [root/"formal-claims.json", root/"tools/check.py"]
identity = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
records = []
for name, cmd in [
    ("build", ["lake", "build"]),
    ("axioms", ["lake", "env", "lean", "Audit.lean"]),
    ("fresh-kernel", ["lake", "env", "leanchecker", "--fresh", "-v", "NearMinimum"]),
]:
    start = time.monotonic()
    log = evidence/(name+".log")
    with log.open("w") as f:
        run = subprocess.run(cmd, cwd=proof, stdout=f, stderr=subprocess.STDOUT)
    record = {"stage": name, "command": cmd, "exit_code": run.returncode,
              "elapsed_seconds": round(time.monotonic()-start,3),
              "log": str(log.relative_to(root)),
              "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest()}
    records.append(record)
    print(json.dumps(record), flush=True)
    if run.returncode:
        print(log.read_text()[-5000:])
        sys.exit(run.returncode)

audit = (evidence/"axioms.log").read_text()
reported = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", audit)
reported += [(name, "") for name in re.findall(r"'([^']+)' does not depend on any axioms", audit)]
allowed = {"propext", "Classical.choice", "Quot.sound"}
for name, raw in reported:
    assert set(raw.replace("\n", " ").replace(",", " ").split()) <= allowed, (name, raw)
expected = json.loads((root/"formal-claims.json").read_text())["declarations"]
assert len(reported) == len(expected), (len(reported),len(expected))
assert {n for n,_ in reported} == {x["name"] for x in expected}
assert all(hashlib.sha256((root/name).read_bytes()).hexdigest()==sha for name,sha in identity.items())
receipt = {"completed_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "lean_toolchain": (proof/"lean-toolchain").read_text().strip(),
           "source_inputs_sha256": identity, "audited_declarations": len(reported),
           "allowed_axioms": sorted(allowed), "stages": records,
           "scope": json.loads((root/"formal-claims.json").read_text())["scope"]}
(evidence/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps({"complete":True,"declarations":len(reported),"full_fresh_import_replay":True}),flush=True)
