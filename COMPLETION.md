# Strengthened research and publication record

14 December 2026. Project: *Information fluctuations near saturation of entropy inequalities*. Public repository: [WillyNilsson/quantum-cut-fluctuations](https://github.com/WillyNilsson/quantum-cut-fluctuations).

## What was completed after the interrupted cut-specific result

The original written stability argument, six-helper sharpness example and 41-declaration finite core were recovered and checked. That first source snapshot was published on GitHub. Its exact minimizing-cut precursor is separately attributed in the manuscript.

The continuation then established a more general theorem for affine combinations of fixed channel-output entropies. If the combination is universally nonnegative, the centered pulled-back modular variance is bounded by its deficit, coefficient masses and largest output dimension. The explicit estimate permits singular states. A one-sided curvature refinement gives the optimal universal logarithmic leading coefficient equal to the positive entropy-coefficient mass; all-negative combinations satisfy an all-deficit linear bound. A conditioned covariance consequence handles several independent inequalities. Mixed states are covered under validity on all density operators.

For two-helper networks, the continuation determines the optimal universal leading squared-error coefficient 1/4. The five-pair example attains it with a fixed positive minimum-cut entropy and has exact uniform error TV/(4T+V) when 0<V<=3T. A four-pair cycle has exact uniform error V/7. The earlier larger family remains as an example with a completely explicit growing covariance spectrum. This strengthens the same paper.

## Independent checks

Separate AI reviews checked the original cut proof, the new general entropy theorem, the signed refinement, and the sharp two-helper construction. The two-helper review independently verified the covariance, inverse, spectrum, cube maximization and ambient-subspace argument. The integration review checks all theorem interfaces, constants, hypotheses, citations and source hashes. These are internal AI reviews; no independent human review or exhaustive priority search is claimed.

The reproduced computational checks comprise five original exact network sizes, the four-cycle exact rational certificate, six rational five-pair parameter cases, eight scalar asymptotic diagnostic points, three direct five-pair quantum states, 43 general entropy/channel cases and 15 near-cut perturbed-state diagnostics. The largest direct five-pair covariance discrepancy was 6.66e-16; the largest finite-difference gradient discrepancy in the entropy checks was 2.93e-9. Floating-point results are error detectors supplementary to the proofs.

## Finite formal coverage

The missing finite set-lattice bridge is now formalized. Lean constructs the membership-class partial order from the actual generated cut family, proves its order isomorphism with the ideal lattice, and gives direct common-space compression. Baseline subtraction and the empty-ground case are included. The expanded bridge's 87-declaration package passed strict compilation, its axiom audit and a full fresh imported-environment replay on 14 December 2026. That replay took 700.676 seconds. The final registry adds eighteen four-cycle theorems, for 105 declarations across eight implementation modules. Its combined verification is recorded separately in the final receipt.

**The final combined verification passed at 2026-12-14T00:33:35.191378+00:00.** Strict compilation completed 1,865 jobs in 78.197 seconds; all 105 registered declarations passed the axiom audit in 33.004 seconds; and the full fresh imported-environment kernel replay passed in 315.956 seconds. All 15 recorded input hashes, including the registry and verification script, remained unchanged.

The authoritative final verification record is [evidence/receipt.json](evidence/receipt.json); it gives the exact audited declaration count, source-input hashes, commands, successful exit codes and log hashes. [formal-claims.json](formal-claims.json) maps every declaration to its implementation. The only permitted axioms are propext, Classical.choice and Quot.sound. The project pins Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474.

Quantum entropy/logarithms, matrix differentiation and regularization, Glaeser descent, state realization, the general Gram-tail principle, the ambient minimax interpretation and asymptotic limits retain written-proof scope. The finite replay does not certify the full analytic paper end to end.

## Publication state

GitHub publication and certXiv submission are separate. Use the immutable final GitHub commit in the delivery receipt when reproducing this version. The authenticated certXiv account was successfully connected after explicit approval of its bundled author scope. Its account response currently reports zero remaining new-paper slots in the rolling 24-hour limit. The prepared submission uses the finished paper and exact public source; the venue preview receipt records any remaining blocker. No venue acceptance, publication identifier or external verification is claimed without an actual receipt.

## Credit

Willy Nilsson directed and coordinated the work. ChatGPT performed the mathematical development, proof analysis, formalization, implementation, literature comparisons, internal review and writing under his direction. Established ingredients and earlier project results are attributed in the manuscript and prior-art review.
