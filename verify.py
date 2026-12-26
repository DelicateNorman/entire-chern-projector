"""Interval enclosures for Sections 2 and 8."""

from flint import arb as R, arb_series, ctx
import json, sys

ctx.prec = 1792
N = 420
ctx.cap = N + 1
p = (1 + R(5).sqrt()) / 2
scale = 10**10


def need(c):
    if not c:
        raise ValueError("uncertified bound")


def enclosures():
    need(2 / p < R(4) / 3 and (2 / p).zeta() < 6 and R(8) ** (p - 1) > R(7) / 2)
    need(8 * R(-112).exp() / (1 - R(-224).exp()) < R("1e-47"))
    err = 8 * R(288).exp() * (R(2) / 3) ** 842 / (1 - R(4) / 9)
    need(err < R("1e-20"))
    logs = [R(0)] + [
        -2 * R(2 * k).zeta() * (2 * k / p).zeta() / (k * R.pi() ** (2 * k))
        for k in range(1, N + 1)
    ]
    coeff = arb_series(logs, prec=N + 1).exp()
    need(coeff.prec == N + 1)

    def integral(x):
        y = x * x
        value = R(0)
        for k in range(N, -1, -1):
            value = value * y + coeff[k] / (2 * k + 1)
        return x * value + R("0 +/- 1e-20")

    tail = R(2) / 7 * R(-28).exp()
    norm = 2 * (integral(R(8)) + R(0).union(tail))
    need(norm > R("1.3904067919") and norm < R("1.3904067921"))
    result = []
    for k in range(17):
        f = R(1) / 2 + integral(R(k) / 8) / norm
        result.append(4 * f * (1 - f) + R("0 +/- 1e-47"))
    return norm, result


def check(certificate, values):
    need(type(certificate) is list and len(certificate) == 17)
    for center, x in zip(certificate, values):
        need(type(center) is int and 0 <= center <= scale)
        need(abs(x * scale - center) < 1)


if __name__ == "__main__":
    norm, values = enclosures()
    with open(sys.argv[1] if len(sys.argv) > 1 else "occupations.json") as f:
        check(json.load(f), values)
    print("normalizer", norm.str(12))
    print("all 17 occupation certificates within 1e-10")
    for i in [0, 1, 4, 8, 12, 16]:
        print("x = %d/1024, P22(x,1/2)" % i, values[i].str(11))
