# How we choose, challenge and retain results

## Frame the authorized task

Use a few lines of working notes once per substantial task. Reuse the [queue](../STATE.md), [register](../README.md), [history](../RESEARCH.md) and [memory](memory.md). Update only what changes. These prompts adapt Liam Price's [template](https://github.com/Leeham06972452/open-math-prompt/blob/9153e76de3c475f3fbbfa2e2a6c04ff164af474d/TEMPLATE.md) and [twin prime example](https://github.com/Leeham06972452/open-math-prompt/blob/9153e76de3c475f3fbbfa2e2a6c04ff164af474d/TWIN-PRIME-CONJECTURE.md). The example frames an investigation. The review procedure and case tests below are lab decisions.

- **Question and domain.** Write a stand-alone question without strategy or verdict. Specify conventions, degeneracies, endpoints, quantifier order, permissible dependencies and what would refute it. Distinguish the original problem from the authorized partial claim and its independent value.
- **Sufficiency and obligations.** Write a sufficient lemma $L$ and justify $L\Rightarrow G$ for the goal $G$. Check the converse separately if claiming equivalence. Name each obligation and the evidence that discharges it. Mark which must hold for the same witness, with the same constants or on the same range. Remove surplus demands. For instance, an unbounded twin prime count along a sequence suffices for infinitude. A finite list and an infinite supply of bounded gaps need not give arbitrarily large prime pairs at distance two.
- **Working and failing cases.** Derive one instance or labelled analogue and show where generalization stops. Give a plausible near miss. Identify the first unsupported inference, the obligation lost and what survives. Apply this to the favored route too. Check theorem hypotheses, hidden parameter dependence, limit exchanges and boundaries. Change technique freely or drop a route for a recorded reason within the stop rule.
- **Evidence and conclusion.** Start from the dated record. Compare primary versions within scope, separating manuscript date from inspection date, exact passages read, verification type and unresolved priority. For originality, distinguish an explicit statement, an implication with a derivation, and a shared technique. Record inaccessible material. At close match evidence to obligations. State the strongest defensible conclusion, including no advance if appropriate. Give the first missing lemma with hypotheses and the consequence it would unlock. Distinguish a gap in an attempted shortcut from a gap established in a manuscript.

## Two tests for the brief

