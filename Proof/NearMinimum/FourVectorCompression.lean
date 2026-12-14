import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Topology.MetricSpace.HausdorffDistance
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Module
import Mathlib.Tactic.NormNum

/-!
# A common three-dimensional space for four vectors

The explicit signed quarter-defect correction applies in any real normed
space. Its span is finite dimensional of dimension at most three, and the
distance to this same span is bounded uniformly by one quarter of the defect.
-/

namespace NearCut.FourVectorCompression

noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def defect (v : Fin 4 → E) : E := v 0 - v 1 - v 2 + v 3

def sign : Fin 4 → ℝ := ![1, -1, -1, 1]

def corrected (v : Fin 4 → E) (i : Fin 4) : E :=
  v i - (sign i / 4) • defect v

def commonSpace (v : Fin 4 → E) : Submodule ℝ E :=
  Submodule.span ℝ (Set.range fun i : Fin 3 => corrected v i.castSucc)

theorem corrected_relation (v : Fin 4 → E) :
    corrected v 0 - corrected v 1 - corrected v 2 + corrected v 3 = 0 := by
  simp [corrected, sign, defect]
  module

theorem commonSpace_finite (v : Fin 4 → E) :
    Module.Finite ℝ (commonSpace v) :=
  Module.Finite.span_of_finite ℝ (Set.finite_range _)

theorem commonSpace_dimension (v : Fin 4 → E) :
    Module.finrank ℝ (commonSpace v) ≤ 3 := by
  have h := finrank_range_le_card (R := ℝ) (fun i : Fin 3 => corrected v i.castSucc)
  exact h

theorem corrected_mem (v : Fin 4 → E) (i : Fin 4) :
    corrected v i ∈ commonSpace v := by
  have h0 : corrected v 0 ∈ commonSpace v :=
    Submodule.subset_span ⟨(0 : Fin 3), rfl⟩
  have h1 : corrected v 1 ∈ commonSpace v :=
    Submodule.subset_span ⟨(1 : Fin 3), rfl⟩
  have h2 : corrected v 2 ∈ commonSpace v :=
    Submodule.subset_span ⟨(2 : Fin 3), rfl⟩
  fin_cases i
  · exact h0
  · exact h1
  · exact h2
  · have heq : corrected v 3 = -corrected v 0 + corrected v 1 + corrected v 2 := by
      simp [corrected, sign, defect]
      module
    change corrected v 3 ∈ commonSpace v
    rw [heq]
    exact (commonSpace v).add_mem ((commonSpace v).add_mem
      ((commonSpace v).neg_mem h0) h1) h2

theorem corrected_error (v : Fin 4 → E) (i : Fin 4) :
    ‖v i - corrected v i‖ = ‖defect v‖ / 4 := by
  rw [corrected, sub_sub_cancel, norm_smul]
  fin_cases i <;> norm_num [sign, Real.norm_eq_abs, div_eq_mul_inv, mul_comm]

theorem commonSpace_distance (v : Fin 4 → E) (i : Fin 4) :
    Metric.infDist (v i) (commonSpace v : Set E) ≤ ‖defect v‖ / 4 := by
  calc
    Metric.infDist (v i) (commonSpace v : Set E)
        ≤ dist (v i) (corrected v i) :=
      Metric.infDist_le_dist_of_mem (corrected_mem v i)
    _ = ‖defect v‖ / 4 := by rw [dist_eq_norm, corrected_error]

/-- The quarter-defect construction produces a single actual subspace,
not merely a separate approximating vector for each cut. -/
theorem simultaneous_compression (v : Fin 4 → E) :
    ∃ W : Submodule ℝ E, Module.Finite ℝ W ∧ Module.finrank ℝ W ≤ 3 ∧
      ∀ i : Fin 4, Metric.infDist (v i) (W : Set E) ≤ ‖defect v‖ / 4 :=
  ⟨commonSpace v, commonSpace_finite v, commonSpace_dimension v,
    commonSpace_distance v⟩

end
end NearCut.FourVectorCompression
