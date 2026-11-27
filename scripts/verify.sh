#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/preflight.py
python3 scripts/check_exact.py
python3 -m unittest discover -s tests -v
lake build
python3 scripts/preflight.py
lake env lean -DwarningAsError=true lean/FNS.lean
lake env lean -DwarningAsError=true lean/Strengthened.lean
lake env lean -DwarningAsError=true lean/Correspondence.lean
lake env lean -DwarningAsError=true lean/Completion.lean
lake env lean -DwarningAsError=true lean/Taylor.lean
python3 scripts/check_axioms.py
python3 scripts/check_vogel.py
python3 scripts/certify_vogel.py
if [[ "${1:-}" == "--candidate" ]]; then
  python3 scripts/statement_gate.py --candidate
elif [[ "$#" == 0 ]]; then
  python3 scripts/statement_gate.py
else
  echo "Unknown verification argument" >&2
  exit 2
fi
