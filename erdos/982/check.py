"""Numerical stress tests, not a proof. Run Python 3 without -O."""
from math import cos,sin,pi,dist,sqrt
from collections import Counter
from random import Random
from fractions import Fraction as Q
assert __debug__
rng=Random(982)
# Rational margins used for the trigonometric estimates.
p=Q(314,100)
q=Q(22,7)
assert 2*p*(1-(q/200)**2/6)>Q(627,100)
x=19*p/400
assert x-x**3/6>Q(148,1000)
assert Q(3991,4000)*Q(627,100)*Q(148,1000)>Q(9,10)
assert 1-(p/30)**2/2+(q/30)**4/24 < Q(1991,2000)

def test(rs, equal=False):
    n=len(rs)
    m=n//2
    b=n//60
    l=n//16
    f=b+l
    t=2*pi/n
    pts=[(r*cos(t*i),r*sin(t*i)) for i,r in enumerate(rs)]
    assert min(rs)>=1-.45/n and max(rs)<=1
    for i,c in enumerate(pts):
        a,bp=pts[i-2],pts[i-1]
        assert (bp[0]-a[0])*(c[1]-a[1])>(bp[1]-a[1])*(c[0]-a[0])
    groups=[rs] if n%2 else [rs[::2],rs[1::2]]
    d=n-sum(max(Counter(g).values()) for g in groups)
    S=U=M=0
    for i,x in enumerate(pts):
        ds=[dist(x,y) for y in pts]
        vals=sorted(v for v in ds if v)
        S+=1+sum(y-z>1e-10 for z,y in zip(vals,vals[1:]))
        prev=0
        for j in range(1,m+1):
            u,v=(i+j)%n,(i-j)%n
            unequal=rs[u]!=rs[v]
            U+=unequal
            if b<j<=m-l+1: assert min(ds[u],ds[v])>prev
            if b<j<=m-l and unequal:
                M+=1
                assert ds[u]!=ds[v]
            prev=max(ds[u],ds[v])
    excess=S-n*(n-1)//2
    assert 2*U>=n*d and M>=U-2*f*d
    assert 40*excess>=n*d
    if 4*d<n: assert 60*excess>=11*n*d
    if equal: assert excess==0
    return d,excess
cases=[]
for n in [100,101,102,103,111,112,119,120,121,127,128,143,144,199,200,239,240,241,400]:
    t=2*pi/n
    cases.append(test([1.]*n,n%2==1))
    if n%2==0:
        c=cos(t)
        r=(c+sqrt(c*c+3))/3 if n%4==0 else sqrt(2+2*c)-1
        cases.append(test([1.,r]*(n//2),True))
    # Small arbitrary changes preserve strict convexity by radial support.
    for count in (1,n//4-1,n//4,n//4+1,n//2,n):
        for discrete in (False,True):
            rs=[1.]*n
            for i in rng.sample(range(n),count):
                rs[i]-=(1-cos(t))*.85*(rng.choice([.5,1.]) if discrete else rng.uniform(.1,1))
            cases.append(test(rs))
    # Use the entire radial slack on a smooth nonconstant curve.
    cases.append(test([1-.225/n*(1+cos(t*i)) for i in range(n)]))
print(len(cases),'polygons,',sum(e==0 for d,e in cases),'equality cases')
