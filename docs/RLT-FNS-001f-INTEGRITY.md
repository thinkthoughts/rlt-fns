# RLT-FNS-001f — Candidate integrity gate

Freeze all four verified mathematical modules by exact Git blob IDs. Enumerate elaborated declarations via Lean, collecting kinds, normalized type expressions, pretty-printed types, definition bodies and axioms. Expect 20 theorems and rotCoordinate. Source inventory includes the four modules and Verify.lean. The enumerator is adapted from our pinned TI gate. Internal Lean declarations and the enumerator namespace are excluded; this is a scoped census, not an independent kernel checker.

Run bash scripts/verify.sh --candidate to generate .lake/fns-candidate-pins.json; candidate generation is not acceptance. Normal verification requires a separate reviewed claims/statement-pins.json, which is intentionally absent until actual elaborated output is available. Transfer candidate JSON for review before committing pins. Nine synthetic parser/comparator tests cover valid input and altered types, display, definition bodies, missing, duplicate, unexpected and wrong-kind declarations and forbidden axioms. These are unit probes, not yet end-to-end adversarial Lean runs. No full lakefile root validation or authenticated reviewer gate yet.

No mathematical theorem changes. Taylor derivative and exact asymptotic statement and certified Vogel determinant remain separate open obligations. Independent replay and release acceptance pending.
