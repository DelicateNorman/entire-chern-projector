"""Independent real-axis checks via a finite sinc product and tail quadrature."""

import json
import numpy as np
from scipy.special import roots_legendre, zeta

p = (1 + np.sqrt(5)) / 2


def density(t):
    # Split the raw sinc product before expanding the small-argument remainder.
    t = np.asarray(t)
    count = 48
    scales = np.arange(1, count + 1) ** (-1 / p)
    a = np.prod(np.sinc(t[..., None] * scales / np.pi), axis=-1) ** 2
    rem = np.zeros_like(t, dtype=float)
    for k in range(1, 15):
        rem -= (
            2 * zeta(2 * k, 1) * zeta(2 * k / p, count + 1) * (t / np.pi) ** (2 * k) / k
        )
    return a * np.exp(rem)


def integral(t, order=72):
    s, w = roots_legendre(order)
    t = np.asarray(t)
    return t / 2 * (density(t[..., None] * (s + 1) / 2) @ w)


def profile(t, order=72):
    return 1 - (integral(t, order) / integral(8, order)) ** 2


if __name__ == "__main__":
    with open("occupations.json") as f:
        certificate = np.array(json.load(f)) / 1.0e10
    for order in [48, 96]:
        x = np.arange(17) / 8
        v = profile(x, order)
        assert np.max(abs(v - certificate)) < 1e-10
        print(
            "quadrature",
            order,
            "normalizer %.11f" % (2 * integral(8, order)),
            "17 comparisons passed",
        )
