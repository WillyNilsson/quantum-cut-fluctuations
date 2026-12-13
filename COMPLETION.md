# Continuation and publication record

This package continues the interrupted near-minimum quantum-cut fluctuation project. Its research manuscript is dated 13 December 2026. The public repository created for this release is [WillyNilsson/quantum-cut-fluctuations](https://github.com/WillyNilsson/quantum-cut-fluctuations).

## Recovered stopping point

The interrupted work had a complete written main argument, an explicit six-helper sharpness family, finite Lean components, exact physical-network checks and numerical diagnostics. Its combined fresh kernel replay, final verification receipt, formalization appendix, PDF production and publication packaging were unfinished. Earlier successful component builds did not establish the outcome of that combined replay.

## Completed during continuation

The written proof received a separate AI mathematical review. No mathematical blocker was found. The review identifies the exact original manuscript hash; it does not claim independent human peer review or priority.

The manuscript now specifies binary lattice operations, names Wasserstein-1 in the Gaussian coupling bound, and gives the actual fixed local dimensions of the lower-bound construction: nine qubits at each terminal and six at each helper. The conflicting LaTeX macro was renamed so the manuscript can be typeset. The formalization appendix now identifies all four finite components, the 41-declaration registry, dependency pins and the remaining written bridges, including the generated-lattice-to-poset identification. The abstract states the scope of the finite checked components and the written analytic arguments.

The package now includes a self-contained README, BibTeX references, certXiv configuration and explicit verification commands. Exact incidence and rational-spectrum checks passed in five finite network sizes; optional matrix diagnostics checked 15 perturbed quantum states. The six-helper spectrum refers to nine selected cuts; the complete near-minimum family has 24 cuts. Both the manuscript and README preserve this distinction.

## Verification and publication status

**The combined verification passed.** `evidence/receipt.json` records completion at 2026-12-13 23:06:42 UTC. Strict compilation completed 1,860 jobs; all 41 registered declarations passed the axiom audit; and the full `leanchecker --fresh -v NearMinimum` replay exited successfully after 419.522 seconds. Every recorded proof-source hash remained unchanged. Only `propext`, `Classical.choice` and `Quot.sound` occur in the audited declaration dependencies.

The ten-page PDF has been built and visually inspected. Exact Python network checks and all 15 optional quantum-state diagnostics passed. The release includes the complete source, pinned dependencies, exact declaration registry, logs, receipts, and the mathematical review.

This source snapshot is prepared for the public repository named above. Its immutable GitHub commit is the publication identifier to use when citing or reproducing it. A certXiv submission is separate: the repository configuration alone does not establish a venue submission, acceptance, AI review outcome, or external replay. Any such outcome must be read from its actual publication receipt.

## Mathematical and formal boundary

The written theorem gives a uniform h+1-dimensional approximation and a normalized covariance-tail bound of order `epsilon log(1/epsilon)` at fixed helper count and dimensions. The lower family attains that order. The finite Lean results cover generated-family loss bounds, reconstruction and span bounds on already-given finite-poset ideals, and exact rational covariance algebra. Quantum entropy, the analytic modular bound, the lattice-to-poset bridge, general Gram-tail optimization, Gaussian estimates, state realization and asymptotics retain written-proof scope. The Gaussian statements concern a mathematical proxy, with no new operational central-limit theorem claimed.

Willy Nilsson directed the work. ChatGPT performed the mathematics, formalization, internal review, implementation and writing under his direction.
