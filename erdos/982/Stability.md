# Finite stability on a radial grid, II. Bounds on the coefficient

27 December 2026 · Addendum to [the original note](README.md), submission bilfa7. AI-assisted research by David Ricardo Méndez using OpenAI ChatGPT. Candidate proof. A separate [external AI reading](https://erdosproblemaday.com/submission/bilfa7) of `7d60813` reported no gap. Human review and full formal verification remain outstanding.

Keep precisely the hypotheses and notation of the original note. In particular $n\ge100$, all points are extreme, the angles are $2\pi i/n$, radii are in $[1-0.45/n,1]$, and $d$ counts exceptions to a modal radius (one mode per parity for even order). Let $E=\sum_i D_i-\binom n2$.

**Theorem.** $E\ge 3nd/10$, and $E\ge 9nd/25$ in odd order. However, for every $n=8k+5\ge101$ there is an example with $d=m=(n-1)/2$ and $E\le m^2-1<nd/2$. In particular the optimal uniform coefficient is in $[0.30,2499/5050]$. The upper examples do not preclude an asymptotic coefficient of one half.

## 1. A gap estimate with the pin fixed

Write $m=\lfloor n/2\rfloor$, $B=\lfloor n/65\rfloor$, and
$$
L=\begin{cases}
\lceil n/43\rceil & n\text{ odd},\\
\lceil n/43+1/2\rceil & n\text{ even}.
\end{cases}
$$
Keep steps $1$ to $m-L$ and call the last $L$ steps the tail. Fix a pin of radius $A$. Compare targets to radius one, leaving the pin unchanged. At angle $\theta$ the reference distance is
$f(\theta)=\sqrt{1+A^2-2A\cos\theta}$.
For $1\le j\le m-L$, with $\delta=2\pi/n$, the reference gap is
$$
\frac{4A\sin((j+1/2)\delta)\sin(\pi/n)}
{f((j+1)\delta)+f(j\delta)}.
$$
With $x=(j+1/2)\delta\le\pi/2$, the denominator is at most $2(1-A)+2x$ by the triangle inequality and the unit chord bound. Since $x\ge3\pi/n$, this is at most $2.1x$. Using $\sin x\ge2x/\pi$ gives a gap of at least $8A\sin(\pi/n)/(2.1\pi)>0.9/n$.

For $x>\pi/2$ the denominator is at most four and $\pi-x\ge2\pi/43$ since $n-2j-1\ge2n/43$. Moving a target inward decreases either distance by between zero and $0.45/n$, since the angle is at least $\pi/2-\pi/n$ and the derivative in target radius is positive. Thus it suffices that the reference gap is at least
$$
 A\sin(2\pi/43)\sin(\pi/n)>0.45/n.
$$
Use $A\ge0.9955$, $\sin t\ge t-t^3/6$ and $3.14<\pi<22/7$. In the first range arbitrary movements cost at most $0.9/n$ in a comparison. Consequently each kept step is separated from all others, including the tail (for later tail steps use monotonicity of $f$ and the same inward error bound).

For $B<j\le m-L$, unequal radii split the step because $A\cos(j\delta)\le\cos(2\pi/65)<0.9955$ and the squared distance is strictly increasing in target radius.

## 2. Recovering a portion of the tail

By the midpoint count in §2 of the original note, at least $nd/2$ row-step pairs have unequal target radii. At most $2d$ such pairs occur per step. Hence the kept contribution is at least
$$
 n(m-L)+nd/2-2(B+L)d.
$$
The first $B$ steps have lost only their possible bonus.

* Odd order. At each tail step take the positive target if its radius is modal. There are $n-d$ choices of pin per step. For each pin these lengths increase strictly with step because the target radius is fixed, even if the pin is exceptional. Thus $E\ge nd/2-(2B+3L)d$. Use $L/n\le1/43+1/100$.
* Even order with $d<n/4$. The alternating template argument of §3 of the original note applies to the tail alone. Its distinct contribution is at least $nL-n/2$ before removing entries with exceptional pin or positive target. At most $2Ld$ entries are removed. Hence $E\ge nd/2-(2B+4L)d$.
* Even order with $d\ge n/4$. Choose the more numerous parity of tail steps. For a fixed pin the positive targets of those steps have a common index parity. Retain only targets of the corresponding modal radius. Again their lengths increase strictly, yielding at least $(n-d)L/2$ in total. The loss from $nL$ is at most $(n+d)L/2\le5Ld/2$. Thus $E\ge nd/2-(2B+9L/2)d$.

For even $n$, $L\le n/27$ by rounding for $n\ge109$ and direct substitution at $100,102,104,106,108$. Now $1/2-2/65-9/54>3/10$, proving the bounds.

## 3. A family forcing collisions

Put $a=\pi/n$, $n=8k+5$, $m=4k+2$. Assign radius $r$ at indices congruent to 0 or 1 modulo 4 among $0,\ldots,n-2$, and radius one elsewhere, including $n-1$. There are $m$ low vertices. Choose $r$ so that
$$
 1+r^2+2r\cos a=2+2\cos(3a).
$$
The left side increases on $[0,1]$. At 1 the excess is $4\sin(2a)\sin a<8a^2$. The derivative exceeds 3 throughout $[1-3a^2,1]$, so $1>r>1-3a^2>1-0.45/n$. Also $r>2\cos(2a)-1$ since $4\sin^2 a>3a^2$. Every high vertex is exposed by radial projection. Each low vertex has one low and one high neighbor, and the signed turn there has sign $r+1-2\cos(2a)>0$ by the determinant formula. The cyclic polygon is simple since edges lie in successive angular sectors. All turns are positive, proving strict convexity.

For a high pin $i$, set $t=i+m\bmod n$ in standard representatives. The targets at step $m$ are $t,t+1$ and those at $m-1$ are $t-1,t+2$, cyclically. The first pair contains a low vertex and the second a high one. Indeed $t\equiv2\bmod4$ is impossible since $i=t-m\bmod n$ would have residue 0 or 1 and cannot be $n-1$ (that pin gives $t=m-1$). For residues 0, 1, 3 respectively use the low/high witnesses $(t,t-1),(t,t+2),(t+1,t-1)$, replacing the first pair by $(0,n-2)$ when $t=n-1$.

The defining equation now identifies one length across the two steps at each high pin. Before cross-step identifications the total is at most $nm+m(m+1)$ by the odd midpoint count. Deduct at least $m+1$ coincidences, one per high row. This gives $E\le m^2-1$ as claimed.

The reviewer's experiments motivated the question about one half. See the [original bibliography](README.md) for prior methods. No priority claim or resolution of general #982 is intended. [Checks](stability.py) are supplementary. The existing Lean file concerns the earlier arithmetic only.
