# RLT-FNS-001b — candidate development

Branch only; no release approval. Original exact Python checks and candidate Lean declarations. Lean 4.34.1, Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612 and dependency manifest taken from the pinned TI build; replay pending. RLT reference revision 0ecc148e80b8f3f5086d25fabc297ffc228346f4, no certificates yet.

FNS-03: finite image cardinality, arithmetic seed size and parameter count are candidate Lean statements. Strict binary64 count and 192-bit specialization remain open.

FNS-08: finite permutation checks and exact rational Rule-of-Thirds coordinates for M=1..256. Shared endpoints can violate global injectivity. The check is not a universal proof or a Float64 comparison.

FNS-09: Taylor remainder ratio on s=1/n² is n, with g(x)=|x|^(3/2). A centered Cartesian affine matrix has form a 1ᵀ + 1 bᵀ, hence rank at most two. For arbitrary non-Cartesian arrangements the centered 4×4 identity has a 3×3 minor 1/4, hence rank at least three; choose x-coordinates equal to the uncentered entries and g(x,y)=x. This is a layout counterexample, not a claim about actual Vogel samples. Fixed epsilon forces normalized magnitudes to zero as s→0, but scale-invariant rank need not vanish. Formal rank and differentiability proofs pending.

Run scripts/verify.sh after installing pinned Lean and obtaining dependencies. Axiom reports are informational; automated axiom policy, statement pins, source gate, adversarial probes and independent review remain pending. No upstream code copied, no energy claims, no kernel changes.
