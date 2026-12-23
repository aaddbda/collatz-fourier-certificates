import Init
namespace Global74

-- p is the constant coefficient. b,c are the real and imaginary parts of the first harmonic.
theorem cubic (p b c : Int) :
  (p+2*b)^3 + 2*(p-b)^3 + 18*(p-b)*c^2 =
  3*p^3 + 18*p*(b^2+c^2) + 6*(b^3-3*b*c^2) := by grind

theorem squareLayer (p b c : Int) :
  (p+2*b)^2 + 2*(p-b)^2 + 6*c^2 = 3*p^2 + 6*(b^2+c^2) := by grind

theorem normCube (b c : Int) :
  (b^3-3*b*c^2)^2 + (3*b^2*c-c^3)^2 = (b^2+c^2)^3 := by grind

theorem sn (x : Int) : 0 ≤ x^2 := by
  by_cases h : 0 ≤ x
  · have z := Int.mul_nonneg h h
    grind
  · have h' : 0 ≤ -x := by omega
    have z := Int.mul_nonneg h' h'
    grind

theorem absBound (x y m p : Int) (h : x^2+y^2=m^3) (hp : 0 ≤ p)
    (hm : 0 ≤ m) (hcap : m ≤ p^2) : x ≤ p*m := by
  have hy := sn y
  have z : 0 ≤ m*m := Int.mul_nonneg hm hm
  have z' := Int.mul_le_mul_of_nonneg_right hcap z
  have w : x*x ≤ (p*m)*(p*m) := by grind
  have pm := Int.mul_nonneg hp hm
  apply Int.le_of_not_gt
  intro h'
  have e : 0 < (x-p*m)*(x+p*m) := Int.mul_pos (by omega) (by omega)
  have d : (x-p*m)*(x+p*m) = x*x-(p*m)*(p*m) := by grind
  omega

theorem twoTerms (p b c : Int) (hp : 0 ≤ p) (hcap : b^2+c^2 ≤ p^2) :
    3*p^3 + 18*p*(b^2+c^2) + 6*(b^3-3*b*c^2) ≤ 3*p^3+24*p*(b^2+c^2) := by
  have g := absBound _ _ _ _ (normCube b c) hp (Int.add_nonneg (sn b) (sn c)) hcap
  grind

theorem three_nonnegative (s q r : Int) (hs : 0 ≤ s) (hq : 0 ≤ q) (hr : 0 ≤ r) :
    3*(s^3+q^3+r^3) ≤ 4*(s+q+r)*(s^2+q^2+r^2)-(s+q+r)^3 := by
  have a : 0 ≤ s*(q-r)^2 := Int.mul_nonneg hs (sn (q-r))
  have b : 0 ≤ q*(s-r)^2 := Int.mul_nonneg hq (sn (s-r))
  have c : 0 ≤ r*(s-q)^2 := Int.mul_nonneg hr (sn (s-q))
  grind

theorem stop (a b c cap : Int) (h : c ≤ 2*b) (t : 4*(a+8*b) ≤ cap) :
    4*(a+6*b+c) ≤ cap := by omega

end Global74
#print axioms Global74.sn
#print axioms Global74.cubic
#print axioms Global74.squareLayer
#print axioms Global74.normCube
#print axioms Global74.absBound
#print axioms Global74.twoTerms
#print axioms Global74.three_nonnegative
#print axioms Global74.stop
namespace Global74

theorem young (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    3*x*y^2 ≤ x^3 + 2*y^3 := by
  have a := Int.mul_nonneg (sn (x-y)) (show 0 ≤ x+2*y by omega)
  grind

theorem scaled (x y a b : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    3*b*a^2*x*y^2 ≤ b^3*x^3 + 2*a^3*y^3 := by
  have h := young (b*x) (a*y) (Int.mul_nonneg hb hx) (Int.mul_nonneg ha hy)
  grind

theorem same (r t u : Int) (h : 3*u ≤ 8*r+2*(t-r)) :
    3*(u+r) ≤ 9*r+2*t := by omega
theorem thirds (r t u h : Int) (upper : r ≤ h) (ineq : 27*u ≤ 32*r+27*(t-r)) :
    27*(u+r) ≤ 32*h+27*t := by omega
theorem uniform (r t u : Int) (hr : 0 ≤ r)
    (ineq : 3*40*91^2*u ≤ 8*40^3*r+2*91^3*(t-r)) :
    60*(u+r) ≤ 91*t := by omega
end Global74
#print axioms Global74.young
#print axioms Global74.scaled
#print axioms Global74.same
#print axioms Global74.thirds
#print axioms Global74.uniform
