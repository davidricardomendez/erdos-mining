# Public research log

## 27 December 2026 · Problem 982

Submitted a partial result to Erdős Problem a Day through the email route indicated by the submission form when the daily intake cap was reached. The first review reported PARTIAL with no gap found and 8,654 additional tests. A second reading remains pending. [Record bilfa7](https://erdosproblemaday.com/submission/bilfa7).

The [note](erdos/982/README.md) gives a candidate surplus of nd/40 above the Fishburn sum threshold for polygons on equally spaced rays under the stated radial constraint. Internal checks passed on 275 examples, including 19 instances of equality in the original sum inequality. Four arithmetic lemmas compiled in Lean 4.19.0.

Next steps include formalizing the count of midpoint indices modulo n and determining which estimates survive angular perturbations. Unequal radii alone need not separate distances once the angular steps change.


### Follow-up on the coefficient

[Addendum](erdos/982/Stability.md) and [checks](erdos/982/stability.py). A fixed-pin gap estimate and partial recovery of the tail give 3/10 uniformly and 9/25 for odd order. A two-radius family rules out 1/2 as a uniform finite coefficient. Independent review pending. The asymptotic question remains open here.