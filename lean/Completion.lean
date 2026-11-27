import Correspondence

namespace RLT.FNS

theorem cartesian_rank_bound {m n : Type*} [Fintype m] [Fintype n]
    (a : m → ℝ) (b : n → ℝ) :
    (Matrix.of (fun i j => a i + b j)).rank ≤ 2 := by
  obtain ⟨U,V,h⟩ := cartesian_factorization a b
  have he : Matrix.of (fun i j => a i + b j) = U * V := by
    ext i j
    exact (h i j).symm
  rw [he]
  calc
    _ ≤ U.rank := Matrix.rank_mul_le_left U V
    _ ≤ Fintype.card (Fin 2) := Matrix.rank_le_card_width U
    _ = 2 := by simp

-- Mathlib's real rpow uses the absolute-value convention for noninteger powers.
theorem taylor_c1 : ContDiff ℝ 1 (fun x : ℝ => x ^ (3/2 : ℝ)) := by
  apply Real.contDiff_rpow_const_of_le (n := 1)
  norm_num

-- Positive-scale witness for the actual real-power function.
theorem taylor_positive_witness (n : ℝ) (hn : 0 < n) :
    ((1/n^2) ^ (3/2 : ℝ)) / (1/n^2)^2 = n := by
  have h : (1/n^2 : ℝ) = n ^ (-2 : ℝ) := by
    rw [Real.rpow_neg (le_of_lt hn)]
    have h2 := Real.rpow_natCast n 2
    norm_num at h2
    rw [h2]
    ring
  have h3 : (n ^ (-2 : ℝ)) ^ (3/2 : ℝ) = 1/n^3 := by
    rw [← Real.rpow_mul (le_of_lt hn)]
    norm_num
    rw [Real.rpow_neg (le_of_lt hn)]
    have hpow := Real.rpow_natCast n 3
    norm_num at hpow
    rw [hpow]
    ring
  conv_lhs => rw [show (1/n^2 : ℝ) ^ (3/2 : ℝ) = 1/n^3 from by rw [h,h3]]
  field_simp [ne_of_gt hn]

end RLT.FNS
