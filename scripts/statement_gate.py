"""Enumerate elaborated declarations; compare against separately frozen candidate snapshot.
Enumerator adapted from our RLT-TI gate at bd06011aa5b562f8fe759064fa5f94cfc91cae2a.
Candidate generation never writes the accepted pin file.
"""
import argparse
import re
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
try:
    from .preflight import static
except ImportError:
    from preflight import static

ROOT = Path(__file__).resolve().parents[1]
MODULES = ["FNS","Strengthened","Correspondence","Completion","Taylor"]
EXPECTED_LAKEFILE = "name = \"rlt_fns\"\nversion = \"0.1.0\"\ndefaultTargets = [\"FNS\", \"Strengthened\", \"Correspondence\", \"Completion\", \"Taylor\"]\n\n[[require]]\nname = \"mathlib\"\ngit = \"https://github.com/leanprover-community/mathlib4.git\"\nrev = \"d13f23b723b8a846827a245b89c10fc7d3f11612\"\n\n[[lean_lib]]\nname = \"FNS\"\nsrcDir = \"lean\"\n\n[[lean_lib]]\nname = \"Strengthened\"\nsrcDir = \"lean\"\n\n[[lean_lib]]\nname = \"Correspondence\"\nsrcDir = \"lean\"\n\n[[lean_lib]]\nname = \"Completion\"\nsrcDir = \"lean\"\n\n[[lean_lib]]\nname = \"Taylor\"\nsrcDir = \"lean\"\n"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
PINS = ROOT / "claims/statement-pins.json"
CANDIDATE = ROOT / ".lake/fns-candidate-pins.json"
ENUMERATOR = r'''

namespace RLTFNSGate
open Lean in
/-- Alpha-normal form: binder names replaced by `x`, metadata removed. -/
partial def anon : Expr → Expr
  | .forallE _ t b bi => .forallE `x (anon t) (anon b) bi
  | .lam _ t b bi => .lam `x (anon t) (anon b) bi
  | .letE _ t v b nd => .letE `x (anon t) (anon v) (anon b) nd
  | .app f a => .app (anon f) (anon a)
  | .mdata _ e => anon e
  | .proj s i e => .proj s i (anon e)
  | e => e
end RLTFNSGate

open Lean Elab Command in
#eval show CommandElabM Unit from do
  let env ← getEnv
  for (n, ci) in env.constants.map₂.toList do
    if n.isInternalDetail || (`RLTFNSGate).isPrefixOf n then continue
    let kind := match ci with
      | .thmInfo _ => "theorem" | .defnInfo _ => "def" | .axiomInfo _ => "axiom"
      | .opaqueInfo _ => "opaque" | .inductInfo _ => "inductive" | .ctorInfo _ => "ctor"
      | .recInfo _ => "rec" | .quotInfo _ => "quot"
    let axs ← Lean.collectAxioms n
    let pp ← liftTermElabM (Lean.PrettyPrinter.ppExpr ci.type)
    let value := match ci with
      | .defnInfo d => toString (RLTFNSGate.anon d.value)
      | _ => ""
    let j := Json.mkObj [("name", toJson n.toString), ("kind", toJson kind),
      ("type_pp", toJson (toString pp)), ("type_expr", toJson (toString (RLTFNSGate.anon ci.type))),
      ("value_expr", toJson value), ("axioms", toJson (axs.map (·.toString)))]
    IO.println s!"FNSGATE {j.compress}"
'''

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

def inventory(root):
    expected = {"lean/" + m + ".lean" for m in MODULES} | {"lean/Verify.lean"}
    actual = {p.relative_to(root).as_posix() for p in root.rglob("*.lean")
              if not {".lake", ".git"} & set(p.relative_to(root).parts)}
    require(actual == expected, "Lean source inventory mismatch: " + str(actual ^ expected))
    # Exact configuration comparison, deliberately stricter than a TOML subset parser.
    require((root / "lakefile.toml").read_bytes() == EXPECTED_LAKEFILE.encode("utf-8"),
            "Lake configuration identity mismatch")

def validate_rows(rows, expected):
    result = {}
    for r in rows:
        name = r["name"]
        require(name in expected and name not in result, "unexpected or duplicate declaration: " + name)
        require(r["kind"] == expected[name], "wrong declaration kind: " + name)
        require(set(r["axioms"]) <= ALLOWED, "forbidden axiom: " + name)
        require(bool(r["type_expr"]), "empty expression: " + name)
        require(r["kind"] != "def" or bool(r["value_expr"]), "empty definition body: " + name)
        result[name] = {"kind": r["kind"], "type": r["type_pp"],
                        "type_sha256": digest(r["type_expr"]),
                        "value_sha256": digest(r["value_expr"]) if r["kind"] == "def" else None,
                        "axioms": sorted(r["axioms"])}
    require(set(result) == set(expected), "missing declarations: " + str(set(expected)-set(result)))
    return result

def compare(actual, pinned):
    require(actual == pinned, "elaborated declaration snapshot mismatch")

def enumerate_module(module):
    with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=ROOT / ".lake", delete=False) as f:
        f.write((ROOT / "lean" / (module + ".lean")).read_text() + ENUMERATOR)
        path = Path(f.name)
    try:
        r = subprocess.run(["lake","env","lean","-DwarningAsError=true",str(path)],
                           cwd=ROOT, text=True, capture_output=True)
        require(r.returncode == 0, r.stdout + r.stderr)
        require(not r.stderr.strip(), r.stderr)
        rows = []
        for line in r.stdout.splitlines():
            if module == "Verify" and (re.fullmatch(r"\x27[^\x27]+\x27 depends on axioms: \[[^\]]*\]", line) or re.fullmatch(r"\x27[^\x27]+\x27 does not depend on any axioms", line)):
                continue
            require(line.startswith("FNSGATE "), "unexpected output: " + line)
            rows.append(json.loads(line[len("FNSGATE "):]))
        return rows
    finally:
        path.unlink()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidate", action="store_true")
    args = ap.parse_args()
    inventory(ROOT)
    static(ROOT)
    baseline = json.loads((ROOT / "claims/lean-baseline.json").read_text())
    expected = {"RLT.FNS."+n:"theorem" for n in baseline["expected_declarations"]}
    expected["RLT.FNS.rotCoordinate"] = "def"
    rows = [r for module in MODULES + ["Verify"] for r in enumerate_module(module)]
    actual = validate_rows(rows, expected)
    if args.candidate:
        pinned = json.loads(PINS.read_text())["declarations"]
        compare({k:actual[k] for k in pinned}, pinned)
        print("Previously registered declaration identities preserved:", len(pinned))
        CANDIDATE.write_text(json.dumps({"declarations":actual},indent=2,sort_keys=True)+"\n")
        print("Candidate snapshot written:", CANDIDATE, "declarations:", len(actual))
        print("REVIEW PENDING; candidate is not an accepted pin file")
    else:
        compare(actual,json.loads(PINS.read_text())["declarations"])
        print("Elaborated statement and definition snapshot matched:",len(actual))

if __name__ == "__main__":
    main()
