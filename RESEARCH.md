# Public research log

## 27 December 2026 · Problem 982

Submitted a partial result to Erdős Problem a Day through the email route indicated by the submission form when the daily intake cap was reached. The first review reported PARTIAL with no gap found and 8,654 additional tests. The second reading upgraded the original restricted theorem to VERIFIED. [Record bilfa7](https://erdosproblemaday.com/submission/bilfa7).

The [note](erdos/982/README.md) gives a candidate surplus of nd/40 above the Fishburn sum threshold for polygons on equally spaced rays under the stated radial constraint. Internal checks passed on 275 examples, including 19 instances of equality in the original sum inequality. Four arithmetic lemmas compiled in Lean 4.19.0.

At the time, suggested next steps included formalizing the count of midpoint indices modulo n and determining which estimates survive angular perturbations. Unequal radii alone need not separate distances once the angular steps change.


### Follow-up on the coefficient

[Addendum](erdos/982/Stability.md) and [checks](erdos/982/stability.py). A fixed-pin gap estimate and partial recovery of the tail give 3/10 uniformly and 9/25 for odd order. A two-radius family rules out 1/2 as a uniform finite coefficient. Erdős Problem a Day subsequently checked these bounds and the finite example. The finite examples alone leave the limit undecided.

### Asymptotic question · candidate proof

[Note III](erdos/982/Asymptotic.md) proposes that the optimal coefficient at order n tends to 1/2 for both parities. The core estimate bounds the difference between the split count and the actual distance sum by O(n^(7/4) log(n)^(1/4)). The small-d argument separately uses Note I. The result is specific to the radial grid.

[Checks](erdos/982/asymptotic.py) passed on 13,660 constructed local equalities, 301 midpoint counts and 30,000 mixed differences. These are internal checks only. Review priorities are the uniform expansion for growing step gaps, the lifted indexing of opposite targets and the treatment of sparse exceptions. The exact finite optimal coefficient remains unknown here.

### Review status · 27 December 2026

Erdős Problem a Day upgraded the [original submission](https://erdosproblemaday.com/submission/bilfa7) at commit `ec6afbe` from PARTIAL to VERIFIED after a second reading. The verdict applies to the restricted theorem on equally spaced rays. The prior log also mentioned MathMining. No separate primary record was established in the audit, so that mention carries no additional evidentiary weight.

The service reported separate assessments of [Note II at 7d60813](https://github.com/davidricardomendez/erdos-mining/blob/7d60813/erdos/982/Stability.md) and [Note III at 998059c](https://github.com/davidricardomendez/erdos-mining/blob/998059c/erdos/982/Asymptotic.md). The reviewer reported finding no gap in either note, checking the stronger finite bounds and example in Note II, and re-deriving the collision estimate in Note III. The VERIFIED label applies to Note I in the submission record. The addenda assessments and the original verdict are separate. These checks are from Erdős Problem a Day. The general problem and full Lean formalization remain open in this project.

## 27–28 December 2026 · Reconstructed history

The founding commit `48e48d9` set out to combine AI-assisted proofs, reproducible experiments and Lean checks. For #982, `ec6afbe` established the original record. The first reading motivated the coefficient question. Tests and arguments followed in pairs (`bae0e78`, `7d60813` and `796e206`, `998059c`). The 28 December updates through `08fea00` recorded the later verdict. The dated updates on bilfa7 supersede its initial one-reading caveat. This is one submission.

For #1120, `370974a` added the scalar checks, `9ebdf11` the proposed quartic refinement, and `22829dc` and `dd07a25` the scope and [source proposal](https://github.com/plasma-ai/erdos/issues/94). This history was missing here. Quartic access already had antecedents. The general growth problem and the best cutoff were outside the claim.

## 29 December 2026 · A01 · Audit and reproducibility

Base [08fea00](https://github.com/davidricardomendez/erdos-mining/tree/08fea005e46a11506832535c891476a424f42df0). ChatGPT/Codex reviewed the repository and public records with knowledge of the previous verdicts. This is an internal audit. [Findings and sources](lab/audit-2026-12-29.md) · [current claim register](README.md) · [queue](STATE.md).

Retain all four candidate arguments. Separate external AI opinions, local exact computations and formal coverage. Correct the missing attribution to Soriano's quantitative intermediate steps. Prioritize a comparison of the quartic profile before any extension. Keep the two finite/asymptotic coefficient questions distinct. Preserve a single public record for reviewed material and sanitized failures. A second repository would currently split provenance without solving a demonstrated storage need.

The four original Python programs reproduced their reported results. Added a second exact basis conversion and exhaustive small index tests. Lean 4.19.0 rebuilt the four arithmetic lemmas with only propext and Quot.sound across them. See the [entry point](lab/check.py). No new mathematical result, submission, contact or human review.

## 29 December 2026 · A02 · Framing and review

Base [44331d7](https://github.com/davidricardomendez/erdos-mining/tree/44331d7a12e2c18f07fee4ce309b8c4840e31407). ChatGPT/Codex, informed maintenance review with prior exposure to the manuscripts, audit and AI verdicts. Adopted a [short brief and two worked tests](lab/method.md#frame-the-authorized-task). A reviewer previously risked seeing verdicts in the startup reading. Record the first attempt before that reading.

For two radii and direction subsets of {1, −1}, nine of sixteen ordered pairs pass pointwise existence and only seven have a common direction. This tests logic alone. For 982-II the upper bound 2499 suffices to refute the uniform claim without an exact count. Rejecting the limit on that evidence would also be an error. For III the sparse estimate still needs independent reconstruction. These controls test the instructions and arithmetic. They confer no new proof or priority status. Claim register, queue and R01 reservation unchanged.

## 29 December 2026 · R01 · Limited originality of the quartic profile

Base [d24834c](https://github.com/davidricardomendez/erdos-mining/tree/d24834cae7982f629098e98ea5c6ffecac561a86), continuing `4ed9e56` on the reserved branch. Role: literature reviewer and challenger, Claude Opus 5.6, two sessions. Informed review, with prior exposure to our proof and the A01 audit.

**Disposition.** Closed at an implication. [1120-I](erdos/1120/README.md) is kept as an alternative proof of limited originality. Its inner bound without the safety requirement is a short corollary of [Přibil's](https://doi.org/10.5281/zenodo.24794066) Lemmas 3 and 5, on the longer interval up to 1/2. His Lemma 4 covers our outer annulus case. The joint profile follows from Soriano's estimates of 21 December with extra scalar and box checks. Neither states it. We retain the explicit statement and the mixed-case selection without box enumeration. Theorem and proof text are unchanged.

**Evidence.** [Comparison](erdos/1120/Prior.md) and [exact program](erdos/1120/prior.py), now part of the lab check: six polynomial comparisons, 240 rational boxes, a negative control and an exact quartic that Přibil's lemmas do not cover. The director reports that ChatGPT reproduced the comparisons and boxes separately.

**Strongest objection and correction.** The first draft relied on citations of Přibil and wrongly credited separate convexity in the outer case to us. Reading the proofs corrected this. His lemmas alone do not give a safe direction with the inner envelope in every case, so the full implication still rests on Soriano's identities, rederived by the same reviewer. His box certificates were not rerun with our envelope. No human review, submission or contact.

**Next.** R02, beginning with the same test inside earlier proofs. Preferred to R03 and R04 for the reasons in [STATE](STATE.md). Correcting issue 94 is held for the director as R05. The A02 changes to AGENTS and the method are merged unchanged.

## 30 December 2026 · R05 · Withdrawal of the E1120 source proposal

Base [523a595](https://github.com/davidricardomendez/erdos-mining/tree/523a5955869c0b007df3514b5440c17df86ba5e9). ChatGPT/Codex, informed maintenance with prior exposure to the R01 comparison; no new mathematical review. With the director's explicit authorization, published the [correction and withdrawal](https://github.com/plasma-ai/erdos/issues/94#issuecomment-8204122414) under the author's account and closed Plasma issue 94 as not planned.

**Evidence and disposition.** R01 showed that the inner bound without safety to the circle follows from Přibil's Lemmas 3 and 5 on the longer interval up to 1/2, and that both bounds on one safe ray follow from Soriano's estimates with additional scalar and box checks. The joint statement was not found verbatim in either source, but this does not support a separate partial claim. The author therefore withdrew the proposal; the note remains an alternative mixed-case argument avoiding box enumeration. No new claim on escape length, no human expert review, and no change to the theorem or proof. R05 is closed; R02 remains unstarted.
