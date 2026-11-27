import Mathlib

namespace RLT.FNS

-- Candidate statements; replay and independent review pending.

theorem seed_bits : 3 * 64 = (192 : ℕ) := by norm_num

theorem seed_bytes : 3 * 8 = (24 : ℕ) := by norm_num

theorem parameter_count (d H : ℕ) : d * H + H = (d + 1) * H := by ring

theorem finite_image_bound {α β : Type*} [DecidableEq β]
    (s : Finset α) (f : α → β) : (s.image f).card ≤ s.card := by
  exact Finset.card_image_le


end RLT.FNS
