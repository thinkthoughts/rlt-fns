# rlt-fns — FNS-003

Independent RLT-FRO mathematical and engineering companion to Fractal Neural Synthesis by Volkan, Zerrin and Daghan Dagli. Third DIY pilot: https://immunesystem.now/pilots/FNS-003/.

**Status:** Frozen technical candidate available for review; independent acceptance pending.

## Available for review — RLT-FNS-001h

November 27, 2026. [Frozen technical candidate](https://github.com/thinkthoughts/rlt-fns/tree/7015035e8b78c3e75f428316a81d9b7f4701b6ff) (branch `rlt-fns-001b`): 23 Lean theorems, one definition, 24 matched declaration identities, 14 negative integrity probes and two positive controls, and a separate rational interval certificate, all supported by user-reported VPS verification. The 74-artifact manifest matched locally; the release gate refused acceptance with exit 1 as intended.

Three correction candidates for the pinned v4 manuscript and implementation:

1. **Modular indexing:** coprime strides permute residues, but adjacent closed cells can share exact coordinates (M=3, indices 1 and 2, normalized coordinates (1/3, −1)).
2. **Taylor remainder:** C¹ alone gives o(s), rather than necessarily O(s²). The Lean counterexample uses real power 3/2 at zero.
3. **Vogel sampling:** the exact centered affine x-field sampled on 256 normalized Vogel points and reshaped to 16×16 has a leading 3×3 determinant in (0.001075694, 0.001075695), hence exact rank at least three. The enclosure uses rational arithmetic with explicit analytic bounds, separate from Lean verification. This concerns an affine test field in the Experiment 2 geometry, not the reported effective rank of the actual generators.

[Source register](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/sources/manifest.json) · [Obligations](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/claims/obligations.json) · [Lean Taylor result](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/lean/Taylor.lean) · [Vogel derivation](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/docs/RLT-FNS-001g-C-VOGEL.md) · [Internal audit](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/docs/RLT-FNS-001h-B-INTERNAL-AUDIT.md) · [Audit repairs](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/docs/RLT-FNS-001h-B1-REPAIRS.md) · [Release manifest](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/claims/release-artifacts.json) · [Pending decision](https://github.com/thinkthoughts/rlt-fns/blob/7015035e8b78c3e75f428316a81d9b7f4701b6ff/claims/release-review.json).

Manifest SHA-256: `6699fa8838e5ba040c1b6019162d2840b358d771b44877500e999e9432354491`.

Volkan, Zerrin and Daghan Dagli, and other interested researchers, are welcome to inspect, reproduce or challenge the findings independently and report discrepancies via GitHub issues. Further joint work is open to discussion. No author endorsement or collaboration is implied. Independent clean replay, independent acceptance, benchmark reproduction, binary64 correspondence and physical energy measurements remain open. The full normal verification transcript was not separately supplied. These findings do not invalidate the empirical classification results.

The default branch retains the initial documentation baseline plus this public review index; the mathematical candidate remains unmerged and unchanged. [Research page](https://immunesystem.now/pilots/FNS-003/).

- [Source register](sources/manifest.json)
- [Obligation register](claims/obligations.json)
- [Initial assessment](docs/RLT-FNS-001-ASSESSMENT.md)
- [Roadmap](docs/RLT-FNS-001-ROADMAP.md)
- [Next development specification](docs/RLT-FNS-001b-SPEC.md)

Upstream revision: [be57087b8b368490e6ed49deb7ed60f0ff0b2fd0](https://github.com/pCwOrM/fractal-neural-synthesis/tree/be57087b8b368490e6ed49deb7ed60f0ff0b2fd0). The Apache license here applies to our original contributions, not upstream BSL-licensed material. No RLT kernel changes.

Reduced storage alone is insufficient to establish reduced energy consumption.

Leading specifications verify trailing generalizations.
