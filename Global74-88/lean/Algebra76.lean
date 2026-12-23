import Init
namespace Global76

theorem commonCap (a b x y t p q : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hx : x-t ≤ p) (hy : y-t ≤ q) :
    a*x+b*y ≤ (a+b)*(t+p+q) := by
  have g := Int.mul_nonneg ha (show 0 ≤ t+p+q-x by omega)
  have h := Int.mul_nonneg hb (show 0 ≤ t+p+q-y by omega)
  grind

theorem pairing (a b x y : Int) :
    2*(a*x+b*y)=(a+b)*(x+y)+(a-b)*(x-y) := by grind

theorem posNeg (x t : Int) : max (x-t) 0 - max (t-x) 0 = x-t := by
  omega

theorem errorBudget (p q u cap : Int) (h : 4*(u-q) ≤ cap-4*(p+q)) :
    4*(p+u) ≤ cap := by omega

theorem overlap (a b x y t : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : t ≤ x) (hy : t ≤ y) : a*x+b*y ≤ (a+b)*(x+y-t) := by
  have q := Int.mul_nonneg ha (show 0 ≤ y-t by omega)
  have k := Int.mul_nonneg hb (show 0 ≤ x-t by omega)
  grind

end Global76
#print axioms Global76.commonCap
#print axioms Global76.pairing
#print axioms Global76.posNeg
#print axioms Global76.errorBudget
#print axioms Global76.overlap
