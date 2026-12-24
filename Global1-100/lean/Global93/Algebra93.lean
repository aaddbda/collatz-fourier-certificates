import Init
namespace Algebra93
set_option maxHeartbeats 3000000

theorem polar (a b c x y z : Int) :
  3*(a*x+b*y+c*z)-(a+b+c)*(x+y+z) =
  (a-b)*(x-y)+(b-c)*(y-z)+(c-a)*(z-x) := by grind

theorem lagrange3 (a b c x y z : Int) :
 (3*(a^2+b^2+c^2)-(a+b+c)^2)*(3*(x^2+y^2+z^2)-(x+y+z)^2)
 -(3*(a*x+b*y+c*z)-(a+b+c)*(x+y+z))^2 =
 3*((b-a)*(z-x)-(c-a)*(y-x))^2 := by grind

theorem exchange (a b x y : Int) :
 a*y+b*x-(a*x+b*y)=(b-a)*(x-y) := by grind

theorem perm_sign (a b x y : Int) (hab : a ≤ b) (hyx : y ≤ x) :
  a*x+b*y ≤ a*y+b*x := by
  have h := Int.mul_nonneg (show 0 ≤ b-a by omega) (show 0 ≤ x-y by omega)
  have d := exchange a b x y
  omega

theorem quantized (a e d j m x y z : Int) :
 m*(a*(x+y+z)+d*z)+j*d*y-m*(a*x+(a+e)*y+(a+d)*z)
 = (j*d-m*e)*y := by grind

theorem upper (a e d j m x y z : Int) (hy : 0 ≤ y) (h : m*e ≤ j*d) :
 m*(a*x+(a+e)*y+(a+d)*z) ≤ m*(a*(x+y+z)+d*z)+j*d*y := by
  have l := Int.mul_nonneg (show 0 ≤ j*d-m*e by omega) hy
  have q := quantized a e d j m x y z
  omega

theorem direction (a e d j m x y z : Int) :
 (3*a+d+e)*(x+y+z)*m + d*(2*z-x-y)*m +
 j*d*(2*y-x-z)+(j*d-m*e)*(x+y+z) =
 3*(m*(a*(x+y+z)+d*z)+j*d*y) := by grind
end Algebra93
#print axioms Algebra93.upper
#print axioms Algebra93.lagrange3
