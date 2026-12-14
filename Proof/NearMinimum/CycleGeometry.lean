import NearMinimum.AmbientNormal
import NearMinimum.CycleCertificate
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.Dimension.Constructions

/-!
# Exact cycle approximation in arbitrary ambient real Hilbert spaces

The four incidence rows are Euclidean resource vectors. A linear isometric
embedding may place them in any real inner-product space. The competitors
are all finite-dimensional ambient subspaces of dimension at most three,
without a containment assumption. The optimal uniform squared distance is
exactly 1/7.
-/

namespace NearCut.CycleGeometry

noncomputable section
open scoped InnerProductSpace
open CycleCertificate

abbrev Resource := EuclideanSpace ℝ (Fin 4)

def cutVector (i : Fin 4) : Resource :=
  WithLp.toLp 2 (fun j => (incidence i j : ℝ))

theorem inner_cutVector (n : Resource) (i : Fin 4) :
    ⟪n, cutVector i⟫_ℝ = realImage (fun j => n j) i := by
  fin_cases i <;>
    simp [cutVector, PiLp.inner_apply, incidence, realImage, Fin.sum_univ_succ,
      add_assoc]

theorem coordinate_lower_bound (n : Resource) (hn : ‖n‖ = 1) (R : ℝ)
    (hR : ∀ i : Fin 4, ⟪n, cutVector i⟫_ℝ ^ 2 ≤ R) :
    (1 : ℝ) / 7 ≤ R := by
  apply uniform_error_lower_bound (fun j => n j) R
  · rw [← EuclideanSpace.real_norm_sq_eq, hn, one_pow]
  · simpa only [inner_cutVector] using hR

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Normal existence pulled back to resource coordinates. -/
theorem exists_coordinate_unit_normal
    (L : Resource →ₗᵢ[ℝ] E) (W : Submodule ℝ E) [FiniteDimensional ℝ W]
    (hdim : Module.finrank ℝ W ≤ 3) :
    ∃ n : Resource, ‖n‖ = 1 ∧ L n ∈ Wᗮ := by
  let U := LinearMap.range L.toLinearMap
  have hu : Module.finrank ℝ U = 4 := by
    rw [LinearMap.finrank_range_of_inj L.injective]
    exact finrank_euclideanSpace_fin
  have hlt : Module.finrank ℝ W < Module.finrank ℝ U := by omega
  obtain ⟨x, hx, hw, hn⟩ := AmbientNormal.exists_unit_normal U W hlt
  obtain ⟨n, rfl⟩ := hx
  exact ⟨n, by simpa using hn, hw⟩

/-- The finite normal certificate gives a lower bound for actual
distances to every ambient competitor. -/
theorem uniform_distance_lower_bound
    (L : Resource →ₗᵢ[ℝ] E) (W : Submodule ℝ E) [FiniteDimensional ℝ W]
    (hdim : Module.finrank ℝ W ≤ 3) (R : ℝ)
    (hR : ∀ i : Fin 4, Metric.infDist (L (cutVector i)) (W : Set E) ^ 2 ≤ R) :
    (1 : ℝ) / 7 ≤ R := by
  obtain ⟨n, hn, horth⟩ := exists_coordinate_unit_normal L W hdim
  apply coordinate_lower_bound n hn R
  intro i
  have hb : |⟪n, cutVector i⟫_ℝ| ≤ Metric.infDist (L (cutVector i)) (W : Set E) := by
    simpa only [L.inner_map_map] using
      AmbientNormal.abs_inner_le_distance W (by simpa using hn) horth (L (cutVector i))
  have hs : ⟪n, cutVector i⟫_ℝ ^ 2 ≤
      Metric.infDist (L (cutVector i)) (W : Set E) ^ 2 := by
    have h := sq_le_sq₀ (abs_nonneg ⟪n, cutVector i⟫_ℝ)
      (Metric.infDist_nonneg (x := L (cutVector i)) (s := (W : Set E)))
    simpa only [sq_abs] using h.mpr hb
  exact hs.trans (hR i)

