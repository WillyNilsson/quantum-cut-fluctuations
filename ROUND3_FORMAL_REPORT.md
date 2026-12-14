# Round 3: actual Hilbert-space approximation for two-helper cuts

## Outcome and verification status

The requested approximation layer is implemented in three new Lean modules. It proves the common-subspace quarter-defect bound for arbitrary four vectors and the exact cycle minimax value \(V/7\) over arbitrary ambient real subspaces of dimension at most three, including attainment and \(V=0\).

The isolated checkout is based on commit 912d6aea4f2970eb6b77e0d46511b1c6df595c8d of the quantum-cut repository. The development retains Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474, with an independent project build directory and the existing shared dependency cache.

**All gates passed** at 2026-12-14T01:05:20.479685+00:00. The full strict build passed with 2,389 jobs; all 149 registered declarations passed the axiom audit with only propext, Classical.choice, and Quot.sound. The fresh full imported-environment kernel replay passed in 346.593 seconds. All 18 hashed verification inputs were unchanged throughout the run. The completed evidence/receipt.json records each stage, source hash, and log hash.

No source contains sorry, admit, native_decide, a custom axiom, unsafe declarations, or implemented_by. The three new modules use ordinary proof terms and Mathlib geometry. The projection and dimension statements are proved from existing kernel-checked mathematics, not introduced as hypotheses asserting the desired approximation result.

## 1. Four-vector common subspace

For any real normed vector space \(E\) and vectors \(v_0,v_1,v_2,v_3\), define
\[
e=v_0-v_1-v_2+v_3,\qquad
r=(1,-1,-1,1),\qquad
w_i=v_i-\frac{r_i}{4}e.
\]
FourVectorCompression constructs
\[
W=\operatorname{span}_{\mathbb R}\{w_0,w_1,w_2\}.
\]
It proves:

- \(w_0-w_1-w_2+w_3=0\), hence all four corrected vectors belong to the same explicit subspace.
- The subspace is finite dimensional and has real dimension at most three.
- Every residual has norm exactly \(\|e\|/4\).
- Every actual point-to-subspace distance is at most \(\|e\|/4\).

The principal exported theorem is NearCut.FourVectorCompression.simultaneous_compression. Its conclusion quantifies over an actual submodule and uses Metric.infDist for distance. No inner-product or completeness hypothesis is needed for this part.

This formalizes the geometric repair step in the sharp two-helper upper bound. The entropy-analytic estimate for the defect remains outside this formalization.

## 2. A normal to an arbitrary ambient competitor

NearCut.AmbientNormal.exists_unit_normal states:

For any real inner-product space \(E\), finite-dimensional subspaces \(U,W\), and
\[
\dim W<\dim U,
\]
there is a unit vector
\[
n\in U\cap W^\perp.
\]

No containment relation between \(W\) and \(U\) is assumed. The proof restricts the orthogonal projection onto \(W\) to \(U\), uses rank-nullity to find a nonzero kernel vector, identifies the kernel condition with membership in \(W^\perp\), and normalizes the vector.

The corollary exists_unit_normal_of_four_independent takes four linearly independent resource vectors directly and produces a normal in their span for every ambient competitor of dimension at most three.

The same module proves the actual distance inequalities needed afterward:
\[
|\langle n,v\rangle|\le\operatorname{dist}(v,W)
\quad(n\in W^\perp,\ \|n\|=1),
\]
and
\[
\operatorname{dist}\bigl(v,(\mathbb R n)^\perp\bigr)
=|\langle n,v\rangle|
\quad(\|n\|=1).
\]
The lower bound follows from Cauchy–Schwarz for every point of the competitor; the upper equality uses the explicit point \(v-\langle n,v\rangle n\) in the hyperplane. This is genuine point-to-set distance geometry.

FiniteDimensional is required explicitly alongside the numerical finrank bound for a competitor. This prevents the misleading interpretation of Lean's finrank on infinite-dimensional subspaces. The ambient space itself may be infinite dimensional and need not be complete.

## 3. Exact cycle minimax in any isometric ambient embedding

CycleGeometry uses the four incidence rows from the existing checked CycleCertificate as vectors \(b_i\) in \(\mathbb R^4\). Let
\[
L:\mathbb R^4\longrightarrow E
\]
be any real linear isometric embedding. For any amplitude \(a\in\mathbb R\), consider the four vectors
\[
v_i=a\,L(b_i).
\]

The module proves that the least achievable uniform squared-error bound is \(a^2/7\). More strongly, it defines the literal maximum
\[
M(W)=\max_{i\in\{0,1,2,3\}}
\operatorname{dist}(v_i,W)^2
\]
and proves that \(a^2/7\) is the least value attained by \(M\) among all finite-dimensional ambient real subspaces with dimension at most three.

For \(V\ge0\), substituting \(a=\sqrt V\) gives the final statement
\[
\boxed{
\inf_{\substack{W\subseteq E\\ \dim_{\mathbb R}W\le3}}
\ \max_{0\le i<4}
\operatorname{dist}\bigl(\sqrt V\,L(b_i),W\bigr)^2
=\frac V7.}
\]

