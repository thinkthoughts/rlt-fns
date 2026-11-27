# RLT-FNS-001b — Initial mathematical baseline

Proposed implementation specification; no proof result yet.

1. FNS-03: formalize finite deterministic image cardinality, then specialize to a finite set of 192-bit seeds. Keep strict inequality conditional on exclusion of encodings; prove encoding count separately if supported. Do not claim entropy or Kolmogorov bounds from cardinality alone.
2. FNS-08: prove modular stride permutation for positive modulus and coprime stride; verify within-cell pair indexing with exact integer/rational coordinates and seek shared-boundary duplicates. Preserve counterexamples.
3. FNS-09: register the C1 remainder counterexample and corrected differentiability statement. Prove Cartesian centered affine matrix rank ≤2 under explicit layout assumptions. Separate Vogel layout and epsilon behavior. Do not assert a rank bound for the actual spiral without proof.

Pin Lean/Mathlib and RLT revisions before implementation. Register exact theorem statements, axiom reports and evidence classes; no sorry or unapproved axioms. RLT only for supported arithmetic statements; do not expand its kernel. Run reproducible build and tests; record negative probes and exact revisions. Review pending; develop on a separate branch. No upstream code redistribution, benchmark execution or hardware claims in this milestone.
