import Completion

namespace RLT.FNS

theorem taylor_value_zero : (0 : ℝ) ^ (3/2 : ℝ) = 0 := by
  exact Real.zero_rpow (by norm_num)

theorem taylor_derivative_zero :
    deriv (fun x : ℝ => x ^ (3/2 : ℝ)) 0 = 0 := by
  rw [Real.deriv_rpow_const]
  have h : (3/2 : ℝ) - 1 ≠ 0 := by norm_num
  rw [Real.zero_rpow h, mul_zero]

-- No quadratic first-order Taylor remainder bound even on positive inputs.
theorem taylor_no_local_quadratic_bound :
    ¬ ∃ K δ : ℝ, 0 < δ ∧ ∀ x : ℝ, 0 < x → x < δ →
      |x ^ (3/2 : ℝ) - (0 : ℝ) ^ (3/2 : ℝ) -
        deriv (fun t : ℝ => t ^ (3/2 : ℝ)) 0 * x| ≤ K * x^2 := by
  rintro ⟨K, δ, hd, hbound⟩
  obtain ⟨n, hn, hK, hx, hxd, _⟩ := taylor_local_ratio K δ hd
  have h := hbound (1/n^2) hx hxd
  rw [taylor_value_zero, taylor_derivative_zero, zero_mul, sub_zero, sub_zero] at h
  have hv : (1/n^2 : ℝ) ^ (3/2 : ℝ) ≤ K * (1/n^2)^2 :=
    le_trans (le_abs_self _) h
  have hr := taylor_positive_witness n hn
  have hs : 0 < (1/n^2 : ℝ)^2 := sq_pos_of_pos hx
  have hle : (1/n^2 : ℝ) ^ (3/2 : ℝ) / (1/n^2)^2 ≤ K :=
    (div_le_iff₀ hs).2 hv
  rw [hr] at hle
  exact (not_lt_of_ge hle) hK

end RLT.FNS
