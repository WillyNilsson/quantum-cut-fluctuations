# Independent round-three review

14 December 2026. Scope: the root quantum diagnostic and the graph covariance proof. No root files were edited. These checks supplement the written-proof audit; numerical checks are not formal proofs.

## Root quantum diagnostic

Reviewed `/workspace/scratch/3520428646cc/quantum-cut-fluctuations/tools/check_averaged_compression.py`, SHA-256:

`b87b3d4e447501860e55b313578f7ba2efb1465ad265c00dd64d1fe7f3c7fffd`.

**No blocker found.** A normalized rectangular factor `X` correctly represents `rho=X X*`; the cut matricization traces out both excluded laboratories and the purification column. Applying the reduced modular matrix to the retained tensor rows and reversing the permutation correctly computes the global centered modular factor. The real covariance, complement CMI identity, uncrossing probabilities, cut-side dimension, Gram-tail normalization and parameterized bound are consistent.

The diagnostic's Walsh signs are `+1` for absent coordinates, opposite the manuscript's convention. This multiplies each coefficient by `(-1)^degree` and leaves the affine projection, coefficient norms, higher-order energy and coercivity unchanged. The implementation uses a symmetric Hadamard matrix consistently.

An independent implementation using explicit computational-basis indices, literal density partial traces and full embedded modular matrices checked five additional cases: helper counts 0, 1, 2, 2, 3 with factor ranks 2, 3, 1, 3, 2. Maximum entropy discrepancy was `4.45e-16`; maximum modular-vector entry discrepancy was `1.27e-15`. Reconstruction using the manuscript's Walsh signs agrees with the root residual. See `review_averaged_diagnostics.py` and its JSON receipt.

The documented `1e-13` eigenvalue support cutoff and floating-point tolerances are appropriate diagnostic qualifications. The script does not certify exact zeros or arbitrary spectra below that cutoff. Its small-deficit branch is a numerical check on its selected test states, not a proof of a universal implication from a tolerance-sized deficit.

## Graph covariance theorem

Reviewed `/workspace/scratch/3520428646cc/exploration-round3-graphs/GRAPH_COVARIANCE_THEOREM.md`, SHA-256:

`8e107933df0538e1d852200a8c6dac4235672339a0927771968d93a186a29b4e`.

**No mathematical blocker found.** The independent-pair vectors give the stated constant, linear and quadratic Walsh coefficients. The coefficient Gram matrix has the stated arrowhead block, its two exceptional eigenvalues have determinant `Cs` and trace `C+(m+1)s`, and its remaining quadratic eigenvalues are `s`. For `s<L`, the leading space contains the exceptional largest mode and all `h` linear modes. The asymptotic tail, arbitrary-ambient lower bound, explicit uniform projection upper bound, complete-graph MaxCut ratios and distinction between the `D` and `epsilon` normalizations are correct.

For weighted resources, Cauchy interlacing and the displayed secular equation give the claimed finite sandwich. The strong-background assumptions ensure spectral separation. The statement correctly fixes the graph before the weak-resource limit and does not infer uniformity for simultaneous growth of the graph.

Eleven independent direct crossing-incidence cases checked the full normalized spectra, weighted tail sandwich and pointwise ambient projection formula: `K2`, `K3`, `P4`, `star4`, `C4`, `matching4`, `K4`, `K5`, and weighted versions of `P4`, `C4`, `K5`. Maximum spectral discrepancy was `5.0e-16`; maximum pointwise projection discrepancy was `4.2e-17`. See `review_graph_spectrum.py` and its JSON receipt.

The helper-only GHZ Walsh calculation also checks. One optional clarification was sent to the author: choosing the reconstructed vector with each weak indicator centered at `1/2` gives an exact uniform error at most one quarter of the total weak variance, in a space spanned by the shifted strong constant vector and its linear directions. No additional `O(V^2)` absorption cost is needed. The weaker wording in the reviewed snapshot does not invalidate its stated leading bound.

## Remaining review scope

The proof notes and numerical diagnostics are reviewed as the snapshots above. A final delta review of the assembled manuscript remains separate. No claim has been made that the optimal general quantum coefficient is `1/2`; the proven range remains the lower coefficient `1/2` and upper coefficient `3/2`.
