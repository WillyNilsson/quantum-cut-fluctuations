# Information fluctuations near saturation of entropy inequalities

An entropy inequality constrains mean information. This paper proves that a universally valid inequality close to equality also constrains the fluctuations of its associated information observable. Several independent inequalities therefore force several directions of the joint covariance to become small. The result applies to finite quantum channels, permits singular output states and has explicit constants.

For all cuts of a network with `h` helpers, a single average of conditional mutual information controls the covariance outside `h+1` real directions. This allows substantial additive trends in the cut entropies, with no additional helper-count factor in the error bound. A separate uniform theorem handles cuts near the minimum entropy. For **two helpers**, its **optimal universal leading constant is 1/4**, attained by a five-pair network whose minimum-cut entropy stays fixed and positive.

This is version 4, dated 14 December 2026, of the earlier *Fluctuation compression for nearly minimal quantum cuts*. The repository name is retained for continuity.

**Read:** [paper PDF](paper.pdf), [LaTeX source](manuscript.tex), [formal claim registry](formal-claims.json), [prior-art review](PRIOR_ART.md), [completion record](COMPLETION.md).

## General theorem

Let `Phi_j` be fixed finite quantum channels with output dimensions at most `d`, and suppose

$$
F(\psi)=b+\sum_j c_j S\bigl(\Phi_j(|\psi\rangle\langle\psi|)\bigr)\ge0
$$

for **every pure input state** in the stated input space. All logarithms are natural. Put

$$
a=\sum_j|c_j|,\qquad a_+=\sum_{c_j>0}c_j,\qquad
\sigma_j=\Phi_j(|\psi\rangle\langle\psi|),
$$

$$
v_j=\bigl(\Phi_j^*(-\log\sigma_j)-S(\sigma_j)I\bigr)\psi,
\qquad z=\sum_j c_jv_j.
$$

The logarithm is taken on the support and assigned zero on the kernel. For subsystem reductions these are the usual centered modular vectors. For general channels, the observable is pulled back to the input; its variance can differ from the output entropy variance.

For `0<F<=a/2`,

$$
\boxed{\|z\|^2\le18aF\left(1+\log d+\log\frac aF\right).}
$$

Exact saturation implies `z=0`, including singular outputs. A stronger, sign-sensitive estimate gives, for fixed coefficients and bounded output dimensions,

$$
\boxed{\limsup_{F\downarrow0}\frac{\|z\|^2}{F\log(a/F)}\le a_+.}
$$

The universal multiplier of `a_+` is sharp. A biased entangled binary pair saturates it for entropy nonnegativity; a conditional-mutual-information example saturates `a_+=2`. When every entropy coefficient is nonpositive, the logarithm can be removed:

$$
\boxed{\|z\|^2\le a(\log d+2)F\quad\text{for all }F\ge0.}
$$

The manuscript gives an optimizable nonasymptotic bound. Its proof regularizes each output, controls entropy derivatives in matrix-amplitude coordinates, and applies the classical Glaeser descent argument. The regularized entropy combination is not assumed to remain nonnegative; its possible negative displacement is explicitly included.

If the inequality is valid for **every density operator**, the statements extend to mixed input `rho`, using the corresponding centered observables acting on `rho^(1/2)` in Hilbert–Schmidt space. Purification leaves the output dimensions unchanged. Validity only on a selected symmetric family is insufficient. The manuscript gives counterexamples explaining the state-domain, dimension and channel-pullback requirements.

## Several entropy constraints

Suppose the rows of a real matrix `Q` specify `k` valid affine inequalities in `m` entropy coordinates. Let `r=rank Q`, and let `sigma` be its smallest nonzero singular value. If `E_l` is the variance bound above for row `l`, then the real covariance `C_jk=Re <v_j,v_k>` satisfies

$$
\sum_{j>m-r}\lambda_j(C)\le\sigma^{-2}\sum_{\ell=1}^k E_\ell.
$$

At simultaneous exact saturation, the covariance has rank at most `m-r`. The singular-value factor quantifies independence of the constraints. Nearly redundant inequalities cannot be counted as well-separated fluctuation constraints.

## Averaged conditional information controls fluctuation geometry

For each subset `S` of the `h` helpers, let `f(S)=S(rho_AS)` and let `v_S` be its centered modular vector. Write `d=dim H_AE`. Define

