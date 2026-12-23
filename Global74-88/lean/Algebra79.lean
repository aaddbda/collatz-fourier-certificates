import Init
namespace Algebra79

-- Independent indeterminates. The formal two coordinates represent 1 and sqrt(3).
def base (h l b c r u : Int) : Int :=
  4*h^3 - r*l + u + 24*h*(b^2+c^2) + 8*b*(b^2-3*c^2)
def realPart (h b c r : Int) : Int :=
  b*(12*h^2-r+12*(b^2+c^2)) + 12*h*(b^2-c^2)
def imagPart (h b c r : Int) : Int :=
  c*(12*h^2-r+12*(b^2+c^2)) - 24*h*b*c

theorem real_sum (w v z h l b c r u : Int) :
   w*(4*(h+2*b)^3-r*(l+2*b)+u) +
   (v+z)*(4*(h-b)^3+36*(h-b)*c^2-r*(l-b)+u)
    = (w+v+z)*base h l b c r u + (2*w-v-z)*realPart h b c r := by
  unfold base realPart
  grind

theorem imag_sum (v z h b c r : Int) :
    (z-v)*c*(12*(h-b)^2+12*c^2-r) = (z-v)*imagPart h b c r := by
  unfold imagPart
  grind

theorem square (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have k : 0 ≤ -x := by omega
    have j := Int.mul_nonneg k k
    grind

theorem tangent (a k d : Int) (p : k*k ≤ a) :
    d*(45021*(2*(k+1)+15007)+2) ≤ 45021*(a+d*d+15009*d)+2*d := by
  have q := square (k-d)
  grind

theorem firstOrder (y s d : Int) (h : d ≤ s) (k : s ≤ 2*d) :
    s*y ≤ d*(y + max 0 y) := by
  by_cases p : 0 ≤ y
  · have a := Int.mul_le_mul_of_nonneg_right k p
    have e : max 0 y = y := by omega
    grind
  · have a := Int.mul_le_mul_of_nonneg_right h (show 0 ≤ -y by omega)
    have e : max 0 y = 0 := by omega
    grind

theorem large (h l a b : Int) (p : 10*h ≤ 39*a)
    (q : 10*l ≤ 31*b) (t : a ≤ 7*b) :
    5*(h+l) ≤ 19*(a+b) := by omega

theorem small (h l a b : Int) (p : 4*h ≤ 13*a)
    (q : l ≤ 3*b) (t : 0 ≤ b) :
    4*(h+l) ≤ 13*(a+b) := by omega

theorem signed (g x y : Int) :
    g+x+y+max 0 y ≤ g+max x (-x)+2*max y (-y) := by omega
-- d scales the radical. Valid for any rational interval enclosed by the two constraints.
theorem oneForm (a y m n s d : Int) (hd : 0 ≤ d) (ha : 0 ≤ a)
    (hy : y ≤ a) (h0 : n*d ≤ m*s) (h1 : m*s ≤ (n+1)*d) :
    m*(d*a+s*y) ≤ d*((m+1)*a+n*y) := by
  by_cases k : 0 ≤ y
  · have t := Int.mul_le_mul_of_nonneg_right h1 k
    have w := Int.mul_le_mul_of_nonneg_left hy hd
    grind
  · have t := Int.mul_le_mul_of_nonneg_right h0 (show 0 ≤ -y by omega)
    have w := Int.mul_nonneg hd ha
    grind
end Algebra79
#print axioms Algebra79.real_sum
#print axioms Algebra79.imag_sum
#print axioms Algebra79.square
#print axioms Algebra79.tangent
#print axioms Algebra79.firstOrder
#print axioms Algebra79.large
#print axioms Algebra79.small
#print axioms Algebra79.signed
#print axioms Algebra79.oneForm
