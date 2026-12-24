import Init
namespace Algebra97
set_option maxHeartbeats 3000000

theorem chord (a b c l x h : Int) :
 (h-x)*(a+b*l+c*l^2)+(x-l)*(a+b*h+c*h^2)
 -(h-l)*(a+b*x+c*x^2)=c*(h-l)*(x-l)*(h-x) := by grind

theorem convex (a b c l x h z : Int) (hc : 0 ≤ c) (hl : l ≤ x) (hh : x ≤ h)
 (lz : a+b*l+c*l^2 ≤ z) (hz : a+b*h+c*h^2 ≤ z) :
 a+b*x+c*x^2 ≤ z := by
 by_cases e : l = h
 · have : x = l := by omega
   rwa [this]
 have p := Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hc
  (show 0 ≤ h-l by omega)) (show 0 ≤ x-l by omega)) (show 0 ≤ h-x by omega)
 have q := Int.mul_nonneg (show 0 ≤ h-x by omega)
  (show 0 ≤ z-(a+b*l+c*l^2) by omega)
 have r := Int.mul_nonneg (show 0 ≤ x-l by omega)
  (show 0 ≤ z-(a+b*h+c*h^2) by omega)
 by_cases t : a+b*x+c*x^2 ≤ z
 · exact t
 have v := Int.mul_pos (show 0 < h-l by omega)
  (show 0 < (a+b*x+c*x^2)-z by omega)
 have key : c*(h-l)*(x-l)*(h-x)+(h-x)*(z-(a+b*l+c*l^2))+
     (x-l)*(z-(a+b*h+c*h^2))+(h-l)*((a+b*x+c*x^2)-z)=0 := by grind
 omega

theorem capacity (u w r v : Int) (hr : 0 ≤ r) (hv : r ≤ v) :
 w*r ≤ u*r + max (w-u) 0 * v := by
 by_cases h : w ≤ u
 · rw [Int.max_eq_right (show w-u ≤ 0 by omega), Int.zero_mul, Int.add_zero]
   exact Int.mul_le_mul_of_nonneg_right h hr
 · rw [Int.max_eq_left (show 0 ≤ w-u by omega)]
   have b := Int.mul_nonneg (show 0 ≤ w-u by omega) (show 0 ≤ v-r by omega)
   rw [show (w-u)*(v-r)=u*r+(w-u)*v-w*r by grind] at b
   omega

abbrev Series := List (Int × Int)
def mass : Series → Int
| [] => 0
| p::ps => p.2 + mass ps
def dot (base : Int) : Series → Int
| [] => 0
| p::ps => (base+p.1)*p.2 + dot (base+p.1) ps
def tails : Series → Int
| [] => 0
| p::ps => p.1 * (p.2 + mass ps) + tails ps
def allowance : Series → Int
| [] => 0
| p::ps => p.1 * max (p.2 + mass ps) 0 + allowance ps

theorem abel (l : Series) (base : Int) : dot base l = base * mass l + tails l := by
 induction l generalizing base with
 | nil => simp [dot,mass,tails]
 | cons p ps ih =>
   rw [dot,ih,mass,tails]
   grind

theorem bound (l : Series) (h : ∀ p ∈ l, 0 ≤ p.1) : tails l ≤ allowance l := by
 induction l with
 | nil => simp [tails,allowance]
 | cons p ps ih =>
   have a := h p (by simp)
   have b := ih (by intro q hq; exact h q (by simp [hq]))
   have c := Int.mul_le_mul_of_nonneg_left (Int.le_max_left (p.2 + mass ps) 0) a
   rw [tails,allowance]
   omega

theorem bridge (l : Series) (h : ∀ p ∈ l, 0 ≤ p.1) :
 dot 0 l ≤ allowance l := by
 rw [abel, Int.zero_mul, Int.zero_add]
 exact bound l h
end Algebra97
#print axioms Algebra97.bridge
#print axioms Algebra97.convex
