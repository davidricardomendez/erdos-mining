# III. The asymptotic coefficient on equally spaced rays

27 December 2026 · Research note for #982, David Ricardo Méndez. Developed and checked with OpenAI ChatGPT. Candidate proof. A separate [external AI reading](https://erdosproblemaday.com/submission/bilfa7) of `998059c` reported no gap. Human review and full formal verification remain outstanding. This is a question about the restricted stability estimate in [I](README.md) and [II](Stability.md), not a solution of general Erdős #982.

Let $n\ge100$, $P_i=r_i(\cos(2\pi i/n),\sin(2\pi i/n))$, $1-0.45/n\le r_i\le1$, indices modulo $n$. All points are extreme. Let $S$ sum over pins the number of distinct positive distances to other vertices. Set $m=\lfloor n/2\rfloor$, $E=S-\binom n2$. Use one group of all indices for odd order, and the two parity groups for even order. In each group select a most frequent radius. Let $d$ be the total number of exceptions.

**Claim.** If $C_n$ is the infimum of $E/(nd)$ for $d>0$ in this family, then
$$
\tfrac12-O((\log n/n)^{1/4})\le C_n\le \tfrac12+O(1/n).
$$
In particular $C_n\to1/2$ along both parities. The finite counterexamples in II are consistent with this limit.

The main assertion is a uniform approximation, independent of how many distinct radii occur. For a pin $i$, step $j$ consists of the targets at $i\pm j$, $1\le j\le m$, with the antipode counted once. Let $U$ count pin-step pairs with unequal target radii. Then
$$
0\le nm+U-S=O(n^{7/4}(\log n)^{1/4}). \tag{1}
$$
Within a step, equal radii give equal distances, proving the left inequality. We bound losses from the putative count $nm+U$.

## 1. Removing the ends

Write $T=(\log n/n)^{1/4}$, and work for sufficiently large $n$. Discard steps $j<\sqrt n$ and $j>n/2-nT$. This loses at most $O(n^2T)$ from the putative count. All retained steps with unequal radii split: the squared length to radius $s$ has derivative $2(s-r_i\cos(2\pi j/n))>0$, using $1-\cos(2\pi/\sqrt n)\sim2\pi^2/n$.

A further loss is bounded by the number of pairs of targets at different retained steps with equal length from the same pin. Indeed a class of $q$ equal step representatives loses $q-1\le\binom q2$. Write the steps as $j<k$, $h=k-j$. Necessarily $j>n/3$ for all large $n$. Moving to unit radii alters each distance by at most $0.9/n$, whereas for $j\le n/3$ even the next unit chord exceeds the current one by at least $(\pi-o(1))/n$, by the mean value theorem.

## 2. A smooth constraint on the two target radii

Write $A$ for the pin radius and $s,r$ for the target radii in increasing step order. Put
$$
 t=\pi(n-j-k)/n,\qquad b=\pi h/n.
$$
Thus $2\pi T\le t<\pi/3$, $0<b\le t$, and the two unsigned angles are $\pi-t-b,\pi-t+b$. Equality of squared lengths gives exactly
$$
 (s-r)(s+r+2A\cos t\cos b)=2A(s+r)\sin t\sin b.
$$
In particular $tb=O(1/n)$ by the radial band and the linear lower bound on sine. Hence $h=O(1/T)$ and $b^2=O(1/n)$. Uniformly,
$$
 n(s-r)=2\pi h\tan(t/2)+O(1/n). \tag{2}
$$
Indeed $2A(s+r)/(s+r+2A\cos t\cos b)=2/(1+\cos t)+O(1/n)$ by substitution, with denominator bounded away from zero. Replacing $\sin b$ by $b$ costs relative error $O(b^2)$ and $nb\sin t=O(1)$. The pin radius has disappeared to the needed accuracy.

If the targets are on the same side (both positive steps or both negative), their indices differ by $h$ up to sign. Each such pair has at most two pins on its perpendicular bisector, by extremality. This costs $O(n/T)$ altogether.

