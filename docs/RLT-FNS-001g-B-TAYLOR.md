# RLT-FNS-001g-B — Taylor remainder candidate

Three candidate theorems in Taylor.lean: value at zero, derivative at zero, and explicit negation of any local quadratic first-order remainder bound on positive inputs. The existing C1 theorem applies on the full real line for Mathlib real rpow; positive inputs suffice to refute a two-sided bound. Proof reuses taylor_local_ratio and taylor_positive_witness. The derivative API is from pinned Mathlib Deriv.lean. No claim of successful compilation yet.

Run bash scripts/verify.sh --candidate. Existing 21 pins must compare unchanged before candidate output (24 declarations). The new source is not yet a verified source pin; register after successful replay and review. Normal mode fails until the extended snapshot is registered. Adversarial harness positive control count updated to 24, not yet replayed on extension. No prior mathematical module or statement pin changes. No independent acceptance or merge.
