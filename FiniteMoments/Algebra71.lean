import Init
namespace Global71
set_option maxHeartbeats 1500000

theorem lag9 (j s k : Nat) (hs : s < 9) :
    (9*j+s+9*k) % 531441 = 9*((j+k)%59049)+s := by omega

theorem wrap3 (j k : Nat) (a : Nat) :
    9*(j+k) + a + 6 + 3 = 9*(j+k+1)+a := by omega

theorem carry_left (j k s : Nat) (p : 0 < s) (q : s < 9) :
    (9*j+s) + (9*k+(9-s)) = 9*(j+k+1) ∧ 0 < 9-s ∧ 9-s < 9 := by omega

theorem stream_split (h l j b k : Nat) :
    (h+243*l)*(9*(j+243*b)+k) =
       h*(9*(j+243*b)+k) + 2187*l*j + 243*l*k + 531441*l*b := by grind

theorem triple (g a b : Int) :
    (g+2*a)^2 + (g-a+b)^2 + (g-a-b)^2 = 3*g^2+6*a^2+2*b^2 := by grind

theorem pair_minor (a b c d e f g h : Int) :
   (a^2+b^2)*(g^2+h^2)+(c^2+d^2)*(e^2+f^2)
     -2*((a*e+b*f)*(c*g+d*h)+(b*e-a*f)*(d*g-c*h))
     = (a*g-b*h-c*e+d*f)^2+(a*h+b*g-c*f-d*e)^2 := by grind

theorem gap (g a b : Int) :
  81*g^2 - (27*g^2+54*(a^2+b^2)) = 54*(g^2-a^2-b^2) := by grind

theorem drop (g c keep rest : Int) (h : g^2-c = keep+rest)
  (k : 0 ≤ keep) (r : 0 ≤ rest) :
  27*g^2+54*c ≤ 81*g^2-54*keep ∧ 81*g^2-54*keep ≤ 81*g^2 := by omega
end Global71
