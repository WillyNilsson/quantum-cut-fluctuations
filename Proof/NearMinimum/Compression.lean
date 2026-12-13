import NearMinimum.Valuation
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Analysis.Normed.Module.Basic

namespace NearMinimum
open Finset Submodule
noncomputable section

variable {α E : Type*} [Fintype α] [DecidableEq α] [PartialOrder α]
  [NormedAddCommGroup E] [NormedSpace ℝ E]

def generator (v : Finset α → E) : Option α → E
  | none => v ∅
  | some a => increment v a

def fluctuationSpace (v : Finset α → E) : Submodule ℝ E :=
  Submodule.span ℝ (Set.range (generator v))

theorem fluctuationSpace_dimension (v : Finset α → E) :
    Module.finrank ℝ (fluctuationSpace v) ≤ Fintype.card α + 1 := by
  change Module.finrank ℝ (Submodule.span ℝ (Set.range (generator v))) ≤ _
  have h := finrank_range_le_card (R := ℝ) (generator v)
  rw [Fintype.card_option] at h
  exact h

theorem fluctuationSpace_finite (v : Finset α → E) :
    Module.Finite ℝ (fluctuationSpace v) := by
  exact Module.Finite.span_of_finite ℝ (Set.finite_range (generator v))

theorem reconstruction_mem (v : Finset α → E) (s : Finset α) :
    reconstruction v s ∈ fluctuationSpace v := by
  unfold reconstruction
  apply Submodule.add_mem
  · exact Submodule.subset_span ⟨none,rfl⟩
  · apply Submodule.sum_mem
    intro a ha
    exact Submodule.subset_span ⟨some a,rfl⟩

/-- A single explicitly generated subspace works simultaneously for every
lower set. Its dimension is controlled by the poset, not the number of cuts. -/
theorem simultaneous_compression (v : Finset α → E) (η : ℝ)
    (hη : 0 ≤ η)
    (hmod : ∀ s t : Finset α, Lower s → Lower t →
      ‖v s + v t - v (s ∩ t) - v (s ∪ t)‖ ≤ η) :
    Module.Finite ℝ (fluctuationSpace v) ∧
    Module.finrank ℝ (fluctuationSpace v) ≤ Fintype.card α + 1 ∧
    ∀ s : Finset α, Lower s → ∃ w ∈ fluctuationSpace v,
      ‖v s - w‖ ≤ ((s.card - 1 : ℕ) : ℝ) * η := by
  refine ⟨fluctuationSpace_finite v, fluctuationSpace_dimension v, ?_⟩
  intro s hs
  exact ⟨reconstruction v s, reconstruction_mem v s,
    reconstruction_error v η hη hmod s hs⟩

end
end NearMinimum
