"""Exact Bernstein certificates for the six inequalities in the note."""
from fractions import Fraction as Q
from math import comb

A = Q(11, 20)


def H(x, target):
    return (3*x/2)**3 - (1-x)**2 * (x*(Q(3, 2)+x+3*x*x/2)+target)**3


def small(x):
    return H(x, -((A-x)**2*(A+x)/2 + Q(1, 200)))


def large(x):
    return H(x, Q(1, 40))


def F(x):
    return (1-x**4+x**5)**2 - (1-x)**2 * (x*x+41*(1-x)/48+26*x/15)**3


def G(x):
    return (1-x**4+x**5)**2 - Q(9, 16)*(1-x)**2 * (x*x+(1-x)+47*x/30)**3


def inner_F(x):
    return F(x) - (1-x**4+x**5)**2 + (1-x**4)**2


def inner_G(x):
    return G(x) - (1-x**4+x**5)**2 + (1-x**4)**2


def coefficients(f, d, a, b):
    # Recover Bernstein coefficients b_i by interpolating
    # (1+t)^d f((a+b*t)/(1+t)) = sum_i binom(d,i) b_i t^i.
    out = [Q(0)] * (d+1)
    for k in range(d+1):
        value = (1+k)**d * f((a+b*k)/(1+k))
        basis = [Q(1)]
        for j in range(d+1):
            if k == j:
                continue
            value /= k-j
            basis = [u-j*v for u, v in zip([0]+basis, basis+[0])]
        for i in range(d+1):
            out[i] += value*basis[i]/comb(d, i)
    return out


for f, d, a, b, pieces in [(small, 11, Q(0), A, 8),
                            (large, 11, A, Q(1), 1),
                            (F, 10, Q(0), Q(1), 4),
                            (G, 10, Q(0), Q(1), 1),
                            (inner_F, 8, Q(0), Q(2, 5), 1),
                            (inner_G, 8, Q(0), Q(2, 5), 1)]:
    step = (b-a)/pieces
    low = min(min(coefficients(f, d, a+i*step, a+(i+1)*step))
              for i in range(pieces))
    print(f.__name__, low)
    if low <= 0 or not isinstance(low, Q):
        raise ArithmeticError("Certificate failed")
