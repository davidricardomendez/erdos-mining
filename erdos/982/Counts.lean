import Std
/- Arithmetic lemmas only. The geometric inputs are hypotheses. -/
namespace E982

-- If all multiplicities are at most b, their squares sum to at most b times the size.
theorem squares (cs : List Nat) (b : Nat) (h : ∀ c ∈ cs, c ≤ b) :
    (cs.map (fun c => c*c)).sum ≤ cs.sum*b := by
  induction cs with
  | nil => simp
  | cons c cs ih =>
    simp only [List.map_cons, List.sum_cons, Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left c (h c (by simp)))
      (ih (fun a ha => h a (by simp [ha])))

theorem trim (n : Nat) : 240*(n/60 + n/16) ≤ 19*n := by omega

-- E denotes S minus n choose 2. M is the number of interior splits.
theorem large (n d f m E : Int) (hf : 240*f ≤ 19*n)
    (fd : 0 ≤ f) (dd : 0 ≤ d) (big : n ≤ 4*d)
    (split : n*d ≤ 2*m+4*(f*d)) (rows : m ≤ E+f*n) :
    n*d ≤ 40*E := by
  have a := Int.mul_le_mul_of_nonneg_right hf dd
  have b := Int.mul_le_mul_of_nonneg_left big fd
  rw [Int.mul_assoc, Int.mul_assoc] at a
  rw [Int.mul_left_comm] at b
  omega

theorem small (n d f m E : Int) (hf : 240*f ≤ 19*n)
    (dd : 0 ≤ d) (split : n*d ≤ 2*m+4*(f*d))
    (rows : m ≤ E+2*(f*d)) : 11*(n*d) ≤ 60*E := by
  have a := Int.mul_le_mul_of_nonneg_right hf dd
  rw [Int.mul_assoc, Int.mul_assoc] at a
  omega
#print axioms squares
#print axioms trim
#print axioms large
#print axioms small
end E982
