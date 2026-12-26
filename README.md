# Entire Chern projectors with two orbitals

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers.

[Research note](proof.pdf) · [Source](proof.tex) · [Orbital occupation](orbital.png)

For a Hermitian two-orbital rank-one projector on the square lattice with Chern number one, can the real-space matrix elements decay at least as fast as a Gaussian? The note gives an entire construction with Fourier decay bounded by C exp(−a|m|^p) for the golden ratio p. A proposed necessary condition on a Gaussian exponent matrix A is √det A < π/2. Both conclusions require mathematical review.

## Reproduce the checks

Use Python 3.12 with python-flint, NumPy, SciPy and SymPy. We tested versions 3.12.3, 0.9.0, 2.5.5, 1.18.1 and 1.14.0 respectively. Keep assertions enabled. Run `sh run.sh` and compare with [output.txt](output.txt).

- [verify.py](verify.py) uses 1792-bit Arb intervals to enclose normalization and 17 orbital occupation samples in Section 8.
- [algebra.py](algebra.py) checks the matrix identities in the switching construction using the relation between the two analytic factors.
- [direct.py](direct.py) independently evaluates a product of 48 sinc factors and its approximate tail by Gauss–Legendre quadrature at two orders.
- [controls.py](controls.py) rejects 24 invalid occupation files and eight altered switches.

To reproduce the figure use `python3 -B figure.py` with Matplotlib 3.11.2. The smooth color map is numerical. The circles in the section plot correspond to interval-checked samples. Compile the note using `latexmk -pdf proof.tex` with TeX Live and newtx.

## Certificate

Run `python3 -B verify.py occupations.json`. The [input](occupations.json) is an ordered JSON list of 17 integers in units of 10^(-10). Entry k for k = 0,…,16 is the second-orbital occupation at momentum (k/1024,1/2) in turns. The verifier requires the exact enclosure to lie strictly within one unit of each supplied integer after scaling.

These checks test finite parts of the construction. The winding, global continuation, conjugated-product tails and curvature obstruction are analytic. See the [audit](audit.md) and [development notes](log.md).
