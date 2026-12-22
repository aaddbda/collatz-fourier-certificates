import Init
namespace Global61
set_option maxRecDepth 4096
set_option maxHeartbeats 800000

def A : List Nat → Int
  | [] => 0
  | x :: xs => (x : Int) + A xs

def V : List Nat → Int
  | [] => 0
  | x :: xs => (x : Int)^2 + V xs

def C : List Nat → Int
  | [] => 0
  | x :: xs => (x : Int)^3 + C xs

theorem square (x : Int) : 0 ≤ x^2 := by
  rw [show x^2 = x*x by grind]
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have g : 0 ≤ -x := by omega
    rw [show x*x=(-x)*(-x) by grind]
    exact Int.mul_nonneg g g

theorem tangent (xs : List Nat) (t : Int) :
    0 ≤ C xs - 2*t*V xs + t^2*A xs := by
  induction xs with
  | nil => simp [A, C, V]
  | cons x xs ih =>
    rw [C, V, A]
    have pos := Int.mul_nonneg (Int.natCast_nonneg x) (square ((x : Int)-t))
    have eq : ((x : Int)^3+C xs)-2*t*((x : Int)^2+V xs)+t^2*(x+A xs) =
       (C xs-2*t*V xs+t^2*A xs)+x*((x : Int)-t)^2 := by grind
    omega

theorem moments (xs : List Nat) :
    0 ≤ A xs ∧ 0 ≤ V xs ∧ 0 ≤ C xs ∧ V xs ≤ (A xs)^2 ∧
    (V xs)^2 ≤ A xs*C xs ∧ 3*A xs*V xs ≤ (A xs)^3+2*C xs := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    obtain ⟨ha,hv,hc,hs,ht,hu⟩ := ih
    have hx := Int.natCast_nonneg x
    have xx := square (x : Int)
    have xxx : 0 ≤ (x : Int)^3 := by
      rw [show (x : Int)^3=x*(x:Int)^2 by grind]
      exact Int.mul_nonneg hx xx
    have h1 := Int.mul_nonneg hx ha
    have h2 := Int.mul_nonneg hx (tangent xs x)
    have h3 := Int.mul_nonneg hx (show 0 ≤ (A xs)^2-V xs by omega)
    have e1 : ((x:Int)+A xs)^2-((x:Int)^2+V xs) =
        (A xs)^2-V xs+2*(x*A xs) := by grind
    have e2 : ((x:Int)+A xs)*((x:Int)^3+C xs)-((x:Int)^2+V xs)^2 =
        A xs*C xs-(V xs)^2 + x*(C xs-2*x*V xs+(x:Int)^2*A xs) := by grind
    have e3 : ((x:Int)+A xs)^3 + 2*((x:Int)^3+C xs)-3*(x+A xs)*((x:Int)^2+V xs) =
        (A xs)^3 + 2*C xs-3*A xs*V xs+3*(x*((A xs)^2-V xs)) := by grind
    rw [A, V, C]
    omega

theorem monoSq (x y : Int) (hx : 0 ≤ x) (h : x ≤ y) : x^2 ≤ y^2 := by
  have a := Int.mul_nonneg (show 0 ≤ y-x by omega) (show 0 ≤ y+x by omega)
  have b : (y-x)*(y+x) = y^2-x^2 := by grind
  omega

theorem polynomial (a v c : Int) (ha : 0 ≤ a) (hv : 0 ≤ v) (_hc : 0 ≤ c)
    (h₁ : v ≤ a^2) (h₂ : v^2 ≤ a*c) (h₃ : 3*a*v ≤ a^3+2*c) :
    4900*v^3 ≤ (29*a*v+41*c)^2 := by
  have h0 := square a
  have p := Int.mul_nonneg ha hv
  have f : 0 ≤ a^2-v := by omega
  by_cases cut : 2*v ≤ a^2
  · by_cases zero : a=0
    · have zz : v=0 := by rw [zero] at h₁; simp at h₁; omega
      rw [zz];simp;exact square _
    have sv := square v
    have m := Int.mul_nonneg h0 hv
    have mult := Int.mul_nonneg (Int.mul_nonneg sv f) (show 0 ≤ 841*a^2-1681*v by omega)
    have e1 : a*(29*a*v+41*c) = 29*(a^2*v)+41*(a*c) := by grind
    have cmp := monoSq (29*(a^2*v)+41*v^2) (a*(29*a*v+41*c)) (by omega) (by omega)
    have e2 : (29*(a^2*v)+41*v^2)^2 - a^2*(4900*v^3) =
        v^2*(a^2-v)*(841*a^2-1681*v) := by grind
    have e3 : (a*(29*a*v+41*c))^2 = a^2*(29*a*v+41*c)^2 := by grind
    have hpos : 0 < a^2 := by
      rw [show a^2=a*a by grind]
      exact Int.mul_pos (by omega) (by omega)
    exact Int.le_of_mul_le_mul_left (by omega : a^2*(4900*v^3) ≤ a^2*(29*a*v+41*c)^2) hpos
  · have g := Int.mul_nonneg ha (show 0 ≤ 2*v-a^2 by omega)
    have ge : a*(2*v-a^2)=2*(a*v)-a^3 := by grind
    have e0 : 3*a*v=3*(a*v) := by grind
    have e1 : 181*a*v-41*a^3=181*(a*v)-41*a^3 := by grind
    have e2 : 29*a*v=29*(a*v) := by grind
    have cmp := monoSq (181*a*v-41*a^3) (2*(29*a*v+41*c)) (by omega) (by omega)
    have m1 := square (2*v-a^2)
    have m2 := Int.mul_nonneg h0 (show 0 ≤ 2*v-a^2 by omega)
    have m3 := square (a^2)
    have mult := Int.mul_nonneg f (show 0 ≤ 19600*(2*v-a^2)^2+12878*(a^2*(2*v-a^2))+2*(a^2)^2 by omega)
    have e3 : 4*((181*a*v-41*a^3)^2-19600*v^3) =
        (a^2-v)*(19600*(2*v-a^2)^2+12878*(a^2*(2*v-a^2))+2*(a^2)^2) := by grind
    have e4 : (2*(29*a*v+41*c))^2=4*(29*a*v+41*c)^2 := by grind
    omega

theorem polynomialAll (xs : List Nat) :
    4900*(V xs)^3 ≤ (29*(A xs)*(V xs)+41*(C xs))^2 := by
  obtain ⟨ha,hv,hc,h₁,h₂,h₃⟩ := moments xs
  exact polynomial _ _ _ ha hv hc h₁ h₂ h₃

#print axioms polynomialAll
end Global61
