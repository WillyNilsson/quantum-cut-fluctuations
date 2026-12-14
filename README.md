# Information fluctuations near saturation of entropy inequalities

An entropy inequality constrains mean information. This paper proves that a universally valid inequality close to equality also constrains the fluctuations of its associated information observable. Several independent inequalities therefore force several directions of the joint covariance to become small. The result applies to finite quantum channels, permits singular output states and has explicit constants.

The network application concerns many cuts with almost the same minimum entropy. With `h` helper laboratories, their centered modular vectors admit a simultaneous approximation in at most `h+1` real directions. At fixed laboratory dimensions the squared error has order `epsilon log(1/epsilon)`. For **two helpers**, we determine the **optimal universal leading constant, 1/4**, and give a five-pair network attaining it while its minimum-cut entropy stays fixed and positive.

This is the strengthened 14 December 2026 version of the earlier *Fluctuation compression for nearly minimal quantum cuts*. The repository name is retained for continuity.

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

The final registry contains **105 declarations: 92 theorems and 13 authored definitions, abbreviations or structures**, across eight finite implementation modules. The four-cycle extension checks graph incidence, the Gram matrix and its inverse, a real lower bound of 1/7 and an attaining unit normal. Its characteristic polynomial is checked by exact Python arithmetic.

The dependency pins are Lean **4.33.1** and Mathlib **0df444a360eaa60ab8c11dca51a86af692955474**. [The registry](formal-claims.json) lists each audited declaration. [The verification receipt](evidence/receipt.json) records source hashes, build and axiom checks, and a fresh imported-environment kernel replay. The allowed axioms are `propext`, `Classical.choice` and `Quot.sound`.

**All final local gates passed:** strict build (1,865 jobs), all 105 registered axiom checks, and the full fresh imported-environment kernel replay. The replay took 315.956 seconds; every recorded input hash remained unchanged.

The entropy calculus, Glaeser descent, general channel and mixed-state arguments, general covariance-tail principle, subspace minimax interpretation, quantum-state realization and small-defect asymptotics retain written-proof scope. The finite Lean replay does not establish the analytic paper end to end. Separate AI mathematical reviews and numerical diagnostics are recorded as internal checks; no independent human peer review is claimed.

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
```

These computations detect errors in examples and formulas; universal statements are proved in the manuscript. To typeset it with Tectonic, run `tectonic -X compile manuscript.tex`; an ordinary LaTeX installation with the declared packages also works.

The [certXiv configuration](certxiv.json) identifies the exact Python checker and Lean project. Publication, venue replay and review outcomes require their actual receipts. A source configuration alone does not establish those outcomes.

## Prior work, scope and credit

The classical Glaeser inequality, entropy derivatives in amplitude coordinates, entropy regularity on the pure-state sphere, and modular identities at strong-subadditivity saturation are established ingredients. Boes, Ng and Wilming already imply a linear single-state varentropy bound near maximum entropy. Yang supplies an earlier CMI-specific logarithmic estimate. The cut closure uses the separator construction of Devanur and coauthors, and its bipartite obstruction occurs in Vondrak's work. The exact minimizing-cut result is earlier work in this research project. These sources are cited in the paper and discussed in [PRIOR_ART.md](PRIOR_ART.md).

The contribution proposed here is the explicit general channel-entropy theorem, its sharp sign-sensitive leading coefficient, the conditioned covariance consequence, and the sharp two-helper network theorem. The literature review is bounded and does not establish priority. The Gaussian statements are mathematical proxy bounds; operational distillation rates and changing-state central-limit limits require additional results.

Willy Nilsson directed and coordinated the project. ChatGPT performed the mathematics, formalization, implementation, internal review and writing under his direction. The paper is offered under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). This paper license does not select a separate license for the proof or verification code.
