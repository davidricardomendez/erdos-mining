"""Exact checks for the comparison of 1120-I with Přibil and Soriano (Prior.md)."""
from fractions import Fraction as Q
from math import comb, isqrt

A0 = 1 - Q(805, 1000)**2           # lower bound for A = 4 - sum r_i^2
CUT = Q(2, 5)


def add(p, q, m=1):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + m*(q[i] if i < len(q) else 0) for i in range(n)]


def mul(*ps):
    out = [Q(1)]
    for p in ps:
        new = [Q(0)]*(len(out)+len(p)-1)
        for i, a in enumerate(out):
            for j, b in enumerate(p):
                new[i+j] += a*b
        out = new
    return out


def low(p, a, b, parts):
    """Least Bernstein coefficient of p over equal parts of [a, b]."""
    d, w = len(p)-1, (b-a)/parts
    best = None
    for k in range(parts):
        left = a+k*w
        c = [sum(p[i]*comb(i, j)*left**(i-j)*w**j for i in range(j, d+1)) for j in range(d+1)]
        m = min(sum(c[j]*Q(comb(i, j), comb(d, j)) for j in range(i+1)) for i in range(d+1))
        best = m if best is None else min(best, m)
    return best


ONE = Q(1)
INNER = [ONE, 0, 0, 0, -ONE]             # 1 - t^4
OUTER = [ONE, 0, 0, 0, -ONE, ONE]        # P(t) = 1 - t^4 + t^5
CUBE = mul([ONE, ONE], [ONE, 0, ONE])    # (1 - t^4)/(1 - t)


def bracket(a):
    """3 + 3t^2 + 2t - a - 2t(.20 - .71a)."""
    return [3-a, 2-2*(Q(1, 5)-Q(71, 100)*a), Q(3)]


def scalar():
    rows = []
    for a in (A0, Q(4)):                 # the condition is affine in A before cubing
        g3 = mul(*[bracket(a)]*3)
        rows.append((f"inner envelope, A={a}", add(mul([Q(27)], CUBE, CUBE), g3, -1), Q(0), CUT, 1))
        rows.append((f"outer envelope, A={a}",
                     add(mul([Q(27)], OUTER, OUTER), mul([ONE, -ONE], [ONE, -ONE], g3), -1), CUT, ONE, 4))
    # (1-t^4)^2 >= (1+3t/2)^3 (1-t)^5, after division by t(1-t)^2
    diff = add(mul(CUBE, CUBE), mul(*[[ONE, Q(3, 2)]]*3, *[[ONE, -ONE]]*3), -1)
    assert diff[0] == 0
    rows.append(("tangent factor", diff[1:], Q(0), ONE, 1))
    rows.append(("moved root, c=.805", add(OUTER, mul([-Q(805, 1000), ONE], CUBE), -1), Q(0), ONE, 4))
    for name, p, a, b, parts in rows:
        m = low(p, a, b, parts)
        assert m > 0, (name, m)
        print(f"{name}: {m}")
    # Control. The same test cannot give 1-t^4 on the whole unit interval.
    p = add(mul([Q(27)], CUBE, CUBE), mul(*[bracket(A0)]*3), -1)
    assert sum(c*Q(3, 4)**i for i, c in enumerate(p)) < 0


