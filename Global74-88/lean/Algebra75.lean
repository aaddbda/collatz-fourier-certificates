import Init
namespace Global75
theorem signed (a b c x y z : Int) :
  3*(a*x+b*y+c*z)-(a+b+c)*(x+y+z) =
  (a-b)*(x-y)+(b-c)*(y-z)+(c-a)*(z-x) := by grind

theorem energy (a b c : Int) :
  3*(a^2+b^2+c^2)-(a+b+c)^2 = (a-b)^2+(b-c)^2+(c-a)^2 := by grind

theorem sn (x : Int) : 0 ≤ x^2 := by
  by_cases h : 0 ≤ x
  · have z := Int.mul_nonneg h h
    grind
  · have h' : 0 ≤ -x := by omega
    have z := Int.mul_nonneg h' h'
    grind

theorem cs (a b c x y z : Int) :
    (a*x+b*y+c*z)^2 ≤ (a^2+b^2+c^2)*(x^2+y^2+z^2) := by
  have h := sn (a*y-b*x)
  have k := sn (b*z-c*y)
  have l := sn (c*x-a*z)
  grind

theorem flip (y d u : Int) (hy : -d ≤ y) (hd : d ≤ u) :
    d - 2*u ≤ y := by omega
theorem correction (m b x l : Int) (h : m ≤ b) (hl : l ≤ x) :
    m*x ≤ b*x - (b-m)*l := by
  have q := Int.mul_nonneg (show 0 ≤ b-m by omega) (show 0 ≤ x-l by omega)
  grind

theorem width (w m x : Int) (hw : w ≤ m) (hm : 2*m ≤ 3*w) (hx : 0 ≤ x) :
    w*x ≤ m*x ∧ 2*(m*x) ≤ 3*(w*x) := by
  have k := Int.mul_le_mul_of_nonneg_right hm hx
  have h := Int.mul_le_mul_of_nonneg_right hw hx
  grind

theorem pairBound (a b c g : Int) (h : 0 ≤ g) (hgap : g ≤ a-b) :
    g^2 ≤ 3*(a^2+b^2+c^2)-(a+b+c)^2 := by
  have s := Int.mul_nonneg (show 0 ≤ a-b-g by omega) (show 0 ≤ a-b+g by omega)
  have i := sn (b-c)
  have j := sn (c-a)
  grind
end Global75
#print axioms Global75.signed
#print axioms Global75.energy
#print axioms Global75.sn
#print axioms Global75.cs
#print axioms Global75.flip
#print axioms Global75.correction
#print axioms Global75.width
#print axioms Global75.pairBound
