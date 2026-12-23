import Init
namespace Algebra85

theorem perm (i : Nat) : (4*(7*i))%9 = i%9 := by omega

theorem sectorDirect (r y a b c d : Int)
    (h0 : 1879000*r ≤ a) (h1 : 1532000*r ≤ b)
    (h2 : 1000000*r ≤ c) (h3 : 347000*r ≤ d)
    (hy : y = min (min (a/1879000) (b/1532000)) (min (c/1000000) (d/347000))) :
    r ≤ y := by omega

theorem trig (x r u : Int) (h : -1 ≤ u) (g : u ≤ 1) (a : x = u*r) :
    x ≤ max r (-r) := by
  rw [a]
  by_cases h₁ : 0 ≤ r
  · have q := Int.mul_le_mul_of_nonneg_right g h₁
    omega
  · have q := Int.mul_le_mul_of_nonneg_right h (show 0 ≤ -r by omega)
    have q' : r ≤ -(u*r) := by grind
    omega

theorem variance (a b c d : Int) (h : d ≤ c) (g : 0 ≤ d) :
    a + 162*(b+d^2) ≤ a + 162*(b+c^2) := by
  have q := Int.mul_nonneg (show 0 ≤ c-d by omega) (show 0 ≤ c+d by omega)
  grind

theorem small (a b : Int) (ha : 0 ≤ a) (hb : 10*a ≤ 127*b) :
    a^2 ≤ 162*b^2 := by
  have h := Int.mul_nonneg (show 0 ≤ 127*b-10*a by omega) (show 0 ≤ 127*b+10*a by omega)
  have k := Int.mul_nonneg (show 0 ≤ b by omega) (show 0 ≤ b by omega)
  grind

theorem cutoff (x v : Int) (h : v ≤ 2*x^2) :
    8*v ≤ 16*x^2 := by omega

theorem threshold (x h : Int) (hh : h ≤ 4*x) :
    max (h-4*x) 0 = 0 := by omega

theorem gap (p l u : Int) (lo : l ≤ p) (ratio : 20*u ≤ 23*l) :
    20*u ≤ 23*p := by omega

theorem tailGap (p l u : Int) (lo : l ≤ p) (ratio : u ≤ 2*l) :
    u ≤ 2*p := by omega

theorem residual (a b x : Int) (lo : b ≤ 4*x) (hi : 2*x ≤ b) :
    4*a+b ≤ 4*(a+x) ∧ 4*(a+x) ≤ 4*a+2*b := by omega

theorem overlap (x y u : Int) (h : 20*y > 23*x) (h' : y ≤ u) :
    20*u > 23*x := by omega

theorem upper (t v u : Int) (h : v ≤ u) (ht : 0 ≤ t) :
    t*v ≤ t*u := Int.mul_le_mul_of_nonneg_left h ht

theorem gapSum (a b c : Int) (h : b ≤ c) :
    a+b ≤ a+c := by omega
theorem reserve (a k : Int) (ha : 0 ≤ a) (hk : a ≤ 2^31*k) :
    17*(2*2^39+a+2) ≤ (62+k)*2^39 := by omega

theorem rounding (n q d b : Int) (hn : 0 < n) (_hd : 0 < d) (hD : d ≤ 2000000)
    (hb : d*(q-1)*n + 2000000*n ≤ b*n) : d*q ≤ b := by
  have t := Int.mul_le_mul_of_nonneg_right hD (show 0 ≤ n by omega)
  have v : (d*q)*n ≤ b*n := by grind
  by_cases bad : d*q ≤ b
  · exact bad
  have z := Int.mul_pos (show 0 < d*q-b by omega) hn
  grind
end Algebra85
#print axioms Algebra85.perm
#print axioms Algebra85.sectorDirect
#print axioms Algebra85.trig
#print axioms Algebra85.variance
#print axioms Algebra85.small
#print axioms Algebra85.cutoff
#print axioms Algebra85.threshold
#print axioms Algebra85.gap
#print axioms Algebra85.tailGap
#print axioms Algebra85.residual
#print axioms Algebra85.overlap
#print axioms Algebra85.upper
#print axioms Algebra85.gapSum

#print axioms Algebra85.reserve
#print axioms Algebra85.rounding