def lam(r, bits=40):
    """Rational lower bound for 4((1-r)^(-1/2)-1) - 2r + r^2, None for infinity."""
    if r == 1:
        return None
    x = 1/(1-r)
    root = Q(isqrt((x.numerator << 2*bits)//x.denominator), 1 << bits)
    return 4*(root-1)-2*r+r*r


def leaf(lo, hi):
    """Decide a box of ordered moduli with sum r_i^2 <= 4 - A0."""
    top = min(4-A0, sum(h*h for h in hi))
    if sum(x*x for x in lo) > 4-A0:
        return "empty"
    terms = []
    for x, h in zip(lo, hi):
        e = Q(1, 5)-Q(71, 100)*(4-top)-Q(5, 2)*(1-h)
        v = lam(x)
        if v is not None:
            e = max(e, (top-v)/2)
        terms.append(e*(h if e > 0 else x))
    for j in range(4):                   # Soriano's (5) for each suffix
        if sum(terms[j:]) + sum(hi[:j])**2/4 < 0:
            return "root direction"
    # Endpoint direction. For t <= R^2 the mean squared distance is at most
    # M = R^4 + R^2 s/2 + top/4. We test M^2 <= 1 - R^8 with s^2 <= sum(terms).
    R2 = hi[3]**2
    rest = 1-R2**4-R2**2-top/4           # sqrt(1-y) >= 1-y for 0 <= y <= 1
    if R2 <= Q(3, 4) and rest >= 0 and R2**2*sum(terms)/4 <= rest**2:
        return "endpoint direction"
    return None


def boxes():
    stack = [((Q(0),)*4, (ONE,)*4, 0)]
    count, depth, radius = {}, 0, Q(0)
    while stack:
        lo, hi, d = stack.pop()
        depth = max(depth, d)
        assert d < 60
        kind = leaf(lo, hi)
        if kind:
            count[kind] = count.get(kind, 0)+1
            if kind == "endpoint direction":
                radius = max(radius, hi[3])
            continue
        i = max(range(4), key=lambda j: hi[j]-lo[j])
        m = (lo[i]+hi[i])/2
        stack.append((lo, tuple(min(h, m) if j <= i else h for j, h in enumerate(hi)), d+1))
        stack.append((tuple(max(x, m) if j >= i else x for j, x in enumerate(lo)), hi, d+1))
    # On [R^2,1] the endpoint direction gives t^2. This is below 1-t^4 up to 2/5 and below P.
    assert CUT**2 < 1-CUT**4
    print("boxes", dict(sorted(count.items())), "depth", depth, "largest endpoint modulus", radius)


def pribil():
    """What Přibil's Lemmas 2 to 5 give for the profile, and a quartic they miss."""
    # Beyond the chosen root the balanced bound is r(1+r)(1+r^2). Then
    # 1-r^4-r(1+r)(1+r^2) = (1-2r)(1+r)(1+r^2), nonnegative exactly up to 1/2.
    gap = add(INNER, mul([Q(0), ONE], CUBE), -1)
    assert gap == mul([ONE, Q(-2)], CUBE)
    # Under his (2) the later part is at most r. Compare r with both envelopes.
    assert add(OUTER, [Q(0), ONE], -1) == mul([ONE, -ONE], INNER) and 1-CUT**4 > CUT
    # All moduli at least 3/4 satisfy (2).
    assert (1-Q(3, 4))*(1+1)*(1+1) == 1

    # f = (z+1/10)^2 (z-v)(z-conj v), v = (5+12i)/13.
    roots = [(Q(-1, 10), Q(0))]*2 + [(Q(5, 13), Q(12, 13)), (Q(5, 13), Q(-12, 13))]
    size = [Q(1, 10), Q(1, 10), ONE, ONE]
    assert all(x*x+y*y == r*r for (x, y), r in zip(roots, size))
    unit = [(x/r, y/r) for (x, y), r in zip(roots, size)]
    applies, admissible = [], 0
    for a in range(4):
        cos = [unit[a][0]*u[0]+unit[a][1]*u[1] for u in unit]
        for c in range(4):
            if c == a:
                continue
            b, d = [i for i in range(4) if i not in (a, c)]
            if cos[b]+cos[d] >= 0:
                admissible += 1
                left = (1-size[a])*(1+size[c])*(1+max(size[b], size[d]))
                assert left > 1
                applies.append((a, left))
    assert admissible and {a for a, _ in applies} == {0, 1}    # only the root -1/10
    jensen = ONE                                               # Lemma 2(b) with s = 1
    for r in size:
        jensen *= 1+r
    end = ONE                                                  # |f(-1)|^2
    for x, y in roots:
        end *= (-1-x)**2+y*y
    assert jensen > 1 and end > 1
    print("balanced direction: 1-r^4 up to 1/2. Missed quartic: least (2) value",
          min(v for _, v in applies), "Lemma 2(b)", jensen, "|f(-1)|^2", end)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    pribil()
    scalar()
    boxes()
