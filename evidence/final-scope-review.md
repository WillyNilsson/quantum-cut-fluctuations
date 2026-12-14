# Final formal-scope delta review

**Verdict: scope and declaration-count check passed; no publication-blocking mismatch found.** This is a bounded source and documentation review of the final root integration. It adds no mathematical claims and makes no changes to the proof inputs, registry, verification script, README, or manuscript.

The reviewed repository is /workspace/scratch/3520428646cc/quantum-cut-fluctuations. The combined strict build has completed successfully with 1,865 jobs, and the axiom log contains all 105 registered declarations with only the three allowed standard axioms. The fresh imported-environment kernel replay is still running. This report does not certify that final stage or the combined completed receipt.

## 1. Declaration and module accounting

The registry contains exactly **105 distinct declarations**:

| Kind | Count |
|---|---:|
| Theorems | 92 |
| Definitions | 11 |
| Abbreviations | 1 |
| Structures | 1 |

Thus the manuscript and README total of 92 theorems plus 13 authored definitions, abbreviations, or structures is correct **as a count of the registered declarations**. It is not a claim that the source files contain only thirteen auxiliary definitions.

All 105 registered declaration names and kinds occur in their listed source files. Audit.lean contains exactly 105 distinct axiom-audit directives. Its set of names agrees exactly with the registry: no missing, duplicate, or extra names were found.

| Finite implementation module | Registered declarations |
|---|---:|
| Closure | 14 |
| Valuation | 7 |
| Compression | 4 |
| MembershipClasses | 30 |
| LatticeBridge | 8 |
| GeneratedCompression | 8 |
| CovarianceWitness | 16 |
| CycleCertificate | 18 |
| **Total** | **105** |

All eight implementation modules are reachable from the formal root through its direct imports and their dependencies. Audit.lean and the importing root are not counted as implementation modules.

The cycle module has exactly eighteen theorem declarations, and all eighteen are registered and audited. Its source SHA-256 agrees with the announced frozen source hash, 9da10a3a8a3b3b041ed67c29e946291e4d2ba82e7cb7139bc7ab9d4bb1e79232.

## 2. What the cycle extension actually proves

The Lean source supports the finite claims made in the formal appendix, README, and registry:

- The displayed incidence matrix agrees with the specified four graph cuts and four edges.
- Each of the four laboratories has degree two.
- The rational incidence Gram matrix is the displayed matrix, and the displayed rational inverse is a two-sided inverse.
- The cut sizes, crossing defect, normal numerator norm, and normal numerator image satisfy the claimed exact identities.
- The real coordinate map is multiplication by the real-cast incidence matrix.
- The inverse-norm identity and a quadratic bound on a real coordinate box hold.
- Every unit vector in the four-dimensional resource coordinates has a squared coordinate image at least \(1/7\) in the stated uniform-bound formulation.
- The explicit normal is a real unit vector and has squared image coordinate exactly \(1/7\) at every cut.
- The two displayed radical numbers solve the quadratic polynomial and have the asserted order.

In particular, uniform_error_lower_bound has hypotheses
\[
\sum_i n_i^2=1,\qquad
(\operatorname{realImage}(n)_i)^2\le R\quad\text{for every }i,
\]
and concludes \(1/7\le R\). It does not quantify over an arbitrary Hilbert space, an ambient subspace, a Hilbert-space distance, or orthogonal projection.

Likewise, optimal_normal_unit and optimal_normal_error certify the attaining normal in resource coordinates. Passing from this normal certificate to an attaining three-dimensional hyperplane, and proving that every ambient real subspace of dimension at most three has a unit orthogonal normal in the resource span, remain written arguments. The scaling by the actual resource variance \(V\), and the construction of the resource score vectors from quantum states, also remain written arguments.

**The documentation preserves this distinction.** The README expressly places the “subspace minimax interpretation” in written-proof scope. The registry expressly leaves the “ambient-subspace interpretation” written. The module header does the same.

The final appendix incorporates both requested editorial clarifications. It now describes the Lean result as “a lower bound for the coordinate errors of real unit normals and an attaining unit normal”. Its written-scope paragraph explicitly includes “the interpretation as approximation by arbitrary ambient real subspaces”. Both changes were reread against the source, and the final manuscript hash below includes them. No remaining scope clarification is requested.

