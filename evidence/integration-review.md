# Bounded integration review

Reviewed 14 December 2026. Scope: the assembled manuscript and all three included extension sections. This is an interface and consistency review of the previously reviewed proofs, not a new independent proof or a fresh Lean replay. No manuscript sources were edited during this review.

## Result

**No mathematical integration blocker found.** All three extension sections match the already reviewed versions; the universal section has the harmless additional hypothesis `m >= 1`. References and equation/theorem labels are defined, with no duplicate labels.

The following interfaces were checked:

- The universal theorem concerns the entire pure input sphere, with mixed inputs requiring validity on all density operators. Arbitrary-channel vectors are pulled-back observables, and the depolarizing example correctly distinguishes their variance from output varentropy. Singular outputs, coefficient normalization, the affine constant, all-negative coefficients, and output-only dimension dependence remain explicit.
- The signed refinement is used with positive coefficient mass two for conditional mutual information. The finite estimate is `72 u [1 + log d_(S union T) + log(4/u)]` for `0 < u <= 2`. The lattice bound gives `u <= 2 eta`; monotonicity on `(0,2]` gives `kappa^2 = 144 eta [1 + log d_U + log(2/eta)]` for `eta <= 1`. Both exact-zero conventions are consistent. Reconstruction, real covariance tails and imaginary covariance use only centered defects, so replacing the earlier uncentered input loses no required hypothesis.
- The two-helper proof uses the near-minimality of both incomparable generators, hence `u <= 2 epsilon` without the general closure loss. Correcting four vectors by the signed quarter-defect gives dimension at most three. The signed CMI estimate yields the uniform leading squared error `1/4`; the five-pair example attains it at fixed dimensions `(4,4,8,8)` and positive fixed bottleneck entropy. The exact minimax formula `T V/(4 T + V)` is stated in its required range `0 < V <= 3T`.
- The four-pair cycle has the separately correct exact error `V/7`, with `epsilon = 2 h_2(p)`, and its normalized covariance-tail constant is distinguished from its uniform minimax constant. It proves minimal helper count, not the optimal universal entropy-gap constant.
- The older six-helper example continues to concern nine selected cuts, not the complete 24-cut near-minimum family. Its covariance spectrum, tail `8V`, and asymptotic normalization agree with the new examples. The positive-baseline remark affects only the constant covariance mode.
- The abstract and scope distinguish universal quantum analysis, finite covariance statements and Gaussian proxies from operational fluctuation limits. The formal appendix accurately reports the current seven finite components and registry of 87 declarations, while retaining analytic and asymptotic written-proof scope. This review did not execute the formal checker.

## Wording clarifications resolved during integration

1. The parent clarified the CMI application by explicitly using the four reduction channels on the original global pure input. The text correctly allows the reduced union subsystem to be mixed. This delta was read and checked.
2. The parent clarified that the general upper order is not uniformly improvable, while no separate sharpness theorem for every helper count is asserted. This delta was read and checked.

These clarifications are included in the source snapshot below. They required no change to the already checked proofs. No unresolved issue remains from this integration review.

## Reviewed source snapshot

The hashes below identify the source snapshot at completion. Later edits need their own delta review.

| Source | SHA-256 |
| --- | --- |
| `manuscript.tex` | `d853f260579cd50625267ecc36b33dc45b05d97e97b3b4f0f3eb6e5e69ebbcab` |
| `extensions/entropy-rigidity.tex` | `ca6e1b272ac36ca7408f34f3ba6402a0a655a4e8dc14c21f93e4c0a61f7c417c` |
| `extensions/two-helper-cycle.tex` | `478e06c682e97b8c6159ca68befea835b3f8ed2b6346491b5c69ae6cc8217c32` |
| `extensions/two-helper-sharp.tex` | `6cc5216eeb6199ebd6d4845ed26d08ab4d53f4914d78eccec2dafb512ae1fa18` |
