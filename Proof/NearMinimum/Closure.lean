import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite lattice closure and a pointwise submodular loss bound.
The generated family is defined by actual finite unions and intersections.
No closure bound is a hypothesis. -/

namespace NearMinimum
open Finset
noncomputable section

variable {α : Type*} [DecidableEq α]

inductive Generated (F : Finset (Finset α)) : Finset α → Prop where
  | base {s} : s ∈ F → Generated F s
  | union {s t} : Generated F s → Generated F t → Generated F (s ∪ t)
  | inter {s t} : Generated F s → Generated F t → Generated F (s ∩ t)

theorem Generated.separator {F : Finset (Finset α)} {s : Finset α}
    (hs : Generated F s) {a b : α} (ha : a ∈ s) (hb : b ∉ s) :
    ∃ t ∈ F, a ∈ t ∧ b ∉ t := by
  induction hs with
  | base h => exact ⟨_, h, ha, hb⟩
  | union h₁ h₂ ih₁ ih₂ =>
    rcases mem_union.mp ha with ha | ha
    · exact ih₁ ha (fun h => hb (mem_union_left _ h))
    · exact ih₂ ha (fun h => hb (mem_union_right _ h))
  | @inter s t h₁ h₂ ih₁ ih₂ =>
    rcases mem_inter.mp ha with ⟨ha₁,ha₂⟩
    by_cases hb₁ : b ∈ s
    · exact ih₂ ha₂ (fun hb₂ => hb (mem_inter.mpr ⟨hb₁,hb₂⟩))
    · exact ih₁ ha₁ hb₁

theorem Generated.member_witness {F : Finset (Finset α)} {s : Finset α}
    (hs : Generated F s) {a : α} (ha : a ∈ s) : ∃ t ∈ F, a ∈ t := by
  induction hs with
  | base h => exact ⟨_,h,ha⟩
  | union h₁ h₂ ih₁ ih₂ =>
    rcases mem_union.mp ha with ha | ha
    · exact ih₁ ha
    · exact ih₂ ha
  | inter h₁ h₂ ih₁ ih₂ => exact ih₁ (mem_inter.mp ha).1

theorem Generated.nonmember_witness {F : Finset (Finset α)} {s : Finset α}
    (hs : Generated F s) {b : α} (hb : b ∉ s) : ∃ t ∈ F, b ∉ t := by
  induction hs with
  | base h => exact ⟨_,h,hb⟩
  | union h₁ h₂ ih₁ ih₂ => exact ih₁ (fun h => hb (mem_union_left _ h))
  | @inter s t h₁ h₂ ih₁ ih₂ =>
    by_cases hb₁ : b ∈ s
    · exact ih₂ (fun hb₂ => hb (mem_inter.mpr ⟨hb₁,hb₂⟩))
    · exact ih₁ hb₁

variable [Fintype α]

def meetFamily {ι : Type*} (I : Finset ι) (g : ι → Finset α) : Finset α :=
  univ.filter (fun a => ∀ i ∈ I, a ∈ g i)

@[simp] theorem mem_meetFamily {ι : Type*} {I : Finset ι}
    {g : ι → Finset α} {a : α} :
    a ∈ meetFamily I g ↔ ∀ i ∈ I, a ∈ g i := by
  simp [meetFamily]

@[simp] theorem meetFamily_singleton {ι : Type*} (i : ι) (g : ι → Finset α) :
    meetFamily {i} g = g i := by
  ext a
  simp

@[simp] theorem meetFamily_insert {ι : Type*} [DecidableEq ι]
    (i : ι) (I : Finset ι) (g : ι → Finset α) :
    meetFamily (insert i I) g = g i ∩ meetFamily I g := by
  ext a
  simp

omit [Fintype α] in
theorem union_le_sum {ι : Type*} [DecidableEq ι]
    (f : Finset α → ℝ) (hu : ∀ s t, f (s ∪ t) ≤ f s + f t)
    (I : Finset ι) (hI : I.Nonempty) (g : ι → Finset α) :
    f (I.biUnion g) ≤ ∑ i ∈ I, f (g i) := by
  induction I using Finset.induction_on with
  | empty => exact False.elim (not_nonempty_empty hI)
  | @insert i I hi ih =>
    by_cases h : I.Nonempty
    · rw [biUnion_insert, sum_insert hi]
      exact le_trans (hu _ _) (add_le_add le_rfl (ih h))
    · have he : I = ∅ := not_nonempty_iff_eq_empty.mp h
      subst I
      simp

theorem meet_le_sum {ι : Type*} [DecidableEq ι]
    (f : Finset α → ℝ) (hm : ∀ s t, f (s ∩ t) ≤ f s + f t)
    (I : Finset ι) (hI : I.Nonempty) (g : ι → Finset α) :
    f (meetFamily I g) ≤ ∑ i ∈ I, f (g i) := by
  induction I using Finset.induction_on with
  | empty => exact False.elim (not_nonempty_empty hI)
  | @insert i I hi ih =>
    by_cases h : I.Nonempty
    · rw [meetFamily_insert, sum_insert hi]
      exact le_trans (hm _ _) (add_le_add le_rfl (ih h))
    · have he : I = ∅ := not_nonempty_iff_eq_empty.mp h
      subst I
      simp

