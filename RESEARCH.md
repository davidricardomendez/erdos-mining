# Public research log

## 27 December 2026 · Problem 982

Submitted a partial result to Erdős Problem a Day through the email route indicated by the submission form when the daily intake cap was reached. The first review reported PARTIAL with no gap found and 8,654 additional tests. The second reading upgraded the original restricted theorem to VERIFIED. [Record bilfa7](https://erdosproblemaday.com/submission/bilfa7).

The [note](erdos/982/README.md) gives a candidate surplus of nd/40 above the Fishburn sum threshold for polygons on equally spaced rays under the stated radial constraint. Internal checks passed on 275 examples, including 19 instances of equality in the original sum inequality. Four arithmetic lemmas compiled in Lean 4.19.0.

Next steps include formalizing the count of midpoint indices modulo n and determining which estimates survive angular perturbations. Unequal radii alone need not separate distances once the angular steps change.


### Follow-up on the coefficient

[Addendum](erdos/982/Stability.md) and [checks](erdos/982/stability.py). A fixed-pin gap estimate and partial recovery of the tail give 3/10 uniformly and 9/25 for odd order. A two-radius family rules out 1/2 as a uniform finite coefficient. Erdős Problem a Day subsequently checked these bounds and the finite example. The finite examples alone leave the limit undecided.

### Asymptotic question · candidate proof

[Note III](erdos/982/Asymptotic.md) proposes that the optimal coefficient at order n tends to 1/2 for both parities. The core estimate bounds the difference between the split count and the actual distance sum by O(n^(7/4) log(n)^(1/4)). The small-d argument separately uses Note I. The result is specific to the radial grid.

[Checks](erdos/982/asymptotic.py) passed on 13,660 constructed local equalities, 301 midpoint counts and 30,000 mixed differences. These are internal checks only. Review priorities are the uniform expansion for growing step gaps, the lifted indexing of opposite targets and the treatment of sparse exceptions. The exact finite optimal coefficient remains unknown here.

### Review status · 27 December 2026

Erdős Problem a Day upgraded the [original submission](https://erdosproblemaday.com/submission/bilfa7) at commit `ec6afbe` from PARTIAL to VERIFIED after a second reading. The verdict applies to the restricted theorem on equally spaced rays. MathMining lists the submission as a verified partial result.

The service reported separate assessments of [Note II at 7d60813](https://github.com/davidricardomendez/erdos-mining/blob/7d60813/erdos/982/Stability.md) and [Note III at 998059c](https://github.com/davidricardomendez/erdos-mining/blob/998059c/erdos/982/Asymptotic.md). The reviewer reported finding no gap in either note, checking the stronger finite bounds and example in Note II, and re-deriving the collision estimate in Note III. The VERIFIED label applies to Note I in the submission record. The addenda assessments and the original verdict are separate. These checks are from Erdős Problem a Day. The general problem and full Lean formalization remain open in this project.
