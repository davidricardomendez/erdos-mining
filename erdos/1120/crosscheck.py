"""Rebuild the six table rows by polynomial arithmetic, without interpolation."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import subprocess
import sys


class Poly(tuple):
    """Coefficients in ascending powers, with exact cancellation."""
    def __new__(cls, values):
        a = list(map(Q, values))
        while len(a) > 1 and not a[-1]:
            a.pop()
        return super().__new__(cls, a)

    def __add__(self, other):
        other = poly(other)
        a = [Q(0)] * max(len(self), len(other))
        for p in (self, other):
            for i, c in enumerate(p):
                a[i] += c
        return Poly(a)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-1) * poly(other)

    def __rsub__(self, other):
        return poly(other) - self

    def __mul__(self, other):
        other = poly(other)
        a = [Q(0)] * (len(self) + len(other) - 1)
        for i, c in enumerate(self):
            for j, d in enumerate(other):
                a[i+j] += c*d
        return Poly(a)

    __rmul__ = __mul__

    def __pow__(self, k):
        a = poly(1)
        for _ in range(k):
            a = a * self
        return a


def poly(c):
    return c if isinstance(c, Poly) else Poly([c])


def bernstein(p, d, left, width):
    if len(p) > d + 1:
        raise ValueError("degree exceeds the certificate")
    # Substitute x = left + width*s, then use the Bernstein expansion of s^k.
    power = [sum(p[i]*comb(i, k)*left**(i-k)*width**k
                 for i in range(k, len(p))) for k in range(d+1)]
    return [sum(power[k]*Q(comb(j, k), comb(d, k)) for k in range(j+1))
            for j in range(d+1)]


def main():
    here = Path(__file__).resolve().parent
    original = subprocess.check_output(
        [sys.executable, "-I", "-B", "verify.py"], cwd=here, text=True)
    table = [line.split("|")[1:-1] for line in (here/"README.md").read_text(
        encoding="utf-8").splitlines() if line.startswith("| $")]
    x, A = Poly([0, 1]), Q(11, 20)
    base = Q(3, 2)*x + x**2 + Q(3, 2)*x**3

    def H(q):
        return Q(27, 8)*x**3 - (1-x)**2*(base+q)**3

    U = (1-x)**2*(x**2+Q(211, 240)*x+Q(41, 48))**3
    V = Q(9, 16)*(1-x)**2*(x**2+Q(17, 30)*x+1)**3
    inner = (1-x**4)**2
    P2 = (1-x**4*(1-x))**2
    rows = [
        ("small", "H(x,q_0)", H(-Q(1, 200)-Q(1, 2)*(A-x)**2*(A+x)), 11, 0, A, 8, "[0,A]"),
        ("large", "H(x,1/40)", H(Q(1, 40)), 11, A, 1, 1, "[A,1]"),
        ("F", "P^2-U", P2-U, 10, 0, 1, 4, "[0,1]"),
        ("G", "P^2-V", P2-V, 10, 0, 1, 1, "[0,1]"),
        ("inner_F", "(1-x^4)^2-U", inner-U, 8, 0, Q(2, 5), 1, "[0,2/5]"),
        ("inner_G", "(1-x^4)^2-V", inner-V, 8, 0, Q(2, 5), 1, "[0,2/5]"),
    ]
    for row, cells, line in zip(rows, table, original.splitlines(), strict=True):
        name, label, p, d, a, b, count, interval = row
        width = Q(b-a, count)
        low = min(min(bernstein(p, d, a+i*width, width)) for i in range(count))
        expected = [f"${label}$", f"${interval}$", str(d), str(count), str(low)]
        if low <= 0 or [c.strip() for c in cells] != expected or line != f"{name} {low}":
            raise ValueError(f"{name} disagrees with table or interpolation, computed {low}")
        print(name, low)


if __name__ == "__main__":
    main()
