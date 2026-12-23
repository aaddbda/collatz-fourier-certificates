import Init
namespace Algebra80
theorem cubeIncreasing (x y : Int) (p : 0 ≤ x) (h : x ≤ y) : x^3 ≤ y^3 := by
  have ny : 0 ≤ y := by omega
  have a := Int.mul_le_mul_of_nonneg_right h p
  have b := Int.mul_le_mul_of_nonneg_left h ny
  have c := Int.mul_le_mul_of_nonneg_right (show x*x ≤ y*y by omega) p
  have d := Int.mul_le_mul_of_nonneg_left h (Int.mul_nonneg ny ny)
  grind

theorem endpoints (x e y f r : Int) (p : 0 ≤ x+e) (q : 0 ≤ r)
    (h : x-y ≤ f-e) (k : y-x ≤ f-e) :
    4*(x+e)^3-r*(x-e) ≤ 4*(y+f)^3-r*(y-f) := by
  have c := cubeIncreasing (x+e) (y+f) p (by omega)
  have g := Int.mul_le_mul_of_nonneg_left (show y-f ≤ x-e by omega) q
  omega

theorem twoOrientations (a b c d u v : Int)
    (p : a ≤ c) (q : b ≤ d) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    u*a+v*b ≤ u*c+v*d := by
  have h := Int.mul_le_mul_of_nonneg_left p hu
  have k := Int.mul_le_mul_of_nonneg_left q hv
  omega

theorem tangent (x m t : Int) (h : x*x ≤ m) : 2*t*x ≤ m+t*t := by
  have a : 0 ≤ (x-t)*(x-t) := by
    by_cases g : 0 ≤ x-t
    · exact Int.mul_nonneg g g
    · have q : 0 ≤ -(x-t) := by omega
      have k := Int.mul_nonneg q q
      grind
  grind

theorem radius (a old q eps d shift : Int)
    (h : old ≤ a+eps+q) (p : shift ≤ 4*eps+3*q) :
    45021*(old+d)+shift ≤ 45021*(a+eps+q+d)+4*eps+3*q := by omega

theorem label (r u k : Nat) (h : u < 3) :
    (3*r+(3*k+u))%2187 = 3*((r+k)%729)+u := by omega
end Algebra80
#print axioms Algebra80.cubeIncreasing
#print axioms Algebra80.endpoints
#print axioms Algebra80.twoOrientations
#print axioms Algebra80.tangent
#print axioms Algebra80.radius
#print axioms Algebra80.label
