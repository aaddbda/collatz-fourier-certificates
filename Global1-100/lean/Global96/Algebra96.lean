import Init
namespace Algebra96
set_option maxHeartbeats 4000000
theorem square (x : Int) : 0 ≤ x*x := by
 by_cases hx : 0 ≤ x
 · exact Int.mul_nonneg hx hx
 · have h : 0 ≤ -x := by omega
   have t := Int.mul_nonneg h h
   have : (-x)*(-x)=x*x := by grind
   omega

theorem pivot (s t : Int) :
  (t-s)^2*(t+2*s)=t^3-3*s^2*t+2*s^3 := by grind

theorem nonneg (s t r : Int) (hs : 0 ≤ s) (ht : 0 ≤ t) (hr : 0 ≤ r) :
   0 ≤ (t-s)^2*(t+2*s)+8*t*r := by
 have h := square (t-s)
 rw [show (t-s)^2=(t-s)*(t-s) by grind]
 exact Int.add_nonneg (Int.mul_nonneg h (by omega)) (Int.mul_nonneg (by omega) hr)

theorem decompose (s t r w k g a : Int) :
  g*((t-s)^2*(t+2*s)+8*t*r) + k*a^2 - 2*g*s^3
    - 2*g*(t*r-w) - k*(t-a)^2 =
  g*(t^3+6*t*r+2*w) - k*t^2 + (2*k*a-3*g*s^2)*t := by grind

theorem variance (x u v w y z a b c : Int)
    (h : x+u+v+w+y+z+a+b+c=0) :
    8*(x^2+u^2+v^2+w^2+y^2+z^2+a^2+b^2+c^2)-9*x^2 ≥ 0 := by
 have eq : (8*u+x)^2+(8*v+x)^2+(8*w+x)^2+(8*y+x)^2+(8*z+x)^2+
           (8*a+x)^2+(8*b+x)^2+(8*c+x)^2 =
           8*(8*(x^2+u^2+v^2+w^2+y^2+z^2+a^2+b^2+c^2)-9*x^2) := by
   rw [show c= -x-u-v-w-y-z-a-b by omega]
   grind
 have q (d : Int) : 0 ≤ d^2 := by rw [show d^2=d*d by grind];exact square d
 have q1:=q (8*u+x)
 have q2:=q (8*v+x)
 have q3:=q (8*w+x)
 have q4:=q (8*y+x)
 have q5:=q (8*z+x)
 have q6:=q (8*a+x)
 have q7:=q (8*b+x)
 have q8:=q (8*c+x)
 omega

theorem upper (x h m : Int) :
 h*m^2-(2*h*m+m^2)*x+(h+2*m)*x^2-x^3=(h-x)*(x-m)^2 := by grind
theorem mix (x r h m : Int) :
 h*m^2-(2*h*m+m^2)*x+(h+2*m)*x^2+8*h*r-(x^3+8*x*r)
 = (h-x)*((x-m)^2+8*r) := by grind
theorem complement (x r h l m : Int) :
 9*(h*m^2-(2*h*m+m^2)*x+(h+2*m)*x^2)-8*l*(x^2-r)-(x^3+8*x*r)
 = 9*(h-x)*(x-m)^2+8*(x-l)*(x^2-r) := by grind
theorem interpolate (x r a b : Int) :
 x^2*(a+b*r)=(x^2-r)*a+r*(a+b*x^2) := by grind
theorem young (x r h k : Int) :
 h*(k^2*x^2+r^2)-k*(2*h*x*r)=h*(k*x-r)^2 := by grind
theorem bernstein (a b c d x y : Int) :
 3*(a*(x+y)^3+b*x*(x+y)^2+c*x^2*(x+y)+d*x^3)=
 3*a*y^3+3*(3*a+b)*x*y^2+3*(3*a+2*b+c)*x^2*y+3*(a+b+c+d)*x^3 := by grind
theorem pair_energy (a b c d : Int) :
 (2*a)^2+(2*b)^2+(2*c)^2+(2*d)^2=2*(2*(a^2+b^2+c^2+d^2)) := by grind
end Algebra96
#print axioms Algebra96.variance
#print axioms Algebra96.bernstein
#print axioms Algebra96.decompose
