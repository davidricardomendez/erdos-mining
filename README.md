# Erdős Lab

AI-assisted mathematical research directed by David Ricardo Méndez. We study partial results, counterexamples and proof techniques related to Erdős problems. The manuscripts below are **candidate proofs**. Neither general problem is solved here. Independent human proof review and publication in a refereed venue remain unconfirmed for all four notes. Priority is unconfirmed for the #982 notes and not claimed for #1120.

## Claims and evidence

The links in the first column open the current manuscripts. The revisions in the last column identify the texts to which the external records refer. The [audit](lab/audit-2026-12-29.md) compares their scope with earlier work.

| Claim | Precise scope | Local evidence | External record |
| --- | --- | --- | --- |
| [982-I](erdos/982/README.md) | Fishburn surplus ≥ nd/40, or 11nd/60 if d < n/4 | Rational margins and numerical tests. [Four arithmetic lemmas](erdos/982/Counts.lean) in Lean, geometry excluded | [bilfa7](https://erdosproblemaday.com/submission/bilfa7) · AI verdict “VERIFIED” for [ec6afbe](https://github.com/davidricardomendez/erdos-mining/blob/ec6afbe628585bac5254f52b8f2d1cee224c1199/erdos/982/README.md) only |
| [982-II](erdos/982/Stability.md) | Surplus ≥ 3nd/10, ≥ 9nd/25 for odd n. A family excludes a uniform 1/2 | Finite checks and numerical collision tests | [bilfa7](https://erdosproblemaday.com/submission/bilfa7) · separate AI reading, no gap reported in [7d60813](https://github.com/davidricardomendez/erdos-mining/blob/7d60813352ad0596c8bb00413b84b56d4d348f76/erdos/982/Stability.md) |
| [982-III](erdos/982/Asymptotic.md) | Infimum of surplus/(nd) over d > 0 tends to 1/2 along both parities | Finite index tests and numerical checks of local estimates | [bilfa7](https://erdosproblemaday.com/submission/bilfa7) · separate AI reading, no gap reported in [998059c](https://github.com/davidricardomendez/erdos-mining/blob/998059cd457d546a52a17897d0fd498dc8882343/erdos/982/Asymptotic.md) |
| [1120-I](erdos/1120/README.md) | One safe ray for a monic quartic with roots in the closed unit disk, with sharp pointwise envelope 1 − r⁴ up to 2/5. **Limited originality**, an alternative proof of a profile [derivable from earlier work](erdos/1120/Prior.md) | Six scalar inequalities checked twice in exact arithmetic. Second derivation with six comparisons and 240 exact boxes. Internal AI review only | [Plasma issue 94](https://github.com/plasma-ai/erdos/issues/94) · proposal withdrawn by the author ([correction and withdrawal](https://github.com/plasma-ai/erdos/issues/94#issuecomment-8204122414)); originally proposed for [9ebdf11](https://github.com/davidricardomendez/erdos-mining/blob/9ebdf113ad81dd118a2d6b4fd5415466482b2321/erdos/1120/README.md), no endorsement |

All three #982 notes require n ≥ 100, extreme vertices on equally spaced rays and radii in [1 − 0.45/n, 1]. The surplus is the sum of distinct positive distance counts minus n(n−1)/2. Here d counts departures from a modal radius, separately by parity for even n. For #1120 the cutoff is sufficient. Earlier work already claims quartic access, contains the inner bound without the safety requirement, and yields the full profile with additional arguments.

## Reproduce

From a full Git checkout with Python 3.10+ and the standard library, run `python3 -B lab/check.py`. Add `--lean` to require Lean 4.19.0 with Std and check the reported axioms. The default run explicitly skips Lean. Neither run certifies a whole manuscript, checks novelty or refreshes external records.

[Research history](RESEARCH.md) · [Methods and sources](lab/method.md) · [Reusable arguments](lab/memory.md) · [Current work](STATE.md) · [Contributor guide](AGENTS.md)

OpenAI ChatGPT/Codex agents developed and wrote the four notes, their code and tests under human direction. Claude (Anthropic) wrote the [1120 comparison](erdos/1120/Prior.md) and its checks. See the [original disclosure](erdos/982/AI.txt), individual notes and dated log for the scope of AI involvement. External AI readings are attributed separately.
