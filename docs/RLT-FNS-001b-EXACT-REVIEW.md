# RLT-FNS-001b — Exact arithmetic review

Finite evidence recorded in evidence/RLT-FNS-001b-exact-run.txt, bound to the two checked source blobs at bd70c6c812b47559d3eb571bcfaf14b6f7e41e6c. All 6087 coprime (L,p) cases within 1..100 passed, all M=1..256 enumerated for coordinate collisions, all 100 Taylor ratios passed, three regression tests passed. Python optimized execution also passed because the check uses explicit exceptions.

## Modular permutation and collision

For gcd(p,L)=1, L>0, equality of pk and pj modulo L implies L divides p(k-j); Bezout gives L divides k-j. For k,j in [0,L), equality follows, so multiplication permutes the finite residue set. This analytical argument is not yet a Lean proof.

For M=3, L=2, p_r=5, p_c=7. Indices 1 and 2 both have q=0, row=-1. Their column offsets are 0 and 1, their sub-column offsets +1/2 and -1/2 respectively, giving the same normalized x=1/3 and y=-1. With arbitrary positive scale s and center c, equality persists in exact arithmetic. The manuscript does not need to claim global injectivity for this to be a relevant distinction. No inference of classification invalidity. M=4352 and M=16640 (parameter counts for d=16 or 64, H=256) show 260 and 512 duplicate coordinates respectively in the exact model. Actual Float64 correspondence and benchmark impact remain open.

## Taylor and rank

The finite checks support the exact witnesses. For s=1/n², the remainder ratio of |s|^(3/2) to s² equals n for every positive integer n by algebra. The centered affine Cartesian matrix has rank ≤2 by sum-of-two-rank-one decomposition. An arbitrary arrangement can have rank ≥3: the centered 4×4 identity has a 3×3 minor 1/4. The actual Vogel sampling arrangement remains untested. Formal Lean proofs pending.

## Next gate

Use the pinned toolchain on a Lean-capable host: lake exe cache get; bash scripts/verify.sh. Record actual axiom output and build exit status. Then strengthen finite seed specialization, modular permutation and rank proofs, with statement pins and axiom enforcement before independent acceptance. RLT certificates pending. No technical release is asserted.
