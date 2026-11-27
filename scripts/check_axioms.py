import json
import re
import subprocess
import hashlib
from preflight import static
from pathlib import Path

root = Path(__file__).resolve().parents[1]
p = json.loads((root / "claims/lean-baseline.json").read_text())
data = (root / p["path"]).read_bytes()
blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
if blob != p["git_blob_sha"]:
    raise SystemExit("baseline source identity mismatch")
for entry in p["additional_baseline"]:
    data = (root / entry["path"]).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if blob != entry["git_blob_sha"]:
        raise SystemExit("baseline source identity mismatch: " + entry["path"])
static(root)
expected = {"RLT.FNS." + n for n in p["expected_declarations"]}
r = subprocess.run(["lake", "env", "lean", "-DwarningAsError=true", "lean/Verify.lean"],
                   cwd=root, text=True, capture_output=True)
print(r.stdout, end="")
print(r.stderr, end="")
if r.returncode:
    raise SystemExit(r.returncode)
if r.stderr.strip():
    raise SystemExit('unexpected axiom stderr')
seen = set()
allowed = {"propext", "Classical.choice", "Quot.sound"}
for line in r.stdout.splitlines():
    m = re.fullmatch(r"'([^']+)' depends on axioms: \[([^\]]*)\]", line)
    none = re.fullmatch(r"'([^']+)' does not depend on any axioms", line)
    if not m and not none:
        if line.strip():
            raise SystemExit("unexpected axiom output: " + line)
        continue
    name = (m or none).group(1)
    axioms = {x.strip() for x in m.group(2).split(",") if x.strip()} if m else set()
    if name not in expected or name in seen or not axioms <= allowed:
        raise SystemExit("unexpected declaration or axiom: " + line)
    seen.add(name)
if seen != expected:
    raise SystemExit("missing axiom reports: " + str(expected - seen))
print("Baseline source identity and registered axiom reports passed:", len(seen))
