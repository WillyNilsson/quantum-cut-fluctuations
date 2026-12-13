import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

/-!
# Exact covariance certificate for the six-helper lower example

The nine cut labels and nine directed resource labels are `Fin 3 × Fin 3`.
Each directed resource is realized in the manuscript by three independent
partially entangled pairs. `gram` is the integer/rational covariance factor,
before multiplying by the common one-pair information variance.

The source certifies the incidence Gram matrix, its full eigenvector matrix,
and an explicit two-sided inverse for that eigenvector matrix. The quantum
state realization and the optimal low-rank spectral consequence are written
arguments; they are not hypotheses or conclusions of this finite certificate.
-/

namespace NearCut.CovarianceWitness

open Matrix

abbrev Idx := Fin 3 × Fin 3

def equalBit (a b : Fin 3) : ℚ := if a = b then 1 else 0

def middle : Matrix Idx Idx ℚ := fun x y =>
  1 - equalBit x.1 y.1 - equalBit x.2 y.2
    + 2 * equalBit x.1 y.1 * equalBit x.2 y.2

def toBob : Matrix Idx Idx ℚ := fun x y => equalBit x.1 y.1

def fromAlice : Matrix Idx Idx ℚ := fun x y => equalBit x.2 y.2

def gram : Matrix Idx Idx ℚ :=
  middle * middle.transpose + toBob * toBob.transpose
    + fromAlice * fromAlice.transpose

def rowSame : Matrix Idx Idx ℚ := fun x y => equalBit x.1 y.1
def colSame : Matrix Idx Idx ℚ := fun x y => equalBit x.2 y.2
def ones : Matrix Idx Idx ℚ := fun _ _ => 1

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
theorem gram_formula : gram = 4 • (1 : Matrix Idx Idx ℚ)
    + 2 • rowSame + 2 • colSame + 3 • ones := by
  decide +kernel

def oneDim : Matrix (Fin 3) (Fin 3) ℚ :=
  !![1, 1, 1; 1, -1, 1; 1, 0, -2]

def eigenvectors : Matrix Idx Idx ℚ := fun pos mode =>
  oneDim pos.1 mode.1 * oneDim pos.2 mode.2

def normSq : Fin 3 → ℚ := ![3, 2, 6]

def inverseEigenvectors : Matrix Idx Idx ℚ := fun mode pos =>
  eigenvectors pos mode / (normSq mode.1 * normSq mode.2)

def eigenvalue (mode : Idx) : ℚ :=
  if mode.1 = 0 ∧ mode.2 = 0 then 43
  else if mode.1 = 0 ∨ mode.2 = 0 then 10 else 4

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
theorem eigenvectors_left_inverse :
    inverseEigenvectors * eigenvectors = 1 := by
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
theorem eigenvectors_right_inverse :
    eigenvectors * inverseEigenvectors = 1 := by
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
theorem complete_diagonalization :
    gram * eigenvectors = eigenvectors * Matrix.diagonal eigenvalue := by
  decide +kernel

/-- Every column is an actual eigenvector, not just a characteristic-polynomial root. -/
theorem eigenvector_equation (mode : Idx) :
    gram *ᵥ (fun pos => eigenvectors pos mode) =
      eigenvalue mode • (fun pos => eigenvectors pos mode) := by
  funext pos
  have h := congrFun (congrFun complete_diagonalization pos) mode
  rw [Matrix.mul_diagonal] at h
  simpa only [Matrix.mulVec, dotProduct, Matrix.mul_apply, Pi.smul_apply,
    smul_eq_mul, mul_comm] using h

/-- Coefficients in the explicit eigenbasis are uniquely recovered. -/
theorem eigenbasis_recovers (c : Idx → ℚ) :
    inverseEigenvectors *ᵥ (eigenvectors *ᵥ c) = c := by
  rw [Matrix.mulVec_mulVec, eigenvectors_left_inverse, Matrix.one_mulVec]

