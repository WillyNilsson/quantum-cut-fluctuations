import NearMinimum.Closure
import NearMinimum.Compression

/-! An explicit membership-class ideal representation of a nonempty finite
family of sets closed under binary union and intersection.  The family need not
contain the empty or universal set.  Its common intersection is kept as a base,
and only variable membership classes become poset elements. -/

namespace NearMinimum
open Finset Submodule
noncomputable section

structure CutFamily (α : Type*) [Fintype α] [DecidableEq α] where
  carrier : Finset (Finset α)
  nonempty : carrier.Nonempty
  union_mem : ∀ s ∈ carrier, ∀ t ∈ carrier, s ∪ t ∈ carrier
  inter_mem : ∀ s ∈ carrier, ∀ t ∈ carrier, s ∩ t ∈ carrier

namespace CutFamily

variable {α : Type*} [Fintype α] [DecidableEq α] (L : CutFamily α)

def core : Finset α := meetFamily L.carrier id
def envelope : Finset α := L.carrier.biUnion id
def active : Finset α := L.envelope \ L.core
def pattern (x : α) : Finset (Finset α) := L.carrier.filter (fun s => x ∈ s)
def patterns : Finset (Finset (Finset α)) := L.active.image L.pattern
abbrev Class := OrderDual {p : Finset (Finset α) // p ∈ L.patterns}

def classOf (x : α) (hx : x ∈ L.active) : L.Class :=
  ⟨L.pattern x, mem_image.mpr ⟨x, hx, rfl⟩⟩

def idealOf (s : Finset α) : Finset L.Class :=
  univ.filter (fun p => s ∈ p.val)

def cutOf (J : Finset L.Class) : Finset α :=
  L.core ∪ L.active.filter (fun x => ∃ p ∈ J, L.pattern x = p.val)

@[simp] theorem mem_core (x : α) : x ∈ L.core ↔ ∀ s ∈ L.carrier, x ∈ s := by
  simp [core]

@[simp] theorem mem_pattern (x : α) (s : Finset α) :
    s ∈ L.pattern x ↔ s ∈ L.carrier ∧ x ∈ s := by
  simp [pattern]

@[simp] theorem mem_idealOf (s : Finset α) (p : L.Class) :
    p ∈ L.idealOf s ↔ s ∈ p.val := by
  simp [idealOf]

theorem class_representative (p : L.Class) :
    ∃ x ∈ L.active, L.pattern x = p.val := by
  exact mem_image.mp p.property

theorem class_nonempty (p : L.Class) : p.val.Nonempty := by
  obtain ⟨x, hx, hp⟩ := L.class_representative p
  have he : x ∈ L.envelope := (mem_sdiff.mp hx).1
  obtain ⟨s, hs, hxs⟩ := mem_biUnion.mp he
  exact ⟨s, hp ▸ (L.mem_pattern x s).mpr ⟨hs, hxs⟩⟩

theorem class_subset (p : L.Class) : p.val ⊆ L.carrier := by
  obtain ⟨x, hx, hp⟩ := L.class_representative p
  rw [← hp]
  exact filter_subset _ _

theorem classes_card_le : Fintype.card L.Class ≤ Fintype.card α := by
  change Fintype.card {p : Finset (Finset α) // p ∈ L.patterns} ≤ _
  rw [Fintype.card_coe]
  exact le_trans (card_image_le) (card_le_univ _)

theorem idealOf_lower (s : Finset α) : Lower (L.idealOf s) := by
  intro p hp q hqp
  apply (L.mem_idealOf s q).mpr
  exact hqp ((L.mem_idealOf s p).mp hp)

theorem core_subset {s : Finset α} (hs : s ∈ L.carrier) : L.core ⊆ s := by
  intro x hx
  exact (L.mem_core x).mp hx s hs

theorem member_subset_envelope {s : Finset α} (hs : s ∈ L.carrier) :
    s ⊆ L.envelope := by
  intro x hx
  exact mem_biUnion.mpr ⟨s, hs, hx⟩

theorem mem_cutOf_active (J : Finset L.Class) (x : α) (hx : x ∈ L.active) :
    x ∈ L.cutOf J ↔ L.classOf x hx ∈ J := by
  have hn : x ∉ L.core := (mem_sdiff.mp hx).2
  constructor
  · intro hm
    rcases mem_union.mp hm with hm | hm
    · exact False.elim (hn hm)
    · obtain ⟨p, hp, heq⟩ := (mem_filter.mp hm).2
      have he : L.classOf x hx = p := Subtype.ext heq
      exact he ▸ hp
  · intro hm
    exact mem_union_right _ (mem_filter.mpr ⟨hx, L.classOf x hx, hm, rfl⟩)

theorem cutOf_idealOf {s : Finset α} (hs : s ∈ L.carrier) :
    L.cutOf (L.idealOf s) = s := by
  ext x
  constructor
  · intro hx
    rcases mem_union.mp hx with hx | hx
    · exact L.core_subset hs hx
    · obtain ⟨p, hp, heq⟩ := (mem_filter.mp hx).2
      have hsp := (L.mem_idealOf s p).mp hp
      rw [← heq] at hsp
      exact ((L.mem_pattern x s).mp hsp).2
  · intro hx
    by_cases hc : x ∈ L.core
    · exact mem_union_left _ hc
    · have ha : x ∈ L.active := mem_sdiff.mpr ⟨L.member_subset_envelope hs hx, hc⟩
      apply (L.mem_cutOf_active _ x ha).mpr
      apply (L.mem_idealOf s _).mpr
      exact (L.mem_pattern x s).mpr ⟨hs, hx⟩

theorem meet_mem {ι : Type*} [DecidableEq ι] (I : Finset ι)
    (hI : I.Nonempty) (g : ι → Finset α) (hg : ∀ i ∈ I, g i ∈ L.carrier) :
    meetFamily I g ∈ L.carrier := by
  induction I using Finset.induction_on with
  | empty => exact False.elim (not_nonempty_empty hI)
  | @insert i I hi ih =>
    by_cases h : I.Nonempty
    · rw [meetFamily_insert]
      exact L.inter_mem _ (hg i (mem_insert_self _ _)) _
        (ih h (fun j hj => hg j (mem_insert_of_mem hj)))
    · have he : I = ∅ := not_nonempty_iff_eq_empty.mp h
      subst I
      simpa using hg i (mem_insert_self _ _)

theorem core_mem : L.core ∈ L.carrier := by
  exact L.meet_mem L.carrier L.nonempty id (fun s hs => hs)

def principalCut (p : L.Class) : Finset α := meetFamily p.val id

theorem principalCut_mem (p : L.Class) : L.principalCut p ∈ L.carrier := by
  exact L.meet_mem p.val (L.class_nonempty p) id (fun s hs => L.class_subset p hs)

theorem principalCut_subset_cutOf (J : Finset L.Class) (hJ : Lower J)
    (p : L.Class) (hp : p ∈ J) : L.principalCut p ⊆ L.cutOf J := by
  intro x hx
  by_cases hc : x ∈ L.core
  · exact mem_union_left _ hc
  · obtain ⟨s, hs⟩ := L.class_nonempty p
    have hxs : x ∈ s := (mem_meetFamily.mp hx) s hs
    have he : x ∈ L.envelope := L.member_subset_envelope (L.class_subset p hs) hxs
    have ha : x ∈ L.active := mem_sdiff.mpr ⟨he, hc⟩
    apply (L.mem_cutOf_active J x ha).mpr
    apply hJ p hp (L.classOf x ha)
    intro t ht
    exact (L.mem_pattern x t).mpr ⟨L.class_subset p ht, (mem_meetFamily.mp hx) t ht⟩

theorem cutOf_eq_union_principal (J : Finset L.Class) (hJ : Lower J) :
    L.cutOf J = L.core ∪ J.biUnion L.principalCut := by
  ext x
  constructor
  · intro hx
    rcases mem_union.mp hx with hx | hx
    · exact mem_union_left _ hx
    · obtain ⟨p, hp, heq⟩ := (mem_filter.mp hx).2
      apply mem_union_right
      apply mem_biUnion.mpr
      refine ⟨p, hp, mem_meetFamily.mpr ?_⟩
      intro s hs
      rw [← heq] at hs
      exact ((L.mem_pattern x s).mp hs).2
  · intro hx
    rcases mem_union.mp hx with hx | hx
    · exact mem_union_left _ hx
    · obtain ⟨p, hp, hxp⟩ := mem_biUnion.mp hx
      exact L.principalCut_subset_cutOf J hJ p hp hxp

theorem core_union_mem {ι : Type*} [DecidableEq ι] (J : Finset ι)
    (g : ι → Finset α) (hg : ∀ p ∈ J, g p ∈ L.carrier) :
    L.core ∪ J.biUnion g ∈ L.carrier := by
  induction J using Finset.induction_on with
  | empty => simpa using L.core_mem
  | @insert p J hp ih =>
    rw [biUnion_insert, ← union_assoc]
    rw [union_comm L.core (g p), union_assoc]
    exact L.union_mem _ (hg p (mem_insert_self _ _)) _
      (ih (fun q hq => hg q (mem_insert_of_mem hq)))

theorem cutOf_mem (J : Finset L.Class) (hJ : Lower J) :
    L.cutOf J ∈ L.carrier := by
  rw [L.cutOf_eq_union_principal J hJ]
  exact L.core_union_mem J L.principalCut (fun p _ => L.principalCut_mem p)

end CutFamily
end
end NearMinimum
