# Erdős problems · David Ricardo Méndez

Research notes, reproducible tests and partial formalizations. All work here is AI-assisted. Each note states its hypotheses, references and verification limits.

## Contributions

| Problem | Result | Status |
| --- | --- | --- |
| [982 · Distinct distances](erdos/982/README.md) | Finite stability for convex polygons on equally spaced rays | Partial result submitted for review on 27 December 2026 |

The submission concerns a restricted class of polygons. Neither a full solution nor independent confirmation of novelty is claimed.

## Reproduction

In the [982 directory](erdos/982), run `python3 check.py` with assertions enabled and `lean Counts.lean` using Lean 4.19.0. The Python experiments are numerical. Lean checks four auxiliary lemmas. The manuscript contains the mathematical proof.

[Research log](RESEARCH.md) · [AI disclosure](erdos/982/AI.txt)
