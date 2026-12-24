import Init
namespace Algebra95
set_option maxHeartbeats 4000000
theorem square (x : Int) : 0 ≤ x*x := by
 by_cases hx : 0 ≤ x
 · exact Int.mul_nonneg hx hx
 · have h : 0 ≤ -x := by omega
   have t := Int.mul_nonneg h h
   have : (-x)*(-x)=x*x := by grind
   omega

theorem cubic (x y : Int) :
  (x*x+y*y)^3-(x*(x*x-3*y*y))^2=(y*(3*x*x-y*y))^2 := by grind

theorem phase (x y t : Int) :
  (t*(x*x+y*y))^2-(x*(x*x-3*y*y))^2 =
  (t*t-x*x-y*y)*(x*x+y*y)^2+(y*(3*x*x-y*y))^2 := by grind

theorem sqle (x y : Int) (hy : 0 ≤ y) (h : x^2 ≤ y^2) : x ≤ y := by
 by_cases bad : x ≤ y
 · exact bad
 have a := Int.mul_pos (show 0 < x-y by omega) (show 0 < x+y by omega)
 have : (x-y)*(x+y)=x^2-y^2 := by grind
 omega

theorem drop (x y t : Int) (ht : 0 ≤ t) (hr : x*x+y*y ≤ t*t) :
    x*(x*x-3*y*y) ≤ t*(x*x+y*y) := by
 have a := square x
 have b := square y
 apply sqle _ _ (Int.mul_nonneg ht (by omega))
 have u := Int.mul_nonneg (show 0 ≤ t*t-x*x-y*y by omega) (square (x*x+y*y))
 have v := square (y*(3*x*x-y*y))
 have w := phase x y t
 rw [show (x*x+y*y)^2=(x*x+y*y)*(x*x+y*y) by grind,
     show (y*(3*x*x-y*y))^2=(y*(3*x*x-y*y))*(y*(3*x*x-y*y)) by grind] at w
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

theorem layers (a b c d e f g h i : Int) :
   (a+b+c+d+e+f+g+h+i) + (2*a-b-c+2*d-e-f+2*g-h-i)
   + (6*a-3*d-3*g) = 9*a := by omega

theorem offset (a b c d e f g h i : Int) :
  9*a - (a+b+c+d+e+f+g+h+i) =
  (a-b)+(a-c)+(a-d)+(a-e)+(a-f)+(a-g)+(a-h)+(a-i) := by omega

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

theorem bridge126 : (8:Nat)*8380 < (1260-1001)^2 := by decide +kernel
end Algebra95
#print axioms Algebra95.drop
#print axioms Algebra95.decompose
#print axioms Algebra95.variance
