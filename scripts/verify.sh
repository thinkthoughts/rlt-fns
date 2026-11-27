#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/check_exact.py
python3 -m unittest discover -s tests -v
lake build
lake env lean -DwarningAsError=true lean/FNS.lean
lake env lean -DwarningAsError=true lean/Strengthened.lean
lake env lean -DwarningAsError=true lean/Correspondence.lean
lake env lean -DwarningAsError=true lean/Completion.lean
python3 scripts/check_axioms.py
python3 scripts/check_vogel.py
