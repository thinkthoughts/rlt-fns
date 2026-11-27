# RLT-FNS-001e — Reported technical verification

2026-11-27. Tested code revision dc7ded95debbbed25078629114f7b86ac2ae41a6, inferred from supplied fast-forward transcript. The VPS transcript reports all 20 registered theorem axiom checks, the 8931-job build, strict compilation, source identity gate and three regression tests passed. The earlier failed build is separately recorded. No independent replay or explicit process exit-code capture.

## Mathematical scope

- cartesian_rank_bound: additive real matrices on finite row and column types have rank at most two.
- taylor_c1: Mathlib real-power function x ↦ x^(3/2) is C1.
- taylor_positive_witness: for positive n, the ratio of the real-power value at 1/n² to (1/n²)² equals n. Combined with taylor_local_ratio this supports the local obstruction; the actual derivative at zero and explicit Taylor remainder Big-O negation have not yet been formalized as declarations.

## Vogel geometry

Independent floating-point affine x-field probe at the pinned Exp2 Vogel layout (256 samples, golden angle, global centering, row-major 16×16 reshape) returns a leading 3×3 determinant of 0.0010756941371921503. This is numerical evidence of rank at least three for this layout, not a certified nonzero determinant of the exact real-valued matrix. It does not reproduce Fourier generator results, establish an effective-rank bound, or invalidate classification experiments. Fixed nonzero normalization scales preserve exact rank, but numerical singular-value thresholds and effective rank require separate treatment.

## Next: RLT-FNS-001f

Freeze all 20 theorem declarations. Add elaborated statement comparison, declaration census, and adversarial gate tests. Complete the Taylor remainder statement or retain its explicit open status. Consider certified interval bounds for the Vogel minor. Independent release acceptance, RLT certificates, benchmark reproduction, numerical correspondence and physical energy evidence remain pending. Main unchanged; no RLT kernel changes.
