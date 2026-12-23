import Init
namespace Global77
theorem sq (x : Int) : 0 ≤ x^2 := by
  by_cases h : 0 ≤ x
  · have z := Int.mul_nonneg h h
    grind
  · have hh : 0 ≤ -x := by omega
    have z := Int.mul_nonneg hh hh
    grind

theorem two (x r : Int) (hx : 0 ≤ x) (hr : 0 ≤ r) :
    88 * max (x^3-r^3) 0 ≤ 23*(4*x^3-3*r^2*x+r^3) := by
  have a := Int.mul_nonneg (sq (2*x-r)) (show 0 ≤ x+r by omega)
  have b := Int.mul_nonneg (sq (5*x-12*r)) (show 0 ≤ 20*x+96*r by omega)
  have c := Int.mul_nonneg (sq r) (show 0 ≤ 15*x+51*r by omega)
  have aa : 0 ≤ 23*(4*x^3-3*r^2*x+r^3) := by grind
  have bb : 88*(x^3-r^3) ≤ 23*(4*x^3-3*r^2*x+r^3) := by grind
  omega

theorem scaled (x r t : Int) (hx : 0 ≤ x) (hr : 0 ≤ r) (ht : 27*r^3 ≤ t) :
    88 * max (27*x^3-t) 0 ≤ 27*23*(4*x^3-3*r^2*x+r^3) := by
  have h := two x r hx hr
  omega

theorem three (x r t : Int) (hx : 0 ≤ x) (hr : 0 ≤ r) (ht : 27*r^3 ≤ t) :
    224 * max (27*x^3-t) 0 ≤ 27*(224*x^3+36*r*x^2-204*r^2*x+65*r^3) := by
  have a := Int.mul_nonneg (sq (2*x-r)) (show 0 ≤ 56*x+65*r by omega)
  have b := Int.mul_nonneg hr (sq (6*x-17*r))
  have h : 0 ≤ 224*x^3+36*r*x^2-204*r^2*x+65*r^3 := by grind
  have q : 224*(x^3-r^3) ≤ 224*x^3+36*r*x^2-204*r^2*x+65*r^3 := by grind
  omega

theorem gap (pay approx ub lb : Int) (h : pay ≤ approx) (a : pay ≤ ub) (b : lb ≤ approx) :
    pay ≤ approx - max 0 (lb-ub) := by omega
theorem price (x z e c : Int) (hx : x ≤ e) (hc : 4*(z+e) ≤ c) : 4*(z+x) ≤ c := by omega
end Global77
#print axioms Global77.sq
#print axioms Global77.two
#print axioms Global77.scaled
#print axioms Global77.three
#print axioms Global77.gap
#print axioms Global77.price
