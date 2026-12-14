# Strengthened research and publication record

14 December 2026. Project: *Information fluctuations near saturation of entropy inequalities*. Public repository: [WillyNilsson/quantum-cut-fluctuations](https://github.com/WillyNilsson/quantum-cut-fluctuations).

## What was completed after the interrupted cut-specific result

The original written stability argument, six-helper sharpness example and 41-declaration finite core were recovered and checked. That first source snapshot was published on GitHub. Its exact minimizing-cut precursor is separately attributed in the manuscript.

The continuation then established a more general theorem for affine combinations of fixed channel-output entropies. If the combination is universally nonnegative, the centered pulled-back modular variance is bounded by its deficit, coefficient masses and largest output dimension. The explicit estimate permits singular states. A one-sided curvature refinement gives the optimal universal logarithmic leading coefficient equal to the positive entropy-coefficient mass; all-negative combinations satisfy an all-deficit linear bound. A conditioned covariance consequence handles several independent inequalities. Mixed states are covered under validity on all density operators.

For two-helper networks, the continuation determines the optimal universal leading squared-error coefficient 1/4. The five-pair example attains it with a fixed positive minimum-cut entropy and has exact uniform error TV/(4T+V) when 0<V<=3T. A four-pair cycle has exact uniform error V/7. The earlier larger family remains as an example with a completely explicit growing covariance spectrum. This strengthens the same paper.

The third round extends compression to arbitrary cut-entropy profiles. Define D as half the uniform average conditional mutual information between complementary helper groups given the terminal. The constant-and-linear Walsh approximation has mean squared residual at most 54D[1+log d+log(3/D)] for 0<D<=3/2, and leading coefficient at most 3/2 relative to D log(1/D). The normalized covariance tail beyond h+1 directions is no larger. At D=0 the reconstruction is exact. The parameterized bound is valid for every D, permits mixed states and singular marginals, and depends on D and the largest cut-side dimension d without an additional helper-count factor. Additive entropy trends cancel in D. Independent pair networks prove that the universal leading coefficient cannot be below 1/2; the gap to 3/2 remains open.

## Independent checks

Separate AI reviews checked the original cut proof, the new general entropy theorem, the signed refinement, and the sharp two-helper construction. The two-helper review independently verified the covariance, inverse, spectrum, cube maximization and ambient-subspace argument. The integration review checks all theorem interfaces, constants, hypotheses, citations and source hashes. These are internal AI reviews; no independent human review or exhaustive priority search is claimed.

The reproduced computational checks comprise five original exact network sizes, the four-cycle exact rational certificate, six rational five-pair parameter cases, eight scalar asymptotic diagnostic points, three direct five-pair quantum states, 43 general entropy/channel cases and 15 near-cut perturbed-state diagnostics. The largest direct five-pair covariance discrepancy was 6.66e-16; the largest finite-difference gradient discrepancy in the entropy checks was 2.93e-9. Floating-point results are error detectors supplementary to the proofs.

The averaged-information proof received a separate mathematical audit. Its shared smoothing parameter avoids an unjustified pointwise small-CMI assumption. Direct matrix diagnostics cover 19 pure and mixed states, including zero and one helper, exact-zero product states, noncommuting near-Markov perturbations, and a full-rank mixed-state square-root comparison. An independently implemented basis-index partial trace checked the diagnostic's tensor reshaping. The full Walsh uncrossing operator was checked in 14 cases through eight helpers. None of these numerical checks replaces the written general proof.

The independent-pair graph extension has an exact normalized covariance spectrum and proves that both optimal average and optimal uniform errors have leading value mV/4. It connects the worst-case entropy-tolerance coefficient to m/[4 MaxCut(G)]. Five finite graphs passed exact rational characteristic-polynomial checks, and eleven independent incidence cases checked the normalized spectra, weighted tail bounds and explicit projection formula. The broader weighted and GHZ resource calculations are retained as a separate research note; they do not prove the conjectural universal coefficient 1/2.

## Finite formal coverage

The missing finite set-lattice bridge is formalized. Lean constructs the membership-class partial order from the actual generated cut family, proves its order isomorphism with the ideal lattice, and gives direct common-space compression. Baseline subtraction and the empty-ground case are included. The earlier 87-declaration bridge and 105-declaration cycle-certificate packages passed fresh replay; their receipts are retained as historical evidence.

The new geometric layer formalizes an actual common subspace for the signed quarter-defect correction. Orthogonal projection and rank-nullity provide a normal to every smaller ambient competitor. This closes the interpretation of the cycle certificate as an optimization over all ambient real subspaces of dimension at most three. Lean proves the exact infimum of maximum squared distances V/7, including attainment, arbitrary isometric ambient embeddings, and V=0. Competitor finiteness is explicit alongside the finrank bound.

**The final combined verification passed at 2026-12-14T01:05:20.479685+00:00.** Strict compilation completed 2,389 jobs; all 149 registered declarations passed the allowed-axiom audit; and the full fresh imported-environment kernel replay passed in 346.593 seconds. All 18 recorded input hashes, including the registry and verification script, remained unchanged. The registry comprises 123 theorems and 26 authored definitions, abbreviations or structures in eleven implementation modules. The isolated result was integrated without changing any verified input bytes.

The authoritative final verification record is [evidence/receipt.json](evidence/receipt.json); it gives the exact audited declaration count, source-input hashes, commands, successful exit codes and log hashes. [formal-claims.json](formal-claims.json) maps every declaration to its implementation. The only permitted axioms are propext, Classical.choice and Quot.sound. The project pins Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.

Quantum entropy/logarithms, matrix differentiation and regularization, Glaeser descent, the averaged-information theorem and its Walsh coercivity lemma, state realization, the general Gram-tail principle, the five-pair parameterized minimax formula and asymptotic limits retain written-proof scope. The cycle's ambient minimax interpretation is now formalized. The replay does not certify the full analytic paper end to end.

## Publication state

This revision is prepared for the authorized public GitHub repository. Use the immutable final GitHub commit in the delivery receipt when reproducing it. CertXiv activity is paused at the user's explicit direction. No venue submission, acceptance, publication identifier or external verification is claimed for this revision.

## Credit

Willy Nilsson directed and coordinated the work. ChatGPT performed the mathematical development, proof analysis, formalization, implementation, literature comparisons, internal review and writing under his direction. Established ingredients and earlier project results are attributed in the manuscript and prior-art review.
