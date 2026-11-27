# RLT-FNS-001c — Reported technical verification

2026-11-27. Tested code revision 60bb071d58b178a0a0149982e0f310bfe905bf17. The user supplied the successful VPS transcript after fast-forwarding to that revision. The preceding failed strict gate is recorded separately. All 11 registered axiom reports passed, with only propext, Classical.choice and Quot.sound present. The 8927-job build, strict compilation, original source identity and three Python regression tests passed. This evidence record is not an independent replay or release approval.

## Scope

- FNS-01/02: arithmetic seed size and parameter count.
- FNS-03: finite image bound and 192-bit string capacity; finite-encoding arithmetic inequality. Exact IEEE encoding correspondence remains open.
- FNS-08: cancellation conditional on a supplied modular inverse, and an exact substituted coordinate collision. Coprime inverse existence and a fully formal aperture remain open.
- FNS-09: vanishing additive 3x3 determinant expression, nonzero counterexample minor, unbounded algebraic ratio. General matrix rank theorem and C1 regularity/asymptotic statement remain open.

No entropy, benchmark, Float64 correspondence or physical energy result is established. The source-identity gate covers the original FNS.lean, not all elaborated declarations. Main unchanged; review pending.

## Next: RLT-FNS-001d

Prove the missing general modular permutation relationship, tie the collision to a formal coordinate definition, and establish rank/differentiability statements as explicitly scoped. Preserve all eleven verified statements; add exact elaborated statement comparisons and adversarial gate tests before release acceptance. Consider a separate exact study of the actual Vogel layout. No RLT kernel change.