def attainingNormal : Resource := WithLp.toLp 2 optimalNormal

theorem attainingNormal_unit : ‖attainingNormal‖ = 1 := by
  have h : ‖attainingNormal‖ ^ 2 = 1 := by
    rw [EuclideanSpace.real_norm_sq_eq]
    exact optimal_normal_unit
  nlinarith [norm_nonneg attainingNormal]

def attainingSpace : Submodule ℝ Resource := (ℝ ∙ attainingNormal)ᗮ

theorem attainingSpace_dimension : Module.finrank ℝ attainingSpace = 3 := by
  have hn : attainingNormal ≠ 0 := by
    intro h
    have := attainingNormal_unit
    rw [h, norm_zero] at this
    norm_num at this
  have h := (ℝ ∙ attainingNormal).finrank_add_finrank_orthogonal
  rw [finrank_span_singleton hn, finrank_euclideanSpace_fin] at h
  change 1 + Module.finrank ℝ attainingSpace = 4 at h
  omega

theorem attainingSpace_distance (i : Fin 4) :
    Metric.infDist (cutVector i) (attainingSpace : Set Resource) ^ 2 = (1 : ℝ) / 7 := by
  rw [attainingSpace, AmbientNormal.distance_to_unit_normal_hyperplane attainingNormal_unit,
    sq_abs, inner_cutVector]
  exact optimal_normal_error i

def embeddedAttainingSpace (L : Resource →ₗᵢ[ℝ] E) : Submodule ℝ E :=
  attainingSpace.map L.toLinearMap

theorem embeddedAttainingSpace_finite (L : Resource →ₗᵢ[ℝ] E) :
    Module.Finite ℝ (embeddedAttainingSpace L) := by
  unfold embeddedAttainingSpace
  infer_instance

theorem embeddedAttainingSpace_dimension (L : Resource →ₗᵢ[ℝ] E) :
    Module.finrank ℝ (embeddedAttainingSpace L) ≤ 3 := by
  have h := Submodule.finrank_map_le L.toLinearMap attainingSpace
  rw [attainingSpace_dimension] at h
  exact h

theorem embeddedAttainingSpace_distance (L : Resource →ₗᵢ[ℝ] E) (i : Fin 4) :
    Metric.infDist (L (cutVector i)) (embeddedAttainingSpace L : Set E) ^ 2 =
      (1 : ℝ) / 7 := by
  rw [embeddedAttainingSpace, Submodule.map_coe]
  change Metric.infDist (L (cutVector i)) (L '' (attainingSpace : Set Resource)) ^ 2 = _
  rw [Metric.infDist_image L.isometry]
  exact attainingSpace_distance i

/-- Uniform squared-error bounds achievable by an actual ambient subspace. -/
def feasibleSquaredErrors (L : Resource →ₗᵢ[ℝ] E) : Set ℝ :=
  {R | ∃ W : Submodule ℝ E, Module.Finite ℝ W ∧ Module.finrank ℝ W ≤ 3 ∧
    ∀ i : Fin 4, Metric.infDist (L (cutVector i)) (W : Set E) ^ 2 ≤ R}

/-- The value 1/7 is achieved, and no ambient competitor can do better. -/
theorem minimax_isLeast (L : Resource →ₗᵢ[ℝ] E) :
    IsLeast (feasibleSquaredErrors L) ((1 : ℝ) / 7) := by
  constructor
  · refine ⟨embeddedAttainingSpace L, embeddedAttainingSpace_finite L,
      embeddedAttainingSpace_dimension L, ?_⟩
    intro i
    exact (embeddedAttainingSpace_distance L i).le
  · intro R hR
    obtain ⟨W, hfinite, hdim, hbound⟩ := hR
    let _ : Module.Finite ℝ W := hfinite
    exact uniform_distance_lower_bound L W hdim R hbound

