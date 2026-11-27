"""End-to-end negative probes in a disposable copy; original tree untouched.

Reuse compiled Lake dependencies via a symlink. Never build modified modules:
statement_gate elaborates temporary source files; original imports remain pinned.
"""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(root, script, marker, success=False):
    r = subprocess.run([sys.executable, "scripts/" + script], cwd=root,
                       text=True, capture_output=True, timeout=600)
    out = r.stdout + r.stderr
    if (r.returncode == 0) != success or marker not in out:
        raise RuntimeError(f"unexpected probe result ({r.returncode}): {out}")
    print("PASS:", marker, flush=True)

def edit_json(path, fn):
    obj = json.loads(path.read_text())
    fn(obj)
    path.write_text(json.dumps(obj, indent=2) + "\n")

def main():
    paths = sorted(p for d in ["lean","claims","scripts"] for p in (ROOT/d).rglob("*")
                   if p.is_file() and "__pycache__" not in p.parts)
    before = {p:sha(p) for p in paths}
    with tempfile.TemporaryDirectory(prefix="fns-probes-") as tmp:
        root = Path(tmp)
        for d in ["lean","claims","scripts"]:
            shutil.copytree(ROOT/d,root/d,ignore=shutil.ignore_patterns("__pycache__"))
        for p in ["lakefile.toml","lake-manifest.json","lean-toolchain"]:
            shutil.copy2(ROOT/p,root/p)
        (root/".lake").symlink_to(ROOT/".lake",target_is_directory=True)
        def probe(label, rel, mutate, script, marker):
            p = root/rel
            original = p.read_bytes() if p.exists() else None
            try:
                mutate(p)
                print("PROBE:",label,flush=True)
                run(root,script,marker)
            finally:
                if original is None:
                    p.unlink()
                else:
                    p.write_bytes(original)
        run(root,"statement_gate.py","Elaborated statement and definition snapshot matched: 24",True)
        probe("source edit","lean/FNS.lean",lambda p:p.write_text(p.read_text()+"\n-- changed\n"),
              "check_axioms.py","baseline source identity mismatch")
        probe("unregistered file","lean/Unexpected.lean",lambda p:p.write_text("import Mathlib\n"),
              "statement_gate.py","Lean source inventory mismatch")
        probe("Lake target edit","lakefile.toml",lambda p:p.write_text(p.read_text().replace('"FNS", "Strengthened"','"Strengthened"')),
              "statement_gate.py","Lake configuration identity mismatch")
        probe("valid altered theorem","lean/FNS.lean",lambda p:p.write_text(p.read_text().replace("3 * 64 = (192 : ℕ)","3 * 8 = (24 : ℕ)")),
              "statement_gate.py","elaborated declaration snapshot mismatch")
        probe("unregistered theorem","lean/Completion.lean",lambda p:p.write_text(p.read_text()+"\ntheorem RLT.FNS.extra : True := trivial\n"),
              "statement_gate.py","unexpected or duplicate declaration: RLT.FNS.extra")
        probe("declaration in verification module","lean/Verify.lean",lambda p:p.write_text(p.read_text()+"\ntheorem RLT.FNS.extra : True := trivial\n"),
              "statement_gate.py","preflight identity mismatch: lean/Verify.lean")
        probe("forbidden axiom in proof","lean/FNS.lean",lambda p:p.write_text(p.read_text().replace("theorem seed_bits : 3 * 64 = (192 : ℕ) := by norm_num","theorem seed_bits : 3 * 64 = (192 : ℕ) := by\n  exact False.elim (Classical.choice (show Nonempty False from by sorry))")),
              "statement_gate.py","sorry")
        probe("altered definition body hash","claims/statement-pins.json",lambda p:edit_json(p,lambda o:o["declarations"]["RLT.FNS.rotCoordinate"].update(value_sha256="0"*64)),
              "statement_gate.py","elaborated declaration snapshot mismatch")
        probe("missing pin","claims/statement-pins.json",lambda p:edit_json(p,lambda o:o["declarations"].pop("RLT.FNS.seed_bits")),
              "statement_gate.py","elaborated declaration snapshot mismatch")
        probe("missing axiom report","lean/Verify.lean",lambda p:p.write_text(p.read_text().replace("#print axioms RLT.FNS.seed_bits\n","")),
              "check_axioms.py","preflight identity mismatch: lean/Verify.lean")
        probe("manifest edit","lake-manifest.json",lambda p:p.write_text(p.read_text()+"\n"),
              "statement_gate.py","preflight identity mismatch: lake-manifest.json")
        probe("toolchain edit","lean-toolchain",lambda p:p.write_text(p.read_text()+"\n"),
              "statement_gate.py","preflight identity mismatch: lean-toolchain")
        probe("verification command edit","lean/Verify.lean",lambda p:p.write_text(p.read_text()+"\n#check True\n"),
              "statement_gate.py","preflight identity mismatch: lean/Verify.lean")
        probe("custom axiom dependency","lean/FNS.lean",lambda p:p.write_text(p.read_text().replace(
              "theorem seed_bits : 3 * 64 = (192 : ℕ) := by norm_num",
              "axiom customSeed : 3 * 64 = (192 : ℕ)\ntheorem seed_bits : 3 * 64 = (192 : ℕ) := customSeed")),
              "statement_gate.py","customSeed")
        run(root,"statement_gate.py","Elaborated statement and definition snapshot matched: 24",True)
    if any(sha(p)!=h for p,h in before.items()):
        raise RuntimeError("original source changed")
    print("INTEGRITY PROBES PASSED: 14 negative, 2 positive controls")

if __name__ == "__main__":
    main()
