# Independent review of the two-helper four-cycle witness

Reviewed 14 December 2026 against `two-helper-cycle.tex` and `check_four_cycle.py` in the entropy-rigidity exploration. The construction is valid as stated, for biased pair parameter \(0<p<1/2\). Degenerate endpoints can be treated separately when needed.

## Physical realization

There are four laboratories \(A,B,P,Q\), with terminals \(A,B\) and helpers \(P,Q\). The four independent pure resources sit on edges \(AB,PQ,PB,QA\). Each vertex has degree two and therefore holds exactly two qubits. The global state is the tensor product of four identical biased entangled pairs, with factors regrouped by laboratory.

For a separating cut, an edge contributes entropy \(w=h_2(p)\) precisely when exactly one endpoint lies on the \(A\)-side. An edge lying entirely on one side contributes a pure tensor factor and zero entropy. The four cut rows, ordered \(\varnothing,P,Q,PQ\), therefore have crossing incidence

\[
B=\begin{pmatrix}1&0&0&1\\1&1&1&1\\1&1&0&0\\1&0&1&0\end{pmatrix}.
\]

The entropies are \((2w,4w,2w,2w)\). Their minimum is \(2w\), and all four cuts belong to the near-minimum family at tolerance \(\varepsilon=2w\).

## Modular vectors and covariance

The centered one-edge surprisal vectors are mutually orthogonal: each is centered on its own independent tensor factor. Their common squared norm is

\[
V=p(1-p)\log^2\frac{1-p}{p}>0.
\]

Either endpoint of a split pair produces the same vector on the bipartite pure state, by its Schmidt decomposition. Thus signs are not introduced by orienting an edge or choosing its endpoint. The four cut vectors have coefficient rows \(B\) in the orthogonal resource basis, giving \(C=VBB^T\).

The matrix \(B\) has determinant two, so all four cut vectors are independent for \(V>0\). The Gram factor has characteristic polynomial \((X-1)^2(X^2-8X+4)\), with positive eigenvalues \(4+2\sqrt3,1,1,4-2\sqrt3\) in decreasing order. Hence the normalized spectral tail past three dimensions is \((4-2\sqrt3)V/4\).

Since \(V/[\varepsilon\log(1/\varepsilon)]\to1/2\), the displayed spectral-tail coefficient \((2-\sqrt3)/4\) is correct. With zero or one helper there are at most \(h+1\) cuts, so a covariance tail beyond \(h+1\) dimensions is impossible. The helper count two is minimal.

## Uniform approximation in the full ambient space

Let \(U\) be the four-dimensional resource span and let \(W\) be any real ambient subspace with dimension at most three. The linear map from \(U\) to \(W\) given by orthogonal projection has rank at most three. Its kernel is \(U\cap W^\perp\), which therefore has dimension at least one. Choose a unit vector \(n\) in that intersection.

For every resource-row cut vector \(v_i\), its distance from \(W\) is at least \(|\langle v_i,n\rangle|\). In resource coordinates, let \(y=Bn\). The explicit inverse Gram matrix gives

\[
1=y^TG^{-1}y=\sum_i y_i^2-y_1(y_0+y_2+y_3).
\]

If each \(y_i^2\le R\), then each cross term \(-y_1y_j\le R\) follows from \((y_1+y_j)^2\ge0\). Therefore \(1\le7R\). This proves the lower bound \(V/7\) for arbitrary ambient \(W\), including subspaces lying partly outside \(U\).

For the normalized vector \(n=(-2,1,1,1)/\sqrt7\), all four squared entries of \(Bn\) equal \(1/7\). The hyperplane \(n^\perp\cap U\) has dimension three and attains that lower bound. Thus the exact uniform squared error is \(V/7\), with asymptotic coefficient \(1/14\) relative to \(\varepsilon\log(1/\varepsilon)\).

## CMI saturation of the sharp coefficient

The crossing difference between cuts \(P\) and \(Q\), subtracting their intersection and union, is \((0,2,0,0)\) in edge coordinates. Consequently its entropy deficit is \(u=2w=\varepsilon\), its centered modular defect has squared norm \(4V\), and the ratio to \(2u\log(1/u)\) tends to one. The cycle therefore realizes the sharp CMI leading coefficient two in the same example.

## Formalization boundary

`CycleCertificate.lean` certifies the actual graph-cut incidence, vertex degree, Gram matrix, inverse, normal numerator, crossing defect, the real quadratic-form identity, the \(1/7\) lower bound for all unit normals, the attaining normalized normal, and the ordering of the scalar spectral roots. The determinants and characteristic polynomial are independently checked by the exact rational Python script supplied with the manuscript. The quantum tensor-product realization, the interpretation of normal errors as ambient Hilbert-space distances, the minimal-helper observation, and the entropy asymptotics are the written arguments above.
