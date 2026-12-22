import Init
namespace Global69
set_option maxHeartbeats 1000000

theorem centers (a b c x y z : Int) :
 (2*a-b-c)*(2*x-y-z)+(2*b-a-c)*(2*y-x-z)+(2*c-a-b)*(2*z-x-y)
    = 3*(3*(a*x+b*y+c*z) - (a+b+c)*(x+y+z)) := by grind

theorem shell (a b c x y z : Int) :
 3*(a*x+b*y+c*z)-(a+b+c)*(x+y+z)
    = (a-b)*(x-y)+(b-c)*(y-z)+(c-a)*(z-x) := by grind

theorem refine (a b c : Int) :
  3*(a^2+b^2+c^2)-(a+b+c)^2 = (a-b)^2+(b-c)^2+(c-a)^2 := by grind

def left : List (Nat × Nat) → Nat
 | [] => 0
 | (a,_)::xs => a + left xs
def right : List (Nat × Nat) → Nat
 | [] => 0
 | (_,b)::xs => b + right xs
def dot : List (Nat × Nat) → Nat
 | [] => 0
 | (a,b)::xs => a*b + dot xs

theorem positiveFilter (xs : List (Nat × Nat)) : dot xs ≤ left xs * right xs := by
 induction xs with
 | nil => simp [dot,left,right]
 | cons x xs ih =>
   rcases x with ⟨a,b⟩
   simp only [dot,left,right,Nat.add_mul,Nat.mul_add]
   omega

theorem consolidate (a b c x y z : Nat) :
 a*x+b*y+c*z ≤ (a+b+c)*(x+y+z) := by
 simp only [Nat.add_mul,Nat.mul_add]
 omega

theorem tail (a b c x y z : Int) :
 3*(a^2+b^2+c^2)*(3*(x^2+y^2+z^2)-(x+y+z)^2) -
 (a+b+c)^2*(3*(x^2+y^2+z^2)-(x+y+z)^2) -
 (3*(a*x+b*y+c*z)-(a+b+c)*(x+y+z))^2 =
 3*(a*(y-z)+b*(z-x)+c*(x-y))^2 := by grind
end Global69
