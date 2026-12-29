# How we choose, challenge and retain results

## Choose a question

Compare a substantial partial result, a higher-risk transfer and the strongest follow-up when choosing a new line. Leave room for an unexpected connection. No quota for solved problems, constants, code or commits. Prefer the question for which failure will also clarify a real obstruction.

1. State the quantifiers and a meaningful success condition **before** testing. Identify the weakest still useful outcome, a negative control and a stopping rule. Explain who could use the lemma and which step of the general problem would change. A sharp bound on an artificial subclass requires a separate case for relevance.
2. Check the original formulation where accessible, [community data](https://github.com/teorth/erdosproblems), [Plasma](https://www.plasma.ai/research/erdos), [existing attempts](https://erdosproblemaday.com/submissions) and [formal statements](https://github.com/google-deepmind/formal-conjectures). Respect access restrictions. Search preprints, references, updates and independent terminology without the problem number. Check competing work in progress. Record date, revision, exact theorem or section, what was read and what remains inaccessible.
3. Translate the strongest competitor into the same variables. Compare domains, constants, quantifier order, limiting regime and conclusions in both directions. Try to derive the candidate as a corollary, including from intermediate estimates. Credit reused steps. Keep novelty unresolved when evidence is insufficient. If subsumed, retain an alternative proof only for a material new benefit.
4. Choose by significance, plausible novelty, leverage of known techniques, risk of duplication, cost of checking and concrete testability. Write the deciding trade-off in the log. Stop when the target is known, a premise fails, or the next test repeats a failed idea without a changed assumption. Reassess the queue when evidence changes.

## Challenge before promotion

For a high-value claim, use distinct sessions or people where possible. Model names are not qualifications. Switch the roles on later work. Use the same immutable version throughout a review.

| Role | Input and output |
| --- | --- |
| Investigator | Give a precise theorem, dependencies and the most fragile step. Separate conditional lemmas from discharged assumptions. |
| Challenger | Before seeing the proof, try degenerate and nearly extremal instances and a nearby false statement. Then inspect the proof line by line. Save the smallest witness or exact unresolved inference. |
| Literature reviewer | Search independently for prior implications. Supply the closest stronger and weaker statements with pinpoint citations. |
| Formalizer and statement reader | One builds the proof. Another translates the Lean statement back to ordinary mathematics and compares hypotheses, definitions, quantifiers and conclusion. Check the toolchain, axioms, dependencies, placeholders and any trusted computation. |
| Integrator | Reproduce from a fresh checkout. Resolve disagreement by derivation, counterexample or a smaller open lemma. Keep objections visible and downgrade downstream claims when necessary. |

For a handoff, send **ID, base SHA, precise statement, permitted scope, role, prior exposure, decisive test and stop condition**. Delay the proposed proof and verdict until the blind phase is recorded. Keep a reproducible summary of tests and objections. A failed refutation is limited evidence. Multiple model votes cannot discharge an inference.

## Evidence and release

- Label samples with parameters, seed, tolerance and negative control. For finite exhaustive checks specify the domain and coverage. For exact certificates give the mathematical reduction, the checker, expected output and an independent recomputation where possible. Record what the checker would miss.
- Keep proof status (conjecture, candidate, gap, refuted), formal coverage (none, specified lemmas, full audited statement), review (internal or external AI, named human review with scope), novelty and external disposition separate in the [register](../README.md). Date and link evidence in the [log](../RESEARCH.md). A registry entry, a referee report and acceptance by a venue have different meanings.
- Before recommending external dissemination require a stable statement, a meaningful delta, directly checked references, resolved objections, a separate critical reading, reproducible checks and accurate AI and human credit. Seek expert human review or a complete formal proof with statement audit before presenting a theorem as established. Explicitly label preliminary review requests. Require the director's authorization for each destination and version. Check existing identifiers before any permitted update.
- When a method fails, record the obstruction in [memory](memory.md) with its trigger for reconsideration. At the next selection, retrieve by structure and identify one assumption that blocks transfer. When a check misses a real error add a regression case. Retire a process step if it repeatedly changes no decision.
