import Init

/- A common denominator turns the positive comparison into a Nat inequality.
The input x stands for 2^38 times a nonnegative value, scaled by c. -/
namespace Global46

def inc (c x : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => inc c x k + (if c*4^k ≤ x then 3*(c*4^k) else 0)

theorem major (c x k : Nat) :
    x ≤ c + inc c x k + (x - c*4^k) := by
  induction k with
  | zero => simp [inc]; omega
  | succ k ih =>
    rw [inc, Nat.pow_succ, ← Nat.mul_assoc c (4^k) 4]
    split <;> omega

abbrev Sample := List (Nat × Nat)
def mass (xs : Sample) : Nat := (xs.map Prod.snd).sum
def cost (xs : Sample) : Nat := (xs.map fun p => p.1*p.2).sum
def tail (t : Nat) (xs : Sample) : Nat := (xs.map fun p => (p.1 - t)*p.2).sum
def above (t : Nat) (xs : Sample) : Nat :=
  (xs.map fun p => if t ≤ p.1 then p.2 else 0).sum

def bill (c : Nat) (xs : Sample) : Nat → Nat
  | 0 => 0
  | k+1 => bill c xs k + 3*(c*4^k)*above (c*4^k) xs

theorem bill_cons (c x y k : Nat) (xs : Sample) :
    bill c ((x,y)::xs) k = inc c x k * y + bill c xs k := by
  induction k with
  | zero => simp [inc,bill]
  | succ k ih =>
    rw [bill, ih, bill, inc, Nat.add_mul]
    simp only [above,List.map_cons,List.sum_cons,Nat.mul_add]
    split <;> (try simp) <;> omega

theorem bound (c k : Nat) (xs : Sample) :
    cost xs ≤ c*mass xs + bill c xs k + tail (c*4^k) xs := by
  induction xs with
  | nil =>
    have he : bill c [] k = 0 := by
      induction k with
      | zero => rfl
      | succ k h => simp [bill,above,h]
    simp [mass,cost,tail,he]
  | cons p xs ih =>
    obtain ⟨x,y⟩ := p
    have hm := Nat.mul_le_mul_right y (major c x k)
    rw [Nat.add_mul, Nat.add_mul] at hm
    rw [bill_cons]
    simp only [cost, mass, tail, List.map_cons, List.sum_cons, Nat.mul_add] at ih ⊢
    omega

theorem cut23 (c : Nat) (xs : Sample) :
    cost xs ≤ c*mass xs + bill c xs 23 + tail (c*2^38*256) xs := by
  have e : c*2^38*256 = c*4^23 := by rw [Nat.mul_assoc]
  rw [e]
  exact bound c 23 xs

#print axioms Global46.cut23
end Global46
