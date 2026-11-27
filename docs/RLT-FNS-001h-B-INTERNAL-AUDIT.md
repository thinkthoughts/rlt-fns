# RLT-FNS-001h-B — Internal pre-release audit

Disposition: DO NOT ACCEPT YET. Internal static review by development assistant, not independent acceptance. Target 8b120f1365b90acaac1cfb340d78306e5efb5c50; upstream be57087b8b368490e6ed49deb7ed60f0ff0b2fd0.

## Inspected evidence

Current target tree, README, source manifest, preliminary assessment, exact arithmetic script, interval evaluator and its tests/derivation, statement gate, axiom gate, adversarial harness, baseline and declaration registry metadata, Taylor module, toolchain and dependency manifest. Earlier development inspection of the other four pinned Lean mathematical modules informs this assessment; their blob identities are unchanged in the target tree. Reopened upstream body.tex and run_paper1_v4_suite.py, verified returned blob identities against manifest, inspected capacity proposition, standardization, Taylor-ramp statement (body.tex line 277), aperture implementation (lines 153–168), Vogel sampling (209–216), Exp2 standardization (649–651) and spectral metric definition. No full upstream PDF comparison or benchmark replay. No fresh Lean or Python execution during this audit; previous user VPS evidence is not independent replay.

## Mathematics and scope

The Taylor C1 counterexample addresses an actual universal claim in the pinned manuscript. The C1 theorem together with the derivative-zero theorem rules out the default-derivative concern. C1 yields first-order little-o remainder; locally Lipschitz derivative suffices for quadratic remainder. The one-dimensional function extends to a planar field independent of y. The centered additive Cartesian rank bound is distinct from a Vogel reshape. The exact interval evaluator uses rational arithmetic; endpoint multiplication, reciprocals excluding zero, integer square-root enclosure, alternating arctangent series for the two positive inverse arguments, periodic reduction, cosine degree-47 Taylor remainder and Lipschitz widening are sound by static mathematical inspection for their actual calls. The resulting positive enclosure establishes a nonzero 3x3 minor of the ideal affine test field, not an effective-rank lower bound or reproduction of the actual Fourier/lattice experiments. The exact normalized Rule-of-Thirds collision matches implementation indexing at M=3 (e.g. d=2,H=1). It establishes an endpoint collision, not failure of all experimental configurations. Proposition 1 explicitly fixes configuration and excludes NaN/Inf for strict cardinality; seed counting and finite image theorems support scoped parts, not proof of full executable-map totality or Shannon/Kolmogorov claims. Energy evidence absent; reduced storage alone insufficient.

## Findings

H01 HIGH — Environment identity is not enforced. lakefile is byte-pinned, but manifest and toolchain are not. Checks happen after lake build, so add fail-closed preflight before any Lake command, verify dependency checkout revisions/cleanliness and record actual compiler version. No successful exploitation executed.

H02 HIGH — No release gate binds an independent decision to exact artifacts. Add a reviewed immutable manifest including scripts, tests, pins, source register, toolchain and evidence; bind review to digest and reject pending/changed records. Do not imply authentication from a self-entered reviewer string.

M01 MEDIUM — Verify.lean remains unpinned and executable Lean commands can emit text; enumerator filters report lines and excludes internal names and its own namespace. The census is scoped, not arbitrary command safety. Pin exact Verify source or generate it exclusively from frozen names; avoid relying on printed reports as sole evidence. Threat model: modification of Verify while mathematical sources and pins remain fixed. No exploit executed. 

M02 MEDIUM — Shared compiled cache trusted; clean replay and independent kernel checking remain outstanding. Current probes intentionally use unchanged imports. Explicitly distinguish this from modified dependency replay.

M03 MEDIUM — Forbidden-axiom probe uses sorry, testing strict compiler warnings. Add a valid elaborating theorem using a custom axiom and test rejection by actual dependency/census gate. Also test manifest/toolchain changes and Verify command tampering. Existing ten negative cases remain legitimate within scope.

L01 LOW — README status still 001a; update release status, evidence links, 23 theorem/24 identities, numerical vs rational vs kernel scope and pending reviews. Older historical notes may remain historical.

L02 LOW — Interval helpers accept some invalid generic inputs (e.g. atan_inv lacks domain guard, point permits float conversion); actual certificate calls satisfy assumptions. Add explicit input contracts and boundary tests; avoid claiming generic interval library certification.

## Next

Repair H01/H02/M01/M03 and update README; add clean-replay protocol for M02. Run full normal verification and expanded adversarial suite on VPS. Submit immutable repaired revision to independent reviewer. Preserve all five mathematical source blobs and 24 declaration pins. No merge or release approval.