$$
D=2^{-h}\sum_{S\subseteq E}f(S)-\frac{f(\varnothing)+f(E)}2
 =\frac12\,\mathbb E_S I(S:E\setminus S\mid A)\ge0.
$$

The constant-and-linear Walsh approximation `w_S` lies in one real space of dimension at most `h+1`. Its mean squared residual satisfies

$$
R_2:=2^{-h}\sum_S\|v_S-w_S\|^2
\le54D\left(1+\log d+\log\frac3D\right),\qquad0<D\le3/2,
$$

and the sharper asymptotic estimate is

$$
\boxed{\frac1{2^h}\sum_{j>h+1}\lambda_j(C)\le R_2
 \le\left(\frac32+o_d(1)\right)D\log(1/D).}
$$

At `D=0`, every vector has the exact affine representation. The parameterized bound in the manuscript is valid for every `D`, covers pure and mixed states with singular marginals, and depends only on `D,d`. The dimension term can grow with the number of helpers; the theorem removes an additional explicit helper-count multiplier. It controls mean squared error over all cuts. A selected family of `m` cuts incurs the density factor `2^h/m`.

The hypothesis does not require the cut entropies themselves to be almost equal. An asymmetric five-pair example has a fixed nonzero entropy range while `D` tends to zero. Its optimal normalized covariance tail has leading coefficient `1/2` relative to `D log(1/D)`. The logarithmic order is necessary. The fourth research round closes the constant question in the following classes and narrows the unrestricted four-helper case.

The proof combines scalar submodularity, a Hilbert-valued Walsh inequality for correlated random uncrossing, and the signed quantum rigidity bound with one common smoothing parameter. The classical unconditioned information measure is established as uniform intricacy; the proposed contribution is its quantitative control of quantum fluctuation geometry.

## Sharp averaged compression and pairwise extremality

The leading coefficients below multiply `D log(1/D)`. All asymptotic statements keep the stated finite dimensions fixed.

| State class | Proved leading upper coefficient | Scope |
| --- | ---: | --- |
| Arbitrary pure or mixed states, two or three helpers | **1/2** | Uniform over all states and approaches to zero; optimal for both Walsh error and covariance tail |
| Arbitrary pure or mixed states, four helpers | **(261-12 sqrt(13))/433 = 0.5028484634…** | Uniform; optimal within the stated positive uncrossing frame method; the quantum optimum remains between 1/2 and this value |
| Arbitrary pure or mixed states, five or more helpers | **3/2** | General bound; lower coefficient 1/2 is attained by pair networks |
| Any number of helpers, a fixed exact-equality background and a C² purification path with positive first support deficit | **1/2** | Covers noncommuting supports, coherent classical-sector perturbations and unused terminal supports; constants may depend on the fixed background |
| Any number of helpers, a pure helper resource, optionally with an independent zero-deficit background | **1/2** | Uniform over all pure helper states, including moving directions and higher-order openings |

For three helpers the proof uses the six square-face conditional mutual informations divided by four, with their correspondingly scaled modular vectors. These scaled gaps sum to `2D`, while their squared modular-vector defects sum to twice the pairwise Walsh energy plus six times the triple energy. Thus the same proof more strongly controls the triple coefficient:

$$
R_2+2\|\widehat v_{123}\|^2
\le\left(\frac12+o_d(1)\right)D\log(1/D).
$$

For a pure resource shared only among the helpers, put `q=log(1/D)`. The stronger uniform result is

$$
\boxed{R_2\le\frac D2(q+\log q)+O_{\mathbf d}(D).}
$$

Both logarithmic coefficients are sharp. A weakly entangled pair has
`R2=(D/2)[q+log q-1-log 2]+o(D)`. In closest-product coordinates, a leading excitation involving exactly `r` helpers contributes the ratio `2^(1-r)` to the entropy-weighted leading error: `1/2` for pairs, `1/4` for triples, `1/8` for four helpers. A sequence attaining `1/2` must concentrate its leading excitation weight on pairs. This is a statement about interaction support; the state need not factor into independent pair resources. A coherent single-excitation family illustrates a sharp opening at fourth order even though its first support deficit vanishes.

The pure-resource theorem concerns the affine Walsh error. Its best covariance tail can be smaller, and is zero for a bare two-helper pair. Adding a fixed independent background with `h+1` nondegenerate affine fluctuation directions makes the same leading coefficient and logarithmic correction attainable by the optimal covariance tail.

