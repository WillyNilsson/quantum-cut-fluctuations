# Prior-art comparison for the averaged-deficit and graph extensions

14 December 2026. This is a bounded primary-source review, not an exhaustive novelty or priority certification. Exact source metadata and retrieval references are in `SOURCE_INDEX.json`.

## What the sources establish

**The averaged mutual-information measure already exists classically.** Buzzi and Zambotti define intricacies as weighted averages of mutual information across complementary subsets. Their uniform intricacy has coefficients 2^(-h). Their section 3.3 distinguishes this from the Edelman–Sporns–Tononi neural-complexity weights, which are uniform over subset sizes after averaging within each size. When the conditioning system A is trivial and the helper variables are classical,

2D = 2 E_S H(X_S)-H(X_E) = E_S I(X_S:X_(E\\S))

is exactly their uniform intricacy. For classical conditioning A, 2D is the expectation over A of that quantity for the conditional distribution. In the quantum theorem it is a conditional quantum analogue. The paper should credit this antecedent and make no new-measure claim. Primary source: [Buzzi–Zambotti, Ann. I.H.P. 48 (2012), 343–367](https://www.numdam.org/articles/10.1214/11-AIHP416/), DOI 10.1214/11-AIHP416; uniform-weight definition inspected in [PDF section 3.3](https://www.numdam.org/item/10.1214/11-AIHP416.pdf).

**Approximate modularity and Walsh analysis are established topics.** Feige, Feldman, and Talgam-Cohen study scalar functions satisfying the modularity identity up to a uniform error and their approximation by modular functions, revisiting Kalton–Roberts. Their abstract also explicitly identifies a Hadamard-transform-based learning procedure. Thus neither the general idea of near modularity leading to approximate linear structure nor the introduction of a Walsh transform is a defensible novelty claim. Primary source: [Approximate Modularity Revisited](https://arxiv.org/abs/1612.02034), journal DOI 10.1137/18M1173873.

**Submodular Fourier concentration is also established.** Feldman and Vondrák prove low-degree L2 approximation results for scalar bounded submodular and XOS functions. Their paper discusses noise sensitivity, self-bounding properties, and earlier dimension-independent approximation bounds. The new theorem instead fixes degree one and controls the higher-degree energy of a Hilbert-space-valued entropy-gradient field using a small scalar information deficit. The dependence on D and its logarithm comes from singular entropy gradients, not from applying a scalar range-normalized Fourier theorem to f. Primary source: [arXiv:1504.03391](https://arxiv.org/abs/1504.03391), [author PDF](https://vtaly.net/papers/FV_SubmodL2.0815.pdf).

**A particularly relevant recent scalar result must be acknowledged.** Chang and Chen, *Talagrand-type correlation inequalities for supermodular and submodular functions on the hypercube*, DOI 10.1016/j.jcta.2026.106243, establish scalar correlation inequalities and use second-difference/semigroup arguments to isolate Fourier levels at least two. The primary publisher extraction gives the abstract and theorem descriptions; direct page opening failed, so this review does not certify every detail of that paper's proof. It is closely related methodological background, but the inspected statement concerns scalar functions and correlations. It does not state a quantum modular-vector covariance compression theorem. Primary [publisher page](https://www.sciencedirect.com/science/article/pii/S0097316526000865).

## Contribution that remains after this comparison

A suitably narrow claim is:

> A single averaged conditional-mutual-information deficit controls the mean squared energy above affine degree in the complete family of centered cut modular Hamiltonians. An explicit regularization bound gives leading coefficient at most 3/2 at fixed output dimension, without a pointwise small-CMI assumption; independent pair networks have exact covariance spectra and show that the coefficient cannot be below 1/2.

The proof combines existing entropy-inequality rigidity from version 2 with a vector-valued random-uncrossing coercivity estimate. The new quantitative target is the joint fluctuation geometry, not the scalar entropy profile. The shared regularization parameter is essential to make the average deficit suffice uniformly; substituting a small-gap estimate separately for every cut pair would leave a genuine hypothesis gap.

The exact graph-family spectrum is a useful explicit proposition. Its derivation uses elementary tensor-factor orthogonality and Walsh characters; it should not be presented as a newly discovered graph transform. The full-cube covariance spectrum depends only on helper and edge counts for the specified equal-resource construction, while the near-minimum tolerance depends on MaxCut. No matching modular-vector spectral formula was found among the targeted primary sources inspected. This is limited search evidence, not proof of first priority.

## Scope and language to preserve

- Say “conditional analogue of half the uniform intricacy” if naming D by its historical connection; avoid identifying it with the original neural-complexity normalization.
- State that 3/2 is a proved upper coefficient and 1/2 is a lower obstruction. The universal optimal coefficient is unresolved in this work.
- State “mean squared error” and “normalized covariance tail”; the general theorem does not prove a helper-independent maximum over cuts.
- The graph-family maximum error has a separate direct argument and the same leading coefficient as its optimal mean error. This fact does not extend automatically to arbitrary quantum states.
- Do not call m/(4 MaxCut(G)) an SDP integrality gap: it is half the random-cut/optimal-cut ratio.
- Do not claim that weighted graphs or helper-only GHZ resources beat 1/2; the written estimates rule that out in those independent-resource classes.
- Avoid claiming a universal classification by graph or hypergraph resources. General quantum support perturbations can be noncommutative, and the tested special families do not settle that issue.
