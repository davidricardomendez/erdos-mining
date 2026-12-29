# Current work · 2026-12-29

[Evidence register](README.md) · [Last decision](RESEARCH.md) · [Audit](lab/audit-2026-12-29.md) · [Closed comparison R01](erdos/1120/Prior.md)

Only READY is active. The Git branch is the reservation. No external action is scheduled or authorized. No reservation is pending. The remote branches `work/R01` and `ops/research-brief` are fully contained in main, closed, and can be deleted.

| ID | Status | Target | Question and stopping rule |
| --- | --- | --- | --- |
| R02 | READY | 982-III | In one session, is the limit 1/2 of the optimal coefficient already implied by earlier work, and if not, does the collision argument hold? First test the implication as below. Only if it fails, reconstruct the error uniform in h, both graph lifts and the sparse case. Stop at an earlier implication, a counterexample, a missing implication or an explicit bound with its range. |
| R03 | WAIT | 982-I | If the common counting dependency remains valuable after R02, formalize the cyclic midpoint multiplicity including the even antipode. Stop with a checked interface to the split count or an isolated obstruction. |
| R04 | WAIT | portfolio | At the next selection review, contrast one ambitious transfer with one neglected partial problem and the best remaining internal question. Stop with a justified choice or a documented reason to pass. |
| R05 | HOLD | 1120-I | Should [Plasma issue 94](https://github.com/plasma-ai/erdos/issues/94) be corrected or withdrawn in view of [R01](erdos/1120/Prior.md)? It still carries the earlier wording. Needs the director's authorization and approved text. |

## Brief for R02 · not started

- **Question.** On the radial grid of [982-III](erdos/982/Asymptotic.md), let C(n) be the infimum of surplus/(nd) over d > 0. Does C(n) tend to 1/2 along both parities?
- **First discriminating test.** Read §5 and Appendix H of the [24 December draft](https://hexagonmath.org/pdf/2612.03846v3) and [Puniru's rotation note](https://github.com/Puniru01/erdos-982-note/blob/367255b5b1ded882e1b4fbfaae6600fba40fb9d3/04-Special-Cases/Rotations.tex) inside the proofs. Translate their counts into our surplus, d and n. Ask which bounds hold before their final hypotheses are used, for d of order n and for d = 1 separately. A result about one vertex gives no bound on the sum by itself.
- **If no implication is found.** Follow the uniformity and sparse tests in the [method](lab/method.md#982-ii-and-iii--which-assertion-fails). Dense lower bound, sparse lower bound and matching upper family are three separate obligations. The estimate E ≥ U − 4Fd is the first to reconstruct.
- **Negative control.** The family of [982-II §3](erdos/982/Stability.md) refutes a uniform finite bound 1/2 and leaves the limit open.
- **Not in scope.** Other angle sets, better finite constants, submissions or contact.

R02 goes first because 982-III is the strongest claim left whose priority has not been tested inside earlier proofs, and R01 showed that this test can decide the matter. R03 would formalize a step whose value depends on the outcome. R04 is better informed after it. Do not extend the 1120 cutoff under any of these tasks.
