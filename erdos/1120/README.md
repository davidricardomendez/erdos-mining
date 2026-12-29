# A sharp inner radial bound for monic quartics in the unit disk

David Ricardo Méndez · 27 December 2026 · AI-assisted research note

## Statement and context

Let $f(z)=\prod_{j=1}^4(z-a_j)$, where $|a_j|\le1$. Call a unit vector $u$ safe if $|f(ru)|\le1$ throughout $0\le r\le1$.

**Proposed theorem.** There is a single unit vector $u$ such that

$$
|f(ru)|\le 1-r^4+r^5\quad(0\le r\le1),\qquad
|f(ru)|\le 1-r^4\quad(0\le r\le 2/5).
$$

Consequently for every $0\le r\le 2/5$,

$$
\sup_f\ \min_{u\ {\rm safe\ for}\ f}|f(ru)|=1-r^4.
$$

Indeed the safe directions form a compact set, and $z^4-1$ gives the reverse inequality by the reverse triangle inequality. The interval endpoint $2/5$ is a sufficient cutoff. Its optimality is unknown here.

This refines the radial question associated with [Erdős #1120](https://www.erdosproblems.com/1120). [Pendyala](https://doi.org/10.2139/ssrn.6850818) reports radial access through degree three and a sextic obstruction. [Přibil's preprint](https://doi.org/10.5281/zenodo.24794066) gives a computer-assisted quartic proof. [Soriano, Note III, §§3–4](https://github.com/juankysoriano/erdos-1120-escape/blob/6d0a02d45f30904713ddb1bb8a03cc97d8e367df/paper/detour.tex) also treats quartics and uses the same root-direction AM–GM estimate and weighted projection identity used below. The [external AI assessment of Soriano](https://erdosproblemaday.com/submission/y9x9nd) concerns his work alone. We claim no priority for quartic access.

**Correction, 29 December 2026.** This note has limited originality. Without the safety requirement the sharp inner value is a short corollary of Přibil's Lemmas 3 and 5, even on $[0,1/2]$, and his Lemma 4 covers our outer annulus case. The full profile can be derived from Soriano's earlier estimates with additional scalar and box checks. Neither author states it. What remains is the explicit joint statement and an alternative argument for mixed moduli without box enumeration. See the [full comparison](Prior.md). This leaves the general escape-length problem open.

## Proof

Write $P(r)=1-r^4+r^5$, $A=11/20$, $b_i=|a_i|$ and $B=\max b_i$. We use $P(r)\ge r$ on the unit interval and $1-r^4\ge r$ for $r\le2/5$.

### All roots in the outer annulus

Suppose $\min b_i\ge3/4$. Order the four arguments cyclically, retaining repetitions. The sums of the two gaps adjacent to each index average $\pi$. Choose an index with sum at most $\pi$ and let $u$ point towards that root of modulus $b$. For the two adjacent gaps $\alpha,\beta$, we have $\cos\alpha+\cos\beta\ge0$.

The product of the other three distances is at most $(1+r)(1+r^2)$. Indeed, by separate convexity of each distance in the corresponding modulus it suffices to take these three moduli in $\{0,1\}$. If one vanishes the product is at most $r(1+r)^2$. Otherwise the arithmetic mean of the two squared neighbor distances is at most $1+r^2$, and the remaining distance is at most $1+r$.

For $r\le b$ this gives $|f(ru)|\le(1-r)(1+r)(1+r^2)=1-r^4$. For $r\ge b$ it gives $|f(ru)|\le4(r-3/4)\le r$.

### All roots in the inner disk

If $B\le A$, choose $|u|=1$ with $|f(u)|\le1$ by the mean value property applied to $\sum_j\log|1-\overline{a_j}z|$ at zero. For $r\ge B$,

$$
|ru-a_j|^2-r|u-a_j|^2=(r-1)(r-b_j^2)\le0,
$$

so $|f(ru)|\le r^2$. For $r\le B$ at least one endpoint distance is at most one. For that factor the same identity gives a squared distance at most $r^2+(1-r)A^2\le A^2(2-A)$ by convexity on $[0,A]$. The remaining distances are at most $2A$. Thus the product is at most $A\sqrt{2-A}(2A)^3<0.882$, below both $\min P=1-256/3125$ and $1-(2/5)^4$.

### Choosing a root in the mixed case

Now $\min b_i\le3/4$ and $B\ge A$. Set $S=\sum_i a_i$, $X=\sum_i b_i^2$ and $p_i=\operatorname{Re}(a_i\overline S)/b_i$ for nonzero roots, with $p_i=0$ otherwise. Define

$$
h(x)=\frac{x^2}{2}+\min\left\{\frac32((1-x)^{-2/3}-1)-x,\ \frac85\right\},
$$

where the first entry is infinite at one. We show that some index with $b_i>0$ satisfies $p_i\ge X/2-h(b_i)$.

Put $T(x)=x(h(x)-2x^2)$. The polynomial checks below give

$$
T(x)>1/40\quad(A\le x\le1),\qquad
T(x)+\tfrac12(A-x)^2(A+x)>-1/200\quad(0\le x\le A).
$$

To see how these checks apply, define

$$
H(x,q)=(3x/2)^3-(1-x)^2[x(3/2+x+3x^2/2)+q]^3.
$$

For $0\le x<1$ the first entry in the minimum gives $T(x)>q$ precisely when $H(x,q)>0$, by monotonicity of cubing. The capped entry gives $x(8/5-3x^2/2)\ge x/10$, sufficient in both ranges.

Now expand

$$
\sum_i b_i(h(b_i)-X/2)=
\sum_i T(b_i)+\tfrac12\sum_{i<j}(b_i-b_j)^2(b_i+b_j).
$$

Reserve one index of modulus $B$. For each modulus $x<A$, use its pair with this reserved index to offset its possible negative contribution, since $(B-x)^2(B+x)\ge(A-x)^2(A+x)$. The sum exceeds $1/40-3/200>0$. Adding $\sum_i b_i p_i=|S|^2$ proves the selection claim.

### Controlling the selected radius

Take $b=b_i$, $u=a_i/b$, $Y=X-b^2$. The arithmetic-geometric mean inequality for the other three squared distances yields

$$
|f(ru)|^2\le(r-b)^2 D(r)^3,\qquad
D(r)=r^2+Y/3+2r(b-p_i)/3.
$$

If $r\ge b$ and $b<1$, the first entry in $h$ gives $D(1)\le(1-b)^{-2/3}$ by substitution. Since $D(0)\le1$, convexity gives $|f(ru)|\le(r-b)/(1-b)\le r$. When $b=r=1$ the product vanishes.

If $r\le b$, the cap gives

$$
D(r)\le r^2+Y(1-r)/3+2r(b+8/5)/3.
$$

For $b>3/4$, one of the other moduli is at most $3/4$, so $Y\le41/16$. For $b\le3/4$, use $Y\le3$ and $b-r\le(3/4)(1-r)$. Thus the respective upper bounds on $|f(ru)|^2$ are

$$
U(r)=(1-r)^2[r^2+41(1-r)/48+26r/15]^3,
$$

$$
V(r)=\tfrac9{16}(1-r)^2[r^2+(1-r)+47r/30]^3.
$$

The final four checks below bound both by $P(r)^2$ on the unit interval and by $(1-r^4)^2$ on the inner interval. This completes the proof.

## Rational certificates

For each row divide the interval into the stated number of equal parts. On each part $[a,b]$ take the Bernstein coefficients of the indicated degree $d$. Their minimum over all parts is given in the last column. Here $q_0=-(A-x)^2(A+x)/2-1/200$.

| Polynomial | Interval | $d$ | Parts | Minimum |
| --- | --- | ---: | ---: | ---: |
| $H(x,q_0)$ | $[0,A]$ | 11 | 8 | 159967326473808311/2254857830400000000000 |
| $H(x,1/40)$ | $[A,1]$ | 11 | 1 | 5564312004303/1638400000000000 |
| $P^2-U$ | $[0,1]$ | 10 | 4 | 5782927/327680000 |
| $P^2-V$ | $[0,1]$ | 10 | 1 | 201053/504000 |
| $(1-x^4)^2-U$ | $[0,2/5]$ | 8 | 1 | 154505609/4800000000 |
| $(1-x^4)^2-V$ | $[0,2/5]$ | 8 | 1 | 159969/390625 |

For a polynomial $g$ of degree at most $d$, the coefficient of $t^j$ in $(1+t)^d g((a+bt)/(1+t))$ divided by $\binom dj$ is its $j$th Bernstein coefficient. Positivity gives $g>0$ on $[a,b)$ by taking $t\ge0$, and the last coefficient is $g(b)$. Run `python3 verify.py` in this directory to reproduce the table by rational interpolation at $t=0,\ldots,d$. The script uses only the Python standard library.

The [second calculation](crosscheck.py) expands the polynomials directly in the power basis, checks their degrees and compares all six minima with the table and the interpolation program. Both calculations check only the scalar inequalities.

**Disclosure.** OpenAI ChatGPT/Codex agents developed the argument, searched for counterexamples and prior work, wrote this note and ran the exact checks. A separate symbolic root count in SymPy found zero roots in each listed interval with a positive left endpoint value. These checks cover the polynomial inequalities. The surrounding proof has received internal AI review only. No human verification or formal proof in a theorem prover is claimed.
