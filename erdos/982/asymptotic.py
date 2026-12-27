"""Supplementary checks for Asymptotic.md. Python 3, no -O."""
from math import pi, sin, cos, tan, sqrt
from random import Random
assert __debug__
rng=Random(98203)
tested=0
for n in [101,200,1001,5000,10001,100000]:
    m=n//2
    for _ in range(12000):
        h=rng.randint(1,max(1,int(sqrt(n)/5)))
        k=m-rng.randrange(1+int(.03*n/h))
        j=k-h
        t=pi*(n-j-k)/n
        b=pi*h/n
        A=1-.45*rng.random()/n
        s=1-.45*rng.random()/n
        # Solve the law of cosines for the larger-step radius r.
        c=A*cos(t-b)
        r=sqrt(c*c+s*s+2*A*s*cos(t+b))-c
        if not 1-.45/n<=r<=1:
            continue
        tested+=1
        assert abs(n*(s-r)-2*pi*h*tan(t/2))<5/n
        assert h*t<1
        i=rng.randrange(n)
        for sign in (-1,1):
            x=(sign*i+j)%n
            y=x+n-j-k
            assert y%n==(sign*i-k)%n
            assert n-(y-x)-h==2*j
assert tested>1000
print(tested,"constructed local equalities (global convexity not assumed)")
for n in range(100,401):
    radii=[rng.randrange(4) for _ in range(n)]
    U=sum(radii[(i-j)%n]!=radii[(i+j)%n]
          for i in range(n) for j in range(1,n//2+1))
    groups=[radii] if n%2 else [radii[::2],radii[1::2]]
    d=0
    exact=0
    for g in groups:
        counts=[g.count(x) for x in set(g)]
        d+=len(g)-max(counts)
        exact+=len(g)**2-sum(c*c for c in counts)
    assert 2*U==len(groups)*exact and 2*U>=n*d and U>=n*d-2*d*d
for _ in range(30000):
    # Check the mixed difference lower bound on rectangles.
    T=rng.uniform(.005,.2)
    a,b,c=[rng.uniform(.001,.1) for _ in range(3)]
    def f(z): return 2*pi*tan(pi*z/2)
    z=T+a
    assert f(z+b+c)-f(z+b)-f(z+c)+f(z)>=pi**4*T*b*c/2
print("midpoint counts and mixed differences passed")