/-- The exact infimum over uniform squared-error bounds for all ambient
real subspaces of dimension at most three. -/
theorem minimax_value (L : Resource →ₗᵢ[ℝ] E) :
    sInf (feasibleSquaredErrors L) = (1 : ℝ) / 7 :=
  (minimax_isLeast L).csInf_eq

/-- Scalar resource amplitudes multiply every squared distance by the
square of the amplitude, including the zero-amplitude endpoint. -/
theorem scaled_attaining_distance
    (L : Resource →ₗᵢ[ℝ] E) (a : ℝ) (i : Fin 4) :
    Metric.infDist (a • L (cutVector i)) (embeddedAttainingSpace L : Set E) ^ 2 =
      a ^ 2 / 7 := by
  rw [← L.map_smul, embeddedAttainingSpace, Submodule.map_coe]
  change Metric.infDist (L (a • cutVector i)) (L '' (attainingSpace : Set Resource)) ^ 2 = _
  rw [Metric.infDist_image L.isometry, attainingSpace,
    AmbientNormal.distance_to_unit_normal_hyperplane attainingNormal_unit,
    sq_abs, inner_smul_right, mul_pow, inner_cutVector]
  have h : realImage (fun j => attainingNormal j) i ^ 2 = (1 : ℝ) / 7 :=
    optimal_normal_error i
  rw [h]
  ring

theorem scaled_uniform_distance_lower_bound
    (L : Resource →ₗᵢ[ℝ] E) (a : ℝ)
    (W : Submodule ℝ E) [FiniteDimensional ℝ W]
    (hdim : Module.finrank ℝ W ≤ 3) (R : ℝ)
    (hR : ∀ i : Fin 4, Metric.infDist (a • L (cutVector i)) (W : Set E) ^ 2 ≤ R) :
    a ^ 2 / 7 ≤ R := by
  by_cases ha : a = 0
  · have h0 := hR 0
    simpa [ha, Metric.infDist_zero_of_mem W.zero_mem] using h0
  have ha2 : 0 < a ^ 2 := sq_pos_of_ne_zero ha
  obtain ⟨n, hn, horth⟩ := exists_coordinate_unit_normal L W hdim
  have hcoord : (1 : ℝ) / 7 ≤ R / a ^ 2 := by
    apply coordinate_lower_bound n hn (R / a ^ 2)
    intro i
    apply (le_div_iff₀ ha2).mpr
    have hb : |a * ⟪n, cutVector i⟫_ℝ| ≤
        Metric.infDist (a • L (cutVector i)) (W : Set E) := by
      simpa only [inner_smul_right, L.inner_map_map] using
        AmbientNormal.abs_inner_le_distance W (by simpa using hn) horth
          (a • L (cutVector i))
    have hs : (a * ⟪n, cutVector i⟫_ℝ) ^ 2 ≤
        Metric.infDist (a • L (cutVector i)) (W : Set E) ^ 2 := by
      have h := sq_le_sq₀ (abs_nonneg (a * ⟪n, cutVector i⟫_ℝ))
        (Metric.infDist_nonneg (x := a • L (cutVector i)) (s := (W : Set E)))
      simpa only [sq_abs] using h.mpr hb
    simpa only [mul_pow, mul_comm] using hs.trans (hR i)
  have h := (le_div_iff₀ ha2).mp hcoord
  nlinarith

def scaledFeasibleSquaredErrors (L : Resource →ₗᵢ[ℝ] E) (a : ℝ) : Set ℝ :=
  {R | ∃ W : Submodule ℝ E, Module.Finite ℝ W ∧ Module.finrank ℝ W ≤ 3 ∧
    ∀ i : Fin 4, Metric.infDist (a • L (cutVector i)) (W : Set E) ^ 2 ≤ R}