## 3. Characteristic polynomial and spectrum boundary

The Lean module does **not** prove that the cycle Gram matrix has the stated characteristic polynomial, does **not** compute its determinant, and does **not** supply an eigenbasis or a complete spectral theorem for that matrix.

The real root identities and their ordering are useful finite checks, but they alone do not link those roots to the Gram spectrum. The remaining matrix-to-polynomial link is correctly attributed to the exact Python checker and the written proof.

The checker computes the determinant by the permutation formula and constructs the entire characteristic polynomial by exact rational polynomial arithmetic. It checks
\[
\det B=2,\qquad \det G=4,\qquad
\det(\lambda I-G)=(\lambda-1)^2(\lambda^2-8\lambda+4).
\]
Its rational identities and box-vertex certificate are separate from the Lean kernel certificates. The README and formal appendix explicitly attribute the characteristic polynomial to exact Python; the registry also attributes the determinant values to Python. No contrary Lean attribution was found.

## 4. Existing bridge and analytic scope

The revised appendix retains the correct division of responsibility for the earlier formal components: the actual generated lattice is represented by membership-class ideals; its modular-defect hypothesis is transported to the established reconstruction and dimension bound; baseline subtraction and the empty-helper case are included.

The analytic entropy theorem, channel and mixed-state analysis, regularization, differentiation, Glaeser descent, sign-sensitive asymptotics, general Gram-tail argument, Gaussian coupling, and quantum-state realization remain outside the claimed Lean scope. The README explicitly says that the finite replay does not establish the analytic paper end to end.

The integrated two-helper sharpness extension is byte-for-byte identical to the separately reviewed source. The integrated cycle extension is also byte-for-byte identical to its corresponding exploration source. The integrated general entropy extension differs from the earlier reviewed exploration copy only by explicitly adding \(m\ge1\) to the channel-family setup. This supplies the expected nonempty index-family hypothesis for the maximum output dimension; it introduces no new analytic claim.

## 5. Frozen-input and evidence discipline

This review performed read-only inspection of the root repository. No optional tests, proof edits, registry edits, or checker edits were made while the combined replay was running. The check script records the hashes of its proof inputs, registry, and its own source before verification, then checks they are unchanged before issuing the completed receipt.

The final build/axiom/fresh-replay outcome should be taken from that receipt once it exists for this frozen cycle integration, not inferred from this review or from an older receipt.

## 6. Reviewed root snapshot hashes

The following are the exact root-manuscript, extension, documentation, and verification-input snapshots read for this final delta review.

| File | Bytes | SHA-256 |
|---|---:|---|
| manuscript.tex | 35,220 | 32e90e23a3de79a61227459302b6d1eab050cf793679829206ca127b6b089557 |
| README.md | 10,827 | 90b309c23abd54596cda1cea421dec4bf63db44612a9c18eea4d69e8210b017d |
| extensions/entropy-rigidity.tex | 19,001 | ca6e1b272ac36ca7408f34f3ba6402a0a655a4e8dc14c21f93e4c0a61f7c417c |
| extensions/two-helper-sharp.tex | 5,531 | 6cc5216eeb6199ebd6d4845ed26d08ab4d53f4914d78eccec2dafb512ae1fa18 |
| extensions/two-helper-cycle.tex | 3,284 | 478e06c682e97b8c6159ca68befea835b3f8ed2b6346491b5c69ae6cc8217c32 |
| formal-claims.json | 15,561 | 0e71bfa8ae179e679b7cc97c1bb23508ce0ccd46470cb07bad3cb08b5a11554f |
| Proof/NearMinimum/CycleCertificate.lean | 6,669 | 9da10a3a8a3b3b041ed67c29e946291e4d2ba82e7cb7139bc7ab9d4bb1e79232 |
| Proof/NearMinimum.lean | 171 | 2c0539690c84a7d8e87916586c241501d13eff0b22fbfa0ff92a09c4f7e29186 |
| Proof/Audit.lean | 10,354 | da0bbd15bece158e113784c574cf3c393bb2e8ab43b7722118e821bfed9bd926 |
| tools/check.py | 2,743 | 5ed109d698d2192b5a92c97643620e1d6d6f421ef38ccff4cd3696a72e65674a |
