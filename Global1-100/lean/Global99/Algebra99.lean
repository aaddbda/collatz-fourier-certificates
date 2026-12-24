import Init
namespace Algebra99
set_option maxHeartbeats 3200000

def sq (x : Int) : Int := x*x
theorem nn (x : Int) : 0 ≤ sq x := by
 unfold sq
 by_cases h : 0 ≤ x
 · exact Int.mul_nonneg h h
 · have g : 0 ≤ -x := by omega
   have m := Int.mul_nonneg g g
   rwa [Int.neg_mul_neg] at m

def mass (a b c d : Int) := a+b+c+d
def digit (b c d : Int) := b+2*c+3*d
def energy (a b c d : Int) := 4*(sq a+sq b+sq c+sq d)-sq (mass a b c d)
theorem cs (a b c d : Int) :
 sq (3*mass a b c d-2*digit b c d) ≤ 5*energy a b c d := by
 have eq : 5*energy a b c d-sq (3*mass a b c d-2*digit b c d) =
   5*sq (a-b-c+d) + sq (a-3*b+3*c-d) := by
    unfold energy mass digit sq
    grind
 have h := nn (a-b-c+d)
 have k := nn (a-3*b+3*c-d)
 omega

theorem square_to_linear (x y : Int) (hy : 0 ≤ y) (hx : sq x ≤ sq y) : x ≤ y := by
 by_cases h : x ≤ y
 · exact h
 have p := Int.mul_pos (show 0 < x-y by omega) (show 0 < x+y by omega)
 rw [show (x-y)*(x+y)=sq x-sq y by unfold sq; grind] at p
 omega

theorem score22 (a b c d : Int) (hn : 0 ≤ mass a b c d)
 (he : 2000*energy a b c d ≤ 3*sq (mass a b c d)) :
 2913*mass a b c d ≤ 2000*digit b c d := by
 have h := cs a b c d
 have y := nn (mass a b c d)
 have z := square_to_linear (1000*(3*mass a b c d-2*digit b c d)) (87*mass a b c d) (by omega)
 have h1 : sq (1000*(3*mass a b c d-2*digit b c d)) ≤ sq (87*mass a b c d) := by
   rw [show sq (1000*(3*mass a b c d-2*digit b c d)) =
        1000000*sq (3*mass a b c d-2*digit b c d) by unfold sq; grind,
       show sq (87*mass a b c d)=7569*sq (mass a b c d) by unfold sq; grind]
   omega
 have := z h1
 omega

theorem dual (x l u c t : Int) (hl : l ≤ x) (hu : x ≤ u) :
 c*x ≤ t*x + max ((c-t)*l) ((c-t)*u) := by
 rw [show c*x = t*x+(c-t)*x by grind]
 by_cases h : 0 ≤ c-t
 · have a := Int.mul_le_mul_of_nonneg_left hu h
   have b := Int.le_max_right ((c-t)*l) ((c-t)*u)
   omega
 · have a := Int.mul_le_mul_of_nonneg_left hl (show 0 ≤ -(c-t) by omega)
   rw [Int.neg_mul,Int.neg_mul] at a
   have b := Int.le_max_left ((c-t)*l) ((c-t)*u)
   omega

theorem reflection (t x : Int) :
 sq (t-x) - sq x = t*(t-2*x) := by unfold sq; grind

theorem squeeze (x y : Int) (h : x ≤ y) :
 sq x + sq y ≤ sq (x-1) + sq (y+1) := by
 rw [show sq (x-1)=sq x-2*x+1 by unfold sq; grind,
     show sq (y+1)=sq y+2*y+1 by unfold sq; grind]
 omega
end Algebra99
#print axioms Algebra99.score22
#print axioms Algebra99.dual
#print axioms Algebra99.reflection
#print axioms Algebra99.squeeze
