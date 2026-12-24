import Init
namespace Algebra94
set_option maxHeartbeats 4000000

theorem splitPrice (a d j x y z : Int) :
  (64*a)*x + (64*a+j*d)*y + (64*a+64*d)*z =
  64*a*(x+y+z) + 64*d*z + j*d*y := by grind

theorem tail (w q x : Int) (hx : 0 ≤ x) (hw : w ≤ q) : w*x ≤ q*x := by
  have H := Int.mul_nonneg (show 0 ≤ q-w by omega) hx
  have : (q-w)*x = q*x-w*x := by grind
  omega

theorem subtract (p whole lo high : Int) (hp : p ≤ high) (hl : lo ≤ whole) :
    p-whole ≤ high-lo := by omega

theorem weightedMean (a b c : Int) :
    36*(a+2*b) + 18*(a-b) + 27*(a-b+2*c) + 27*(a-b-2*c) = 108*a := by grind

theorem signedCube (a b c : Int) :
    36*(a+2*b)^3 + 18*(a-b)^3 + 27*(a-b+2*c)^3 + 27*(a-b-2*c)^3 =
    108*(a^3+6*a*(b^2+c^2)+2*b*(b^2-3*c^2)) := by grind

theorem negTail (s r : Int) (hs : 0 ≤ s) (hr : s ≤ 2*r) :
    234*s^3 ≤ 18*s^3+27*(s+2*r)^3+27*(s-2*r)^3 := by
  have h := Int.mul_nonneg (show 0 ≤ 2*r-s by omega) (show 0 ≤ 2*r+s by omega)
  have k := Int.mul_nonneg hs h
  have : 18*s^3+27*(s+2*r)^3+27*(s-2*r)^3-234*s^3 =
     162*(s*((2*r-s)*(2*r+s))) := by grind
  omega

theorem sq (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have t : 0 ≤ -x := by omega
    have d := Int.mul_nonneg t t
    have : -x * -x = x*x := by grind
    omega

theorem tangent (w a : Int) (ha : 0 ≤ a) :
    2*a*w-a^2 ≤ (max w 0)^2 := by
  by_cases hw : 0 ≤ w
  · rw [Int.max_eq_left hw]
    have h := sq (w-a)
    have : (w-a)*(w-a) = w^2 - (2*a*w-a^2) := by grind
    omega
  · rw [Int.max_eq_right (by omega : w ≤ 0)]
    have h := Int.mul_nonneg ha (show 0 ≤ -w by omega)
    have hh := sq a
    have : 2*a*w-a^2 = -2*(a*(-w))-a*a := by grind
    omega

theorem shifted (q a : Int) : 2*a*(a-q)-a^2 = a^2-2*a*q := by grind

theorem surplus (b q p s t : Int) (hq : 0 ≤ q) (hs : p ≤ s) :
    b+q*(p-t) ≤ b+q*(s-t) := by
  have h := Int.mul_nonneg hq (show 0 ≤ s-p by omega)
  have : q*(s-p) = (b+q*(s-t))-(b+q*(p-t)) := by grind
  omega
end Algebra94
#print axioms Algebra94.signedCube
#print axioms Algebra94.tangent
