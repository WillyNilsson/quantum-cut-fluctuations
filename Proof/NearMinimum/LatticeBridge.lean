import NearMinimum.MembershipClasses

namespace NearMinimum
open Finset Submodule
noncomputable section
namespace CutFamily
variable {α : Type*} [Fintype α] [DecidableEq α] (L : CutFamily α)

theorem idealOf_cutOf (J : Finset L.Class) (hJ : Lower J) :
    L.idealOf (L.cutOf J) = J := by
  ext p
  obtain ⟨x, hx, hp⟩ := L.class_representative p
  have he : L.classOf x hx = p := Subtype.ext hp
  rw [L.mem_idealOf, ← hp, L.mem_pattern]
  rw [L.mem_cutOf_active J x hx, he]
  exact and_iff_right (L.cutOf_mem J hJ)

theorem cutOf_inter (J K : Finset L.Class) :
    L.cutOf (J ∩ K) = L.cutOf J ∩ L.cutOf K := by
  ext x
  by_cases hx : x ∈ L.active
  · rw [mem_inter, L.mem_cutOf_active J x hx, L.mem_cutOf_active K x hx,
      L.mem_cutOf_active (J ∩ K) x hx, mem_inter]
  · simp [cutOf, hx]

theorem cutOf_union (J K : Finset L.Class) :
    L.cutOf (J ∪ K) = L.cutOf J ∪ L.cutOf K := by
  ext x
  by_cases hx : x ∈ L.active
  · rw [mem_union, L.mem_cutOf_active J x hx, L.mem_cutOf_active K x hx,
      L.mem_cutOf_active (J ∪ K) x hx, mem_union]
  · simp [cutOf, hx]

theorem cutOf_empty : L.cutOf ∅ = L.core := by
  ext x
  simp [cutOf]

theorem idealOf_inter {s t : Finset α} (hs : s ∈ L.carrier) (ht : t ∈ L.carrier) :
    L.idealOf (s ∩ t) = L.idealOf s ∩ L.idealOf t := by
  ext p
  obtain ⟨x, hx, hp⟩ := L.class_representative p
  simp only [mem_inter, L.mem_idealOf, ← hp, L.mem_pattern, hs, ht,
    L.inter_mem s hs t ht, true_and]

theorem idealOf_union {s t : Finset α} (hs : s ∈ L.carrier) (ht : t ∈ L.carrier) :
    L.idealOf (s ∪ t) = L.idealOf s ∪ L.idealOf t := by
  ext p
  obtain ⟨x, hx, hp⟩ := L.class_representative p
  simp only [mem_union, L.mem_idealOf, ← hp, L.mem_pattern, hs, ht,
    L.union_mem s hs t ht, true_and]

theorem idealOf_subset_iff {s t : Finset α} (hs : s ∈ L.carrier) (ht : t ∈ L.carrier) :
    L.idealOf s ⊆ L.idealOf t ↔ s ⊆ t := by
  constructor
  · intro h
    apply union_eq_right.mp
    have he := congrArg L.cutOf (union_eq_right.mpr h)
    simpa only [L.cutOf_union, L.cutOf_idealOf hs, L.cutOf_idealOf ht] using he
  · intro h
    apply union_eq_right.mp
    rw [← L.idealOf_union hs ht, union_eq_right.mpr h]

/-- The actual order isomorphism: the fixed core is not a poset element. -/
def idealOrderIso : {s : Finset α // s ∈ L.carrier} ≃o
    {J : Finset L.Class // Lower J} where
  toFun s := ⟨L.idealOf s.val, L.idealOf_lower s.val⟩
  invFun J := ⟨L.cutOf J.val, L.cutOf_mem J.val J.property⟩
  left_inv s := Subtype.ext (L.cutOf_idealOf s.property)
  right_inv J := Subtype.ext (L.idealOf_cutOf J.val J.property)
  map_rel_iff' := by
    intro s t
    exact L.idealOf_subset_iff s.property t.property

end CutFamily
end
end NearMinimum
