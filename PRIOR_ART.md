# Prior art and contribution boundary

14 December 2026. Bounded source review for *Information fluctuations near saturation of entropy inequalities*.

## What the strengthened paper proposes

The main claim is an explicit fluctuation bound for any affine combination of entropies of fixed finite quantum-channel outputs that is universally nonnegative on the specified state domain. The positive entropy-coefficient mass determines the optimal universal logarithmic leading coefficient. All-negative combinations admit a linear deficit bound. Independent valid constraints then suppress joint covariance directions with an explicit conditioning factor.

The network application now determines the optimal universal two-helper leading constant 1/4. Its five-pair family has a fixed positive entropy baseline and exact uniform squared error TV/(4T+V) for 0<V<=3T. A four-pair cycle gives a minimal-helper example with exact error V/7. The earlier near-minimum-cut theorem and larger covariance family remain applications.

The third-round theorem uses the averaged conditional-information deficit D to control all-cut modular-vector fluctuations outside h+1 directions, even in the presence of arbitrary modular entropy trends. The explicit estimate is 54D[1+log d+log(3/D)], and the proved leading upper coefficient is 3/2. Independent pair networks give lower coefficient 1/2. The exact universal constant is open. The statement concerns mean squared error over the full Boolean cut cube; it does not assert an equally strong maximum-error bound or a constant-factor bound for arbitrary sparse selected families.

These are candidate original contributions. The bounded review found no matching theorem in the inspected sources. It does not certify priority or replace expert review.

## Established analytic ingredients

