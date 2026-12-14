# Prior art and current parallel work

13 December 2026. Bounded source review for the near-minimum-cut fluctuation project.

## Current public sources recovered

The comparison used a checkout pinned to
`8b16271d0b752905a9c5b460df477c59af85dcd8` of
[OpenAIAnthropicMathExtensions](https://github.com/WillyNilsson/OpenAIAnthropicMathExtensions/tree/8b16271d0b752905a9c5b460df477c59af85dcd8).
The most recent commit, at 22:04 UTC, concerns the unique-flat-cut endpoint and
the finite exact flow law. The preceding commits develop growing helper groups
and simultaneous local helper measurements.

In `notes/assistance.tex`, Section 4, lines 573–655 of this pin, the paper already
derives the exact zero-defect vector identity for entropy-minimizing cuts,
their distributive-lattice representation, covariance rank at most h+1, and
weighted-closure evaluation of the Gaussian minimum. These exact statements
must be cited as earlier work of the project, not rediscovered here.

Section 12 also already treats a unique flat minimizing cut and gives sources
with identical spectra at every separating cut but different limiting
fidelities. A claim merely that cut spectra do not determine the operational
answer would duplicate this source. The unrestricted vanishing-error capacity
of the crossed seven-site example is still explicitly open in its README.

The separate completion branch
`research/information-unification-verification-20261213-completion`, pin
`e5900af18b338b9b95fa8eee762286a640919f43`, develops physical-resource and
capacity-moment inequalities, exact quantum constructions, operational
finite-copy testing and the exceptional-qubit frontier. Its README and named
research notes inspected here contain no near-minimum-cut covariance stability
theorem. Five exact public documents were inspected in that comparison; the
review copies are not part of this standalone release.

## Yang: the gap-free modular second-moment ingredient already exists

Tai-Hsuan Yang, *Modular commutator as a robust topological invariant and
approximate Markovianity*, [arXiv:2609.09019v1](https://arxiv.org/abs/2609.09019v1),
8 September 2026. The actual primary PDF was downloaded from arXiv and read;
its SHA-256 is `0e906070bc27f2d607787d163df5802fea806dbe4b99279a028f6bd062f2c9c2`.
Theorem 2.1, pp. 6–8, supplies, for natural logarithms and 0<u<=1/2,

    ||Delta rho^(1/2)||_2
      <= 14 sqrt(u [1 + log(d_AB d_BC) + log(1/u)]),

where `Delta=K_AB+K_BC-K_B-K_ABC` and `u=I(A:C|B)`.
The endpoint at u=0 vanishes. No lower spectral bound on the original state
is assumed. The proof uses depolarization, a classical eigenbasis-overlap law,
a scalar second-moment inequality and CMI continuity. Its large-u branch uses
a separate dimension estimate with a stated small-dimension convention;
our small-defect application should state its range explicitly.

Consequently, a spectral-free CMI-to-modular-defect estimate must not be a new
claim of this project. The proposed contribution uses this established bound
to control the *joint cut covariance* of an entire near-minimum family.

## The sharp separator mechanism is established combinatorics

Nikhil R. Devanur, Shaddin Dughmi, Roy Schwartz, Ankit Sharma and Mohit Singh,
*On the Approximation of Submodular Functions*,
[arXiv:1304.4948](https://arxiv.org/abs/1304.4948).
Theorem 1.1 and its proof, pp. 5–6 of the primary PDF, use pair-separating sets
and the reconstruction

    S = union_(u in S) intersection_(v outside S) T_uv.

Nonnegative submodularity bounds the value by the sum of separator values,
leading to the sharp n^2/4 directed-cut approximation factor. The paper's
headline statement assumes zero values at the empty set and universe.
The same interior separator proof applies to our lattice-closure question;
the endpoint term h and the explicit generated-family formulation need to
be presented as a refinement/corollary of this mechanism, not a new technique.

Jan Vondrak, *Symmetry and Approximability of Submodular Maximization
Problems*, [author PDF](https://theory.stanford.edu/~jvondrak/data/submod-symmetry-SICOMP.pdf),
Appendix C, final paragraph, p. 36, already uses the complete directed
bipartite cut with value one on partition-matroid bases and value n^2/4 at
the full first part. Its selected bases are our one-first-part/all-but-one-
second-part family. Thus the abstract directed-cut lower example also has
prior art. Our physical pure-pair realization and its explicit covariance
spectrum are the additional constructions to assess.

## Other nearby literature

Kalton–Roberts and subsequent approximate-modularity results concern stability
of set functions and measures. They are relevant to the generic language of
approximate valuations. We did not rely on an unverified vector-valued version
or claim that approximate modularity itself is a new subject.

Cheng, Lancien, Penington, Walter and Witteveen, *Random tensor networks with
nontrivial links*, [arXiv:2206.10482v2](https://arxiv.org/abs/2206.10482v2),
already analyze competing minimal cuts and limiting entanglement spectra.
Their model and operational statement differ from the present near-cut
covariance-compression question. This source is relevant background, not a
proof of absence of overlap.

## Proposed novelty boundary

The candidate contribution is the quantitative stability of the earlier
exact cut-fluctuation dimension bound: a near-optimal entropy-cut family
admits an h+1-dimensional covariance approximation with an explicit error,
including singular marginals. It combines established modular control with
a controlled lattice closure and a vector-valued reconstruction.

An explicit six-helper pure-pair network supplies the matching small-defect
order. Its nine selected cuts have a covariance factor with eigenvalues
43 (once), 10 (four times), and 4 (four times). The incidence matrix uses
the fact that Alice--v crosses exactly when v is excluded from the cut;
its covariance divided by V is 4I+2R+2C+3J, with diagonal entries 11.
After multiplying by the single-pair information variance V, the normalized eigenvalue tail beyond
rank seven is 8V/9. If the cut entropy gap is epsilon=2H(p), then
V/[epsilon log(1/epsilon)] tends to 1/2 as p tends to zero. This prevents a
uniform O(epsilon) bound in the spectral-free setting and matches the
epsilon log(1/epsilon) order supplied by Yang's estimate at fixed network
size. The graph-to-state and asymptotic arguments require full written
proofs; the separate Lean file certifies the exact finite covariance algebra.

This bounded search found no matching theorem stated for near-minimum cut
covariance compression. It does not establish priority. A manuscript should
identify Yang's analytic estimate, the separator argument and the directed
bipartite example explicitly, and reserve its new claim for the combined
network statement and the stated sharpness result.
