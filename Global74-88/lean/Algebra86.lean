import Init
namespace Algebra86

-- Interleaved class differences, including the sign of lag two.
theorem differences (t d : Nat) :
    ((t + d) % 9 + 9 - t % 9) % 3 = 1 ↔ d%9=1 ∨ d%9=4 ∨ d%9=7 := by omega

theorem mirror (t : Nat) : ((t + 7)%9 + 2)%9 = t%9 := by omega

theorem orientation (a b c x y z : Int) :
   (b-a)*(z-x) - (y-x)*(c-a) = (a*y-x*b) + (b*z-y*c) + (c*x-z*a) := by grind
theorem norms (a b c x y z : Int) :
   (a+b+c)^2 + (x+y+z)^2 - (a^2+b^2+c^2+x^2+y^2+z^2) =
   2*((a*b+x*y)+(b*c+y*z)+(c*a+z*x)) := by grind

theorem foldReal (N A R₁ R₂ R₃ R₄ : Int)
    (h : N = A + 2*(R₁ + R₂ + R₃ + R₄)) :
    N - A - 2*R₃ - 2*(R₁+R₂) = 2*R₄ := by omega
theorem foldImag (M I₁ I₂ I₄ : Int)
    (h : M = I₁ - I₂ + I₄) : M - I₁ + I₂ = I₄ := by omega

theorem box (x p b bottom top E : Int)
    (h : bottom ≤ p) (g : p ≤ top) (h₁ : p - E ≤ x + b) (h₂ : x + b ≤ p + E) :
    bottom - E - b ≤ x ∧ x ≤ top + E - b := by omega

theorem coarse (x d n low : Int)
    (_hd : 0 < d) (_hn : 0 < n) (hl : low*d ≤ x) (hu : x < (low+n)*d) :
    low*d ≤ x ∧ x ≤ low*d + n*d - 1 := by
  rw [Int.add_mul] at hu
  omega

theorem square (a b : Int) (ha : 0 ≤ a) (h : a ≤ b) : a^2 ≤ b^2 := by
  have q := Int.mul_nonneg (show 0 ≤ b-a by omega) (show 0 ≤ b+a by omega)
  grind
theorem boxSquare (l x u : Int) (hl : l ≤ x) (hu : x ≤ u) :
    (max 0 (max l (-u)))^2 ≤ x^2 ∧ x^2 ≤ max (l^2) (u^2) := by
  by_cases h : x ≥ 0
  · have a := square (max 0 (max l (-u))) x (by omega) (by omega)
    have b := square x u h hu
    exact ⟨a, by omega⟩
  · have a := square (max 0 (max l (-u))) (-x) (by omega) (by omega)
    have b := square (-x) (-l) (by omega) (by omega)
    have e : (-x)^2=x^2 := by grind
    have f : (-l)^2=l^2 := by grind
    rw [e] at a b
    rw [f] at b
    exact ⟨a, by omega⟩

theorem combine (xl xu yl yu x y cap : Int)
    (a : xl ≤ x) (b : x ≤ xu) (c : yl ≤ y) (d : y ≤ yu) (e : x+y ≤ cap) :
    xl+yl ≤ x+y ∧ x+y ≤ min (xu+yu) cap := by omega

theorem projectionGuard (a n : Int) (ha : 0 ≤ a) (hn : a ≤ 2^30*n) :
    8*2^40+64*(a+2) ≤ (64+n)*2^40 := by omega

theorem residual (R lo hi x : Int) (h : lo ≤ x) (g : x ≤ hi)
    (a : R ≤ 4*lo) (b : 2*hi ≤ R) : R ≤ 4*x ∧ 2*x ≤ R := by omega

theorem aggregate (R lo hi x : Int) (h : lo ≤ R+x) (g : R+x ≤ hi)
    (a : 5*R ≤ 4*lo) (b : 2*hi ≤ 3*R) : R ≤ 4*x ∧ 2*x ≤ R := by omega
theorem residualPayment (x y l u : Int) (h : l ≤ x) (g : 20*u ≤ 23*(l+y)) :
    20*u ≤ 23*(x+y) := by omega

theorem noTail (x v t : Int) (h : v ≤ 2*x^2) (hx : 0 ≤ x)
    (upper : ∀ w : Int, 0 ≤ w → 8*v ≤ w^2 → t ≤ w) : max (t - 4*x) 0 = 0 := by
  have h' : 8*v ≤ (4*x)^2 := by grind
  have a := upper (4*x) (by omega) h'
  omega
end Algebra86
#print axioms Algebra86.differences
#print axioms Algebra86.mirror
#print axioms Algebra86.orientation
#print axioms Algebra86.norms
#print axioms Algebra86.foldReal
#print axioms Algebra86.foldImag
#print axioms Algebra86.box
#print axioms Algebra86.coarse
#print axioms Algebra86.square
#print axioms Algebra86.boxSquare
#print axioms Algebra86.combine
#print axioms Algebra86.projectionGuard
#print axioms Algebra86.residual
#print axioms Algebra86.aggregate
#print axioms Algebra86.residualPayment
#print axioms Algebra86.noTail
