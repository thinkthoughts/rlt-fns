# RLT-FNS-001 — Preliminary assessment

2026-11-27. Static AI-assisted inspection, not independent technical acceptance. Source: FNS-SRC-001, pinned revision in the source manifest. Selected manuscript sections, benchmark CSV, relevant experimental functions, fixed-point Lean source and core tests inspected. Full manuscript audit, dependency replay and physical testing remain open.

## A01 — Capacity and storage

Proposition 1: for a fixed deterministic generator, image cardinality is bounded by seed cardinality. Binary64 has 64 bits per encoding; three encodings occupy 192 bits. Excluding nonfinite encodings yields a strict bound below 2^192. Distinguish bit patterns from numerical values (signed zero). Fix gamma, epsilon, aperture, dimensions, cutoff, bailout, platform arithmetic and all other configuration; otherwise account for their information separately. Conditional Kolmogorov bound needs a fixed decoding machine and coding overhead. Seed storage excludes firmware, metadata, readout and volatile buffers. The paper explicitly distinguishes these regimes.

## A02 — Taylor-ramp rank

Experiment 2 asserts an O(s²) remainder for arbitrary C1 generators. Differentiability guarantees o(s); locally Lipschitz derivative or bounded Hessian is sufficient for O(s²). Counterexample g(x)=|x|^(3/2) at zero is C1 and the ratio of remainder to s² diverges. Even with a nonzero gradient, a rank-at-most-two centered affine ramp requires a Cartesian product matrix arrangement; the experiment uses Vogel samples reshaped to 16×16. No such rank implication follows from differentiability alone. With fixed positive epsilon, normalized variation tends to zero as s tends to zero; scale-free rank of a nonzero matrix is a separate question. At stationary points higher-order terms may dominate. Report finite measured effective ranks separately from asymptotic exact matrix rank. These are preliminary mathematical findings, not a claim that reported results are false.

## A03 — Modular aperture

For L>0 and gcd(p,L)=1, multiplication by p modulo L is a permutation. Verify row and column indexing within each cell, then examine adjacent cells sharing endpoints. Do not infer global geometric injectivity merely from coprimality. Float64 coordinate collisions at fine zoom require separate tests.

## A04 — Kernel correspondence

Verify.lean requests axiom reports for ten WerracleProof theorems: four modular facts, two escape output bounds, one square bound, two closed sensitivity examples, one gas-model inequality. An additional bounded-fuel lemma appears in the source. No Lean replay performed. The radius-two Q16.16 model checks before updating; v4 escape_field_points checks after updating, radius 256, smooth log-based output, finite cutoff. The legacy src/mandelbrot_core.py uses radius 2 and zero-based escape indices. These are distinct specifications. A finite nonescape sentinel is not proof of Mandelbrot membership. The fixed-point square theorem does not prove all arithmetic operations or compiled hardware safety; gas-model arithmetic is not measured gas.

## A05 — Reported comparisons

| Dataset | FNS INT8 accuracy | Seeded ELM INT8 accuracy | FNS bytes | Seeded ELM bytes |
|---|---:|---:|---:|---:|
| Ionosphere | 90.30% | 90.32% | 285 | 269 |
| Optical Digits | 97.22% | 98.22% | 2598 | 2582 |
| PenDigits | 97.90% | 98.50% | 2598 | 2582 |
| Satimage | 87.00% | 88.05% | 1570 | 1554 |

Source: pinned exp4_real_world_summary.csv. Author-reported mean accuracy only; no independent reproduction or statistical superiority inferred. Seeded ELM uses 16 fewer reported bytes with slightly higher mean accuracy on each dataset. FNS's distinctive research targets may be structured adaptation and local continuity. Check selection history, actual serialization and deployment arithmetic; NumPy timings do not constitute MCU energy measurements.

## Disposition

Register twelve obligations; prioritize FNS-03, FNS-08 and FNS-09. No upstream modifications, copied implementation, proof execution or benchmark execution. Release acceptance pending.
