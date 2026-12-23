import Init
namespace Algebra88

theorem tangent (x h r : Int) :
    (4*x^3-3*r^2*x+r^3)-(4*h^3-3*r^2*h+r^3)-(12*h^2-3*r^2)*(x-h) =
    4*(x-h)^2*(x+2*h) := by grind

theorem positive (x r : Int) : 4*x^3-3*r^2*x+r^3 = (2*x-r)^2*(x+r) := by grind

theorem endpoint (x s r : Int) (h : 0 ≤ x) (g : x ≤ s) :
    4*x^3-3*r^2*x ≤ (4*s^2-3*r^2)*x := by
  have p := Int.mul_nonneg (Int.mul_nonneg h (show 0 ≤ s-x by omega)) (show 0 ≤ s+x by omega)
  grind

theorem small (w m k : Int) (h : m ≤ w) (g : k ≤ 0) : k*w ≤ k*m := by
  have q := Int.mul_nonneg (show 0 ≤ -k by omega) (show 0 ≤ w-m by omega)
  grind

theorem large (w m k : Int) (h : w ≤ m) (g : 0 ≤ k) : k*w ≤ k*m := by
  exact Int.mul_le_mul_of_nonneg_left h g

theorem split (E R a v : Int) :
    4*(a+v+E)^3-3*R^2*(a+v-E)+R^3 =
    (4*(a+E)^3-3*R^2*(a-E)+R^3)+(12*(a+E)^2-3*R^2)*v+12*(a+E)*v^2+4*v^3 := by grind

theorem pair (x y w v u t : Int) :
    (u+t)*(w*x+v*y)+(u-t)*(w*y+v*x) =
    u*(w+v)*(x+y)+t*(w-v)*(x-y) := by grind

theorem constant (s f y m c : Int) :
    m*(s+c*y)-y*(f+m*c) = m*s-y*f := by grind

theorem remove (d y r q : Int) :
    (- (y-q) ≤ 20*(d-r) ∧ 20*(d-r) ≤ y-q) ↔
    (q-20*r ≤ y-20*d ∧ q+20*r ≤ y+20*d) := by omega

theorem envelope (a b x y : Int) (l : a ≤ x) (h : x ≤ b) :
    a+y ≤ x+y ∧ x+y ≤ b+y := by omega

theorem upperUpdate (a b x y : Int) (l : a ≤ x) (h : x ≤ b) :
    0 ≤ (b+y)-(x+y) ∧ (b+y)-(x+y) ≤ b-a := by omega

theorem averageError (x a b : Int) (h : a ≤ x) (g : x ≤ b) (p : b-a ≤ 2*(x/20)) :
    -2*x ≤ 20*(a+b-2*x) ∧ 20*(a+b-2*x) ≤ 2*x := by omega
end Algebra88
#print axioms Algebra88.tangent
#print axioms Algebra88.positive
#print axioms Algebra88.endpoint
#print axioms Algebra88.small
#print axioms Algebra88.large
#print axioms Algebra88.split
#print axioms Algebra88.pair
#print axioms Algebra88.constant
#print axioms Algebra88.remove
#print axioms Algebra88.envelope
#print axioms Algebra88.upperUpdate
#print axioms Algebra88.averageError

namespace Algebra88
theorem uniformSplit (g h p : Int) :
    3*((9*h+2*g)*p) = 2*(3*g*p) + 27*h*p := by grind

theorem shiftToBin (m top a d : Int)
    (h : m ≤ top) (pos : 0 ≤ a+3*d) :
    3*m*(a+d) ≤ 2*m*a+top*(a+3*d) := by
  have h' := Int.mul_nonneg (show 0 ≤ top-m by omega) pos
  grind

theorem saving (m top a d : Int)
    (h : m ≤ top) (pos : 0 ≤ a) :
    2*m*a+top*(a+3*d) ≤ 3*top*(a+d) := by
  have h' := Int.mul_nonneg (show 0 ≤ top-m by omega) pos
  grind

theorem chord (a d : Int) (h : -a ≤ 3*d) (g : 3*d ≤ 8*a) :
    27 * max (-d) 0 ≤ 8*a-3*d := by omega
end Algebra88
#print axioms Algebra88.uniformSplit
#print axioms Algebra88.shiftToBin
#print axioms Algebra88.saving
#print axioms Algebra88.chord
