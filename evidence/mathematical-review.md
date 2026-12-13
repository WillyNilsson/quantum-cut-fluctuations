# Independent mathematical review of the near-minimum-cut manuscript

This is a separate AI review, not independent human peer review. It reviews the written mathematical argument rather than certifying an end-to-end Lean formalization.

## Reviewed snapshot and conclusion

Reviewed `manuscript.tex` from the interrupted near-minimum-cuts package, SHA-256 `5bdcf1bcbbbcefacc33c7b9a7999d3dda1b9274022aac265b7c271c59633a8a0`, together with `PRIOR_ART.md`, the exact finite verifier, and the locally retained primary Yang paper.

**No mathematical blocker was found in the stated main theorem or its sharpness family.** The conclusions and assumptions are coherent. The error order is sharp in epsilon at fixed helper count and dimensions. No claim of an optimal upper-bound constant or optimal helper dependence follows from this argument, and the manuscript correctly avoids those claims.

## Main proof

1. **Submodular closure (lines 182–225).** Submodularity together with the global minimum gives both union and intersection excess at most the sum of input excesses. The endpoint construction requires at most h witnesses. For an interior generated set, the separator argument gives at most ab witnesses, where a+b is at most h. The coefficient `max(h,floor(h²/4))` follows. The implication used to obtain each separator is preserved under both binary operations. The endpoint cases I=E and U=empty are addressed. The h=0 case is separate and valid.

2. **Sharpness of the closure coefficient (lines 227–267).** The endpoint modular example attains h. The complete directed bipartite cut attains ab, and the stated three-pair replacement exactly realizes its values up to the additive baseline and a positive scale as separating-cut entropies of a pure state. Existing attribution to Devanur et al. and Vondrak should remain.

3. **Modular second-moment input (lines 273–306).** The displayed partition of the union of the cuts is the correct tripartition for conditional mutual information. Its dimensions in Yang's theorem are precisely d_S and d_T. Every cut in the closure has entropy between H and H+eta, yielding u at most 2 eta. The scalar function `u*(1+log(D)+log(1/u))` is increasing throughout the stated small-defect interval. Subtracting the expectation reduces the squared norm by u². Hence the stated kappa is valid, including the zero-defect endpoint.

4. **Ideal reconstruction (lines 313–351).** Removing a maximal poset element gives exactly the union/intersection pair used in the induction. The empty and singleton ideals have zero error. There are r+1 spanning vectors and the error is at most `(r-1)_+*kappa`. The explicit membership-class quotient of a finite union/intersection family yields the asserted ideal representation, with r at most h.

5. **Covariance and mixed states (lines 155–178, 353–377).** The real Gram matrix is positive semidefinite. Orthogonal projection onto the reconstruction span gives the stated total residual, and the Gram spectral decomposition identifies the optimal residual with the eigenvalue tail. The entrywise estimate follows by expanding the two residuals. The nested covariance is real by cyclicity and the fact that the larger marginal commutes with its modular logarithm. The general imaginary bound follows from the approximate valuation relation. Purifying an arbitrary state into the excluded terminal preserves every cut marginal and every centered modular inner product without enlarging the cut-side dimensions. Singular supports cause no ambiguity in the actions on the state.

6. **Gaussian proxy (lines 379–429).** One isonormal process produces the claimed coupling. The union tail bound and exponential-moment maximum bound are valid without independence of coordinates. The minimum is 1-Lipschitz in the maximum coordinate difference. The CDF brackets have the correct signs and need no anti-concentration hypothesis. The scope restriction to a proxy is necessary and is present.

## Sharpness family

The pair incidence and tensor decomposition at lines 433–483 are correct. Independent centered pair vectors are orthogonal; crossing from either Schmidt side gives the same vector; a wholly included or excluded pure pair contributes zero. Thus `C=V M M^T` is exact.

The four spectral sectors have the displayed dimensions and eigenvalues. All noninteraction eigenvalues are at least 4V for a,b at least 2, so the exact tail beyond h+1 is `4V*max(0,ab-h-1)`. Independently reconstructed incidence matrices for (a,b)=(2,2),(2,3),(2,5),(3,3),(3,4),(4,4) agree numerically with the claimed full spectrum; this is an error check supplementing the algebraic derivation.

For a=b=3, the spectrum is exactly 43V once, 10V four times and 4V four times. The final two eigenvalues sum to 8V. Any seven-dimensional approximation therefore incurs total squared residual at least 8V, and maximum squared residual at least 8V/9. As p tends to zero, `w~p log(1/p)` and `V~w log(1/w)`, so the normalized lower tail is asymptotic to `(4/9)*epsilon*log(1/epsilon)` when epsilon=2w. The network uses 27 qubit pairs; the terminals each contain 9 qubits and every helper contains 6 qubits, so all local dimensions remain fixed.

The nine selected cuts are only a subfamily. The count 24 for the full near-minimum family is correct: 15 cuts satisfy g=0 and 9 satisfy g=1. The selected family is sufficient to force the uniform approximation obstruction for the complete family. The manuscript correctly distinguishes these claims.

## Primary analytic input verified

The retained Yang primary PDF has SHA-256 `0e906070bc27f2d607787d163df5802fea806dbe4b99279a028f6bd062f2c9c2`. Theorem 2.1, equations (2.4)–(2.5), gives the quoted constant 14 for the right-GNS norm, permits singular density matrices, and includes the u=0 branch. Its small-CMI proof and Appendix B.4 do not require a spectral lower bound or the dimension-at-least-four convention used for its separate large-CMI entropy-moment estimate. The current manuscript uses only the justified small-CMI and zero-CMI branches.

Web search independently confirms the arXiv identity and author of arXiv:2609.09019. Direct web opens of that arXiv page/PDF failed in this environment, so detailed theorem verification used the retained primary PDF, not a secondary summary. Devanur et al.'s arXiv page and Vondrak's primary author PDF were accessible; they support the manuscript's prior-art attribution.

## Minor editorial clarifications

- At lines 104–105, say that L is generated under **binary unions and intersections** (equivalently nonempty finite unions/intersections). This avoids a possible reading in which nullary operations add the ambient empty and full sets even when they are not generated by the near-minimum family.
- At lines 406–407, specify **Wasserstein-1 distance**, because the displayed expected absolute difference directly establishes the W1 estimate.
- Complete the explicit formalization/replay paragraph at lines 584–585. The present appendix accurately keeps entropy, the external analytic theorem, the Gram tail principle, Gaussian estimates, and the asymptotic calculation in written-proof scope.

These are clarity/publication-completion items, not repairs of a mathematical counterexample. This bounded review does not establish priority or exclude all possible errors.

## Continuation editorial note

This review targets the original manuscript hash given above. Subsequent editorial and formal-scope changes were integrated by the release coordinator; they are not silently included in that original review hash. The current manuscript records binary lattice closure, Wasserstein-1, the explicit local qubit counts, a repaired LaTeX macro and a more precise four-component formalization boundary.
