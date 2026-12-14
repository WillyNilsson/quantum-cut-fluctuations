import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Exact finite certificate for the minimal two-helper cycle

The rational matrix identities certify actual graph-cut incidence, the Gram
matrix and inverse. Real inequalities certify the minimax lower
bound and an attaining unit normal. Determinants and characteristic polynomial are checked
by the accompanying exact rational Python calculation. Quantum realization,
ambient projection interpretation, and entropy asymptotics are written proofs.
-/

namespace NearCut.CycleCertificate

open Matrix

abbrev Idx := Fin 4

def incidence : Matrix Idx Idx ℚ :=
  !![1, 0, 0, 1; 1, 1, 1, 1; 1, 1, 0, 0; 1, 0, 1, 0]

/-- Laboratory order is A, B, P, Q; rows are the four A-side cuts. -/
def cutSide : Matrix Idx Idx Bool :=
  !![true, false, false, false; true, false, true, false;
     true, false, false, true; true, false, true, true]

def edgeSource : Idx → Idx := ![0, 2, 2, 3]
def edgeTarget : Idx → Idx := ![1, 3, 1, 0]

theorem actual_cycle_incidence : incidence = fun i j =>
    if cutSide i (edgeSource j) ≠ cutSide i (edgeTarget j) then 1 else 0 := by
  funext i j
  fin_cases i <;> fin_cases j <;> decide +kernel

theorem every_lab_degree_two (i : Idx) :
    ((Finset.univ : Finset Idx).filter fun j =>
      edgeSource j = i ∨ edgeTarget j = i).card = 2 := by
  fin_cases i <;> decide +kernel

def gram : Matrix Idx Idx ℚ :=
  !![2, 2, 1, 1; 2, 4, 2, 2; 1, 2, 2, 1; 1, 2, 1, 2]

def inverseGram : Matrix Idx Idx ℚ :=
  !![1, -1/2, 0, 0; -1/2, 1, -1/2, -1/2;
     0, -1/2, 1, 0; 0, -1/2, 0, 1]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
theorem incidence_gram : incidence * incidence.transpose = gram := by
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
theorem gram_inverse_left : inverseGram * gram = 1 := by
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
theorem gram_inverse_right : gram * inverseGram = 1 := by
  decide +kernel

def normalNumerator : Idx → ℚ := ![-2, 1, 1, 1]

theorem normal_numerator_norm :
    (∑ i : Idx, normalNumerator i ^ 2) = 7 := by
  decide +kernel

theorem normal_numerator_image :
    incidence *ᵥ normalNumerator = ![-1, 1, -1, -1] := by
  decide +kernel

theorem cut_sizes : (fun i => ∑ j : Idx, incidence i j) = ![2, 4, 2, 2] := by
  decide +kernel

theorem crossing_defect :
    (fun j => incidence 1 j + incidence 2 j - incidence 0 j - incidence 3 j)
      = ![0, 2, 0, 0] := by
  decide +kernel

def realImage (n : Idx → ℝ) : Idx → ℝ :=
  ![n 0 + n 3, n 0 + n 1 + n 2 + n 3, n 0 + n 1, n 0 + n 2]

theorem realImage_is_incidence (n : Idx → ℝ) :
    realImage n = incidence.map (fun q => (q : ℝ)) *ᵥ n := by
  funext i
  fin_cases i <;>
    simp [realImage, incidence, Matrix.map, Matrix.mulVec, dotProduct,
      Fin.sum_univ_succ, add_assoc]

theorem inverse_norm_identity (n : Idx → ℝ) :
    (∑ i : Idx, n i ^ 2) =
      (∑ i : Idx, realImage n i ^ 2)
        - realImage n 1 * (realImage n 0 + realImage n 2 + realImage n 3) := by
  simp [realImage, Fin.sum_univ_succ]
  ring

/-- The inverse-Gram quadratic form on a real coordinate box. -/
theorem quadratic_box_bound (y₀ y₁ y₂ y₃ R : ℝ)
    (h₀ : y₀^2 ≤ R) (h₁ : y₁^2 ≤ R)
    (h₂ : y₂^2 ≤ R) (h₃ : y₃^2 ≤ R) :
    y₀^2 + y₁^2 + y₂^2 + y₃^2 - y₁*(y₀+y₂+y₃) ≤ 7*R := by
  have h₁₀ : -y₁*y₀ ≤ R := by nlinarith [sq_nonneg (y₁+y₀)]
  have h₁₂ : -y₁*y₂ ≤ R := by nlinarith [sq_nonneg (y₁+y₂)]
  have h₁₃ : -y₁*y₃ ≤ R := by nlinarith [sq_nonneg (y₁+y₃)]
  nlinarith

