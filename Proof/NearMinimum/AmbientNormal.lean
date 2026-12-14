import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Topology.MetricSpace.HausdorffDistance

/-!
# Orthogonal normals for low-dimensional ambient competitors

The competitor subspace need not lie inside the resource span. Restricting
its orthogonal projection to that span and applying rank-nullity supplies a
nonzero orthogonal vector, which can then be normalized.
-/

namespace NearCut.AmbientNormal

noncomputable section
open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A larger finite-dimensional resource span contains a unit normal to
any smaller finite-dimensional ambient subspace. No containment between
the two subspaces is assumed. -/
theorem exists_unit_normal
    (U W : Submodule ℝ E) [FiniteDimensional ℝ U] [FiniteDimensional ℝ W]
    (hdim : Module.finrank ℝ W < Module.finrank ℝ U) :
    ∃ n : E, n ∈ U ∧ n ∈ Wᗮ ∧ ‖n‖ = 1 := by
  let f : U →ₗ[ℝ] W :=
    W.orthogonalProjectionOnto.toLinearMap.comp U.subtype
  have hk : LinearMap.ker f ≠ ⊥ :=
    LinearMap.ker_ne_bot_of_finrank_lt hdim
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hk
  have horth : (x : E) ∈ Wᗮ := by
    apply (Submodule.orthogonalProjectionOnto_eq_zero_iff).mp
    exact hx
  have hxE : (x : E) ≠ 0 := by
    intro h
    apply hx0
    exact Subtype.ext h
  refine ⟨‖(x : E)‖⁻¹ • (x : E), ?_, ?_, ?_⟩
  · exact U.smul_mem _ x.property
  · exact Wᗮ.smul_mem _ horth
  · simp [norm_smul, norm_inv, hxE]

/-- In particular, four independent resource vectors have a unit normal
to every ambient competitor of dimension at most three. -/
theorem exists_unit_normal_of_four_independent
    (v : Fin 4 → E) (hv : LinearIndependent ℝ v)
    (W : Submodule ℝ E) [FiniteDimensional ℝ W]
    (hdim : Module.finrank ℝ W ≤ 3) :
    ∃ n : E, n ∈ Submodule.span ℝ (Set.range v) ∧ n ∈ Wᗮ ∧ ‖n‖ = 1 := by
  let U := Submodule.span ℝ (Set.range v)
  let _ : FiniteDimensional ℝ U :=
    Module.Finite.span_of_finite ℝ (Set.finite_range v)
  have hu : Module.finrank ℝ U = 4 := by
    exact finrank_span_eq_card hv
  apply exists_unit_normal U W
  omega

/-- A unit vector orthogonal to a subspace controls the actual distance
to that subspace, even when the ambient space is infinite dimensional. -/
theorem abs_inner_le_distance
    (W : Submodule ℝ E) {n : E} (hn : ‖n‖ = 1) (horth : n ∈ Wᗮ) (v : E) :
    |⟪n, v⟫_ℝ| ≤ Metric.infDist v (W : Set E) := by
  apply (Metric.le_infDist ⟨0, W.zero_mem⟩).mpr
  intro w hw
  have ho : ⟪n, w⟫_ℝ = 0 := W.inner_left_of_mem_orthogonal hw horth
  have hb := abs_real_inner_le_norm n (v - w)
  simpa [inner_sub_right, ho, hn, dist_eq_norm] using hb

/-- The distance to the hyperplane orthogonal to a unit vector is the
absolute inner product with that vector. -/
theorem distance_to_unit_normal_hyperplane {n : E} (hn : ‖n‖ = 1) (v : E) :
    Metric.infDist v ((ℝ ∙ n)ᗮ : Set E) = |⟪n, v⟫_ℝ| := by
  apply le_antisymm
  · let w := v - ⟪n, v⟫_ℝ • n
    have hw : w ∈ (ℝ ∙ n)ᗮ := by
      apply Submodule.mem_orthogonal_singleton_iff_inner_right.mpr
      simp [w, inner_sub_right, inner_smul_right, hn]
    calc
      Metric.infDist v ((ℝ ∙ n)ᗮ : Set E) ≤ dist v w :=
        Metric.infDist_le_dist_of_mem hw
      _ = |⟪n, v⟫_ℝ| := by
        simp [w, norm_smul, hn, Real.norm_eq_abs]
  · apply (Metric.le_infDist ⟨0, Submodule.zero_mem _⟩).mpr
    intro w hw
    have ho : ⟪n, w⟫_ℝ = 0 :=
      Submodule.mem_orthogonal_singleton_iff_inner_right.mp hw
    have hb := abs_real_inner_le_norm n (v - w)
    simpa [inner_sub_right, ho, hn, dist_eq_norm] using hb

end
end NearCut.AmbientNormal
