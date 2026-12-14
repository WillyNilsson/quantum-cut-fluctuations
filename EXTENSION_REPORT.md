> Historical record of the intermediate 87-declaration bridge. The final package adds the four-cycle certificate; see `formal-claims.json` and `evidence/receipt.json` for its complete current scope. The original bridge receipt is preserved in `evidence/history/bridge-87-receipt.json`.

# Membership-class bridge: completed finite formal extension

This extension closes the generated-cut-lattice-to-poset bridge that remained a written argument in the 13 December 2026 quantum-cut paper. It also checks the entropy-baseline subtraction as a general submodular calculation and includes the empty ground-set case. It does not formalize quantum states, matrix logarithms, or the analytic modular-vector estimate.

## The representation is constructed from the input sets

`CutFamily` consists of a nonempty finite family of subsets of a finite ground type, with proofs of closure under binary union and binary intersection. The empty set and universal set are not required to belong to the family.

The implementation forms the common core, the union envelope, and their difference. An active element's membership pattern is the collection of family members containing that element. Distinct membership patterns form the poset, ordered by reverse inclusion. Thus a class is below another class precisely when every member containing the second also contains the first. The number of classes is proved to be at most the ground-set cardinality.

The map `idealOf` sends a family member to the classes it contains. The inverse `cutOf` adjoins the fixed common core to the selected classes. Both inverse identities, preservation of unions and intersections, and order preservation are proved. The public definition

`NearMinimum.CutFamily.idealOrderIso`

is an actual Lean order isomorphism between the subtype of family members and the subtype of lower sets of the constructed poset. In particular, `cutOf_empty` identifies the empty ideal with the common core. No nullary set operation has silently enlarged the original family.

## Direct theorems

`NearMinimum.generated_cut_compression` starts from a nonempty finite family `F` and its actual binary-generated closure. For a map from ground-set subsets into a real normed vector space, assume the modular-vector defect has norm at most a nonnegative `η` for every pair of generated cuts. The theorem constructs a single finite-dimensional real subspace whose dimension is at most the ground-set cardinality plus one, and approximates every generated cut vector with error at most `(h - 1 : Nat) * η`. The poset representation is not an additional hypothesis.

The more precise `CutFamily.finite_cut_compression` bounds the dimension by the actual number of membership classes plus one and bounds each residual by one less than that cut's ideal cardinality. `generated_exact_common_space` specializes exact modularity to exact membership in a common subspace of dimension at most `h + 1`.

`NearMinimum.generated_near_minimum_bound` takes a real-valued submodular function, an attained global lower bound `H`, and a nonnegative tolerance `ε`. If the initial family satisfies `f(t) ≤ H + ε`, every generated cut satisfies `f(s) ≤ H + closureConstant(h) * ε`. Baseline subtraction is proved in `baseline_submodular`; the theorem handles both empty and nonempty ground types.

## Verification

The new source is divided into `MembershipClasses.lean`, `LatticeBridge.lean` and `GeneratedCompression.lean` under `Proof/NearMinimum/`. Together they have 33 authored theorems and 13 authored definitions, abbreviations or structures. All 46 are registered for individual axiom auditing, giving 87 registered declarations together with the original 41. The distinction between theorem count and definition count should be retained when reporting the extension.

The strict standalone elaboration of the initial combined module passed with warnings treated as errors. Its first full build exhausted the process memory budget, so the same development was split into the three logical stages above. The full verification command is `python3 tools/check.py`; its authoritative outcome is the newly generated `evidence/receipt.json`. It builds the expanded root, checks all registered axioms, and freshly replays the complete imported environment. The audit parser now also recognizes declarations with no axioms, in addition to the usual `propext`, `Classical.choice` and `Quot.sound` reports.

**The complete verification passed at 2026-12-14 00:07:21 UTC.** Strict Lake compilation completed 1,863 jobs in 57.77 seconds. All 87 registered declarations passed the individual axiom audit in 2.395 seconds. The full fresh imported-environment kernel replay passed in 700.676 seconds. Every one of the twelve recorded proof-input hashes remained unchanged; all stages exited with code zero. The Mathlib checkout remained clean at the pinned commit. There are no local unfinished proofs, custom axioms, native decision procedures or unsafe declarations in the proof sources.

The original mathematical and quantum-analytic boundaries remain: state realization and logarithms, the analytic modular-vector estimate, the general covariance spectral-tail principle, Gaussian coupling and small-probability asymptotics are written arguments. The baseline, empty-ground and lattice-to-poset gaps can now be removed from that list. The original paper PDF and manuscript in this isolated checkout have not been revised; this report and the declaration registry describe the new formal scope.

Willy Nilsson directed the research. ChatGPT performed this formalization and verification work under his direction.
