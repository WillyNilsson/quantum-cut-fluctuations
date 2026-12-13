import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Order.Preorder.Finite
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Abel
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Quantitative reconstruction of an approximately modular vector-valued
function on the lower sets of a finite poset. The modular error hypothesis is
explicit. No entropy, quantum operator inequality, or Gaussian limit is assumed
to have been formalized by this module. -/

namespace NearMinimum
open Finset
noncomputable section

variable {α E : Type*} [Fintype α] [DecidableEq α] [PartialOrder α]
  [NormedAddCommGroup E]

def Lower (s : Finset α) : Prop :=
  ∀ a ∈ s, ∀ b, b ≤ a → b ∈ s

def principal (b : α) : Finset α := by
  classical
  exact univ.filter (fun a => a ≤ b)

def predecessor (b : α) : Finset α := (principal b).erase b

omit [DecidableEq α] in
@[simp] theorem mem_principal {a b : α} : a ∈ principal b ↔ a ≤ b := by
  simp [principal]

omit [DecidableEq α] in
theorem lower_principal (b : α) : Lower (principal b) := by
  intro a ha c hc
  exact mem_principal.mpr (le_trans hc (mem_principal.mp ha))

omit [Fintype α] in
theorem lower_erase_maximal {s : Finset α} {b : α}
    (hs : Lower s)
    (hm : ∀ a ∈ s, b ≤ a → a = b) : Lower (s.erase b) := by
  intro a ha c hc
  have ha' := mem_erase.mp ha
  apply mem_erase.mpr
  constructor
  · intro hcb
    subst c
    exact ha'.1 (hm a ha'.2 hc)
  · exact hs a ha'.2 c hc

omit [DecidableEq α] in
theorem principal_subset {s : Finset α} {b : α}
    (hs : Lower s) (hb : b ∈ s) : principal b ⊆ s := by
  intro a ha
  exact hs b hb a (mem_principal.mp ha)

theorem erase_union_principal {s : Finset α} {b : α}
    (hs : Lower s) (hb : b ∈ s) : s.erase b ∪ principal b = s := by
  ext a
  constructor
  · intro ha
    rcases mem_union.mp ha with h | h
    · exact mem_of_mem_erase h
    · exact principal_subset hs hb h
  · intro ha
    by_cases hab : a = b
    · subst a
      exact mem_union_right _ (mem_principal.mpr le_rfl)
    · exact mem_union_left _ (mem_erase.mpr ⟨hab, ha⟩)

theorem erase_inter_principal {s : Finset α} {b : α}
    (hs : Lower s) (hb : b ∈ s) :
    s.erase b ∩ principal b = predecessor b := by
  ext a
  constructor
  · intro ha
    rcases mem_inter.mp ha with ⟨h1,h2⟩
    exact mem_erase.mpr ⟨(mem_erase.mp h1).1,h2⟩
  · intro ha
    rcases mem_erase.mp ha with ⟨h1,h2⟩
    exact mem_inter.mpr ⟨mem_erase.mpr ⟨h1,principal_subset hs hb h2⟩,h2⟩

def increment (v : Finset α → E) (b : α) : E :=
  v (principal b) - v (predecessor b)

def reconstruction (v : Finset α → E) (s : Finset α) : E :=
  v ∅ + ∑ b ∈ s, increment v b

/-- Every lower-set value is within one less than cardinality times the modular defect of
the same affine valuation, using one base vector and one increment per element. -/
theorem reconstruction_error (v : Finset α → E) (η : ℝ)
    (_hη : 0 ≤ η)
    (hmod : ∀ s t : Finset α, Lower s → Lower t →
      ‖v s + v t - v (s ∩ t) - v (s ∪ t)‖ ≤ η)
    (s : Finset α) (hs : Lower s) :
    ‖v s - reconstruction v s‖ ≤ ((s.card - 1 : ℕ) : ℝ) * η := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases hempty : s = ∅
    · subst s
      simp [reconstruction]
    · have hne : s.Nonempty := Finset.nonempty_iff_ne_empty.mpr hempty
      obtain ⟨b,hb,hm⟩ := s.exists_maximal hne
      by_cases herase : s.erase b = ∅
      · have hsone : s = {b} := ((erase_eq_empty_iff s b).mp herase).resolve_left hempty
        have hp : principal b = {b} := by
          apply Finset.eq_singleton_iff_unique_mem.mpr
          refine ⟨mem_principal.mpr le_rfl, ?_⟩
          intro a ha
          have ha' := principal_subset hs hb ha
          simpa only [hsone, mem_singleton] using ha'
        have hpred : predecessor b = ∅ := by simp [predecessor,hp]
        simp [hsone,reconstruction,increment,hp,hpred]
      · have hmax : ∀ a ∈ s, b ≤ a → a = b := by
          intro a ha hba
          exact le_antisymm (hm ha hba) hba
        have hlow := lower_erase_maximal hs hmax
        have hi := ih (s.erase b) (erase_ssubset hb) hlow
        have hd := hmod (s.erase b) (principal b) hlow (lower_principal b)
        rw [erase_inter_principal hs hb,erase_union_principal hs hb] at hd
        have hsum : reconstruction v s =
            reconstruction v (s.erase b) + increment v b := by
          unfold reconstruction
          rw [← sum_erase_add _ _ hb]
          abel
        have heq : v s - reconstruction v s =
            (v (s.erase b) - reconstruction v (s.erase b)) -
            (v (s.erase b) + v (principal b) - v (predecessor b) - v s) := by
          rw [hsum]
          unfold increment
          abel
        rw [heq]
        calc
          _ ≤ ‖v (s.erase b) - reconstruction v (s.erase b)‖ +
              ‖v (s.erase b) + v (principal b) - v (predecessor b) - v s‖ := norm_sub_le _ _
          _ ≤ (((s.erase b).card - 1 : ℕ) : ℝ) * η + η := add_le_add hi hd
          _ = ((s.card - 1 : ℕ) : ℝ) * η := by
            have hc : (s.erase b).card + 1 = s.card := card_erase_add_one hb
            have hpos : 0 < (s.erase b).card := card_pos.mpr (nonempty_iff_ne_empty.mpr herase)
            have hnat : (s.erase b).card - 1 + 1 = s.card - 1 := by omega
            have hcr : (((s.erase b).card - 1 : ℕ) : ℝ) + 1 = ((s.card - 1 : ℕ) : ℝ) := by exact_mod_cast hnat
            rw [← hcr]
            ring


end
end NearMinimum