The all-background support theorem rests on the operator inequality `H <= G/2`, with `H` the higher-Walsh energy of double-kernel support projections and `G` their endpoint-adjusted mean. Its proof combines the established quantum Markov-star decomposition with an explicit operator self-bounding argument. The unresolved general case involves four or more helpers, including degenerate directions and simultaneously collapsing background spectra outside the uniform pure-resource class. The exact four-helper frame barrier is a limitation of that proof method, not a quantum counterexample.

Complete proofs are in the [sharp averaged extension](extensions/sharp-averaged-compression.tex) and [four-helper certificate](extensions/four-helper-certificate.tex). The [discovery record](ROUND4_DISCOVERY.md) links the proof notes, checks, prior work and remaining question.

## Nearly minimal cuts

For terminals `A,B` and `h` helpers, let `f(S)` be the entropy on `A` together with the helpers in `S`, let `H=min f`, and generate `L` from the cuts with `f(S)<=H+epsilon` using binary unions and intersections. Empty unions and intersections are not silently added. Put

$$
c_0=0,\qquad c_h=\max\{h,\lfloor h^2/4\rfloor\}\ (h\ge1),
\qquad \eta=c_h\varepsilon.
$$

Let `d_U` be the dimension of the largest generated cut side. For `0<eta<=1`, set

$$
\kappa=12\sqrt{\eta\left(1+\log d_U+\log\frac2\eta\right)},
\qquad R=(h-1)_+\kappa.
$$

With `kappa=0` at `eta=0`, there is a real subspace `W` of dimension at most `h+1` with

$$
\max_{S\in\mathcal L}\operatorname{dist}(v_S,W)\le R.
$$

For any nonempty selected family of `m` cuts in `L`,

$$
\frac1m\sum_{j>h+1}\lambda_j(C)\le R^2.
$$

This improves the previous explicit cut bound and its permitted defect range. The manuscript also controls individual covariance entries, imaginary covariances and a coupled Gaussian proxy. Pure and mixed states are covered.

## Sharp two-helper constant

For two helpers, the optimal uniform squared error satisfies

$$
\mathcal R_\varepsilon:=\inf_{\dim W\le3}
\max_{S\in\mathcal L}\operatorname{dist}(v_S,W)^2
\le\left(\frac14+o(1)\right)\varepsilon\log(1/\varepsilon).
$$

The error term is uniform over states at fixed laboratory dimensions. If all four cuts occur, the incomparable cuts were both near-minimal generators, and their conditional mutual information is at most `2epsilon`. Subtracting one quarter of their single vector defect from each signed cut vector forces a rank-three relation. The sharp leading coefficient for conditional mutual information gives `1/4`.

**The coefficient cannot be reduced.** Place fixed biased pure pairs on `AP,PB,AQ,QB`, each with entropy `t>0` and variance `T>0`, and a weak pair on `PQ`, with entropy `epsilon` and variance `V`. The minimum cut entropy is the fixed value `2t`. The covariance spectrum is

$$
2T,\quad2T,\quad 2T+V\pm\sqrt{4T^2+V^2}.
$$

Its normalized tail beyond rank three is asymptotic to `V/4`, and `V~epsilon log(1/epsilon)`. For `0<V<=3T`, the exact optimal uniform squared error is

$$
\boxed{\mathcal R_\varepsilon=\frac{TV}{4T+V}.}
$$

A four-pair cycle gives a second explicit example, using only two qubits per laboratory. Its exact optimal uniform squared error is `V/7`. Two helpers are minimal: with zero or one helper, the number of cuts itself is at most `h+1`. The earlier six-helper, nine-selected-cut example is retained to display a larger exact covariance spectrum, with eigenvalues `43V` once, `10V` four times and `4V` four times.

## Formal verification and its boundary

The finite Lean development constructs the membership-class partial order **from the actual generated set family**, proves its order isomorphism with the lower-set lattice, and establishes the common-space theorem directly for that family. It also checks the baseline shift, the empty-ground case, the submodular closure bound, vector reconstruction, dimension bounds and exact finite covariance certificates.

