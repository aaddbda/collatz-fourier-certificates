import Init
namespace Algebra98
set_option maxHeartbeats 3000000
abbrev Series := List (Int × Int)
def mass : Series → Int
| [] => 0
| p::xs => p.2 + mass xs
def value (b : Int) : Series → Int
| [] => 0
| p::xs => (b+p.1)*p.2 + value (b+p.1) xs
def suffix : Series → Int
| [] => 0
| p::xs => p.1 * (p.2 + mass xs) + suffix xs

theorem abel (l : Series) (b : Int) : value b l = b * mass l + suffix l := by
 induction l generalizing b with
 | nil => simp [value,mass,suffix]
 | cons p xs ih =>
   rw [value,ih,mass,suffix]
   grind

theorem wings (l r : Series) (m n spikes : Int) :
 value m l + m*n + value m r + spikes =
 m*(mass l+n+mass r) + suffix l + suffix r + spikes := by
 rw [abel,abel]
 grind

def shifted (t r s : Int) := (t-s)^2*(t+2*s)+8*t*r

theorem increasing (t r s d e : Int) (hs : 0 ≤ s) (ht : s ≤ t)
 (hr : 0 ≤ r) (hd : 0 ≤ d) (he : 0 ≤ e) :
 shifted t r s ≤ shifted (t+d) (r+e) s := by
 have h0 : 0 ≤ t := by omega
 have h1 := Int.mul_nonneg (show 0 ≤ t-s by omega) (show 0 ≤ t+s by omega)
 have h2 := Int.mul_nonneg hd (show 0 ≤ 3*((t-s)*(t+s))+8*r by omega)
 have h3 := Int.mul_nonneg (Int.mul_nonneg hd hd) (show 0 ≤ 3*t+d by omega)
 have h4 := Int.mul_nonneg (show 0 ≤ 8*(t+d) by omega) he
 have h5 : shifted (t+d) (r+e) s - shifted t r s =
   d*(3*((t-s)*(t+s))+8*r) + d*d*(3*t+d) + 8*(t+d)*e := by
   unfold shifted
   grind
 omega

theorem loc (a x B u v : Int) (ha : a ≤ x) (hb : x ≤ B) :
 0 ≤ (B-x)*(x-a)*(u+v*x)^2 := by
 have h0 : 0 ≤ (u+v*x)^2 := by
  rw [Int.pow_succ,Int.pow_one]
  by_cases ht : 0 ≤ u+v*x
  · exact Int.mul_nonneg ht ht
  · have h := Int.mul_nonneg (show 0 ≤ -(u+v*x) by omega) (show 0 ≤ -(u+v*x) by omega)
    rw [Int.neg_mul_neg] at h
    exact h
 exact Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) h0

theorem guard (a b c x p z j : Int) (hp : p+z*j ≤ a+b*x+c*x^2) :
 p ≤ a+b*x+c*x^2-z*j := by omega

theorem sufficient (C A H q : Int) (small : 5*C-2*H ≤ 5*q) (hu : 2*H ≤ 5*A) :
 C-A ≤ q := by omega

theorem numbers (C A H D : Int) (pos : 0 ≤ D) (hc : C ≤ 85016667293250*D) (hh : 385456488792*D ≤ H)
 (ha : 2*H ≤ 5*A) : C-A ≤ 84870000000000*D := by
 apply sufficient C A H _ _ ha
 omega
end Algebra98
#print axioms Algebra98.wings
#print axioms Algebra98.increasing
#print axioms Algebra98.loc
#print axioms Algebra98.guard
#print axioms Algebra98.numbers
