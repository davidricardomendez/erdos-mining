# A finite stability bound for Erdős problem 982 on equally spaced rays

Candidate partial result · 27 December 2026

[Erdős Problem a Day](https://erdosproblemaday.com/submission/bilfa7) assigned its AI verdict VERIFIED to the restricted theorem at `ec6afbe` after two readings. See the [research log](../../RESEARCH.md) for the separate assessments of the addenda.

## Statement

Erdős asks whether some vertex of every convex $n$-gon sees at least $\lfloor n/2\rfloor$ distinct positive distances. Here is a restricted result with a quantitative surplus for the stronger sum conjecture of Fishburn.

Let $n\ge100$, $\delta=2\pi/n$, and
$$
 P_i=r_i(\cos(i\delta),\sin(i\delta)),\qquad
 1-\frac{9}{20n}\le r_i\le1,\qquad i\in\mathbb Z/n\mathbb Z.
$$
Assume every point is an extreme point of their convex hull. In odd order choose a most frequent radius. In even order choose one most frequent radius separately on each parity of indices. Let $d$ count the indices that differ from their chosen radius. Ties in the choice do not affect $d$. Write $D_i$ for the number of distinct positive distances from $P_i$ and $S=\sum_i D_i$.

**Claim.**
$$
 S\ \ge\ \binom n2+\frac{nd}{40}.
$$
If $d<n/4$, the coefficient $1/40$ may be replaced by $11/60$. Thus some vertex sees at least $\lceil (n-1)/2+d/40\rceil$ lengths. The radii need not have any periodicity. The angular spacing, in contrast, is exact.

## 1. Isolating a block of steps

Let $m=\lfloor n/2\rfloor$. Step $j$ in row $i$ consists of the targets at $i\pm j$, for $1\le j\le m$, counted just once if identical. Put
$$
 B=\lfloor n/60\rfloor,\quad L=\lfloor n/16\rfloor,\quad F=B+L\le19n/240.
$$
Call the steps $B<j\le m-L$ interior. The other $F$ steps include the antipode when $n$ is even.

With $w=9/(20n)$ and $R=1-w/2$, moving every point to radius $R$ moves each by at most $w/2$. Consequently each distance at step $j$ differs from $2R\sin(j\pi/n)$ by at most $w$. The consecutive reference gaps for $B\le j\le m-L$ satisfy
$$
 4R\sin(\pi/(2n))\cos((j+1/2)\pi/n)
 \ \ge\ 4R\sin(\pi/(2n))\sin(19\pi/400)>2w .
$$
Indeed $(L-1/2)/n\ge 1/16-3/(2n)\ge19/400$. For the strict inequality use $R\ge0.99775$, $4n\sin(\pi/(2n))>6.27$ and $\sin(19\pi/400)>0.148$, from $\sin t\ge t-t^3/6$ and $3.14<\pi<22/7$. By monotonicity of the reference lengths, every interior step is separated from every other step, including all exterior ones.

The squared distance to a target of radius $s$ at step $j$ is
$$
 r_i^2+s^2-2r_i s\cos(j\delta).
$$
For an interior step, $r_i\cos(j\delta)\le\cos(\pi/30)<0.9955\le s$ (use $\cos t\le1-t^2/2+t^4/24$ at $\pi/30$). Hence unequal target radii give two different distances at that step.

## 2. Counting split steps

Let $U$ count all row-step pairs with unequal target radii, whether or not their distances coincide. For odd $n$ each unordered pair of distinct indices $u,v$ occurs once, since $2i=u+v$ modulo $n$ has one solution. For even $n$ just the same-parity pairs occur, each twice. In each case the midpoint index determines the unsigned step uniquely.

In a group of size $q$ with multiplicities $c_t$ and largest multiplicity $q-e$, there are
$$
 \tfrac12(q^2-\sum_t c_t^2)\ \ge\ qe/2
$$
unequal pairs. Apply this to one group of size $n$ in odd order, or twice the counts from two groups of size $n/2$ in even order. Thus $U\ge nd/2$.

At any fixed step the targets have the same chosen radius. An unequal pair therefore uses at least one of the $d$ exceptional indices, each of which appears at most twice at that step over all rows. At least $nd/2-2Fd$ unequal pairs remain in the interior. By Section 1 the interior contributes at least
$$
 n(m-F)+nd/2-2Fd. \tag{1}
$$

If $d\ge n/4$, discard all exterior contributions. Since $nm\ge\binom n2$ and $nF\le4Fd$, the surplus is at least $nd/2-6Fd\ge nd/40$.

## 3. Restoring the exterior when $d<n/4$

Replace all exceptional radii by their chosen values to form a reference polygon. For odd order it is regular. For even order scale its two radii to $1,r$ with $r\le1$. Then $r>\cos\delta$. Indeed, among the $n/2$ centers of the smaller-radius parity, at most $2d$ have an exception at the center or either neighbor. At a surviving triple the middle point must lie beyond the chord of its neighbors. The origin lies inside the original hull since the rays are not contained in any closed semicircle. This proves the assertion, including the trivial equal-radius case.

For completeness we give the template computation used in [1, §5]. In even order set $c=\cos\delta$ and let $A$ be a reference pin radius after scaling. Write $T_s(j)^2=A^2+s^2-2As\cos(j\delta)$. This increases weakly with $s\in[c,1]$ for $j\ge1$. For $1\le j<m$,
$$
 T_c(j)^2-T_1(j-1)^2
 =\sin\delta\,(2A\sin(j\delta)-\sin\delta)>0
$$
since $A\ge c>1/2$ and $\sin(j\delta)\ge\sin\delta$. Thus steps $1,\ldots,m-1$ have distinct lengths. The antipode adds another whenever its radius is 1, in at least half the rows. Consequently the exterior steps in the reference give at least $nF-n/2$ distinct lengths summed by rows in even order, and $nF$ in odd order.

Use only the positive-direction target $i+j$ at each exterior step. This realizes all reference lengths there by reflection. Deleting entries with exceptional pin or exceptional target costs at most $2Fd$ entries in total, as each fixed step is a permutation of the indices. Every remaining entry is unchanged in the original configuration (undo the common scaling). Removing one entry destroys at most one distinct length. By Section 1 these surviving exterior lengths do not conflict with any interior length. Adding them to (1) gives
$$
 S\ge\binom n2+nd/2-4Fd\ge\binom n2+11nd/60 .
$$
This concludes the proof.

## Scope, attribution and checks

* [1] [Proofs of Erdős Problem #982 and the Fishburn Conjecture for Sufficiently Large Convex Polygons](https://hexagonmath.org/pdf/2612.03846v3), research draft, 24 December 2026, §5 and Appendix H. The alternating reference calculation and the idea of counting split steps are prior work. This argument does not assume the draft's asymptotic claims.
* [2] Puniru, [Pinned distances under exact and approximate rotational symmetry](https://github.com/Puniru01/erdos-982-note/blob/367255b5b1ded882e1b4fbfaae6600fba40fb9d3/04-Special-Cases/Rotations.tex) and [Large orders](https://github.com/Puniru01/erdos-982-note/blob/v1/05-Large-Orders-Working-Paper/LargeOrders.tex). Related symmetry and deletion arguments. Equal angular spacing alone does not require the radii to be rotation invariant.
* [3] [Erdős problem 982](https://www.erdosproblems.com/982), [statement and literature mirror](https://erdosproblems.ai/wiki/problems/distance_problems/E0982).

The proposed contribution is the explicit finite surplus in terms of departures from the most frequent radii, using separation of a central block and counting only unchanged exterior entries. Priority is unconfirmed. This does not settle arbitrary convex polygons. The argument is elementary and does not rely on computation. AI assistance included development, drafting, adversarial checks and numerical experiments. No independent human review or complete Lean formalization is claimed.

## Reproduction

The accompanying files are optional checks. Run `python3 check.py` with assertions enabled and `lean Counts.lean` with Lean 4.19.0 and Std. The Python script checks rational margins, then tests 275 polygons, including 19 instances of equality in the original sum bound. The numerical portion uses floating point with a gap threshold of $10^{-10}$ when counting distinct lengths. The Lean file proves the multiplicity inequality, the trimming budget and two final arithmetic implications conditional on the counts. It does not formalize the geometry or the entire theorem.
