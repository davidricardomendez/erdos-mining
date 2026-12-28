# Erdős problems · David Ricardo Méndez

Research notes, reproducible tests and partial formalizations. All work here is AI-assisted. Each note states its hypotheses, references and verification limits.

## Contributions

| Problem | Result | Status |
| --- | --- | --- |
| [982 · Distinct distances](erdos/982/README.md) | Finite stability for convex polygons on equally spaced rays | [VERIFIED](https://erdosproblemaday.com/submission/bilfa7) for the original restricted theorem · [Stronger bounds and counterexamples to coefficient 1/2](erdos/982/Stability.md) checked separately by Erdős Problem a Day · [Asymptotic coefficient 1/2](erdos/982/Asymptotic.md) checked separately by Erdős Problem a Day |
| [1120 · Polynomial lemniscates](erdos/1120/README.md) | Simultaneous quartic modulus bound, sharp for 0 ≤ r ≤ 2/5 | Proposed refinement · [exact rational checks](erdos/1120/verify.py) · [Proposed for inclusion, plasma-ai/erdos #94](https://github.com/plasma-ai/erdos/issues/94) · unrefereed |

The #982 submission concerns a restricted class of polygons. Neither a full solution nor independent confirmation of novelty is claimed.

## Reproduction

In the [982 directory](erdos/982), run `python3 asymptotic.py` for Note III, `python3 stability.py` for the addendum and `python3 check.py` with assertions enabled and `lean Counts.lean` using Lean 4.19.0. The Python experiments are numerical. Lean checks four auxiliary lemmas. The manuscript contains the mathematical proof.

[Research log](RESEARCH.md) · [AI disclosure](erdos/982/AI.txt)
