import Init
namespace Algebra100
set_option maxHeartbeats 4000000

def sq (x : Int) : Int := x*x
def norm (x y z : Int) : Int := sq x + sq y + sq z

theorem nn (x : Int) : 0 ≤ sq x := by
 unfold sq
 by_cases h : 0 ≤ x
 · exact Int.mul_nonneg h h
 · have g : 0 ≤ -x := by omega
   have m := Int.mul_nonneg g g
   rwa [Int.neg_mul_neg] at m

theorem color (a b c d : Int) :
 norm (a+b-c-d) (a-b+c-d) (a-b-c+d) =
 4*(sq a+sq b+sq c+sq d)-sq (a+b+c+d) := by
 unfold norm sq
 grind

theorem within_cross (a b c x y z : Int) :
 norm (a+x) (b+y) (c+z) = norm a b c+norm x y z+2*(a*x+b*y+c*z) := by
 unfold norm sq
 grind

theorem cs (a b c x y z : Int) :
 sq (a*x+b*y+c*z) ≤ norm a b c * norm x y z := by
 have e : norm a b c * norm x y z - sq (a*x+b*y+c*z) =
  sq (a*y-b*x) + sq (a*z-c*x) + sq (b*z-c*y) := by
   unfold norm sq
   grind
 have := nn (a*y-b*x)
 have := nn (a*z-c*x)
 have := nn (b*z-c*y)
 omega

theorem signed (a b c x y z : Int)
 (h : (a+b+c)*(x+y+z) ≤ 0) (hp : 0 ≤ a*x+b*y+c*z) :
 3*sq (a*x+b*y+c*z) ≤ (3*norm a b c-sq (a+b+c))*norm x y z := by
 let u := 2*a-b-c
 let v := 2*b-c-a
 let w := 2*c-a-b
 have e : u*x+v*y+w*z=3*(a*x+b*y+c*z)-(a+b+c)*(x+y+z) := by
   unfold u v w
   grind
 have j : norm u v w=3*(3*norm a b c-sq (a+b+c)) := by
   unfold u v w norm sq
   grind
 have p := cs u v w x y z
 rw [j,Int.mul_assoc] at p
 have m := Int.mul_nonneg
   (show 0 ≤ (u*x+v*y+w*z)-3*(a*x+b*y+c*z) by omega)
   (show 0 ≤ (u*x+v*y+w*z)+3*(a*x+b*y+c*z) by omega)
 rw [show ((u*x+v*y+w*z)-3*(a*x+b*y+c*z))*((u*x+v*y+w*z)+3*(a*x+b*y+c*z)) =
     sq (u*x+v*y+w*z)-9*sq (a*x+b*y+c*z) by unfold sq;grind] at m
 omega

theorem cap (B A p J M T : Int)
 (a : A ≤ M) (j : 0 ≤ J)
 (bound : 0 ≤ p → 3*sq p ≤ J*A)
 (left : 0 ≤ T-B-M)
 (right : 4*J*M ≤ 3*sq (T-B-M)) :
 B+A+2*p ≤ T := by
 by_cases h : 2*p ≤ T-B-M
 · omega
 have q := bound (by omega)
 have k := Int.mul_le_mul_of_nonneg_left a j
 rw [Int.mul_assoc] at right
 have r := Int.mul_pos (show 0 < 2*p-(T-B-M) by omega)
    (show 0 < 2*p+(T-B-M) by omega)
 rw [show (2*p-(T-B-M))*(2*p+(T-B-M))=4*sq p-sq (T-B-M) by unfold sq;grind] at r
 omega

theorem reflect (x y z t : Int) (h : 3*t=2*(x+y+z)) :
 sq (t-x)+sq (t-y)+sq (t-z)=sq x+sq y+sq z := by
 have h1 : sq (t-x)+sq (t-y)+sq (t-z) - (sq x+sq y+sq z) = t*(3*t-2*(x+y+z)) := by
  unfold sq
  grind
 rw [h] at h1
 simp at h1
 omega
end Algebra100
#print axioms Algebra100.color
#print axioms Algebra100.within_cross
#print axioms Algebra100.signed
#print axioms Algebra100.cap
#print axioms Algebra100.reflect
