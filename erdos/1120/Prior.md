# How much of 1120-I was already available

29 December 2026 · task R01 · AI-assisted comparison (Claude), internal review only

**Finding.** The [quartic profile](README.md) has limited originality. No source compared here states it, but most of it was within reach of earlier texts.

- **The inner half is a short corollary of [Přibil](https://doi.org/10.5281/zenodo.24794066), Lemmas 3 and 5**, of 3 December. If the direction need not be safe up to the circle, his estimate gives the sharp value $1-r^4$ on the longer interval $[0,1/2]$. For a balanced root and well separated points, the bound $1-r^4$ up to that root was already in [Pendyala's Lemma 1](https://arxiv.org/abs/2606.24875) of 23 June.
- **The whole profile follows from [Soriano, Note III, §§3, 4 and 6](https://github.com/juankysoriano/erdos-1120-escape/blob/6d0a02d45f30904713ddb1bb8a03cc97d8e367df/paper/detour.tex)** of 21 December, with additional arguments given below. They need new scalar comparisons and a new run over 240 boxes, so this is a derivation from his estimates and not a corollary of his theorem.
- **What we keep** is the explicit joint statement and a selection argument for mixed moduli that uses six one-variable certificates and no box enumeration. We present 1120-I as an alternative proof with a quantitative remark, and withdraw the suggestion that it is a substantive advance.

Our note is dated 27 December. [prior.py](prior.py) checks the exact arithmetic on this page.

## What Přibil's lemmas give

Přibil's text was read in full (version 1, PDF with MD5 `f8e1e9e23e3591495105c1e54359fe3d` as listed by Zenodo). His programs were not run. For a root $A$ of modulus $\rho_A$ and direction $w$, name the other roots $B,C,D$ so that the angles seen from $w$ satisfy $\cos\psi_B+\cos\psi_D\ge0$, and put $m=\max(\rho_B,\rho_D)$. His Lemma 5 supplies such a root for every quartic, called balanced. Lemma 3 and the proof of Lemma 4 give

$$|f(rw)|\le|r-\rho_A|\,(r+\rho_C)\,(r^2+m\max(r,m)),\qquad |f(rw)|\le1-r^4\quad(r\le\rho_A).$$

The second bound does not use his condition (2), $(1-\rho_A)(1+\rho_C)(1+m)\le1$. This has three consequences. He states none of them.

1. **Inner envelope without safety.** For $r\ge\rho_A$ the first bound is at most $r(1+r)(1+r^2)$, and
$$1-r^4-r(1+r)(1+r^2)=(1-2r)(1+r)(1+r^2).$$
Hence every balanced direction satisfies $|f(rw)|\le1-r^4$ on $[0,1/2]$. With $z^4-1$ this gives $\sup_f\min_{|u|=1}|f(ru)|=1-r^4$ there. The endpoint is exact for this statement about every balanced direction, by roots $0,-1,\pm i$ and $w=1$.
2. **Full profile under (2).** For $r\ge\rho_A$ we have $r-\rho_A\le r(1-\rho_A)$, so the first bound is at most $r$. Thus $|f(rw)|\le\max(1-r^4,r)$ with the first value up to $\rho_A$, which implies both of our envelopes. This includes every quartic in his Corollary 6 whose largest modulus exceeds $2/3$.
3. **Our outer annulus case is subsumed.** If all moduli are at least $3/4$, the left side of (2) is at most $1$. His Lemma 3 already uses the separate convexity in the moduli that we used. For four unit roots his Remark 1 states $1-r^4$ on the whole radius and credits Pendyala's argument.

**Where this stops.** Safety and the inner envelope must hold on the same ray, and a balanced direction can be unsafe. Take

$$f(z)=(z+\tfrac1{10})^2\left(z^2-\tfrac{10}{13}z+1\right).$$

Its balanced roots are the two at $-1/10$, and $|f(-1)|>2$. No naming of the roots satisfies the hypotheses of Lemma 4 or Corollary 6, and both parts of Lemma 2 fail. Přibil treats such quartics by direct box certificates for the bound one (Lemma 8). Those certificates do not record the envelope, and we did not rerun them with it. The first missing implication from his lemmas alone is therefore one **safe** direction with the inner envelope when (2) fails for every balanced root. Soriano's estimates supply it.

A floating-point sample of 150,000 quartics with 300,000 balanced roots (seed 20261230, 201 radii) found no excess above $1-r^4$ on $[0,1/2]$ beyond rounding and did find excess just past $1/2$. It also met 6,968 quartics with no safe balanced direction for the sampled arguments, some with roots at the origin. This was a sanity check. It is not part of the argument and its script is not kept.

## Deriving the profile from Soriano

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

## What was known, what is derived, what is ours

| Ingredient of 1120-I | Status | Source |
| --- | --- | --- |
| Quartic radial access | Stated earlier | Přibil, Theorem 1. Soriano, Theorem 1 |
| $1-r^4$ on the whole radius for unit roots | Stated earlier | Přibil, Remark 1, after Pendyala. Soriano §6 |
| $1-r^4$ up to a balanced root | Inside an earlier proof | Pendyala, Lemma 1 under separation. Přibil, Lemma 4 |
| Sharp inner value on $[0,1/2]$, direction not required to be safe | One-line corollary | Přibil, Lemmas 3 and 5 |
| Outer annulus case, moduli at least $3/4$ | One-line corollary | Přibil, Lemmas 3 to 5 |
| AM–GM along a root, projection identity | Stated earlier | Soriano (1), (5) |
| Later part of the radius | Stated earlier in weaker form | Soriano (2). The first entry of our $h$ is the sharper $k=3$ version |
| Mean-zero logarithm and endpoint comparison | Stated earlier | Přibil, Lemma 2. Soriano (6). The factor $r$ in our identity gives the decay $r^2$ and is a small variation |
| Both envelopes on one safe ray | Derived with extra work | Soriano, by the previous section. Not stated by him |
| Capped selection inequality with $T$, no boxes | Not found earlier | Our mixed case |

The last row is the part with methodological value. Přibil writes that he found no proof without a computer, and Soriano's quartic case uses 149 boxes for small $|f(0)|$. Our case uses six certificates for polynomials in one variable, which can be checked by hand arithmetic in principle. That comparison covers these sources only. It is no evidence of priority, and the result adds nothing to the escape-length problem since a safe radius already gives length one.

## Challenge to the mixed case

The expansion with $T$, the reserved largest modulus, the cap, the bounds $Y\le41/16$ and $Y\le3$, and the exhaustiveness of the three cases were recomputed by hand. No gap was found. Floating-point searches agree (seed 20261229). Twenty-four adversarial climbs over quartics found no excess above $e$ beyond rounding. Among 1.6 million sampled root sets, those in the mixed case gave a selection margin of at least .077. The false envelope with $1.05r^4$ in place of $r^4$ was rejected, so the search can detect a small error near $z^4-1$. These searches are not proofs and their script is not kept as evidence.

The quantifier matters. For $f=z^4-1$ take $u^4=e^{i\pi/3}$. Then $|f(ru)|^2=1-r^4+r^8$, so $u$ is safe, but this exceeds $(1-r^4)^2=1-2r^4+r^8$ for every $r>0$. Safety of a given radius, or $|f(u)|\le1$, never implies the profile by itself. Any derivation must use the choice of direction.

## Limits

The reviewer had seen our proof and the earlier audit, so this was not a blind review. Pendyala's 2606.24875 was read in full, his cubic paper only through its abstract. Later releases of Soriano's repository, through 21 December, leave Note III unchanged. Two web searches on 29 December found no earlier statement of the profile, which does not exclude one. The director reports that a separate ChatGPT session read Přibil's text and reproduced the six polynomial comparisons and the 240 boxes. That session's record was not inspected here. All derivations share elementary distance bounds, and no human or formal verification is claimed.

The first version of this page (`4ed9e56`) was written without access to Přibil's text and credited separate convexity in the outer annulus to us. This version corrects that.
