import Positive46

namespace Global48
open Global46

theorem cap (c x k : Nat) :
    inc c x k + c ≤ c * 4^k := by
  induction k with
  | zero => simp [inc]
  | succ k ih =>
    rw [inc, Nat.pow_succ, ← Nat.mul_assoc c (4^k) 4]
    split <;> omega

theorem payment (c x k : Nat) :
    inc c x k + (x - c * 4^k) ≤ 4*x := by
  induction k with
  | zero => simp [inc]; omega
  | succ k ih =>
    have h := cap c x k
    rw [inc, Nat.pow_succ, ← Nat.mul_assoc c (4^k) 4]
    split <;> omega

theorem payment_all (c k : Nat) (xs : Sample) :
    bill c xs k + tail (c * 4^k) xs ≤ 4 * cost xs := by
  induction xs with
  | nil =>
    have hz : bill c [] k = 0 := by
      induction k with
      | zero => rfl
      | succ m hm => simp [bill,above,hm]
    simp [hz,tail,cost]
  | cons p xs ih =>
    obtain ⟨x,y⟩ := p
    have h := Nat.mul_le_mul_right y (payment c x k)
    rw [Nat.add_mul, Nat.mul_assoc 4 x y] at h
    rw [bill_cons]
    simp only [tail,cost,List.map_cons,List.sum_cons,Nat.mul_add] at ih ⊢
    omega

#print axioms Global48.payment_all
end Global48
