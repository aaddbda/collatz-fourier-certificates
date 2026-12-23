import Init
namespace Global78

theorem sameGroup (a b : Int) :
    max (a+b) 0 ≤ max a 0 + max b 0 := by omega

theorem split (chosen rest upper budget : Int)
    (h : rest ≤ upper) (b : chosen + upper ≤ budget) :
    chosen + rest ≤ budget := by omega

theorem topGap (inLo inVal outVal outHi : Int)
    (h : inLo ≤ inVal) (g : outVal ≤ outHi) (s : outHi < inLo) :
    outVal < inVal := by omega

theorem monotoneCost (f : Int → Int)
    (mono : ∀ a b, a ≤ b → f a ≤ f b)
    (s t l : Int) (order : s ≤ t) (lb : l ≤ f s) :
    l ≤ f t := by
  have h := mono s t order
  omega

theorem boundOnRest (m1 lo1 m3 hi3 scale base : Int)
    (h : lo1 ≤ m1) (j : m3 ≤ hi3) (s : 0 ≤ scale) :
    4*m3 - 3*scale*m1 + base ≤ 4*hi3 - 3*scale*lo1 + base := by
  have p := Int.mul_le_mul_of_nonneg_left h s
  grind

theorem joint (d a n total rest fee : Int)
    (h : d*rest ≤ n*a) (p : d*fee + 621*n*a ≤ d*total) (hd : 0 < d) :
    fee + 621*rest ≤ total := by
  by_cases hh : fee + 621*rest ≤ total
  · exact hh
  · have hg := Int.mul_lt_mul_of_pos_left (show total < fee + 621*rest by omega) hd
    grind
end Global78
#print axioms Global78.sameGroup
#print axioms Global78.split
#print axioms Global78.topGap
#print axioms Global78.monotoneCost
#print axioms Global78.boundOnRest
#print axioms Global78.joint