The principal declaration is NearCut.CycleGeometry.exact_variance_minimax. Its set attainedSquaredErrors explicitly contains the values of the maximum of the four squared Metric.infDist expressions, with the finite-dimensional and dimension constraints on \(W\).

### Lower bound

For an arbitrary competitor \(W\), the normal-existence theorem gives a coordinate unit vector \(n\in\mathbb R^4\) whose image \(L(n)\) is orthogonal to \(W\). The existing CycleCertificate proves that the four squared incidence-image coordinates cannot all be less than \(1/7\). Isometry preserves inner products, and the distance inequality turns this into a lower bound for the actual ambient distances.

The amplitude-scaled argument proves the same result for every real \(a\). The zero-amplitude endpoint is handled separately, so the final variance theorem includes \(V=0\).

### Attainment

The checked unit normal
\[
n_*=\frac{1}{\sqrt7}(-2,1,1,1)
\]
defines a three-dimensional hyperplane in resource coordinates. Its isometric image is the explicit ambient attaining subspace. The real coordinate certificate and the hyperplane distance identity prove that all four squared distances are exactly \(a^2/7\).

The attaining subspace remains valid even when \(E\) has additional dimensions. The lower bound already quantifies over competitors outside the resource span, so the theorem optimizes over all admissible ambient subspaces.

## 4. Exact scope boundary

The following previously written geometric steps are now included in Lean:

- the signed quarter-defect common-space construction and its actual distance bound;
- existence of a unit orthogonal normal for arbitrary ambient competitors;
- transfer from the cycle's coordinate certificate to actual point-to-subspace distances;
- the exact infimum-of-maximum cycle formula \(V/7\), attainment, isometric ambient embedding, and zero-variance endpoint.

The following remain outside the new scope:

- quantum density-operator construction and identification of modular vectors with the orthogonal pair-resource model;
- entropy and logarithm calculus, the general signed rigidity bound, and the small-probability asymptotics;
- the five-pair parameterized formula \(TV/(4T+V)\);
- the general covariance spectral-tail and Gaussian arguments;
- the cycle characteristic polynomial and determinant values, which remain exact Python checks rather than Lean matrix-spectrum theorems.

The general normal lemma is available for further applications, but this package does not claim a formalization of the full five-pair theorem or the entire analytic paper.

## 5. Registry and integration

The extension adds **44 registered declarations: 31 theorems, 12 definitions, and one abbreviation**. The cumulative registry has **149 declarations: 123 theorems and 26 definitions, abbreviations, or structures**, across eleven implementation modules.

The formal root imports the new common-space module and cycle geometry module; the latter imports the ambient-normal module. Every newly authored declaration is listed in formal-claims.json and has both a type check and an axiom check in Audit.lean. The existing verification script is unchanged.

The parent checkout, public repository, manuscript, and README were not modified. Their editorial integration should update the counts above and replace the old blanket statement that the cycle ambient-subspace interpretation is written only. The scope paragraph should continue to reserve the quantum realization and the five-pair parameterized minimax theorem.

## 6. Frozen source hashes

| File | Bytes | SHA-256 |
|---|---:|---|
| Proof/NearMinimum/FourVectorCompression.lean | 3,346 | 5853905f42f52cafdd6c8d541097cb8d451a9906f602e50756b0055e88dda99b |
| Proof/NearMinimum/AmbientNormal.lean | 3,800 | efa62e20b5ecb012ced3979f1198e53abf8df6d327942c362a69c47fa2cb4f9c |
| Proof/NearMinimum/CycleGeometry.lean | 11,858 | 9863dabce0e1ddd89597aaba6664e1ccfc118669674afb5c0ec21f0fbc10835f |
| Proof/NearMinimum.lean | 245 | 6fb3f9debd47abc1d50072449ddfa3f4bc0fb2221786217a0f6b95bffb7388ff |
| Proof/Audit.lean | 15,360 | 39f3166f3a280d2cd6a3f8b803e1ef99f8f70df4c84a1658783a585913eea8ba |
| formal-claims.json | 22,881 | 660c973323c3038d9d26a0fbc2bec0f9c266cf059fee9ac9495959569df05366 |
| tools/check.py | 2,743 | 5ed109d698d2192b5a92c97643620e1d6d6f421ef38ccff4cd3696a72e65674a |

## 7. Completed verification evidence

| Stage | Exit code | Seconds | Log SHA-256 |
|---|---:|---:|---|
| build | 0 | 15.866 | e73eba26d2a6c302bdd75f441158bd97c80cdfe50477073079a90b67b43d5b9b |
| axioms | 0 | 2.034 | f6f519ca19e3fb334346adf078e61c88a51a4cd5776db79a43f31c359a672cea |
| fresh-kernel | 0 | 346.593 | 396cd6f8cff4fbd9a403073c45cc485cb7271d5faca90669da2891031acc00b1 |

Receipt SHA-256: ba45631f76f0c5146c02bd6b7bb8c5f0e90f69eff38adece98ef989a4505cc85
