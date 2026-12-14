# Independent bounded audit of the fixed-Markov support theorem

14 December 2026. Reviewed `../exploration-round4-entropy/FIXED_MARKOV_RAY_THEOREM.md` in full. No mathematical blocker found.

- The Markov-star structure follows from vanishing of every nonnegative CMI in D. Its established decomposition is properly attributed to Poulin and Hastings, Appendix A, Theorem 2, arXiv:1012.2050, which recursively uses HJPW. I opened the primary paper independently.
- Canonical purification and support restriction give the stated joint A/B sector decomposition. Distinct supported labels j,k are allowed. Every support projector is block diagonal, so coherent sums across sectors are covered without dephasing.
- For occupied sectors, the adjacent projection fields commute by the four other-site support sectors. Positive drops split into selected and unselected families of mutually orthogonal projections, each dominated by R_S. The averaged flip identity has the correct factor four in the Walsh Dirichlet expression. The operator bound H<=G/2 follows.
- On one-sided unsupported terminal sectors, common eigenblocks reduce to OR indicators. The stated G_r=1/2-2^-r, H_r=2^-r-(r+1)4^-r and H_r<=G_r/4 are correct, including the affine r=0,1 endpoints. The doubly unsupported sector is constant and contributes zero.
- In the C² amplitude expansion, the isolated large singular spectrum permits fixed-gap C² spectral projections. Differentiating Q_L(s)M(s)P_R(s)=0 gives the correct double-kernel derivative Q_LNQ_R. Factoring the small block as sC(s) yields the entropy and modular-amplitude logarithmic terms. Boundedness of x log x and sigma log sigma at zero handles additional singularities of C(s) without a spectral-gap assumption there.
- The first derivative of D vanishes at its global minimum. Exact base affine reconstruction removes the zero-order high Walsh coefficients. The error orders O(s²) for D and O(s² log(1/s²)) for R_2 are correct.
- The ratio conclusion requires d_phi>0. The draft states this and does not pass path-dependent constants through moving-background or degenerate-tangent limits.
- The best covariance tail is bounded by the Walsh residual, but equality is not asserted without an affine-rank condition. This distinction is maintained.

Direct actual-state diagnostics are in `check_actual_markov_rays.py` and `actual_markov_rays.json`. They cover supported off-diagonal sectors, nonfaithful terminals, a coherent combination of those sectors, a d_phi=0 rare-flag family, and a genuinely quantum product star, all with four helpers. They verify the predicted logarithmic coefficients by direct partial-cut Schmidt decompositions. These finite checks are diagnostics, not the proof.
