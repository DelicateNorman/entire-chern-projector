# Scope and cross-checks

## Relation to prior work

Bezrukavnikov and Kapustin, arXiv:1808.07602v2, p. 4, discuss whether a nonzero Hall response and faster-than-exponential equal-time localization could coexist for a Hamiltonian with infinite range. They rule this out for finite-range gapped Hamiltonians. Our construction allows infinite range, and the question is specifically about Gaussian decay of an orthogonal projector with two orbitals.

The lowest Landau band parent Hamiltonians of Kapit and Mueller, arXiv:1005.3282v2, and Dong and Mueller, arXiv:1910.08429v2, allow dispersion in the remaining spectrum. Gaussian hopping of that parent by itself gives no estimate of the required form for the projector. We did not find a previous resolution of the Gaussian projector question. The search cannot guarantee novelty.

The argument tracking both holomorphic lines in imaginary momentum was informed by the complex extension method in Physics Commons PC-90317, including issue 3366. That question optimizes finite-range spectral errors with growing rank. The real-space condition here fixes rank one, orbital count two and exact idempotence.

## Analytic checks

- A genus-one canonical product with one half of the zeros has growth bounded by exp(C|z|^p) since 1 < p < 2. Pairing is by complex conjugation, preserving multiplicities. The zero-free quotient is constant by circle averages and evenness.
- The positive-shift tail contains conjugation by powers of D. The number of central factors depends on the imaginary parts of both variables. Applying one normalization to the central product avoids charging conjugation at each central factor.
- The curvature estimate counts both the range and its dual. At equality the projected derivatives obey the Cauchy–Riemann equation. A degree-one map from a torus to a sphere cannot be holomorphic.
- The infinite set of zeros is never approximated to claim exact unitarity. The finite tests instead use a diagonal occupation whose leading term is independent of the factor phase. The omitted real-axis factors have the explicit error bound in Section 8.

## Verification details

The interval verifier exponentiates a formal series to degree 420 in t². It checks the returned precision and includes truncation and integral-tail allowances. The logarithmic series alone would fail beyond the first sinc zero. The integrated Taylor polynomial is for the entire squared product, with a separate Cauchy estimate. The second computation splits the product before expanding its logarithmic remainder and uses 48-point and 96-point ordinary quadrature. The latter is a numerical check only.
