import Init
namespace Algebra82

theorem three (a b c x y z : Int) :
    3*(a*x+b*y+c*z) = (a+b+c)*(x+y+z) +
      (a-b)*(x-y)+(b-c)*(y-z)+(c-a)*(z-x) := by grind

theorem contrast (a b c x y z : Int) :
    3*(a*x+b*y+c*z)-(a+b+c)*(x+y+z) =
    (2*a-b-c)*x+(2*b-c-a)*y+(2*c-a-b)*z := by grind

theorem variance (x y z : Int) :
    3*(x^2+y^2+z^2)-(x+y+z)^2 =
    (x-y)^2+(y-z)^2+(z-x)^2 := by grind

theorem pairSwap (a b x y : Int) (h : a ≤ b) (k : x ≤ y) :
    a*y+b*x ≤ a*x+b*y := by
  have s := Int.mul_nonneg (show 0 ≤ b-a by omega) (show 0 ≤ y-x by omega)
  grind

theorem poly (x r : Int) :
    4*x^3-3*r^2*x+r^3=(2*x-r)^2*(x+r) := by grind

theorem nonneg (x r : Int) (hx : 0 ≤ x) (hr : 0 ≤ r) :
    0 ≤ 4*x^3-3*r^2*x+r^3 := by
  rw [poly]
  apply Int.mul_nonneg _ (by omega)
  have e : 0 ≤ (2*x-r)*(2*x-r) := by
    by_cases h : 0 ≤ 2*x-r
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  grind

theorem bin (m h c p q : Int) (hm : 0 ≤ m) (mh : m ≤ h) (nn : 0 ≤ p+c) (le : p ≤ q) :
    m*p ≤ h*(q+c)-m*c := by
  have a := Int.mul_le_mul_of_nonneg_right mh nn
  have b := Int.mul_le_mul_of_nonneg_left (show p+c ≤ q+c by omega) (show 0 ≤ h by omega)
  grind

theorem fourierMean (p q r a b c : Int) :
    3*(p*a+q*b+r*c) = (p+q+r)*(a+b+c)+
       p*(2*a-b-c)+q*(2*b-c-a)+r*(2*c-a-b) := by grind

theorem split_ratio (a b : Int) (h : a ≤ 7*b) :
    39*a+31*b ≤ 38*(a+b) := by omega

theorem coset (k : Nat) :
    (729*k)%4782969 = 729*(k%6561) := by omega
end Algebra82
#print axioms Algebra82.three
#print axioms Algebra82.contrast
#print axioms Algebra82.variance
#print axioms Algebra82.pairSwap
#print axioms Algebra82.poly
#print axioms Algebra82.nonneg
#print axioms Algebra82.bin
#print axioms Algebra82.fourierMean
#print axioms Algebra82.split_ratio
#print axioms Algebra82.coset
