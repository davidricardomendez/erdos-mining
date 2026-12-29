# Deriving 1120-I from earlier estimates

29 December 2026 · task R01 · AI-assisted comparison, internal review only

**Finding.** The [quartic profile](README.md) follows from intermediate estimates in [Soriano, Note III, §§3, 4 and 6](https://github.com/juankysoriano/erdos-1120-escape/blob/6d0a02d45f30904713ddb1bb8a03cc97d8e367df/paper/detour.tex), dated 21 December, six days before our note. The extra input is one sharper scalar comparison and a simpler endpoint test, both checked in [prior.py](prior.py). Soriano does not state the profile. His Theorem 1 alone does not give it, as the last section shows. We withdraw the suggestion that the profile is a substantive advance over that work.

Let $f(z)=\prod_{i=1}^4(z-a_i)$ with $r_i=|a_i|\le1$ and $r_1\le\dots\le r_4$. Put $S=\sum a_i$, $s=|S|$, $Q=\sum r_i^2$, $A=4-Q$, $c=\prod r_i=|f(0)|$ and $P(t)=1-t^4+t^5$. The target is one direction $u$ with $|f(tu)|\le P(t)$ on $[0,1]$ and $|f(tu)|\le1-t^4$ on $[0,2/5]$. Let $e(t)$ be $1-t^4$ up to $2/5$ and $P(t)$ afterwards. Equation numbers are Soriano's.

## Large constant term, c ≥ .805

For $c<1$, his (7) writes $f$ as a convex combination of $g_{v,c}(z)=(z-cv)g(z)/(z-v)$, where $g$ is monic with all roots $v$ on the unit circle. His §6 finds a root $u$ of $g$ with $|g(tu)|\le1-t^4$. He credits this last argument to Přibil, Remark 1, following [Pendyala, proof of Lemma 1](https://arxiv.org/abs/2606.24875). His (8) is

$$|g_{v,c}(z)|^2=c|g(z)|^2+(1-c)(|z|^2-c)\left|\frac{g(z)}{z-v}\right|^2.$$

For $t\le\sqrt c$ the second term is nonpositive, so $|f(tu)|\le\sqrt c\,(1-t^4)$ at once. This covers $[0,2/5]$. For $t\ge\sqrt c$ he bounds every summand by $(t-c)(1+t)(1+t^2)$, which is below $P(t)$ for $c\ge.805$. If $c=1$ then $f=g$. Here the profile is an immediate corollary, with no new idea.

## Small constant term, c ≤ .805

Now $.351975\le A\le4$. Write $a_i=r_iu_i$, $D_i=\operatorname{Re}(S\bar u_i)$ and

$$E_i=\max\left(\tfrac12(Q-\lambda(r_i)),\ .20-.71A-2.5(1-r_i)\right),\qquad \lambda(r)=4((1-r)^{-1/2}-1)-2r+r^2.$$

**Root directions.** Suppose $r_i>0$ and $D_i\ge E_i$. Soriano shows that $u_i$ is safe. The same condition gives the profile.

- For $t\ge r_i$, his (1) and (2) with convexity of the bracket give $|f(tu_i)|\le(t-r_i)/(1-r_i)\le t$ (for $r_i=1$ only $t=1$ occurs, where $f$ vanishes). Also $t\le P(t)$, and $t\le1-t^4$ up to $2/5$.
- For $0<t<r_i$, replace the bound one by $e(t)$ in his derivation of (3). Since $e(t)^2\ge(1-t^4)^2\ge(1+\tfrac32t)^3(1-t)^5$, failure would require

$$2tD_i<3+3t^2+2t-3\left(\frac{e(t)}{1-t}\right)^{2/3}-A-5t(1-r_i).$$

This contradicts $D_i\ge.20-.71A-2.5(1-r_i)$ if $3+3t^2+2t-A-2t(.20-.71A)\le3(e/(1-t))^{2/3}$. The left side is affine in $A$, so $A=.351975$ and $A=4$ suffice. After cubing these are polynomial inequalities, certified by positive Bernstein coefficients.

**Endpoint direction.** Suppose $D_i<E_i$ for every nonzero root. His (5) bounds $s^2=\sum r_iD_i$ through suffix sums. It either gives a contradiction or bounds $s^2$ by $\sum r_iE_i$. In the second case take $|u|=1$ with $|f(u)|\le1$. The identity

$$|tu-a_i|^2-t|u-a_i|^2=(t-1)(t-r_i^2)$$

gives $|f(tu)|\le t^2$ for $t\ge r_4^2$, below both envelopes. For $t\le r_4^2$ the arithmetic-geometric mean inequality gives $|f(tu)|\le M^2$ with $M=r_4^4+\tfrac12r_4^2s+\tfrac14Q$. It suffices that $M^2\le1-r_4^8$.

The program covers all ordered moduli with $Q\le4-.351975$ by 240 rational boxes: 168 contradictions in (5) and 72 endpoint cases. Both halves of a bisection contain the cut. This completes the derivation, conditional on Soriano's (1)–(5), (7) and (8), which we rederived by hand.

## What differs

| Step | Earlier source | Our note |
| --- | --- | --- |
| Unit roots, $1-t^4$ | Pendyala's gap argument, then Přibil and Soriano §6 | Outer annulus case. Allows moduli down to 3/4 by separate convexity |
| AM–GM along a root | Soriano (1) | Same bound |
| Later part of the radius | Soriano (2) | The first entry of $h$ is the sharper $k=3$ form of the same condition |
| Choice of root | Soriano (5), boxes | Capped inequality with $T$, no enumeration |
| No good root | Soriano (6), adapting Přibil's Lemma 2 | Needed only for $\max r_i\le11/20$ |
| Profile $e(t)$ and its sharpness | Not stated | Stated. The lower bound uses only $z^4-1$ |

What remains ours is the explicit statement and a shorter selection argument with six scalar certificates and no box enumeration. That is an alternative proof, not evidence of priority. We did not optimize the cutoff in either proof.

## Challenge to the mixed case

The expansion with $T$, the reserved largest modulus, the cap, the bounds $Y\le41/16$ and $Y\le3$, and the exhaustiveness of the three cases were recomputed by hand. No gap was found. Floating-point searches agree (seed 20261229). Twenty-four adversarial climbs over quartics found no excess above $e$ beyond rounding. Among 1.6 million sampled root sets, those in the mixed case gave a selection margin of at least .077. The false envelope with $1.05r^4$ in place of $r^4$ was rejected, so the search can detect a small error near $z^4-1$. These searches are not proofs and their script is not kept as evidence.

The quantifier matters. For $f=z^4-1$ take $u^4=e^{i\pi/3}$. Then $|f(ru)|^2=1-r^4+r^8$, so $u$ is safe, but this exceeds $(1-r^4)^2=1-2r^4+r^8$ for every $r>0$. Safety of a given radius, or $|f(u)|\le1$, never implies the profile by itself. Any derivation must use the choice of direction.

## Limits

[Přibil's preprint](https://doi.org/10.5281/zenodo.24794066) could not be opened in this session. We know Lemma 2 and Remark 1 only through Soriano's citations, so an even earlier or more direct implication is possible. Pendyala's lemma was read through an automated summary of the arXiv text. The auditor had seen our proof and the earlier audit, so this was not a blind review. Agreement between two derivations supports the theorem but both use the same AM–GM bound, and no human or formal verification is claimed.
