# Sharp averaged compression and pairwise extremality

14 December 2026. Research direction: Willy Nilsson. Mathematical development, implementation, internal review and writing: ChatGPT.

## The scientific advance

The previous version bounded the fluctuation geometry of all cuts in a quantum network by a small averaged information deficit. Its universal leading upper coefficient was 3/2, while explicit pair networks required at least 1/2. This round proves the matching half coefficient in several substantial classes and identifies a mechanism behind the extremal examples: at the boundary of entropy equality, pairwise excitation support produces the largest leading fluctuation error per unit of entropy deficit.

There are now three complementary proofs. Six conditional-information inequalities settle every state with three helpers. An operator inequality handles the support geometry at every fixed exact-equality background, including noncommuting supports and coherent changes between classical sectors. A closest-product argument makes the half coefficient uniform over every pure helper resource, with no regular-path or first-order assumption, and determines the next logarithmic term. These strengthen the same manuscript. The general quantum-network constant for four or more helpers remains open.

## Quantities and exact scope

For a cut consisting of terminal A and a helper subset S, write f(S)=S(rho_AS), and let v_S be its centered modular vector. The deficit is

\[
D=2^{-h}\sum_S f(S)-\frac{f(\varnothing)+f(E)}2
 =\frac12\mathbb E_S I(S:E\setminus S\mid A).
\]

Subtract the constant and single-helper Walsh components of the vector field. Its mean squared residual is R2. The remaining approximating vectors lie in a space of dimension at most h+1. The normalized covariance tail beyond h+1 directions is at most R2, but need not equal it. Every leading coefficient below multiplies D log(1/D), with finite dimensions fixed.

| Class | Proved coefficient | Boundary |
| --- | ---: | --- |
| Two or three helpers, arbitrary pure or mixed states | 1/2 | Universal and sharp for both R2 and optimal tail |
| Four helpers, arbitrary pure or mixed states | (261-12 sqrt(13))/433, approximately 0.5028484635 | Exact optimum of the specified positive-uncrossing proof method; the quantum optimum may be 1/2 |
| Any helper count, fixed equality state, C² purification path with positive first support deficit | 1/2 | Path-dependent remainder; arbitrary directions and all terminal sectors are covered |
| Any helper count, pure helper resource, optionally with an independent zero-deficit background | 1/2 | Uniform over all states and approaches to zero; two-term refinement below |
| Arbitrary quantum networks with five or more helpers | 3/2 | Existing general upper bound; pair networks still require at least 1/2 |

### Three helpers

For each pair of helpers and each fixed value of the remaining helper, divide the corresponding square-face conditional mutual information by four. The six resulting nonnegative functionals F have positive entropy-coefficient mass 1/2. Their exact scalar sum is 2D. Their modular-vector squared norms sum to

\[
2\sum_{|J|=2}\|\widehat v_J\|^2+6\|\widehat v_{123}\|^2.
\]

Applying the established signed bound with one common smoothing parameter therefore proves a stronger weighted estimate:

\[
R_2+2\|\widehat v_{123}\|^2
\le (1/2+o_d(1))D\log(1/D).
\]

The finite-parameter inequality remains valid when individual face gaps vanish. There is no exchange of nonuniform limits. The derivation is in [THREE_HELPER_HALF_BOUND.md](research/sharp-half/THREE_HELPER_HALF_BOUND.md).

### Every fixed equality background

At a pure equality state psi_0, let P_AS and P_BScomplement be the two marginal support projections for a cut, and define the double-kernel projection

\[
R_S=(I-P_{AS})(I-P_{B(E\setminus S)}),\qquad
G=\mathbb E_S R_S-\frac{R_\varnothing+R_E}{2},\qquad
H=\sum_{|J|\ge2}\widehat R_J^2.
\]

The proved operator inequality is **0 <= H <= G/2**. The established quantum Markov-star structure decomposes the conditioning terminal into classical sectors and local factors. In every occupied pair of terminal sectors, even when the labels differ, the projections have the form

\[
R_S=\left(I-\prod_{i\in S}P_i^+\right)
    \left(I-\prod_{i\notin S}P_i^-\right).
\]

The two projections on one local factor can fail to commute. Nevertheless neighboring cut projections commute. Their positive drops divide into two orthogonal groups, each bounded by R_S. The Walsh Dirichlet identity gives the factor 1/2. Sectors outside one terminal support obey the stronger factor 1/4; sectors outside both have zero deficit and zero higher energy. Coherence between sectors is retained throughout the operator proof.

For a C² normalized path psi(s)=psi_0+s phi+O(s²), set d_phi=<phi,G phi>. If d_phi>0, the actual Schmidt-matrix expansion gives

\[
D=s^2\log(1/s^2)d_\phi+O(s^2),\qquad
R_2=s^2\log^2(1/s^2)\langle\phi,H\phi\rangle
     +O(s^2\log(1/s^2)).
\]

The limiting ratio is exactly <phi,H phi>/d_phi <= 1/2. A near-extremal direction must suppress Walsh degrees above two, with an explicit positive-operator remainder. The proof and all-sector reduction are in [FIXED_MARKOV_RAY_THEOREM.md](research/sharp-half/FIXED_MARKOV_RAY_THEOREM.md) and [SUPPORT_OPENING_HALF_BOUND.md](research/sharp-half/SUPPORT_OPENING_HALF_BOUND.md).

### A uniform theorem and a sharp second logarithm

For a pure resource xi shared among the helpers, D is the average cut entropy because both endpoint entropies vanish. Choose a product vector with maximal overlap. The established stationarity argument removes every one-helper excitation exactly. In these coordinates,

\[
\xi=\sqrt{1-\gamma}|0\cdots0\rangle+\sqrt\gamma\,\phi,
\]

