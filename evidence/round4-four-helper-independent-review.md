# Independent four-helper certificate integration review

14 December 2026. **Result: no blocker found.** This is a bounded mathematical and checker review, not a new research claim. Root repository sources were read only. The existing exact checker was copied into an isolated folder before execution, so its generated receipt did not overwrite root evidence.

## Claims reviewed

The main theorem proves a universal pure/mixed-state bound with leading coefficient

C4 = (261 - 12 sqrt(13))/433 = 0.5028484634...,

through a positive combination of raw conditional-mutual-information uncrossings. The appendix proves that C4 is the exact optimum of the stated method: nonnegative weights over all incomparable cut pairs, unrestricted Hilbert-valued vectors, and an exact scalar budget identity valid for all set functions. It does not establish that the quantum coefficient is larger than one-half.

## Mathematical audit

- **Symmetrization:** helper permutations and simultaneous complement preserve D and act orthogonally on high Walsh coordinates. Averaging a certificate preserves nonnegative weights, the exact scalar cost, and Q >= I. Thus allowing nonsymmetric initial weights cannot improve the method optimum.
- **Orbit completeness:** I independently constructed orbits by all 24 permutations and both complements, not just by the checker's numerical signature. There are exactly 55 incomparable unordered pairs in five orbits of sizes 4, 3, 24, 12, 12. The two sorted pair labels used in the theorem classify these actual group orbits.
- **Walsh normalization:** I used x_i=+1 for membership, matching the manuscript. The supplied checker uses its negative convention, which reverses all odd-degree columns. Complement symmetrization kills even-odd cross terms and the odd block is unchanged, so the certificates agree exactly. Degrees zero and one vanish in every uncrossing vector.
- **Scalar budget:** the five degree-two means and degree-four means in the appendix are correct. With C(x) and B(x) as printed, 2 times the weighted mean defect equals C(x) D if and only if B(x)=0. No condition on odd coefficients is omitted; their orbit means vanish.
- **Hilbert frame:** the independent matrix calculation matches all five printed entry formulas. The invariant pieces have dimensions 3, 2, 1, 3, and 2, totaling eleven. The supplied exact checker verifies a nonsingular rational change of basis and orthogonality of distinct pieces; the sole nonscalar block becomes symmetric in the normalized pair-constant basis.
- **Primal positivity:** Delta=C4-1/2 is positive and less than 1/100. All orbit weights are nonnegative. The standard and harmonic eigenvalues equal one; the two triple eigenvalues exceed one. The critical 2x2 slack block has positive diagonal entries and determinant (356 Delta-1732 Delta^2-1)/6=0, hence is positive semidefinite. The total weight is m4=(21-18C4)/32.
- **Finite-delta estimate:** every raw defect has coefficient masses a=4 and a_plus=2. Weighted L2 Minkowski gives the displayed square-root bound exactly after substituting sum(weight*u)=C4 D/2 and sum(weight)=m4. The coefficients 2 C4 Hdelta D, 32 Hdelta Bdelta m4, and 4 sqrt(delta m4) are correct. Taking delta=D/log^2(1/D) yields leading C4 uniformly at fixed dimension. Taking delta to zero directly covers D=0.
- **Exact method lower bound:** the rational dual identity is valid. In the radical dual family, the denominator is positive and all required coefficients are nonnegative for 0<=z<1. The chosen z_star lies strictly in that interval and produces C4 exactly. The primal and dual values agree; optimizing the family by differentiation is unnecessary for the conclusion. The rational alternative and its positive critical determinant also check.
- **Scope and verification boundary:** the manuscript consistently says method-optimal, explicitly disclaims optimality of the quantum coefficient, and does not treat the certificate as a quantum counterexample. The appendix accurately calls the computation exact SymPy plus written proof, without a new Lean claim.

## Reproduction

`review_four_helper.py` runs the copied original checker, independently enumerates the actual group action, reconstructs all frame matrices using the manuscript convention, and verifies the appendix formulas, positive weights, radical root, scalar balance and dual. It completed successfully. Its receipt is `four-helper-independent-review.json`; copied-checker output is `h4-review/checker-output.json`.

## Reviewed root source hashes

| Source relative to root repository | SHA256 |
| --- | --- |
| `extensions/four-helper-certificate.tex` | `18cfee634be8e9bab8f181cc1184965c888c396150269632d3d795a07d184baa` |
| `extensions/four-helper-certificate-appendix.tex` | `c7e64e7ad0fc22e01680beb78ceff2cad0f83a0ea85044a9d8fc6bffd78200ea` |
| `tools/check_four_helper_certificate.py` | `cd54c6f092e5dc4aa760dbabc55e6c43a56173e2f82dd9535839a46b07678156` |
