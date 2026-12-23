import Init
namespace Algebra81

theorem expansion (t e d r : Int) :
    (4*(t+d+e)^3-r*(t+d-e))-(4*(t+e)^3-r*(t-e)) =
    (12*(t+e)^2-r)*d+(12*(t+e)+4*d)*d^2 := by grind

theorem zeroMean (b u : Int) : 2*b+(-b-u)+(-b+u)=0 := by omega

theorem spread (b c u : Int) (h : u^2=3*c^2) :
    (2*b)^2+(-b-u)^2+(-b+u)^2 = 6*(b^2+c^2) := by grind

theorem secant (x e h t : Int) :
    t*(4*(x+h+e)^3-4*(x+e)^3) - h*(4*(x+t+e)^3-4*(x+e)^3) =
    4*h*t*(h-t)*(3*(x+e)+h+t) := by grind

theorem lowerFloor (y u v : Int) (k : u*u ≤ 4*y*v) :
    0 ≤ 4*y*(y+u+v) := by
  have p : 0 ≤ (2*y+u)*(2*y+u) := by
    by_cases g : 0 ≤ 2*y+u
    · exact Int.mul_nonneg g g
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  grind

theorem projected (x y z : Int) :
    (x-y)^2+(y-z)^2+(z-x)^2 = 3*(x^2+y^2+z^2)-(x+y+z)^2 := by grind

theorem remainder (t e d rho w : Int) (h : d ≤ rho) (hw : 0 ≤ w) :
    w*((12*(t+e)+4*d)*d^2) ≤ w*((12*(t+e)+4*rho)*d^2) := by
  have p : 0 ≤ d*d := by
    by_cases g : 0 ≤ d
    · exact Int.mul_nonneg g g
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  apply Int.mul_le_mul_of_nonneg_left _ hw
  apply Int.mul_le_mul_of_nonneg_right (by omega)
  grind
end Algebra81
#print axioms Algebra81.expansion
#print axioms Algebra81.zeroMean
#print axioms Algebra81.spread
#print axioms Algebra81.secant
#print axioms Algebra81.lowerFloor
#print axioms Algebra81.projected
#print axioms Algebra81.remainder