theorem generated_representation {F : Finset (Finset α)} {s : Finset α}
    (hs : Generated F s) :
    ∃ g : {a // a ∈ s} → {b // b ∈ sᶜ} → Finset α,
      (∀ a b, g a b ∈ F ∧ a.val ∈ g a b ∧ b.val ∉ g a b) ∧
      s = univ.biUnion (fun a => meetFamily univ (g a)) := by
  classical
  have hw : ∀ a : {a // a ∈ s}, ∀ b : {b // b ∈ sᶜ},
      ∃ t, t ∈ F ∧ a.val ∈ t ∧ b.val ∉ t := by
    intro a b
    exact hs.separator a.property (mem_compl.mp b.property)
  choose g hg using hw
  refine ⟨g,hg,?_⟩
  ext x
  constructor
  · intro hx
    apply mem_biUnion.mpr
    refine ⟨⟨x,hx⟩,mem_univ _,mem_meetFamily.mpr ?_⟩
    intro b hb
    exact (hg ⟨x,hx⟩ b).2.1
  · intro hx
    obtain ⟨a,ha,hax⟩ := mem_biUnion.mp hx
    by_contra hn
    let b : {b // b ∈ sᶜ} := ⟨x,mem_compl.mpr hn⟩
    exact (hg a b).2.2 ((mem_meetFamily.mp hax) b (mem_univ _))

/-- A nonempty proper generated set uses at most |s| |sᶜ| generators in
its separating union-of-intersections representation. -/
theorem generated_loss_bound {F : Finset (Finset α)} {s : Finset α}
    (hs : Generated F s) (hS : s.Nonempty) (hC : sᶜ.Nonempty)
    (f : Finset α → ℝ) (ε : ℝ)
    (h0 : ∀ t, 0 ≤ f t)
    (hsub : ∀ u v, f (u ∪ v) + f (u ∩ v) ≤ f u + f v)
    (hF : ∀ t ∈ F, f t ≤ ε) :
    f s ≤ ((s.card * sᶜ.card : ℕ) : ℝ) * ε := by
  classical
  obtain ⟨g,hg,heq⟩ := generated_representation hs
  have hu : ∀ u v, f (u ∪ v) ≤ f u + f v := by
    intro u v
    have := hsub u v
    have := h0 (u ∩ v)
    linarith
  have hm : ∀ u v, f (u ∩ v) ≤ f u + f v := by
    intro u v
    have := hsub u v
    have := h0 (u ∪ v)
    linarith
  have hA : (univ : Finset {a // a ∈ s}).Nonempty := by
    obtain ⟨a,ha⟩ := hS
    exact ⟨⟨a,ha⟩,mem_univ _⟩
  have hB : (univ : Finset {b // b ∈ sᶜ}).Nonempty := by
    obtain ⟨b,hb⟩ := hC
    exact ⟨⟨b,hb⟩,mem_univ _⟩
  calc
    f s = f (univ.biUnion (fun a => meetFamily univ (g a))) := congrArg f heq
    _ ≤ ∑ a : {a // a ∈ s}, f (meetFamily univ (g a)) :=
      union_le_sum f hu univ hA _
    _ ≤ ∑ a : {a // a ∈ s}, ∑ b : {b // b ∈ sᶜ}, f (g a b) := by
      apply sum_le_sum
      intro a ha
      exact meet_le_sum f hm univ hB _
    _ ≤ ∑ _a : {a // a ∈ s}, ∑ _b : {b // b ∈ sᶜ}, ε := by
      apply sum_le_sum
      intro a ha
      apply sum_le_sum
      intro b hb
      exact hF _ (hg a b).1
    _ = ((s.card * sᶜ.card : ℕ) : ℝ) * ε := by
      simp [Nat.cast_mul, mul_assoc]

theorem generated_univ_loss_bound [Nonempty α]
    {F : Finset (Finset α)} (hs : Generated F univ)
    (f : Finset α → ℝ) (ε : ℝ)
    (h0 : ∀ t, 0 ≤ f t)
    (hsub : ∀ u v, f (u ∪ v) + f (u ∩ v) ≤ f u + f v)
    (hF : ∀ t ∈ F, f t ≤ ε) :
    f univ ≤ (Fintype.card α : ℝ) * ε := by
  classical
  have hw : ∀ a : α, ∃ t, t ∈ F ∧ a ∈ t := by
    intro a
    exact hs.member_witness (mem_univ a)
  choose g hg using hw
  have heq : univ.biUnion g = (univ : Finset α) := by
    apply eq_univ_iff_forall.mpr
    intro a
    exact mem_biUnion.mpr ⟨a,mem_univ _,(hg a).2⟩
  have hu : ∀ u v, f (u ∪ v) ≤ f u + f v := by
    intro u v
    have := hsub u v
    have := h0 (u ∩ v)
    linarith
  calc
    f univ = f (univ.biUnion g) := congrArg f heq.symm
    _ ≤ ∑ a : α, f (g a) := union_le_sum f hu univ univ_nonempty g
    _ ≤ ∑ _a : α, ε := sum_le_sum (fun a _ => hF _ (hg a).1)
    _ = (Fintype.card α : ℝ) * ε := by simp

theorem generated_empty_loss_bound [Nonempty α]
    {F : Finset (Finset α)} (hs : Generated F ∅)
    (f : Finset α → ℝ) (ε : ℝ)
    (h0 : ∀ t, 0 ≤ f t)
    (hsub : ∀ u v, f (u ∪ v) + f (u ∩ v) ≤ f u + f v)
    (hF : ∀ t ∈ F, f t ≤ ε) :
    f ∅ ≤ (Fintype.card α : ℝ) * ε := by
  classical
  have hw : ∀ a : α, ∃ t, t ∈ F ∧ a ∉ t := by
    intro a
    exact hs.nonmember_witness (by simp)
  choose g hg using hw
  have heq : meetFamily univ g = (∅ : Finset α) := by
    apply eq_empty_iff_forall_notMem.mpr
    intro a ha
    exact (hg a).2 ((mem_meetFamily.mp ha) a (mem_univ _))
  have hm : ∀ u v, f (u ∩ v) ≤ f u + f v := by
    intro u v
    have := hsub u v
    have := h0 (u ∪ v)
    linarith
  calc
    f ∅ = f (meetFamily univ g) := congrArg f heq.symm
    _ ≤ ∑ a : α, f (g a) := meet_le_sum f hm univ univ_nonempty g
    _ ≤ ∑ _a : α, ε := sum_le_sum (fun a _ => hF _ (hg a).1)
    _ = (Fintype.card α : ℝ) * ε := by simp

def closureConstant (h : ℕ) : ℕ := max h (h * h / 4)

theorem card_mul_compl_le (s : Finset α) :
    s.card * sᶜ.card ≤ Fintype.card α * Fintype.card α / 4 := by
  have hc : (s.card : ℝ) + (sᶜ.card : ℝ) = (Fintype.card α : ℝ) := by
    exact_mod_cast s.card_add_card_compl
  have hd := sq_nonneg ((s.card : ℝ) - (sᶜ.card : ℝ))
  have hh : (4 : ℝ) * ((s.card : ℝ) * (sᶜ.card : ℝ)) ≤
      (Fintype.card α : ℝ) * (Fintype.card α : ℝ) := by nlinarith
  have hn : 4 * (s.card * sᶜ.card) ≤ Fintype.card α * Fintype.card α := by
    exact_mod_cast hh
  omega

/-- The uniform constant combines the endpoint cost h with the maximum
interior rectangle size floor(h²/4). Optimality is established separately. -/
theorem generated_uniform_loss_bound [Nonempty α]
    {F : Finset (Finset α)} {s : Finset α} (hs : Generated F s)
    (f : Finset α → ℝ) (ε : ℝ) (hε : 0 ≤ ε)
    (h0 : ∀ t, 0 ≤ f t)
    (hsub : ∀ u v, f (u ∪ v) + f (u ∩ v) ≤ f u + f v)
    (hF : ∀ t ∈ F, f t ≤ ε) :
    f s ≤ (closureConstant (Fintype.card α) : ℝ) * ε := by
  have hc : (Fintype.card α : ℝ) ≤ (closureConstant (Fintype.card α) : ℝ) := by
    exact_mod_cast (le_max_left (Fintype.card α) (Fintype.card α * Fintype.card α / 4))
  by_cases he : s = ∅
  · subst s
    exact le_trans (generated_empty_loss_bound hs f ε h0 hsub hF)
      (mul_le_mul_of_nonneg_right hc hε)
  by_cases hu : s = univ
  · subst s
    exact le_trans (generated_univ_loss_bound hs f ε h0 hsub hF)
      (mul_le_mul_of_nonneg_right hc hε)
  have hS : s.Nonempty := nonempty_iff_ne_empty.mpr he
  have hC : sᶜ.Nonempty := by
    apply nonempty_iff_ne_empty.mpr
    intro hc
    apply hu
    have hh := congrArg (fun t : Finset α => tᶜ) hc
    simpa using hh
  have hp : ((s.card * sᶜ.card : ℕ) : ℝ) ≤
      (closureConstant (Fintype.card α) : ℝ) := by
    exact_mod_cast le_trans (card_mul_compl_le s)
      (le_max_right (Fintype.card α) (Fintype.card α * Fintype.card α / 4))
  exact le_trans (generated_loss_bound hs hS hC f ε h0 hsub hF)
    (mul_le_mul_of_nonneg_right hp hε)

end
end NearMinimum
