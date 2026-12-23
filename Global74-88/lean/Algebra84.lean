import Init
namespace Algebra84
theorem energy (a b c : Int) :
   (a+2*b)^2+(a-b-c)^2+(a-b+c)^2 = 3*a^2+6*b^2+2*c^2 := by grind

theorem variance (s t z : Int) :
   9*(z+2*t*s+9*t^2)-(s+9*t)^2=9*z-s^2 := by grind

theorem priceShift (x d e f : Int) (h : d ≤ e-f) (l : -d ≤ e-f) :
   x+f ≤ x+d+e ∧ x+d-e ≤ x-f := by omega

theorem project (u a b v : Int) (h : b ≤ a) (r : u ≤ 8*v) :
   a*u+b*(9*v-u) ≤ (8*a+b)*v := by
  have s := Int.mul_nonneg (show 0 ≤ a-b by omega) (show 0 ≤ 8*v-u by omega)
  grind

theorem complete (l m t : Int) :
   4*m*(l*t-m*t^2) = l^2-(l-2*m*t)^2 := by grind

theorem threeTerms (x s z : Int) :
    729*(4*x^3-z*x) =
    4*s^3-81*z*s+(12*s^2-81*z)*(9*x-s)+4*(3*s+(9*x-s))*(9*x-s)^2 := by grind

theorem tail (x r t : Int) :
    r ≤ t*x + max 0 (r-t*x) := by omega

theorem pool (a b c d : Int) :
   (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2=(a*d-b*c)^2 := by grind

theorem bound (x t v : Int) (h : v ≤ t) (a : 0 ≤ x) :
    x*v ≤ x*t := Int.mul_le_mul_of_nonneg_left h a

theorem lower (x y : Int) (h : 0 ≤ x) (p : x < y) : x^2 < y^2 := by
  have q := Int.mul_pos (show 0 < y-x by omega) (show 0 < y+x by omega)
  grind
end Algebra84
#print axioms Algebra84.energy
#print axioms Algebra84.variance
#print axioms Algebra84.priceShift
#print axioms Algebra84.project
#print axioms Algebra84.complete
#print axioms Algebra84.threeTerms
#print axioms Algebra84.tail
#print axioms Algebra84.pool
#print axioms Algebra84.bound
#print axioms Algebra84.lower
