# Final independent integration review

14 December 2026. **Verdict: pass; no mathematical blocker found.** This was a read-only review of the integrated math source, with all outputs and exact-check execution isolated under `exploration-round4-counterexamples/integration-review`. The source snapshot is identified in `source_hashes.json`.

## Reviewed scope

The manuscript abstract, introduction, integration order, scope discussion, attribution and formalization appendix; the complete sharp averaged-compression extension; the four-helper certificate and its dual appendix; and the signed rigidity, averaged-deficit, covariance-tail and graph-spectrum statements on which the new results depend.

## Mathematical checks

- **Common smoothing parameter.** For raw CMI, coefficient mass four and positive mass two give `||e|| <= sqrt((4H_delta/alpha)(u+8B_delta))+4sqrt(delta/alpha)`. Weighted Minkowski with total orbit mass `m4` and scalar budget `sum x E u=C4 D/2` gives exactly the displayed four-helper finite bound. The six scaled face inequalities at three helpers have mass one; their sum and Parseval factors give the displayed `D+6B_delta` and `sqrt(3delta/alpha)` terms. No pointwise-small-CMI restriction is used for these parameterized bounds.
- **Four-helper primal.** The 55 incomparable unordered pairs split into the stated five orbits. The scalar means give the exact two-equation budget `C=C(x)`, `B(x)=0`. The five invariant pieces of the high-Walsh space have the stated dimensions and eigenvalues. The critical two-by-two slack has positive diagonal entries and determinant `(356 Delta-1732 Delta^2-1)/6`, which vanishes at the stated radical value. All primal weights are nonnegative and their total is the stated `m4`.
- **Four-helper dual.** Both the rational identity and the one-parameter exact dual identity check. The dual coefficients are nonnegative on `0<=z<1`; the displayed `z_*` lies in that interval and produces `C4`. Symmetrizing arbitrary nonnegative pair weights preserves the exact scalar set-function identity and the Hilbert-frame inequality. This proves the claimed method optimum, not a quantum counterexample or a lower quantum optimum above one half.
- **Sharp-support results.** The occupied and nonfaithful terminal-sector reductions, adjacent-commutation/drop argument, double-kernel amplitude expansion, positive-opening path hypothesis, and new degree-two concentration corollary are consistent. The path-dependent remainders are not promoted to uniform bounds over arbitrary moving Markov backgrounds.
- **Pure-helper two-term theorem.** Exact singleton elimination, the product-distance estimate, common spectral contour, uniform singular-block bounds, weighted excitation formula, and logarithmic inversion are correct. Both sharp logarithmic coefficients and the constant `-1-log 2` in the biased-pair expansion check. Independence is explicit in the background extension.
- **Covariance scope.** The manuscript keeps affine Walsh residual, optimal mean tail and uniform maximum error distinct. The graph example supplies the required affine gap for tail sharpness. The isolated pure helper pair is explicitly not claimed to have a matching tail. General quantum sharpness at four or more helpers remains open outside the stated subclasses.
- **Attribution and formal scope.** Established Markov decompositions, closest-product stationarity, scalar self-bounding/Fourier methods, uniform intricacy and prior entanglement-fluctuation work are credited. New analytic and exact-SymPy results are not described as Lean verified.

## Mechanical corroboration

A verbatim copy of `tools/check_four_helper_certificate.py` was run in this isolated directory. All exact SymPy identities, basis decompositions, radical/rational primal data and dual identities passed. Its isolated receipt is `evidence/four-helper-certificate.json`.

Recursive source cross-reference checks found 118 unique labels and 131 reference uses, no duplicate labels, no undefined references and no undefined citation keys. The record is `cross_references.json`. A PDF/build review is outside this read-only mathematical review.

## Nonblocking wording clarification

In the three-helper constant-18 paragraph, “each of the six face gaps is at most 2D” refers to the scaled quantities `F_{ij,sigma}=u_{ij,sigma}/4`. Writing “each of the six scaled face gaps F_{ij,sigma}” would remove ambiguity: raw CMIs can be as large as 8D. The argument and constants already use the scaled quantities correctly.