**Glaeser inequality.** Ghisi and Gobbino, *Higher order Glaeser inequalities and optimal regularity of roots of real functions*, [arXiv:1107.2694v2](https://arxiv.org/abs/1107.2694v2), Eq. (1.1), state the classical nonnegative-function gradient self-bound. The descent argument in this paper is an application of this established fact. The paper does not claim that self-bounding gradients are new. Smooth-loss analogues are discussed by Srebro, Sridharan and Tewari, [arXiv:1009.3896v2](https://arxiv.org/abs/1009.3896v2).

**Entropy in amplitude coordinates.** Ruskai and Yard, *Local Additivity Revisited*, [arXiv:2111.11385v4](https://arxiv.org/abs/2111.11385v4), use amplitude-matrix entropy derivatives, stationarity and rank-deficient analysis. Hayden, Leung and Winter, *Aspects of generic entanglement*, [quant-ph/0407049](https://arxiv.org/abs/quant-ph/0407049), Lemma III.2, give entropy regularity on the pure-state sphere. Our proof includes its own estimates for constants, sign-dependent curvature and arbitrary fixed channels; the underlying calculus is established.

**Exact modular identities.** Casini, Teste and Torroba, *Modular Hamiltonians on the null plane and the Markov property of the vacuum state*, [arXiv:1703.10656v4](https://arxiv.org/abs/1703.10656v4), Section 7.1, Eq. (7.2), discuss strong-subadditivity saturation and modular identities, with earlier equality references. Exact stationarity at a universally nonnegative entropy minimum is not claimed as a new principle.

**Prior linear varentropy suppression.** Boes, Ng and Wilming, *The Variance of Relative Surprisal as Single-Shot Quantifier*, [arXiv:2009.08391v3](https://arxiv.org/abs/2009.08391v3), [PRX Quantum 3, 010325](https://doi.org/10.1103/PRXQuantum.3.010325), Result 3 and Theorem 12, imply in natural logarithms the special-case bound V(rho)<=2(1+ln d)(ln d-S(rho)), with an additional quadratic improvement. Thus the qualitative fact that single-state varentropy vanishes linearly near maximum entropy is prior work. Our all-negative theorem treats sums of channel entropies and arbitrary valid offsets; its single-state phenomenon is explicitly credited.

**Earlier CMI estimate.** Yang, *Modular commutator as a robust topological invariant and approximate Markovianity*, [arXiv:2609.09019v1](https://arxiv.org/abs/2609.09019v1), Theorem 2.1, already supplies a spectral-gap-free CMI-to-modular-second-moment estimate with logarithmic small-defect scale. It was the analytic input to the earlier cut-specific version. The strengthened paper proves a general channel-entropy theorem and obtains an improved centered CMI constant and range as a corollary. CMI control without a spectral gap is not claimed as a first discovery here.

## Existing combinatorial and project results

The earlier project manuscript [Reliability of entanglement distillation with many helpers](https://github.com/WillyNilsson/OpenAIAnthropicMathExtensions/blob/8b16271d0b752905a9c5b460df477c59af85dcd8/notes/assistance.tex) already proves the exact minimizing-cut vector valuation, lattice representation and covariance-rank bound. The present paper extends those exact results to near minima and now derives them from a broader analytic theorem.

The separator construction is established in Devanur, Dughmi, Schwartz, Sharma and Singh, *On the Approximation of Submodular Functions*, [arXiv:1304.4948](https://arxiv.org/abs/1304.4948), proof of Theorem 1.1. The directed complete-bipartite obstruction occurs in Vondrak, *Symmetry and Approximability of Submodular Maximization Problems*, [author manuscript](https://theory.stanford.edu/~jvondrak/data/submod-symmetry-SICOMP.pdf), Appendix C. The lattice-closure formulation and physical covariance calculations are presented with this attribution.

The detailed source comparisons for the earlier cut version, including primary-PDF locations and the pinned parallel project checkout, are preserved in [prior-art-cut-version.md](evidence/prior-art-cut-version.md). They describe that historical version, whose analytic input and remaining formal gaps have since changed.

## Nearby work and limits of the comparison

**Averaged mutual information is established.** Buzzi and Zambotti, *Mean mutual information and symmetry breaking for finite random fields*, [Ann. Inst. H. Poincare Probab. Statist. 48 (2012), 343–367](https://doi.org/10.1214/11-AIHP416), classify intricacies, weighted averages of mutual information across complementary subsystems. Their earlier manuscript is [arXiv:0908.1006v3](https://arxiv.org/abs/0908.1006v3). With a trivial conditioning terminal and classical variables, twice our D is their uniform intricacy. The contribution proposed here is control of quantum modular-vector geometry from this conditional average, not invention of an averaged information measure or a claim about consciousness.

**Approximate modularity and Fourier approximation are established subjects.** Feige, Feldman and Talgam-Cohen, *Approximate Modularity Revisited*, [arXiv:1612.02034](https://arxiv.org/abs/1612.02034), [DOI10.1137/18M1173873](https://doi.org/10.1137/18M1173873), study scalar uniform modular stability and learning. The paper's finite Walsh expansion and orthogonality are standard tools. Its correlated-pair coercivity estimate is proved directly, and the proposed novelty is the quantum entropy-to-covariance consequence rather than a blanket first claim about modular stability or Fourier concentration.

The internal primary-source index [entropy-rigidity-sources.json](evidence/entropy-rigidity-sources.json) records exactly which full texts, sections or abstracts were inspected. Adjacent sources include entropy saturation/recovery and entropy-cone faces. An abstract-only comparison is not treated as a full-text exclusion of overlap. Classical inequalities are applied through fixed dephasing/coarse-graining channels; arbitrary classical entropy inequalities are not assumed valid for noncommuting quantum marginals.

A tempting helper-independent reconstruction route also has a known limitation: Kochanek, *Stability of vector measures and twisted sums of Banach spaces*, [arXiv:1208.4755](https://arxiv.org/abs/1208.4755), Corollary 4.4, rules out the unrestricted Hilbert-valued version of uniform approximate-additive stability. The [literature note](evidence/vector-stability-literature-note.md) states the boundary. This does not exclude quantum-specific low-rank approximation improvements.

## Review evidence and scientific status

The independent AI analysis [entropy-rigidity-review.md](evidence/entropy-rigidity-review.md) checks the general theorem, singular-state smoothing, channel pullback and covariance consequence. [signed-rigidity-review.md](evidence/signed-rigidity-review.md) separately checks the sign-sensitive curvature calculation and leading coefficient. A further review checks the two-helper sharp constant and exact minimax formula. No independent human review is claimed.

The main analytic results have complete written proofs. Lean certifies the explicitly registered finite cut-lattice, reconstruction, matrix-arithmetic and ambient Hilbert-space approximation statements, including the cycle's exact minimax formula. It does not certify the entropy theorem, averaged Walsh analysis, state realization or asymptotic arguments end to end. The direct-state diagnostics and exact rational checks are reproducible error detectors, not substitutes for those proofs.
