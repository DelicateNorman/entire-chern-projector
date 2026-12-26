"""Polynomial checks of the switch, independent of its complex-zero representation."""

from sympy import Matrix, diag, eye, symbols, cancel

f, g, h, w = symbols("f g h w")
D = diag(w, 1 / w)
B = Matrix([[1 + f * (w - 1), g * (w - 1)], [-h * (1 / w - 1), 1 + f * (1 / w - 1)]])


def star(A):
    return A.T.subs({g: h, h: g, w: 1 / w}, simultaneous=True)


def zero(A):
    return all(cancel(a.subs(h, f * (1 - f) / g)) == 0 for a in A)


def switch(A):
    I = eye(2)
    if not zero(star(A) * A - I) or not zero(A * star(A) - I):
        return False
    if not zero(Matrix([A.det() - 1])):
        return False
    c = 2 - w - 1 / w
    if not zero(star(A - I) * (A - I) - f * c * I):
        return False
    if not zero(star(A - D) * (A - D) - (1 - f) * c * I):
        return False
    if not zero(Matrix([(A * diag(1, 0) * star(A))[1, 1] - f * (1 - f) * c])):
        return False
    return True


if __name__ == "__main__":
    if not switch(B):
        raise RuntimeError("switch identity failed")
    print("unitarity, determinant, both tail distances and central occupation passed")