where phi has excitation support on at least two helpers. The entropy cost of every such direction is bounded below by 1/2. A fixed rank-one spectral gap makes the Schmidt expansion uniform over all directions, including moving ones. Small D also forces gamma to zero uniformly, through the singleton entropies and a product-projector union bound.

Writing q=log(1/D), this proves

\[
\boxed{R_2\le\frac D2(q+\log q)+O_{\mathbf d}(D).}
\]

An excitation supported on r helpers has entropy-weighted leading ratio **2^(1-r)**. The ratios are 1/2 for pairs, 1/4 for triples and 1/8 for four-helper excitations. A sequence reaching 1/2 must concentrate its closest-product excitation weight on pairs. This does not require the physical state to factor into independent pair resources.

A rare biased pair has the exact expansion

\[
R_2=\frac D2[q+\log q-1-\log2]+o(D).
\]

Both logarithmic coefficients are therefore sharp with an O(D) remainder. Tensoring with an independent zero-deficit background preserves D and R2 exactly, even if the background varies. A fixed background with h+1 nondegenerate affine fluctuation directions makes the optimal covariance tail match the two-term lower asymptotic. The bare pair itself has zero tail beyond h+1, so that qualification matters.

The full proof is [UNIFORM_PURE_HELPER_HALF_THEOREM.md](research/sharp-half/UNIFORM_PURE_HELPER_HALF_THEOREM.md). [CORRELATED_HIGHER_ORDER_WITNESS.md](research/sharp-half/CORRELATED_HIGHER_ORDER_WITNESS.md) gives a coherent single-excitation family whose first support deficit is zero but whose entanglement opens at fourth order. Its leading residual still attains 1/2 through emergent pair terms.

## Why four helpers require more

The four-helper calculation allows every incomparable cut pair, with arbitrary nonnegative weights. It asks for a Hilbert-space quadratic form dominating all high Walsh coefficients and an exact scalar entropy budget. Symmetry reduces that optimization to five orbit weights. Exact algebra gives the optimum

\[
C_4=(261-12\sqrt{13})/433>1/2.
\]

The primal certificate gives the universal quantum upper bound at four helpers. A matching dual proves optimality within this precisely defined method. Even the simpler rational dual forces C >= 883/1756 > 1/2. This is a proof-method obstruction. It is not a quantum state with residual above the half coefficient, and it does not rule out a more effective use of quantum compatibility or a different nonlinear argument.

The [main certificate](extensions/four-helper-certificate.tex), [dual proof](extensions/four-helper-certificate-appendix.tex) and [exact checker](tools/check_four_helper_certificate.py) are reproducible. The earlier correlated-random-uncrossing route and its own limitation remain in [FULL_UNCROSSING_OPERATOR.md](research/sharp-half/FULL_UNCROSSING_OPERATOR.md) as an exploration record.

## Verification and provenance

The analytic proofs received separate internal AI mathematical reviews. Exact SymPy arithmetic checks the three-helper face identities and the four-helper orbit, invariant-subspace, primal and dual identities. Direct quantum diagnostics use actual partial-cut Schmidt decompositions: 19 states and 95 smoothing checks for the three-helper bound; five four-helper Markov-background families; and 22 pure-helper examples across two through six helpers, together with the higher-order correlated ray and high-precision biased-pair expansion. Numerical samples are error detectors, not universal proofs.

The Lean development remains at 149 registered declarations. Its 18 attested inputs are unchanged. The new analytic, projection, Fourier and asymptotic results are written proofs and exact algebraic diagnostics; the previous finite Lean replay does not certify them end to end. Source hashes and current check results are recorded in [evidence/round4-release-checks.json](evidence/round4-release-checks.json).

The established inputs are explicitly credited: Hayden–Jozsa–Petz–Winter for the equality structure, Poulin–Hastings for its star form, Vondrák and the self-bounding literature for the scalar mechanism, and Carteret–Higuchi–Sudbery for closest-product stationarity. Earlier work already studied entanglement fluctuations near separability. The candidate contribution is the particular joint-cut operator geometry and its sharp uniform consequences. [PRIOR_ART.md](PRIOR_ART.md) records the bounded source review; priority and independent human review are not claimed.

The current sibling projects were recovered at [information-fluctuations aa820a6](https://github.com/WillyNilsson/information-fluctuations/tree/aa820a64142e3d80ebd78b2cdcfc0de102afa67a) and [OpenAIAnthropicMathExtensions ab3509b](https://github.com/WillyNilsson/OpenAIAnthropicMathExtensions/tree/ab3509bccf6494ba9f5da2e7687f85bdf7db9542). Their resource-constrained likelihood frontier and spectral conditional-information work are related context. This result uses a different object, the whole field of cut modular vectors, and supplies a concrete connection through support openings and the distribution of entropy cost among interaction orders. It does not settle their operational many-copy network-rate questions.

## Remaining research target

Determine whether the coefficient 1/2 is universal for arbitrary fixed-dimensional networks with four or more helpers. The first unresolved families include mixed or coherent Markov backgrounds with collapsing nonzero spectra and directions whose first support cost vanishes. The pure-resource theorem resolves such degeneracy within its class, but a general state need not split into that resource and an independent equality background.

Any proposed counterexample must report both the Walsh residual and the optimal normalized covariance tail. A failure of the half bound for the former would not automatically disprove it for the latter. Any proposed proof must control its remainder uniformly as background ranks and spectral scales change. The exact four-helper frame barrier explains why simply retuning positive weights in the existing scalar argument cannot complete the half-coefficient proof.

CertXiv remains paused at the user's direction. This is an authorized GitHub research release with a strengthened manuscript and explicit verification boundaries.
