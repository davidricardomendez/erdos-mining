"""Finite regression tests for parity, antipodes, wraparound and the graph lift."""
from collections import Counter
from itertools import combinations


def check(n):
    m = n // 2
    pairs = Counter(tuple(sorted(((i-j) % n, (i+j) % n)))
                    for i in range(n) for j in range(1, m+1) if 2*j != n)
    expected = Counter({(u, v): 1 if n % 2 else 2
                        for u, v in combinations(range(n), 2)
                        if n % 2 or (u+v) % 2 == 0})
    if pairs != expected:
        raise ValueError(f"midpoints at {n}")
    # Exhaust both orientations for every pair of non-antipodal steps.
    for sign in (-1, 1):
        for h in range(1, (n+1)//2):
            edges = set()
            for j in range(1, (n+1)//2-h):
                k = j+h
                for i in range(n):
                    x = (sign*i+j) % n
                    y = x+n-j-k
                    recovered = (n-(y-x)-h) // 2
                    if not (x < y < 2*n and sign*x % n == (i+sign*j) % n
                            and sign*y % n == (i-sign*k) % n and recovered == j
                            and sign*(x-recovered) % n == i):
                        raise ValueError((n, i, j, k, sign))
                    edges.add((x, y))
            if len(edges) != n*((n+1)//2-h-1):
                raise ValueError("duplicate edge")


for order in [*range(3, 33), 100, 101, 102, 103]:
    check(order)
print("midpoint and lift checks passed for 34 orders")
