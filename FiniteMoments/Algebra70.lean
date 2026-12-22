import Init
namespace Global70
set_option maxHeartbeats 1000000

theorem carry_zero (i j r : Nat) :
   r*i + r*j = r*(i+j) := by grind

theorem carry_one (i j r s : Nat) (h : s < r) :
   (r*i+s) + (r*j+(r-s)) = r*(i+j+1) := by
   rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
   omega

theorem quotient_step (r a b : Nat) :
   (3*r)*a + (3*r)*b = r*(3*(a+b)) := by grind

theorem covariance (a b c u v w : Int) :
   3*(a*u+b*v+c*w)-(a+b+c)*(u+v+w)
    = (a-b)*(u-v)+(b-c)*(v-w)+(c-a)*(w-u) := by grind

theorem residual (a b c u v w : Int) :
   (3*(a*a+b*b+c*c)-(a+b+c)^2)*(3*(u*u+v*v+w*w)-(u+v+w)^2)
    - (3*(a*u+b*v+c*w)-(a+b+c)*(u+v+w))^2
    = 3*(a*(v-w)+b*(w-u)+c*(u-v))^2 := by grind

theorem merge (a b c : Nat) : a*a+b*b+c*c ≤ (a+b+c)*(a+b+c) := by
  simp only [Nat.mul_add,Nat.add_mul]
  omega

theorem child (a b c : Int) :
   3*(a^2+b^2+c^2)-(a+b+c)^2 = (a-b)^2+(b-c)^2+(c-a)^2 := by grind

theorem phase (a b c : Int) :
   2*((a-b)^2+(b-c)^2+(c-a)^2) = (2*a-b-c)^2 + 3*(b-c)^2 := by grind
end Global70