theorem eigenbasis_injective : Function.Injective eigenvectors.mulVec := by
  intro c d h
  have h' := congrArg inverseEigenvectors.mulVec h
  simpa only [eigenbasis_recovers] using h'

theorem interaction_eigenvalue (a b : Fin 3) (ha : a ≠ 0) (hb : b ≠ 0) :
    eigenvalue (a, b) = 4 := by
  simp [eigenvalue, ha, hb]

/-- The four coefficient positions with neither coordinate zero span the
interaction eigenspace. The preceding injectivity theorem guarantees that
these four independently chosen coefficients give independent vectors. -/
theorem interaction_superposition (c : Idx → ℚ)
    (hc : ∀ i, i.1 = 0 ∨ i.2 = 0 → c i = 0) :
    gram *ᵥ (eigenvectors *ᵥ c) = (4 : ℚ) • (eigenvectors *ᵥ c) := by
  have hd : (Matrix.diagonal eigenvalue) *ᵥ c = (4 : ℚ) • c := by
    funext i
    by_cases h : i.1 = 0 ∨ i.2 = 0
    · simp [Matrix.mulVec_diagonal, hc i h]
    · simp only [not_or] at h
      simp [Matrix.mulVec_diagonal, eigenvalue, h.1, h.2]
  calc
    gram *ᵥ (eigenvectors *ᵥ c) = (gram * eigenvectors) *ᵥ c :=
      Matrix.mulVec_mulVec c gram eigenvectors
    _ = (eigenvectors * Matrix.diagonal eigenvalue) *ᵥ c := by
      rw [complete_diagonalization]
    _ = eigenvectors *ᵥ ((Matrix.diagonal eigenvalue) *ᵥ c) :=
      (Matrix.mulVec_mulVec c eigenvectors (Matrix.diagonal eigenvalue)).symm
    _ = (4 : ℚ) • (eigenvectors *ᵥ c) := by rw [hd, Matrix.mulVec_smul]

theorem eigenvalue_four_count :
    ((Finset.univ : Finset Idx).filter fun i => eigenvalue i = 4).card = 4 := by
  decide

theorem eigenvalue_ten_count :
    ((Finset.univ : Finset Idx).filter fun i => eigenvalue i = 10).card = 4 := by
  decide

theorem eigenvalue_forty_three_count :
    ((Finset.univ : Finset Idx).filter fun i => eigenvalue i = 43).card = 1 := by
  decide

theorem positive_eigenvalues (i : Idx) : 0 < eigenvalue i := by
  unfold eigenvalue
  split_ifs <;> norm_num

/-- Enumerate every mode once in descending eigenvalue order. -/
def descendingMode : Fin 9 → Idx :=
  ![(0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (1, 1), (1, 2), (2, 1), (2, 2)]

theorem descendingMode_bijective : Function.Bijective descendingMode := by decide

theorem descending_eigenvalues : Antitone (eigenvalue ∘ descendingMode) := by decide

/-- Sum the actual spectral tail after the first seven of the nine modes,
with the conventional normalization by the number of cuts. -/
theorem seven_direction_tail :
    (∑ i : Fin 9, if 7 ≤ i.val then eigenvalue (descendingMode i) else 0) / 9
      = 8 / 9 := by decide +kernel

#print axioms gram_formula
#print axioms eigenvectors_left_inverse
#print axioms eigenvectors_right_inverse
#print axioms complete_diagonalization
#print axioms eigenvector_equation
#print axioms eigenbasis_recovers
#print axioms eigenbasis_injective
#print axioms interaction_eigenvalue
#print axioms interaction_superposition
#print axioms eigenvalue_four_count
#print axioms eigenvalue_ten_count
#print axioms eigenvalue_forty_three_count
#print axioms positive_eigenvalues
#print axioms descendingMode_bijective
#print axioms descending_eigenvalues
#print axioms seven_direction_tail

end NearCut.CovarianceWitness
