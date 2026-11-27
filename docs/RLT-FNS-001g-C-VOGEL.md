# RLT-FNS-001g-C — Rational Vogel determinant enclosure

## Exact target

For k=0,...,255 define phi=(1+sqrt(5))/2, theta=2*pi/phi^2,
x_k=sqrt((2k+1)/512)*cos(k*theta), and mu=sum(x_k)/256.
Set B_ij=x_(16i+j)-mu for 0<=i,j<16, and D=det(B[0:3,0:3]).
This is the ideal normalized geometry in the independent affine x-field probe,
not the manuscript's actual Fourier or escape field. The pinned Exp2 source
uses Vogel sampling and a 16x16 reshape. Physical scale, translation and
nonzero common normalization do not change exact rank; floating-point
execution and effective rank are distinct questions.

## Derivation and trusted mathematical facts

Intervals are closed rational pairs; addition, subtraction and products
enclose all possible endpoint combinations. Division uses reciprocal
monotonicity on intervals excluding zero. All operations round outwards to
a grid of spacing 10^-24 via exact floor/ceiling. Square roots use integer
square root of floor(q*10^48), with the upper integer incremented by one.
Machin's identity pi=16 atan(1/5)-4 atan(1/239) and the alternating arctan
series enclose pi using 32 terms and the next positive term. Subtracting an
integer multiple of the exact period 2*pi preserves cosine; interval
dependency is conservatively retained. The rational midpoint m of the
reduced argument is checked to satisfy |m|<=4. The degree-47 cosine Taylor
polynomial has terms through degree 46 and Lagrange remainder bounded by
|m|^48/48!, since the 48th derivative is bounded by one. The mean-value
theorem gives |cos(t)-cos(m)|<=|t-m|, so add the interval radius to that
remainder. Propagate bounds through all 256 samples, global mean and
the cyclic 3x3 determinant expansion. All acceptance comparisons are rational.

## Development execution

Exact rational lower endpoint: 67230883574507370657/62500000000000000000000
Exact rational upper endpoint: 268923534298029482913/250000000000000000000000
Thus 0.001075694 < D < 0.001075695.

The certificate script was executed successfully in the development container.
The committed implementation repeats that script. Nine new regression tests
are proposed; VPS replay of the committed version is pending. The nonzero
minor proves rank >=3 for the specified exact affine sampled matrix, assuming
the stated interval lemmas and arithmetic implementation. No Lean
formalization of the interval evaluator, independent review, or exact
correspondence with binary64 execution is claimed. This does not establish
a lower bound on entropy-based effective rank or refute classification
benchmarks. It addresses the general transfer of a Cartesian rank bound
to the Vogel geometry.

No changes to the five mathematical Lean modules or their 24 pins.
Run python3 scripts/certify_vogel.py, then bash scripts/verify.sh.
Independent acceptance remains pending.
