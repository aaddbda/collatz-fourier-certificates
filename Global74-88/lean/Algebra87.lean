import Init
namespace Algebra87
theorem carry (t d : Nat) (h : t < 9) (k : d ≤ 4) :
    (t+d)%9 + 9*((t+d)/9) = t+d ∧ (t+d)/9 ≤ 1 := by omega

theorem difference (r t d l v a b : Int) (h : v=t+d-9*l) :
    (r+729*v+6561*b) - (r+729*t+6561*a) = 729*d+6561*(b-a-l) := by omega

theorem label (d q s : Int) :
    (729*d+6561*q) - (729*d+6561*s) = 6561*(q-s) := by omega

theorem period (x k v : Int) (h : x=k+19683*v) :
    6561*x=6561*k+129140163*v := by omega

theorem covariance (a b c u v w : Int) :
    3*(a*u+b*v+c*w) - (a+b+c)*(u+v+w) =
    (a-b)*(u-v)+(a-c)*(u-w)+(b-c)*(v-w) := by grind

theorem lagrange (a b c x y z : Int) :
    (a^2+b^2+c^2)*(x^2+y^2+z^2) - (a*x+b*y+c*z)^2 =
    (a*y-b*x)^2+(a*z-c*x)^2+(b*z-c*y)^2 := by grind

theorem certify (m a b : Int)
    (lo : a-b ≤ m) (hi : m ≤ a+b) (pass : 21*b ≤ a) :
    20*(a-m) ≤ m ∧ 20*(m-a) ≤ m := by omega

theorem external (m a b e : Int)
    (he : 0 ≤ e) (lo : a-b ≤ m) (hi : m ≤ a+b+e)
    (pass : 21*b+20*e ≤ a) :
    20*(a-m) ≤ m ∧ 20*(m-a) ≤ m := by omega

theorem convert (m a : Int) :
    (20*(a-m) ≤ m ∧ 20*(m-a) ≤ m) ↔ (19*m ≤ 20*a ∧ 20*a ≤ 21*m) := by omega

theorem ceiling (x u l : Int) (lo : 19*x ≤ 20*u) (_hi : 20*u ≤ 21*x)
    (p : 20*u ≤ 19*l) : x ≤ l := by omega

theorem moveFloor (m r x : Nat) (h : r<x) : m*r / x ≤ m := by
  have hx : 0 < x := by omega
  have hm := Nat.mul_le_mul_left m (Nat.le_of_lt h)
  have hh : m*r < (m+1)*x := by
    rw [Nat.add_mul, Nat.one_mul]
    omega
  have hl : m*r / x < m+1 := (Nat.div_lt_iff_lt_mul hx).mpr hh
  omega
end Algebra87
#print axioms Algebra87.carry
#print axioms Algebra87.difference
#print axioms Algebra87.label
#print axioms Algebra87.period
#print axioms Algebra87.covariance
#print axioms Algebra87.lagrange
#print axioms Algebra87.certify
#print axioms Algebra87.external
#print axioms Algebra87.convert
#print axioms Algebra87.ceiling
#print axioms Algebra87.moveFloor
