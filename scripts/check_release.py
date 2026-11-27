"""Release decision gate; technical verification alone never approves release."""
import hashlib
import json
from pathlib import Path
import subprocess
import argparse

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/"claims/release-artifacts.json"
DECISION=ROOT/"claims/release-review.json"
EXCLUDE={"claims/release-artifacts.json","claims/release-review.json"}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def inventory():
    # Tracked files only: reject dirty or untracked nonignored repository files.
    if subprocess.check_output(["git","status","--porcelain","--untracked-files=all"],cwd=ROOT).strip():
        raise SystemExit("release requires clean working tree")
    paths=subprocess.check_output(["git","ls-files","-z"],cwd=ROOT).decode().split("\0")
    result={}
    for p in sorted(set(paths)-EXCLUDE-{""}):
        f=ROOT/p
        if f.is_symlink() or not f.is_file():
            raise SystemExit("unsupported artifact: "+p)
        result[p]=sha(f.read_bytes())
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--candidate",action="store_true")
    args=ap.parse_args()
    actual=inventory()
    if args.candidate:
        path=ROOT/".lake/release-candidate.json"
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps({"schema":"rlt-fns-release-v1","artifacts":actual},indent=2,sort_keys=True)+"\n")
        print("Release candidate inventory:",path,len(actual))
        print("REVIEW PENDING")
        return
    manifest=json.loads(MANIFEST.read_text())
    if manifest.get("schema")!="rlt-fns-release-v1" or manifest.get("artifacts")!=actual:
        raise SystemExit("release artifact mismatch")
    review=json.loads(DECISION.read_text())
    if review.get("decision")!="ACCEPT":
        raise SystemExit("independent release review pending")
    if review.get("manifest_sha256")!=sha(MANIFEST.read_bytes()):
        raise SystemExit("review manifest digest mismatch")
    if not isinstance(review.get("reviewer"),str) or not review["reviewer"].strip():
        raise SystemExit("reviewer missing")
    if not isinstance(review.get("review_record"),str) or not review["review_record"].strip():
        raise SystemExit("review record missing")
    print("RELEASE RECORD CONSISTENT (reviewer authenticity requires human verification)")

if __name__=="__main__":
    main()