These are replays of the [29 December audit](audit-2026-12-29.md) at [44331d7](https://github.com/davidricardomendez/erdos-mining/tree/44331d7a12e2c18f07fee4ce309b8c4840e31407). Use the current register for later decisions.

### 1120-I · Can the witness change?

For every monic quartic with roots in the closed unit disk, including zeros and repetitions, does **one** unit direction $u(f)$ give **global** $|f(ru)|\le 1-r^4+r^5$ on $[0,1]$ and **inner** $|f(ru)|\le 1-r^4$ on $[0,2/5]$? Global implies safety since $r^5\le r^4$. This concerns the modulus in degree four. It leaves the general escape-length question open.

Let $A_r$ be the set of unit directions satisfying all applicable bounds at $r$. For fixed $f$, $\forall r\,\exists u\in A_r$ falls short of $\exists u\,\forall r\ (u\in A_r)$. Two nonempty sets $\{1\}$ and $\{-1\}$ already defeat that inference. This is a logical model only. A polynomial counterexample would require an admissible $f$ with empty total intersection. In the [candidate proof](../erdos/1120/README.md), check case coverage and a selection independent of $r$ before bounding the selected ray. In particular the selected mixed-case root must be nonzero. The six [rational checks](../erdos/1120/crosscheck.py) certify scalar inequalities only.

**Extremal value.** For $f(z)=z^4-1$, $u=1$ gives $|f(r)|=1-r^4$ throughout $[0,1]$. Every unit $v$ gives $|f(rv)|\ge 1-r^4$ by reverse triangle inequality. Hence this instance attains that minimum among safe rays. The proposed common ray would give a nonempty compact safe set (closed in the unit circle) and the upper bound needed for $\sup_f\min_{u\text{ safe}}|f(ru)|=1-r^4$ in the inner interval. Even that pointwise equality alone would allow different minimizing rays at different radii. The example still works beyond $2/5$, so it cannot exclude a longer universal interval.

**Priority test.** Compare [the 27 December note](https://github.com/davidricardomendez/erdos-mining/blob/9ebdf113ad81dd118a2d6b4fd5415466482b2321/erdos/1120/README.md) with the [dated source table](audit-2026-12-29.md#1120--closest-prior-argument). Přibil v1 (3 December, record and abstract) announces access. Soriano (21 December, Note III §§3–4) shares the root-direction bound after squaring (1) and the projection identity (5). Ask whether earlier estimates imply both profiles on a common ray. Shared steps alone and unsuccessful text searches settle neither that implication nor priority. Defer the full comparison to its reserved task.

### 982-II and III · Which assertion fails?

On [Note I’s radial grid](../erdos/982/README.md), let $E$ be the surplus and $d>0$ the number of exceptions to the modal radii. The question concerns the best surplus coefficient on that grid. The original problem asks for one vertex of an arbitrary convex polygon. In [II §3](../erdos/982/Stability.md) take $n=101$, $m=d=50$. The collision count gives $E\le m^2-1=2499<2525=nd/2$. This refutes the **uniform bound** $E\ge nd/2$. Requiring exact equality with 2499 would discard sufficient evidence.

For the **limit** $C_n=\inf E/(nd)\to1/2$, a single order cannot contradict an eventual bound. Even the family's upper estimate $(m^2-1)/((2m+1)m)$ tends to $1/2$. To refute convergence from below, exhibit a fixed positive deficit along unbounded orders.

**Uniformity test.** In [III §§1–4](../erdos/982/Asymptotic.md) put $T=(\log n/n)^{1/4}$. Dividing a loss $O(n^2T)$ by $nd$ gives $O(nT/d)$, hence $O(T)$ for $d\ge n/12$. At $d=1$ this bound gives no decay. The failed inference is uniform decay, even if the absolute estimate holds. Recheck its uniformity in the step gap and both lifted orientations separately.

**Sparse dependency.** For $0<d<n/12$, let $U$ count pin-step pairs with unequal target radii and $F=\lfloor n/60\rfloor+\lfloor n/16\rfloor$. Reconstruct [I §§1–3](../erdos/982/README.md) retaining the actual $U$. Check midpoint multiplicities, separation, the alternating reference and the two losses of at most $2Fd$ each. The even antipode counts once and the $n/2$ reference deficit cancels against $n\lfloor n/2\rfloor-\binom n2$ in even order.

The estimate to reconstruct is $E\ge U-4Fd$. With $U\ge nd-2d^2$ and $F\le19n/240$ it gives $E/(nd)\ge1-1/6-19/60=31/60$. This would cover the sparse lower bound. The dense lower bound and matching upper construction remain separate obligations. Neither Note I's final coefficient nor the [version-specific AI readings](../README.md) discharge this estimate.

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

For independent review use two deliveries against one immutable revision.

1. Give ID, SHA, role, scope, time or test budget, definitions, exact question, success criteria and stop rule. Supply the text directly, without a manuscript link. Withhold solution hints, source trails, examples that reveal the strategy and earlier assessments. Record model, exposure, an independent attempt and the strongest objection before disclosure. If already exposed, specify what was seen and label the reading informed.
2. Reveal the proof and its dependencies, then the bibliography and prior evaluations. Compare the first assessment with the argument line by line. Keep the decisive test, earliest unsupported step and any change of mind with reasons in the existing log. A failed refutation is limited evidence. Multiple model votes cannot discharge an inference.

## Evidence and release

- Label samples with parameters, seed, tolerance and negative control. For finite exhaustive checks specify the domain and coverage. For exact certificates give the mathematical reduction, the checker, expected output and an independent recomputation where possible. Record what the checker would miss.
- Keep proof status (conjecture, candidate, gap, refuted), formal coverage (none, specified lemmas, full audited statement), review (internal or external AI, named human review with scope), novelty and external disposition separate in the [register](../README.md). Date and link evidence in the [log](../RESEARCH.md). A registry entry, a referee report and acceptance by a venue have different meanings.
- Before recommending external dissemination require a stable statement, a meaningful delta, directly checked references, resolved objections, a separate critical reading, reproducible checks and accurate AI and human credit. Seek expert human review or a complete formal proof with statement audit before presenting a theorem as established. Explicitly label preliminary review requests. Require the director's authorization for each destination and version. Check existing identifiers before any permitted update.
- When a method fails, record the obstruction in [memory](memory.md) with its trigger for reconsideration. At the next selection, retrieve by structure and identify one assumption that blocks transfer. When a check misses a real error add a regression case. Retire a process step if it repeatedly changes no decision.
