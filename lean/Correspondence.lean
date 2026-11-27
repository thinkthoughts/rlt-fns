import Strengthened

namespace RLT.FNS

theorem coprime_stride_bijective (L p : ℕ) (h : Nat.Coprime p L) :
    Function.Bijective (fun x : ZMod L => (p : ZMod L) * x) := by
  have hi : (p : ZMod L) * (p : ZMod L)⁻¹ = 1 :=
    ZMod.coe_mul_inv_eq_one p h
  constructor
  · intro a b hab
    exact coprime_residue_cancel (p : ZMod L) (p : ZMod L)⁻¹ a b
      (by rw [mul_comm, hi]) hab
  · intro y
    refine ⟨(p : ZMod L)⁻¹ * y, ?_⟩
    change (p : ZMod L) * ((p : ZMod L)⁻¹ * y) = y
    rw [← mul_assoc, hi, one_mul]

-- Parameterized rational grid; L, pr and pc are supplied by the caller.
-- For the manuscript M=3 case these are 2,5,7.
def rotCoordinate (L pr pc k : ℕ) : ℚ × ℚ :=
  let r := k % 9
  let q := k / 9
  ((2/3 : ℚ) * ((↑(r % 3) : ℚ) - 1 +
      (↑((q / L * pc + 3*r) % L) : ℚ) / (↑(L-1) : ℚ) - 1/2),
   (2/3 : ℚ) * ((↑(r / 3) : ℚ) - 1 +
      (↑((q * pr) % L) : ℚ) / (↑(L-1) : ℚ) - 1/2))

theorem rot_coordinate_collision :
    rotCoordinate 2 5 7 1 = rotCoordinate 2 5 7 2 := by
  norm_num [rotCoordinate]

theorem rot_collision_transformed (cx cy s : ℚ) :
    (cx + s * (rotCoordinate 2 5 7 1).1,
     cy + s * (rotCoordinate 2 5 7 1).2) =
    (cx + s * (rotCoordinate 2 5 7 2).1,
     cy + s * (rotCoordinate 2 5 7 2).2) := by
  rw [rot_coordinate_collision]

-- Explicit factorization through a two-dimensional inner index.
theorem cartesian_factorization {m n : Type*} (a : m → ℝ) (b : n → ℝ) :
    ∃ U : Matrix m (Fin 2) ℝ, ∃ V : Matrix (Fin 2) n ℝ,
      ∀ i j, (U * V) i j = a i + b j := by
  refine ⟨Matrix.of (fun i k => if k = 0 then a i else 1),
    Matrix.of (fun k j => if k = 0 then 1 else b j), ?_⟩
  intro i j
  simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.of_apply]

theorem cartesian_minor_general {m n : Type*} (a : m → ℝ) (b : n → ℝ)
    (i j k : m) (x y z : n) :
    (a i+b x)*((a j+b y)*(a k+b z)-(a j+b z)*(a k+b y)) -
    (a i+b y)*((a j+b x)*(a k+b z)-(a j+b z)*(a k+b x)) +
    (a i+b z)*((a j+b x)*(a k+b y)-(a j+b y)*(a k+b x)) = 0 :=
  affine_minor_zero (a i) (a j) (a k) (b x) (b y) (b z)

-- Local algebraic witness: arbitrarily small positive scale and arbitrarily large ratio.
theorem taylor_local_ratio (K δ : ℝ) (hd : 0 < δ) :
    ∃ n : ℝ, 0 < n ∧ K < n ∧ 0 < 1/n^2 ∧ 1/n^2 < δ ∧
      (1/n^3) / (1/n^2)^2 = n := by
  let n := max (max K 1) (1/δ) + 1
  have hK : K ≤ max K (1 : ℝ) := le_max_left _ _
  have h1 : (1 : ℝ) ≤ max K 1 := le_max_right _ _
  have hA : max K (1 : ℝ) ≤ max (max K 1) (1/δ) := le_max_left _ _
  have hB : 1/δ ≤ max (max K 1) (1/δ) := le_max_right _ _
  have hn : 1 < n := by dsimp [n]; linarith
  have hp : 0 < n := by linarith
  have hδ : 1/δ < n := by dsimp [n]; linarith
  have hm : 1 < n*δ := (div_lt_iff₀ hd).mp hδ
  have hsq : n < n^2 := by nlinarith [mul_pos hp (sub_pos.mpr hn)]
  have hd2 : 1 < n^2*δ := lt_trans hm (mul_lt_mul_of_pos_right hsq hd)
  refine ⟨n, hp, ?_, by positivity, ?_, ?_⟩
  · dsimp [n]; linarith
  · apply (div_lt_iff₀ (sq_pos_of_pos hp)).2
    simpa [mul_comm] using hd2
  · field_simp [ne_of_gt hp]

end RLT.FNS
