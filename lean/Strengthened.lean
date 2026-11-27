import FNS

namespace RLT.FNS

-- Fixed deterministic map on all 192-bit strings.
theorem seed_capacity {β : Type*} [DecidableEq β]
    (f : (Fin 192 → Bool) → β) :
    (Finset.univ.image f).card ≤ 2 ^ 192 := by
  calc
    _ ≤ (Finset.univ : Finset (Fin 192 → Bool)).card := finite_image_bound _ _
    _ = 2 ^ 192 := by simp [Fintype.card_fun]

-- Count encodings with exponent not all ones; signed zero counted twice.
theorem finite_encoding_count :
    ((2 : ℕ)^64 - 2^53)^3 < 2^192 := by norm_num

-- Cancellation in a modular ring via a certified multiplicative inverse.
-- Existence of this inverse from gcd(p,L)=1 is a separate obligation.
theorem coprime_residue_cancel {L : ℕ} (p q a b : ZMod L)
    (h : q * p = 1) (he : p * a = p * b) : a = b := by
  calc
    a = q * (p * a) := by rw [← mul_assoc, h, one_mul]
    _ = q * (p * b) := by rw [he]
    _ = b := by rw [← mul_assoc, h, one_mul]

-- Exact normalized manuscript coordinates for M=3, L=2.
-- The two column/sub-column offsets are (0,+1/2) and (1,-1/2).
theorem rot_collision :
    ((2/3 : ℚ) * (0 + 1/2), (2/3 : ℚ) * (-1 - 1/2)) =
    ((2/3 : ℚ) * (1 - 1/2), (2/3 : ℚ) * (-1 - 1/2)) := by norm_num

-- Any 3×3 minor of an additive row/column matrix vanishes.
theorem affine_minor_zero (a b c x y z : ℝ) :
    (a+x)*((b+y)*(c+z)-(b+z)*(c+y)) -
    (a+y)*((b+x)*(c+z)-(b+z)*(c+x)) +
    (a+z)*((b+x)*(c+y)-(b+y)*(c+x)) = 0 := by ring

-- Leading 3×3 minor of I₄ - J₄/4.
theorem noncartesian_minor_nonzero :
    (3/4 : ℚ)*((3/4)*(3/4)-(-1/4)*(-1/4)) -
    (-1/4)*((-1/4)*(3/4)-(-1/4)*(-1/4)) +
    (-1/4)*((-1/4)*(-1/4)-(3/4)*(-1/4)) = 1/4 := by norm_num

-- Algebraic witness family for failure of a quadratic remainder bound.
-- This is not yet a differentiability theorem for |x|^(3/2).
theorem taylor_ratio_unbounded (K : ℝ) :
    ∃ n : ℝ, 0 < n ∧ K < n ∧
      (1/n^3) / (1/n^2)^2 = n := by
  refine ⟨max K 0 + 1, ?_, ?_, ?_⟩
  · have h := le_max_right K (0 : ℝ)
    linarith
  · have h := le_max_left K (0 : ℝ)
    linarith
  · have h : (max K 0 + 1 : ℝ) ≠ 0 := by
      have h' := le_max_right K (0 : ℝ)
      linarith
    field_simp

end RLT.FNS
