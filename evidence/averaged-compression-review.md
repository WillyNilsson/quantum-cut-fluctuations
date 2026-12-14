# Independent audit of averaged conditional-information compression

14 December 2026. Reviewed `../exploration-round3-entropy/AVERAGED_ENTROPY_COMPRESSION.md` independently, including its dependence on the signed parameterized rigidity theorem from version 2. Verdict: **the argument is valid as stated after the explicit zero-mean-defect endpoint clarification now present in section 4.** No proof blocker was found.

## Statement checked

For f(S)=S(rho_AS), D=E_S f(S)-[f(empty)+f(E)]/2, and centered modular vectors v_S, the exact identity D=(1/2) E_S I(S:E\\S|A)>=0 is correct for arbitrary finite-dimensional mixed states. The affine Walsh truncation has at most h+1 coefficient directions and residual R_2=sum_{|J|>=2}||vhat_J||^2.

The proof establishes exact reconstruction at D=0, the explicit R_2<=54D[1+log d+log(3/D)] for 0<D<=3/2, and the parameterized bound giving leading constant 3/2 at fixed output dimension. The normalized covariance tail past h+1 is at most R_2. It does not establish a helper-independent maximum over cuts.

## Scalar step

The diagonal multilinear extension g(t) is concave because its second derivative is twice the sum of expected discrete submodular second differences. Under coordinate disagreement q, the two uniform sets have intersection and union distributions Bernoulli((1-q)/2) and Bernoulli((1+q)/2). Thus the mean uncrossing defect is 2g(1/2)-g((1-q)/2)-g((1+q)/2). Applying concavity separately on each side of 1/2 proves 0<=mean u<=2qD. This needs no range bound on f and is invariant under every modular addition.

## Hilbert-valued coercivity

Writing the four cut sign vectors as Z+D, Z-D, Z-M, and Z+M, with M=|D| coordinatewise, gives the stated expansion of each Walsh monomial. The retained monomials D_B Z_(J\\B), for nonempty even B, are pairwise orthogonal. If two B sets differ, one coordinate has an odd D factor, or the product DZ is identically zero. If B agrees and J differs, a lone mean-zero Z factor remains. They are also orthogonal to the discarded Z,M-only component by conditional sign symmetry of a nonempty D coordinate. These arguments work for vector coefficients by expansion of the Hilbert inner product.

The retained weight is exactly 2[1+(1-2q)^k-2(1-q)^k]. At q=2/3 it is at least 16/9 for every k>=2, with equality at k=2,3. Therefore R_2<=(9/16) E||e||^2. The full operator can have greater coercivity, so the resulting constant is not claimed optimal.

## Shared regularization and averaging

For each uncrossing, the v2 signed estimate has coefficient mass 4, positive mass 2, and every output dimension at most d. With one common 0<delta<1, it bounds

||e|| <= sqrt((4 H_delta/alpha)(u+8 B_delta)) + 4 sqrt(delta/alpha)

for every u>=0. This unrestricted parameterized statement is the crucial input. Taking the L2 norm over the pair coupling and applying Minkowski bounds the right side by precisely the same expression with u replaced by E u. There is no need to apply a small-gap corollary pointwise, no hidden maximum-u condition, and no use of a smallest coupling atom that might depend exponentially on h.

Substituting E u<=4D/3 and square-root coercivity 3/4 yields the displayed parameterized theorem.

## Constants and endpoints

The unspecialized v2 estimate, again averaged with common delta, can be optimized in the mean variable f=(E u)/4. For 0<E u<=2, put L=1+log d+log(4/E u) and delta=f/(16L). The already-proved normalized constant-18 calculation gives E||e||^2<=72(E u)[1+log d+log(4/E u)]. The scalar function is increasing up to 2. Multiplying 72 by 4/3 and 9/16 gives exactly 54.

When E u=0, the parameterized estimate tends to zero as delta tends to zero. This case must be separated before dividing by E u or taking its logarithm; the current draft does so explicitly. This also proves D=0 exact reconstruction and covers singular marginals.

For D tending to zero at fixed d, delta=D/log(1/D)^2 gives B_delta/D=O_d(1/log(1/D)), H_delta/log(1/D)->1/2, and a negligible smoothing-vector error. The leading squared coefficient is (9/16)*4*(1/2)*(4/3)=3/2. All remainders are controlled by D and d, so the uniformity statement is justified.

## Covariance and mixed states

Every Walsh affine approximation lies in the span of at most h+1 vectors. Orthogonal projection onto that span can only improve its error. The usual finite-dimensional trace minimization therefore bounds the normalized covariance eigenvalue tail by R_2. For a selected family one can only infer the stated density factor 2^h/m from the total uniform error, absent additional hypotheses.

Purifying a mixed state into the excluded terminal B preserves every cut marginal and its Hilbert-Schmidt inner products; it does not enlarge the maximum output cut dimension d. The mixed extension is valid.

## Publication wording

The result connects an existing averaged mutual-information quantity with quantum modular-vector covariance compression. It does not introduce uniform intricacy as a new information measure, establish a universal sharp coefficient 1/2, or turn the L2 estimate into a uniform error theorem. Classical approximate modularity and scalar low-degree spectral concentration are relevant background, while the actual dependent quantity here is a Hilbert-space-valued entropy gradient.