## 3. Opposite sides and rectangles

Fix $h$ and the orientation $\sigma=\pm1$ so the targets are $i+\sigma j,i-\sigma k$. Use reflected coordinates if necessary: let $x$ be the representative of $\sigma i+j$ in $[0,n)$ and $y=x+n-j-k$ in $[0,2n)$. Write $R_z=r_{\sigma z\bmod n}$. Form a bipartite graph on these two integer ranges, one edge $(x,y)$ per collision. It is simple: $j+k=n-(y-x)$ and $k-j=h$ recover both steps, then $x$ recovers the pin.

Every edge satisfies
$$
 n(R_x-R_y)=F_h((y-x)/n)+O(1/n),\qquad
 F_h(z)=2\pi h\tan(\pi z/2),\quad 2T\le z\le1/3.
$$
Consider a rectangle of four edges with $x_1<x_2$, $y_1<y_2$. Taking the alternating sum cancels the radii exactly. All arguments in the full rectangle lie between their corner extrema. Since
$$
 F_h''(z)=\pi^3 h\sec^2(\pi z/2)\tan(\pi z/2)\ge c h T,
$$
the absolute alternating sum of the four function values is at least $chT(x_2-x_1)(y_2-y_1)/n^2$, by integration of the mixed derivative of constant sign. Consequently
$$
 (x_2-x_1)(y_2-y_1)=O(n/(hT)).
$$
For fixed left vertices at separation $D$, the common neighbors thus lie in an interval of length $O(n/(hTD))$ if there are at least two. Counting pairs at each right vertex gives
$$
 \sum_y\binom{\deg y}{2}
 \le\sum_{D=1}^{n-1}n(1+O(n/(hTD)))
 =O(n^2+n^2\log n/(hT)).
$$
By Cauchy-Schwarz, with at most $2n$ right vertices and at most $2n^2$ edges, the edge count is
$O(n^{3/2}(1+\sqrt{\log n/(hT)}))$.
Summing over both orientations and $1\le h\le O(1/T)$ costs
$$
 O(n^{3/2}\sqrt{\log n}/T)=O(n^2T).
$$
Here we used $\sum_{h\le H}h^{-1/2}\le2\sqrt H$. This proves (1).

## 4. Uniformity for sparse exceptions and sharpness

By the midpoint identity of [I, §2](README.md), each unequal unordered pair in a group contributes once in odd order, twice in even order. Thus $U\ge nd/2$ by the multiplicity bound. Counting only modal versus exceptional pairs also gives $U\ge nd-2d^2$: a group of size $q$ with $e$ exceptions has at least $e(q-e)$ such pairs before weighting.

For $d\ge n/12$, (1) now gives $E/(nd)\ge1/2-O(T)$. For $0<d<n/12$, retain the actual $U$ in the proof of [I, §§2–3](README.md). With $F=\lfloor n/60\rfloor+\lfloor n/16\rfloor$, the separated interior contributes at least $n(m-F)+U-2Fd$, and the surviving exterior contributes at least $nF-2Fd$ minus $n/2$ in even order only. Hence
$$
 E\ge U-4Fd\ge nd(1-2d/n-19/60)\ge31nd/60.
$$
This avoids dividing a uniform additive error by a small $nd$.

Finally take all radii distinct in $(\max(1-0.45/n,\cos(2\pi/n)),1)$. Every vertex is exposed by its radial direction. Then $d\ge n-2$ and $S\le n(n-1)$, giving $C_n\le(n-1)/(2(n-2))$.

## Scope and reproducibility

The earlier [bibliography](README.md) describes the Fishburn problem and prior split counting. The review of [bilfa7](https://erdosproblemaday.com/submission/bilfa7) motivated the coefficient question. The rectangle estimate above uses only the law of cosines, calculus and double counting. No asymptotic theorem from the cited research draft is assumed. Priority is unconfirmed. Run [asymptotic.py](asymptotic.py) for numerical and combinatorial sanity checks. These are not a formalization or independent verification.
