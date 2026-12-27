"""Additional checks for Stability.md. Run with Python 3, assertions enabled."""
from math import sin, cos, pi, sqrt, dist
from fractions import Fraction as Q
assert __debug__
p,q=Q(314,100),Q(22,7)
assert Q(1991,2000)*p*(1-(q/100)**2/6)*(2*p/43-(2*q/43)**3/6)>Q(9,20)
assert 1-(2*p/65)**2/2+(2*q/65)**4/24<Q(1991,2000)
assert Q(1,2)-Q(2,65)-Q(9,54)>Q(3,10)
assert Q(1,2)-Q(2,65)-3*(Q(1,43)+Q(1,100))>Q(9,25)
for n in range(100,10001):
    L=(2*n+43*(1-n%2)+85)//86
    assert 86*L>=2*n+43*(1-n%2)
    if n%2==0: assert 27*L<=n
    m=n//2
    assert 2*(m-L)+1<=n-2*n/43
for n in range(101,1002,8):
    m=n//2
    low={i for i in range(n-1) if i%4<2}
    assert len(low)==m
    for i in set(range(n))-low:
        assert {(i+m)%n,(i-m)%n}&low
        assert {(i+m-1)%n,(i-m+1)%n}-low
    if n>301: continue
    a=pi/n
    r=sqrt(2+2*cos(3*a)-sin(a)**2)-cos(a)
    assert 1-.45/n<1-3*a*a<r<1
    P=[((r if i in low else 1)*cos(2*a*i),
        (r if i in low else 1)*sin(2*a*i)) for i in range(n)]
    S=0
    for i,(x,y) in enumerate(P):
        u,v=P[i-1]
        s,t=P[(i+1)%n]
        assert (x-u)*(t-y)>(y-v)*(s-x)
        ds=sorted(dist((x,y),z) for z in P)
        S+=sum(b-c>1e-10 for c,b in zip(ds,ds[1:]))
    E=S-n*m
    assert 25*E>=9*n*m and E<=m*m-1
    if n==101: print(n,m,E)
print("checks passed")
