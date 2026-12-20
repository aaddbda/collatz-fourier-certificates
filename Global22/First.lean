import Init

/-! First-moment upper bounds from one coordinate only.
    No approximation to x or y is made inside the bin theorem. -/

namespace Global22.First

abbrev Row := Nat × Nat

def mass : List Row → Nat
  | [] => 0
  | (x,_) :: rs => x + mass rs

def joint : List Row → Nat
  | [] => 0
  | (x,y) :: rs => x*y + joint rs

def InBin (m i D y : Nat) : Prop := i*D ≤ m*y ∧ m*y < (i+1)*D

/-- The ratio bound is uniform in x and independent of group size. -/
theorem row_bound {m i D U x y : Nat} (hm : 0 < m) (hi : m ≤ i)
    (h : InBin m i D y) (hy : y ≤ U) (hu : m*U ≤ (i+1)*D) :
    x*y ≤ U*x ∧ m*(U*x) ≤ (m+1)*(x*y) := by
  have hd : D ≤ y :=
    Nat.le_of_mul_le_mul_left (Nat.le_trans (Nat.mul_le_mul_right D hi) h.1) hm
  have q : m*U ≤ (m+1)*y := by
    rw [Nat.add_mul, Nat.one_mul] at hu ⊢
    exact Nat.le_trans hu (Nat.add_le_add h.1 hd)
  constructor
  · rw [Nat.mul_comm U x]
    exact Nat.mul_le_mul_left x hy
  · rw [← Nat.mul_assoc, Nat.mul_comm x y, ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right x q

theorem group_bound (rs : List Row) {m i D U : Nat} (hm : 0 < m) (hi : m ≤ i)
    (hu : m*U ≤ (i+1)*D)
    (h : ∀ p ∈ rs, InBin m i D p.2 ∧ p.2 ≤ U) :
    joint rs ≤ U*mass rs ∧ m*(U*mass rs) ≤ (m+1)*joint rs := by
  induction rs with
  | nil => simp [mass, joint]
  | cons r rs ih =>
    obtain ⟨x,y⟩ := r
    obtain ⟨h1,h2⟩ := h (x,y) (by simp)
    have ht := ih (fun p hp => h p (List.mem_cons_of_mem _ hp))
    have hr := row_bound (x := x) hm hi h1 h2 hu
    simp only [joint, mass, Nat.mul_add]
    exact ⟨Nat.add_le_add hr.1 ht.1, Nat.add_le_add hr.2 ht.2⟩

structure Group where
  i : Nat
  D : Nat
  U : Nat
  rows : List Row

def Valid (m : Nat) (g : Group) : Prop :=
  m ≤ g.i ∧ g.D > 0 ∧ m*g.U ≤ (g.i+1)*g.D ∧
    ∀ p ∈ g.rows, InBin m g.i g.D p.2 ∧ p.2 ≤ g.U

def charge : List Group → Nat
  | [] => 0
  | g :: gs => g.U*mass g.rows + charge gs

def flatten : List Group → List Row
  | [] => []
  | g :: gs => g.rows ++ flatten gs

theorem joint_append (a b : List Row) : joint (a ++ b) = joint a + joint b := by
  induction a with
  | nil => simp [joint]
  | cons r a ih => simp [joint, ih, Nat.add_assoc]

theorem groups_bound (gs : List Group) {m : Nat} (hm : 0 < m)
    (h : ∀ g ∈ gs, Valid m g) :
    joint (flatten gs) ≤ charge gs ∧ m*charge gs ≤ (m+1)*joint (flatten gs) := by
  induction gs with
  | nil => simp [flatten, charge, joint]
  | cons g gs ih =>
    obtain ⟨hi,_,hu,hg⟩ := h g (by simp)
    have ht := ih (fun p hp => h p (List.mem_cons_of_mem _ hp))
    have hr := group_bound g.rows hm hi hu hg
    simp only [flatten, charge, joint_append, Nat.mul_add]
    exact ⟨Nat.add_le_add hr.1 ht.1, Nat.add_le_add hr.2 ht.2⟩

def scale (y : Nat) := 2 ^ y.log2
def index (m y : Nat) := (m*y) / scale y
def endpoint (m i D : Nat) := ((i+1)*D - 1) / m

theorem endpoint_ok {m i D y : Nat} (hm : 0 < m) (h : InBin m i D y) :
    y ≤ endpoint m i D ∧ m*endpoint m i D ≤ (i+1)*D := by
  unfold endpoint
  constructor
  · apply (Nat.le_div_iff_mul_le hm).mpr
    rw [Nat.mul_comm y m]
    have := h.2
    omega
  · rw [Nat.mul_comm m]
    exact Nat.le_trans (Nat.div_mul_le_self _ _) (Nat.sub_le _ _)

/-- Works for every positive m, so in particular for any power of two. -/
theorem key_ok {m y : Nat} (hm : 0 < m) (hy : 0 < y) :
    0 < scale y ∧ m ≤ index m y ∧ index m y < 2*m ∧
    InBin m (index m y) (scale y) y ∧
    y ≤ endpoint m (index m y) (scale y) ∧
    m*endpoint m (index m y) (scale y) ≤ (index m y+1)*scale y := by
  have hd : 0 < scale y := Nat.pow_pos (by decide)
  have low : scale y ≤ y := Nat.log2_self_le (by omega)
  have high : y < scale y * 2 := by
    unfold scale
    rw [← Nat.pow_succ]
    exact Nat.lt_log2_self
  have h : InBin m (index m y) (scale y) y := by
    refine ⟨Nat.div_mul_le_self _ _, ?_⟩
    rw [Nat.mul_comm (index m y + 1)]
    exact Nat.lt_mul_div_succ _ hd
  refine ⟨hd, (Nat.le_div_iff_mul_le hd).mpr (Nat.mul_le_mul_left m low), ?_,
          h, endpoint_ok hm h⟩
  apply (Nat.div_lt_iff_lt_mul hd).mpr
  have t := Nat.mul_lt_mul_of_pos_left high hm
  rw [Nat.mul_comm (scale y), ← Nat.mul_assoc, Nat.mul_comm m 2] at t
  exact t

theorem power_two_key (k y : Nat) (hy : 0 < y) :
    0 < scale y ∧ 2^k ≤ index (2^k) y ∧ index (2^k) y < 2*(2^k) ∧
    InBin (2^k) (index (2^k) y) (scale y) y ∧
    y ≤ endpoint (2^k) (index (2^k) y) (scale y) ∧
    2^k*endpoint (2^k) (index (2^k) y) (scale y) ≤
      (index (2^k) y+1)*scale y :=
  key_ok (Nat.pow_pos (by decide)) hy

/-- A group carrying a shared computed key is valid with the canonical
    endpoint. The empty case requires no witness, but needs valid keys. -/
theorem from_key (rs : List Row) (m y : Nat) (hm : 0 < m) (hy : 0 < y)
    (h : ∀ r ∈ rs, 0 < r.2 ∧ scale r.2 = scale y ∧ index m r.2 = index m y) :
    Valid m ⟨index m y, scale y, endpoint m (index m y) (scale y), rs⟩ := by
  obtain ⟨hd,hi,_,_,_,hu⟩ := key_ok hm hy
  refine ⟨hi,hd,hu,?_⟩
  intro p hp
  obtain ⟨p0,p1,p2⟩ := h p hp
  obtain ⟨_,_,_,t,v,_⟩ := key_ok hm p0
  rw [p1,p2] at t v
  exact ⟨t,v⟩

def Below (a b : Row) : Prop := a.1 ≤ b.1 ∧ a.2 ≤ b.2

inductive Rowwise : List Row → List Row → Prop
  | nil : Rowwise [] []
  | cons {r s : Row} {rs ss : List Row} :
      Below r s → Rowwise rs ss → Rowwise (r :: rs) (s :: ss)

theorem joint_mono {a b : List Row} (h : Rowwise a b) :
    joint a ≤ joint b := by
  induction h with
  | nil => exact Nat.le_refl 0
  | @cons r s rs ss h _ ih =>
    exact Nat.add_le_add (Nat.mul_le_mul h.1 h.2) ih

/-- The multiplicative bound is relative to the upper-endpoint table.
    The gap to a lower-endpoint table must also be paid. -/
theorem interval_transfer (gs : List Group) {m : Nat} (hm : 0 < m)
    (h : ∀ g ∈ gs, Valid m g)
    (lo actual : List Row) (low : Rowwise lo actual)
    (high : Rowwise actual (flatten gs)) :
    joint lo ≤ joint actual ∧ joint actual ≤ charge gs ∧
      m*charge gs ≤ (m+1)*joint (flatten gs) :=
  ⟨joint_mono low, Nat.le_trans (joint_mono high) (groups_bound gs hm h).1,
    (groups_bound gs hm h).2⟩

end Global22.First

#print axioms Global22.First.group_bound
#print axioms Global22.First.groups_bound
#print axioms Global22.First.power_two_key
#print axioms Global22.First.from_key
#print axioms Global22.First.interval_transfer
#eval IO.println "G22_PASS"
