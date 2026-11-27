"""Pinned verification inputs. No Lake execution before static checks."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import re

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "lakefile.toml": "6f5178cccbb187be8794593f500ff492929ae959",
    "lake-manifest.json": "1db82664b72ac3c249d750e7ad675a8d6983df1b",
    "lean-toolchain": "ba8ebf2dbaf6a668cd2a0e086186d6d569b69ff5",
    "lean/Verify.lean": "83f9992b51dc06a0c1d398b8490d1978663352fe",
}

def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def static(root=ROOT):
    for path, expected in PINS.items():
        if blob(root/path) != expected:
            raise SystemExit("preflight identity mismatch: "+path)
    for path in ("lakefile.lean",):
        if (root/path).exists():
            raise SystemExit("unexpected Lake configuration: "+path)

def command(args, cwd):
    return subprocess.check_output(args,cwd=cwd,text=True).strip()

def environment(root=ROOT):
    static(root)
    manifest=json.loads((root/"lake-manifest.json").read_text())
    for p in manifest["packages"]:
        path=root/manifest["packagesDir"]/p["name"]
        if not (path/".git").exists():
            raise SystemExit("dependency checkout missing: "+p["name"])
        if command(["git","rev-parse","HEAD"],path)!=p["rev"]:
            raise SystemExit("dependency revision mismatch: "+p["name"])
        if command(["git","status","--porcelain","--untracked-files=all"],path):
            raise SystemExit("dirty dependency checkout: "+p["name"])
    version=command(["lean","--version"],root)
    if not re.search(r"\bversion 4\.34\.1(?:,|\s|$)",version):
        raise SystemExit("compiler version mismatch: "+version)
    print(version)
    print("ENVIRONMENT PREFLIGHT PASSED: 9 dependency checkouts")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--static",action="store_true")
    args=ap.parse_args()
    if args.static:
        static()
        print("STATIC PREFLIGHT PASSED")
    else:
        environment()
