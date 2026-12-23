import Init
namespace Algebra83
theorem outer (p q r x y z : Int) :
    3*(p*x+q*y+r*z) = (p+q+r)*(x+y+z)+
    (2*p-q-r)*x+(2*q-r-p)*y+(2*r-p-q)*z := by grind

theorem paidShift (p q x y z t : Int) :
    (p+q)*(x+y+(z-t)) + ((2*p-q)*x+(2*q-p)*y-(p+q)*(z-t))
    = 3*(p*x+q*y) := by grind

theorem discount (b d u k n : Int) :
    n*(b-u)+k*(d+u) = n*b+k*d-(n-k)*u := by grind

theorem charge (z w top : Int) (hz : 0 ≤ z) (hw : w ≤ top) :
    w*z ≤ top*z := Int.mul_le_mul_of_nonneg_right hw hz

theorem translate (v j s : Nat) :
    j+3*(v+81*s)=j+3*v+243*s := by omega

theorem label (h t : Nat) :
    (3*(h + 2187*t)) % 6561 = (3*h) % 6561 := by omega

theorem cubic (x r : Int) :
    4*x^3 - 3*r^2*x + r^3 = (2*x-r)^2*(x+r) := by grind

theorem tripleSum (a b c : Int) :
    (a+2*b)+(a-b-c)+(a-b+c) = 3*a := by omega

theorem tripleSquare (a b c : Int) :
    (a+2*b)^2+(a-b-c)^2+(a-b+c)^2 = 3*a^2+6*b^2+2*c^2 := by grind

theorem centeredCube (x s z : Int) :
    729*(4*x^3-z*x) =
    4*s^3-81*z*s + (12*s^2-81*z)*(9*x-s)+4*(3*s+(9*x-s))*(9*x-s)^2 := by grind

theorem quadraticUpper (x s h top w : Int) (hx : 0 ≤ x) (hs : 0 ≤ s)
    (hh : 9*x-s ≤ h) (hw : 0 ≤ w) (ht : w ≤ top) :
    w*((3*s+(9*x-s))*(9*x-s)^2) ≤ top*((3*s+h)*(9*x-s)^2) := by
  have hsq : 0 ≤ (9*x-s)^2 := by
    rw [show (9*x-s)^2 = (9*x-s)*(9*x-s) by grind]
    by_cases h : 0 ≤ 9*x-s
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have h₁ := Int.mul_le_mul_of_nonneg_right (show 3*s+(9*x-s) ≤ 3*s+h by omega) hsq
  have h₂ := Int.mul_le_mul_of_nonneg_left h₁ hw
  have h₃ := Int.mul_le_mul_of_nonneg_right ht
    (Int.mul_nonneg (show 0 ≤ 3*s+h by omega) hsq)
  exact Int.le_trans h₂ h₃

theorem upperRound (x y d : Int) (hd : 0 < d) (h : x ≤ y) :
    x*d ≤ y*d := Int.mul_le_mul_of_nonneg_right h (by omega)
end Algebra83
#print axioms Algebra83.outer
#print axioms Algebra83.paidShift
#print axioms Algebra83.discount
#print axioms Algebra83.charge
#print axioms Algebra83.translate
#print axioms Algebra83.label
#print axioms Algebra83.cubic
#print axioms Algebra83.tripleSum
#print axioms Algebra83.tripleSquare
#print axioms Algebra83.centeredCube
#print axioms Algebra83.quadraticUpper
#print axioms Algebra83.upperRound