theorem scaled_minimax_isLeast (L : Resource →ₗᵢ[ℝ] E) (a : ℝ) :
    IsLeast (scaledFeasibleSquaredErrors L a) (a ^ 2 / 7) := by
  constructor
  · refine ⟨embeddedAttainingSpace L, embeddedAttainingSpace_finite L,
      embeddedAttainingSpace_dimension L, ?_⟩
    intro i
    exact (scaled_attaining_distance L a i).le
  · intro R hR
    obtain ⟨W, hfinite, hdim, hbound⟩ := hR
    let _ : Module.Finite ℝ W := hfinite
    exact scaled_uniform_distance_lower_bound L a W hdim R hbound

theorem scaled_minimax_value (L : Resource →ₗᵢ[ℝ] E) (a : ℝ) :
    sInf (scaledFeasibleSquaredErrors L a) = a ^ 2 / 7 :=
  (scaled_minimax_isLeast L a).csInf_eq

/-- With pair variance V, the optimum over all ambient real subspaces of
dimension at most three is exactly V/7, including V = 0. -/
theorem variance_minimax_value
    (L : Resource →ₗᵢ[ℝ] E) (V : ℝ) (hV : 0 ≤ V) :
    sInf (scaledFeasibleSquaredErrors L (Real.sqrt V)) = V / 7 := by
  rw [scaled_minimax_value, Real.sq_sqrt hV]

/-- The literal maximum of the four squared point-to-subspace distances. -/
def maximumSquaredDistance (v : Fin 4 → E) (W : Submodule ℝ E) : ℝ :=
  max (max (Metric.infDist (v 0) (W : Set E) ^ 2)
           (Metric.infDist (v 1) (W : Set E) ^ 2))
      (max (Metric.infDist (v 2) (W : Set E) ^ 2)
           (Metric.infDist (v 3) (W : Set E) ^ 2))

theorem maximumSquaredDistance_le_iff
    (v : Fin 4 → E) (W : Submodule ℝ E) (R : ℝ) :
    maximumSquaredDistance v W ≤ R ↔
      ∀ i : Fin 4, Metric.infDist (v i) (W : Set E) ^ 2 ≤ R := by
  unfold maximumSquaredDistance
  simp only [max_le_iff]
  constructor
  · rintro ⟨⟨h0, h1⟩, ⟨h2, h3⟩⟩ i
    fin_cases i
    · exact h0
    · exact h1
    · exact h2
    · exact h3
  · intro h
    exact ⟨⟨h 0, h 1⟩, ⟨h 2, h 3⟩⟩

/-- The attainable values of the literal maximum error, rather than only
upper bounds on it. -/
def attainedSquaredErrors (L : Resource →ₗᵢ[ℝ] E) (a : ℝ) : Set ℝ :=
  {R | ∃ W : Submodule ℝ E, Module.Finite ℝ W ∧ Module.finrank ℝ W ≤ 3 ∧
    maximumSquaredDistance (fun i => a • L (cutVector i)) W = R}

theorem exact_minimax_isLeast (L : Resource →ₗᵢ[ℝ] E) (a : ℝ) :
    IsLeast (attainedSquaredErrors L a) (a ^ 2 / 7) := by
  constructor
  · refine ⟨embeddedAttainingSpace L, embeddedAttainingSpace_finite L,
      embeddedAttainingSpace_dimension L, ?_⟩
    simp only [maximumSquaredDistance, scaled_attaining_distance, max_self]
  · rintro R ⟨W, hfinite, hdim, hR⟩
    let _ : Module.Finite ℝ W := hfinite
    apply scaled_uniform_distance_lower_bound L a W hdim R
    exact (maximumSquaredDistance_le_iff _ W R).mp hR.le

/-- The paper's infimum of maximum squared distances, with arbitrary
ambient real subspaces and arbitrary nonnegative resource variance. -/
theorem exact_variance_minimax
    (L : Resource →ₗᵢ[ℝ] E) (V : ℝ) (hV : 0 ≤ V) :
    sInf (attainedSquaredErrors L (Real.sqrt V)) = V / 7 := by
  have h := (exact_minimax_isLeast L (Real.sqrt V)).csInf_eq
  simpa only [Real.sq_sqrt hV] using h

end
end NearCut.CycleGeometry
