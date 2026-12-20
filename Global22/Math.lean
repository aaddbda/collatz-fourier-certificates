import Init

/-! Integer moment bounds for a finite group.  Rows may repeat.
    Each statistic is an exact integer sum.  The count and all products
    use arbitrary precision.  Centering uses signed subtraction. -/

namespace Global22
variable {α : Type}

def total : List α → (α → Int) → Int
  | [], _ => 0
  | r :: rs, f => f r + total rs f

def dot (rs : List α) (f g : α → Int) : Int :=
  total rs (fun r => f r * g r)

@[simp] theorem dot_nil (f g : α → Int) : dot [] f g = 0 := rfl

@[simp] theorem dot_cons (r : α) (rs : List α) (f g : α → Int) :
    dot (r :: rs) f g = f r * g r + dot rs f g := rfl

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg (by omega) (by omega)

theorem residual_nonneg (rs : List α) (f g : α → Int) (a b : Int) :
    0 ≤ a*a*dot rs f f - 2*a*b*dot rs f g + b*b*dot rs g g := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    simp only [dot_cons]
    have h := Int.add_le_add (sq_nonneg (a*f r - b*g r)) ih
    rw [Int.zero_add] at h
    grind

theorem cauchy (rs : List α) (f g : α → Int) :
    dot rs f g * dot rs f g ≤ dot rs f f * dot rs g g := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    simp only [dot_cons]
    apply Int.le_of_sub_nonneg
    have h := Int.add_le_add (Int.sub_nonneg.mpr ih)
      (residual_nonneg rs f g (g r) (f r))
    rw [Int.zero_add] at h
    grind

def center (rs : List α) (f : α → Int) (r : α) : Int :=
  (rs.length : Int) * f r - total rs f

def cov (rs : List α) (f g : α → Int) : Int :=
  (rs.length : Int) * dot rs f g - total rs f * total rs g

private theorem affine_dot (rs : List α) (f g : α → Int) (n a b : Int) :
    dot rs (fun r => n*f r-a) (fun r => n*g r-b) =
      n*n*dot rs f g - n*b*total rs f - n*a*total rs g + (rs.length : Int)*a*b := by
  induction rs with
  | nil => simp [total]
  | cons r rs ih =>
    simp only [dot_cons, total, List.length_cons, Int.natCast_add, ih]
    grind

theorem centered_dot (rs : List α) (f g : α → Int) :
    dot rs (center rs f) (center rs g) = (rs.length : Int) * cov rs f g := by
  unfold center cov
  rw [affine_dot]
  grind

theorem centered_cauchy (rs : List α) (f g : α → Int) :
    cov rs f g * cov rs f g ≤ cov rs f f * cov rs g g := by
  have h := cauchy rs (center rs f) (center rs g)
  simp only [centered_dot] at h
  by_cases pos : 0 < (rs.length : Int)
  · apply Int.le_of_mul_le_mul_left _ (Int.mul_pos pos pos)
    grind
  · have e : rs = [] := List.length_eq_zero_iff.mp (by omega)
    subst rs
    simp [cov, total]

private theorem le_of_squared_upper {x u : Int} (hu : 0 ≤ u)
    (h : x*x ≤ u*u) : x ≤ u := by
  by_cases p : u < x
  · have h' := Int.mul_self_lt_mul_self hu p
    omega
  · omega

/-- Uncentered upper certificate, checked by squaring. -/
theorem upper (rs : List α) (f g : α → Int) (u : Int)
    (hu : 0 ≤ u) (h : dot rs f f * dot rs g g ≤ u*u) :
    dot rs f g ≤ u :=
  le_of_squared_upper hu (Int.le_trans (cauchy rs f g) h)

/-- Centered upper certificate for a nonempty group. The signed margin
    needs to be nonnegative before comparing its square. -/
theorem centered_upper (rs : List α) (f g : α → Int) (u : Int)
    (pos : 0 < (rs.length : Int))
    (hu : 0 ≤ (rs.length : Int)*u - total rs f * total rs g)
    (h : cov rs f f * cov rs g g ≤
      ((rs.length : Int)*u - total rs f * total rs g) *
      ((rs.length : Int)*u - total rs f * total rs g)) :
    dot rs f g ≤ u := by
  have m := le_of_squared_upper hu (Int.le_trans (centered_cauchy rs f g) h)
  unfold cov at m
  exact Int.le_of_mul_le_mul_left (by omega) pos

/-- Number of rows with absolute scaled residual at least |d|. -/
def outliers : List α → (α → Int) → Int → Int
  | [], _, _ => 0
  | r :: rs, f, d =>
    (if d*d ≤ f r*f r then 1 else 0) + outliers rs f d

theorem outlier_energy (rs : List α) (f : α → Int) (d : Int) :
    outliers rs f d * (d*d) ≤ dot rs f f := by
  induction rs with
  | nil => simp [outliers]
  | cons r rs ih =>
    rw [outliers, Int.add_mul, dot_cons]
    apply Int.add_le_add _ ih
    split
    · simpa only [Int.one_mul] using (show d*d ≤ f r*f r from by assumption)
    · rw [Int.zero_mul]
      exact sq_nonneg _

theorem centered_outliers (rs : List α) (f : α → Int) (d : Int) :
    outliers rs (center rs f) d * (d*d) ≤ (rs.length : Int)*cov rs f f := by
  rw [← centered_dot]
  exact outlier_energy _ _ _

def x (p : Nat × Nat) : Int := p.1
def y (p : Nat × Nat) : Int := p.2

theorem nat_pairs (rs : List (Nat × Nat)) :
    dot rs x y * dot rs x y ≤ dot rs x x * dot rs y y ∧
    cov rs x y * cov rs x y ≤ cov rs x x * cov rs y y :=
  ⟨cauchy rs x y, centered_cauchy rs x y⟩

/-- Nat-valued certificate form. A zero-size group is also allowed.
    The subtractions are in Int throughout. -/
theorem pair_upper (rs : List (Nat × Nat)) (u : Nat)
    (margin : total rs x * total rs y ≤ (rs.length : Int)*u)
    (squared :
      ((rs.length : Int)*dot rs x x - total rs x * total rs x) *
      ((rs.length : Int)*dot rs y y - total rs y * total rs y) ≤
      ((rs.length : Int)*u - total rs x * total rs y) *
      ((rs.length : Int)*u - total rs x * total rs y)) :
    dot rs x y ≤ u := by
  by_cases pos : 0 < (rs.length : Int)
  · exact centered_upper rs x y u pos (Int.sub_nonneg.mpr margin) squared
  · have e : rs = [] := List.length_eq_zero_iff.mp (by omega)
    subst rs
    rw [dot_nil]
    omega

end Global22

#print axioms Global22.cauchy
#print axioms Global22.centered_cauchy
#print axioms Global22.upper
#print axioms Global22.centered_upper
#print axioms Global22.centered_outliers
#print axioms Global22.nat_pairs
#print axioms Global22.pair_upper
#eval IO.println "G22_PASS"