The final registry contains **149 declarations: 123 theorems and 26 authored definitions, abbreviations or structures**, across eleven implementation modules. The new geometric layer constructs the quarter-defect common subspace and proves actual point-to-subspace distance bounds. It also proves the cycle's exact minimax value `V/7` over every ambient finite-dimensional competitor of dimension at most three, including attainment, arbitrary real isometric embeddings, and `V=0`. The cycle characteristic polynomial is checked by exact Python arithmetic.

The dependency pins are Lean **4.33.1** and Mathlib **0df444a360eaa60ab8c11dca51a86af692955474**. [The registry](formal-claims.json) lists each audited declaration. [The verification receipt](evidence/receipt.json) records source hashes, build and axiom checks, and a fresh imported-environment kernel replay. The allowed axioms are `propext`, `Classical.choice` and `Quot.sound`.

**The recorded Lean verification passed:** strict build (2,389 jobs), all 149 registered axiom checks, and the full fresh imported-environment kernel replay. The replay took 346.593 seconds. The fourth research round leaves all 18 recorded formal inputs unchanged. [The geometric formalization report](ROUND3_FORMAL_REPORT.md) states the exact theorem interfaces.

The entropy calculus, Glaeser descent, general channel and mixed-state arguments, averaged-information theorem and its Walsh lemma, all new sharp averaged-compression and support-opening theorems, general covariance-tail principle, five-pair parameterized minimax formula, quantum-state realization and small-defect asymptotics retain written-proof scope. The Lean replay does not establish the analytic paper end to end. Separate AI mathematical reviews and numerical diagnostics are recorded as internal checks; no independent human peer review is claimed.

## Reproduce

The original exact network verifier and the new five-pair verifier use the Python standard library:

```bash
python3 verify.py
python3 tools/check_five_pair.py
```

The full Lean verification is:

```bash
cd Proof
lake exe cache get
cd ..
python3 tools/check.py
```

Optional matrix diagnostics, with NumPy and Matplotlib installed, are:

```bash
python3 tools/quantum_diagnostics.py
python3 tools/check_entropy_rigidity.py
python3 tools/check_five_pair.py --quantum
python3 tools/check_averaged_compression.py
python3 tools/check_uncrossing.py
```

The graph spectra additionally have an exact rational characteristic-polynomial checker, requiring SymPy and NumPy:

```bash
python3 tools/check_graphs.py
python3 tools/check_three_helper_half.py
python3 tools/check_four_helper_certificate.py
```

The support-opening and pure-resource diagnostics use NumPy; the latter also uses mpmath for the second logarithmic term:

```bash
python3 tools/check_markov_rays.py
python3 tools/check_pure_helper_half.py
```

These computations detect errors in examples and formulas; universal statements are proved in the manuscript. To typeset it with Tectonic, run `tectonic -X compile manuscript.tex`; an ordinary LaTeX installation with the declared packages also works.

The [certXiv configuration](certxiv.json) identifies the exact Python checker and Lean project for possible future use. CertXiv activity is paused at the user's direction. This revision is a GitHub research release; no venue publication or venue verification is claimed.

## Prior work, scope and credit

The classical Glaeser inequality, entropy derivatives in amplitude coordinates, entropy regularity on the pure-state sphere, and modular identities at strong-subadditivity saturation are established ingredients. Boes, Ng and Wilming already imply a linear single-state varentropy bound near maximum entropy. Yang supplies an earlier CMI-specific logarithmic estimate. The cut closure uses the separator construction of Devanur and coauthors, and its bipartite obstruction occurs in Vondrak's work. The exact minimizing-cut result is earlier work in this research project. These sources are cited in the paper and discussed in [PRIOR_ART.md](PRIOR_ART.md).

The contribution proposed here is the explicit general channel-entropy theorem, its sharp sign-sensitive leading coefficient, the conditioned covariance consequence, the averaged conditional-information compression theorem and its sharp subclasses, the all-Markov support-opening inequality, the pure-resource two-term law and pairwise extremality, and the sharp two-helper near-minimum theorem. The quantum Markov-star decomposition, closest-product stationarity, scalar self-bounding methods and Fourier identities are established ingredients with explicit attribution. The literature review is bounded and does not establish priority. The Gaussian statements are mathematical proxy bounds; operational distillation rates and changing-state central-limit limits require additional results.

Willy Nilsson directed and coordinated the project. ChatGPT performed the mathematics, formalization, implementation, internal review and writing under his direction. The paper is offered under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). This paper license does not select a separate license for the proof or verification code.