/-- Every unit normal gives a squared coordinate error at least 1/7. -/
theorem uniform_error_lower_bound (n : Idx → ℝ) (R : ℝ)
    (hn : (∑ i : Idx, n i ^ 2) = 1)
    (hR : ∀ i : Idx, realImage n i ^ 2 ≤ R) :
    (1 : ℝ)/7 ≤ R := by
  have hi := inverse_norm_identity n
  rw [hn] at hi
  have hb := quadratic_box_bound
    (realImage n 0) (realImage n 1) (realImage n 2) (realImage n 3) R
    (hR 0) (hR 1) (hR 2) (hR 3)
  simp only [Fin.sum_univ_succ, Fin.sum_univ_zero, add_zero] at hi
  change 1 = realImage n 0 ^ 2 + (realImage n 1 ^ 2 +
    (realImage n 2 ^ 2 + realImage n 3 ^ 2)) -
      realImage n 1 * (realImage n 0 + realImage n 2 + realImage n 3) at hi
  nlinarith

noncomputable def optimalNormal : Idx → ℝ :=
  ![-2 / Real.sqrt 7, 1 / Real.sqrt 7, 1 / Real.sqrt 7, 1 / Real.sqrt 7]

theorem optimal_normal_unit : (∑ i : Idx, optimalNormal i ^ 2) = 1 := by
  have hs : (Real.sqrt (7 : ℝ))^2 = 7 := Real.sq_sqrt (by norm_num)
  simp [optimalNormal, Fin.sum_univ_succ, div_pow, hs]
  norm_num

theorem optimal_normal_error (i : Idx) :
    realImage optimalNormal i ^ 2 = (1 : ℝ)/7 := by
  have hs : (Real.sqrt (7 : ℝ))^2 = 7 := Real.sq_sqrt (by norm_num)
  have hi : realImage optimalNormal i ^ 2 = (1 / Real.sqrt (7 : ℝ))^2 := by
    fin_cases i <;>
      simp [realImage, optimalNormal, Matrix.cons_val_two, Matrix.cons_val_three,
        Matrix.vecHead, Matrix.vecTail] <;> ring_nf <;> norm_num [inv_pow, hs]
  rw [hi, div_pow, hs]
  norm_num

theorem small_spectral_root :
    (4 - 2*Real.sqrt (3 : ℝ))^2 - 8*(4 - 2*Real.sqrt (3 : ℝ)) + 4 = 0 := by
  have hs : (Real.sqrt (3 : ℝ))^2 = 3 := Real.sq_sqrt (by norm_num)
  nlinarith

theorem large_spectral_root :
    (4 + 2*Real.sqrt (3 : ℝ))^2 - 8*(4 + 2*Real.sqrt (3 : ℝ)) + 4 = 0 := by
  have hs : (Real.sqrt (3 : ℝ))^2 = 3 := Real.sq_sqrt (by norm_num)
  nlinarith

theorem spectral_order :
    0 < 4 - 2*Real.sqrt (3 : ℝ) ∧
    4 - 2*Real.sqrt (3 : ℝ) < 1 ∧
    1 < 4 + 2*Real.sqrt (3 : ℝ) := by
  have hs : (Real.sqrt (3 : ℝ))^2 = 3 := Real.sq_sqrt (by norm_num)
  have hp := Real.sqrt_nonneg (3 : ℝ)
  constructor
  · nlinarith
  constructor <;> nlinarith

#print axioms incidence_gram
#print axioms actual_cycle_incidence
#print axioms every_lab_degree_two
#print axioms gram_inverse_left
#print axioms gram_inverse_right
#print axioms normal_numerator_norm
#print axioms normal_numerator_image
#print axioms cut_sizes
#print axioms crossing_defect
#print axioms realImage_is_incidence
#print axioms inverse_norm_identity
#print axioms quadratic_box_bound
#print axioms uniform_error_lower_bound
#print axioms optimal_normal_unit
#print axioms optimal_normal_error
#print axioms small_spectral_root
#print axioms large_spectral_root
#print axioms spectral_order

end NearCut.CycleCertificate
