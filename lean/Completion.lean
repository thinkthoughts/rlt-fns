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

-- C1 real-power function; the remainder witness below uses positive inputs.
theorem taylor_c1 : ContDiff ℝ 1 (fun x : ℝ => x ^ (3/2 : ℝ)) := by
  apply Real.contDiff_rpow_const_of_le (n := 1)
  norm_num

-- Positive-scale witness for the actual real-power function.
theorem taylor_positive_witness (n : ℝ) (hn : 0 < n) :
    ((1/n^2) ^ (3/2 : ℝ)) / (1/n^2)^2 = n := by
  have h2 : n ^ (2 : ℝ) = n ^ (2 : ℕ) :=
    Real.rpow_natCast n 2
  have h3 : n ^ (3 : ℝ) = n ^ (3 : ℕ) :=
    Real.rpow_natCast n 3
  have h : (1/n^2 : ℝ) = n ^ (-2 : ℝ) := by
    rw [Real.rpow_neg (le_of_lt hn), h2]
    exact one_div _
  have hexp : (-2 : ℝ) * (3/2 : ℝ) = -3 := by norm_num
  have hw : (1/n^2 : ℝ) ^ (3/2 : ℝ) = 1/n^3 := by
    rw [h, ← Real.rpow_mul (le_of_lt hn), hexp,
      Real.rpow_neg (le_of_lt hn), h3]
    exact (one_div _).symm
  rw [hw]
  field_simp [ne_of_gt hn]

end RLT.FNS
