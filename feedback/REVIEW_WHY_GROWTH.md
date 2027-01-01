# Referee report on WHY_GROWTH.md (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every untrapped collapse, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. WHY_GROWTH.md claims a sufficient criterion in the spherically symmetric Einstein-scalar model that needs no cone field, no echoing, and no compactness. This review decides whether later work may build on it.

**Overall result.** Theorem 1, Theorem 2, and Propositions 1, 2, 4, and 5 hold, with corrections of wording. No counterexample to Theorem 1 was found. Three findings change how it can be used:
1. **Hypothesis (c) can be removed** for families in P_R (Section 3). It follows from Christodoulou's Theorem 2.1, [GA] Theorem 2, and Baire's theorem, if M is averaged over unit windows of t.
2. **Hypothesis (b), bounded variation of V, cannot be removed by the method of the proof** (Section 4). An explicit abstract family satisfies every other relation that the proof uses, has M ≥ 3/4 at all radii, and has V Hölder continuous. In a model flow, (b) fails for every growth rate ≥ 1−κ. This is exactly the range in which the criterion is to be used.
3. **(b) does not follow from DOMINATION.** That file proves monotonicity of the central proper time u_\*. Theorem 1 needs the label V. These are different functions of p, and neither controls the variation of the other by a known argument.

The summary sentence "an amount that does not tend to 0" is wrong. The theorem needs a positive lower limit.

**Implication:** Theorem 1 trades the cone field for bounded variation of V. This is not a technical condition. In the model it is as hard as the conclusion. A proof along this route must derive (b) from a sign, and a sign of M on the own past cone alone is not sufficient for the present argument.
**Verdict: good for the correctness of both theorems, neutral for WCC and SCC (no case is proved), bad for the claim that only one scalar inequality is left.**

One AI referee. Marks: [read] = checked line by line; [derived] = my own argument, no second reader; [num] = double precision, no error bounds; [not checked]. Scripts and logs: `review_why_growth/`. [GA] GROWTH_A, [NL] NOLIMIT, [NM] NO_MODE, [D] DOMINATION, [RD] REVIEW_DOMINATION.

---

## 1. Verdicts

| no. | item | verdict |
|---|---|---|
| 1 | (1.1), (1.2) | **hold** [read]. ν means −∂_ur, which should be stated |
| 2 | Lemma 1, Lemma 2 | **hold** [read] |
| 3 | Theorem 1, steps 1, 2, 3 | **hold** [read] |
| 4 | Theorem 1, step 4 (Fatou) | **holds** as stated with liminf. The wording in the summary **fails** |
| 5 | Hypothesis (c) | **can be derived** in P_R, in averaged form (Section 3) |
| 6 | Hypothesis (b) | **independent assumption** (Section 4) |
| 7 | Proposition 1 | **holds** [read, num]. "⟨ℒ⟩ = 2κ exactly" needs a principal value if f has zeros |
| 8 | Proposition 2 | **holds** [read]. Pointwise (c) is sufficient |
| 9 | Theorem 2 (i) to (iii) | **hold** [read] |
| 10 | Proposition 3 (i), (ii) | **hold**, given [GA] Theorem 2 and [NL] 3.3 [read]. "Useless for smooth data" is correct only for perturbations that stay smooth |
| 11 | Lemma 3 | **holds**; the constant can be B² in place of 2B² |
| 12 | Proposition 4 (i) to (iv) | **hold** [read]; (i) includes (b) |
| 13 | Proposition 5 | **holds**; formulas and invariance derived again |
| 14 | (MR) "equivalent to M4′" | **holds with correction** (Section 6) |
| 15 | Heuristic V ~ \|p\|^{1/λ} (weak point 3) | **wrong exponent**: this is the scaling of u_\*. For V it is (1−κ)/λ |
| 16 | "its value adds nothing to the known rate" (mean of ℒ) | **correct**, and stronger: it is an identity of the script |

---

## 2. Theorem 1, line by line

**What M is.** V(p) moves with p. The total derivative of the mass on the own past cone is, where V is differentiable,
> G′(p) = M_p(r)+∂_cm·V′(p).

M_p is the linear response at *fixed ray and fixed radius*. The second term is the motion of the cone. **Theorem 1 averages M only.** The average of G′ is at most r/2 trivially, because 0 ≤ G ≤ r/2. So the phrase "the change of the Hawking mass on the past cone" is ambiguous and must read "the change at the fixed ray c = V(p)". A smooth change of the labels that depends on p adds a term of size e^{−γ}f to M, so it does not change the conclusion.

| step | check | verdict |
|---|---|---|
| 1 | 0 ≤ μ < 1 on C_p gives G ∈ [0,r/2] | holds |
| 2, regularity | The sphere (C_p,r), r > 0, lies on a cone u < V(p). Cauchy stability on a compact region that contains labels up to V(p)+η gives m ∈ C¹ near the graph. Because ν > 0, r is a valid parameter on each ray | holds |
| 2, chain rule | F is C¹ near the compact graph, and V is continuous. For a fine partition the segment from (p_i,V(p_i)) to (p_{i+1},V(p_{i+1})) stays in the neighborhood. The mean value theorem gives the increment with a uniform o(1). The sum of the errors is o(1)(\|J\|+TV(V)). The Stieltjes integral exists, since ∂_cm is continuous in p | holds. TV(V) < ∞ is used here, and continuity of V is used here |
| 3 | 1−μ ≤ 1, λ₀ bounded on J | holds |
| 4 | The nonnegative functions are p ↦ r_n^{−s}M_p(r_n), r_n → 0. Fatou: ∫liminf ≤ liminf∫ = 0 | holds |

**Consequences of step 4 [derived].**
- For one sign, r^{−s}M → 0 in L¹(J). So for each sequence r_n → 0, liminf r_n^{−s}M_p(r_n) = 0 for almost all p.
- **limsup > 0 is not excluded.** Nonnegative functions of height 1 on intervals of length ≤ r that move through J have mean → 0 and limsup 1 at each p. So "does not tend to 0" (summary, item 1, and the table of controls) must read "has a positive lower limit".
- The lower bound need not be uniform in p.
- The threshold r₀ need not be uniform, if the sign holds for r ≤ r₀(p) at *each* p. The sets {p : M_p(r) ≥ 0 for r ≤ 1/n} are closed, since M is continuous in p. One of them contains an interval (Baire).
- The line can be replaced by any C¹ curve of data.

---

## 3. Hypothesis (c) can be removed [derived]

> **Lemma A.** *At a smooth datum in P_R, for all t,* θ_C(t)² ≤ (1+a(t))∫_t^∞e^{−(γ(τ)−γ(t))}dτ, *and* ∫_t^∞e^{−γ}ζ²dτ ≤ (1+a(t))e^{−γ(t)}.
> *Proof.* On C, a′ = (1+a)(a−ζ²), so (e^{−γ}(1+a))′ = −e^{−γ}(1+a)ζ². Since a is bounded ([NL] 3.1) and γ → ∞, ∫_t^∞e^{−γ}(1+a)ζ² = e^{−γ(t)}(1+a(t)). This is the second bound. Christodoulou 1999, Theorem 2.1: if θ_C(0) ≠ lim I, trapped spheres accumulate at O. So θ_C(0) = lim I in P_R, and θ_C(t) = −e^{γ(t)}∫_t^∞e^{−γ}ζ. Use Cauchy–Schwarz with the second bound. ∎

*Check.* K = 1/3: 3 ≤ 4. Eleven echoing solutions: the ratio is at most 0.50 (`cone_bound.log`) [num].

> **Theorem 1′.** *Let h_p, p ∈ J, be a C¹ curve of smooth data in P_R, with V continuous and of bounded variation. Let 0 ≤ s < m₀, or let s < liminf γ_p(t)/t at each p. Then J contains an interval J′ with* ∫_t^{t+1}e^{sτ}∫_{J′}M_p(e^{−τ})dp dτ → 0. *So it is impossible that at each p ∈ J both M_p(r) ≥ 0 for small r and liminf r^{−s}M_p(r) > 0.*
> *Proof.* For s < m₀ the lower bound of γ_p is [GA] Theorem 2 (confirmed by its referee report). The sets {p : γ_p(t) ≥ mt for t ≥ n}, m > s rational, n integer, are closed, and these countably many sets cover J. So one contains an interval J′ (Baire). There Lemma A gives e^{−γ}θ_C² ≤ C∫_t^∞e^{−mτ}dτ and ∫_t^{t+1}e^{−γ}ζ² ≤ Ce^{−mt}, with one C. So the term ∫∂_cm dV of step 3, multiplied by e^{sτ} and averaged over the window, is O(e^{(s−m)t})·TV(V). The rest is step 4, applied to the window average. The sign threshold is treated as in Section 2. ∎

- So no bound of θ_C and no uniformity has to be assumed. **The only hypothesis on the family is (b).** Proposition 2 and (MR) improve in the same way.
- *Inputs:* Christodoulou's Theorem 2.1 [text read]; [GA] Theorem 2; [NL] 3.1. I did not check the proofs of the last two again. A second reader should check Lemma A, because it is short and useful elsewhere.

---

## 4. Hypothesis (b) is the real content

### 4.1 It does not follow from DOMINATION
[D] step 5 proves that u_\*, the *central proper time* of O, is monotone, if a strictly invariant cone field and a decreasing scale exist, for lines that stay near the limit set. Theorem 1 uses V, the *label of the ray on the data cone*. WHY_GROWTH 3.1 uses both names for one object.
- At fixed p the two scales are related by u_\*−U_p(c) ~ (V−c)^{1/(1−κ)}, where U_p(c) is the time at which the ray c reaches the center. K = 1/3: exponent 3/2 [closed form].
- To pass from u_\*(p) to V(p) one traces the past cone back through a neighborhood of the tip. There the response in p is not bounded uniformly. So monotone u_\* does not give monotone V by a known argument.
- Even with this step, (b) would use the cone field that Theorem 1 is meant to avoid.
- The sufficient condition named in the report is correct: if M ≥ 0 on *all* rays c ≤ V, then V does not increase in p. Otherwise a regular ray would carry at least the mass of a singular one as r → 0.

### 4.2 The proof does not work without it
> **Example [derived; `families.py` (3)].** *Let κ ∈ (0,1) and 1−κ < α < 1. There are a continuous V ∈ C^{0,α}, and for each small r a smooth function F_r(p,c), with 0 ≤ F_r(p,V(p)) ≤ r/2, ∂_pF_r ≥ 3/4, and |∂_cF_r| ≤ Cr^κ on the curve c = V(p).*
> *Construction.* V = Σ_jN_j^{−α}sin(N_jp), N_j = q^j, q a large integer, V_k the partial sum. b = −2N_k^{−(1−α)}cos(N_kp), with k chosen by N_k^{−(1−α)} ~ r^κ. F_r = r/4+p+∫₀^pbV_k′+b·(c−V_k). On the curve ∂_pF_r = 1+b′(V−V_k) = 1+O(q^{−α}). The mean of bV_k′ is −1, so F_r−r/4 = O(1/N_k), and this is o(r), since 1−α < κ. ∎

Values for κ = 1/3, α = 0.8, q = 16: M in 0.76 to 1.24, |∂_cF|/r^{1/3} ≤ 2, and |F−r/4|/r = 0.22, 0.17, 0.08 at three scales (needed: at most 1/4) [num].
- So the three facts used in the proof (mass bound, size of the shift term, M of one sign and not decaying) are consistent if V is only Hölder continuous, for each κ > 0. **(b) cannot be replaced by Hölder continuity.**
- *Limit.* The family is abstract. It does not satisfy (1.1) or a wave equation. It refutes a proof without (b), and not the statement without (b).

### 4.3 In a model, (b) fails exactly where the criterion is used
Model flow: an expanding circle map along the line of data, with rate λ per unit t, and singular label V(p) = Σ_nq^{−(1−κ)n}cos(q^{λn}p). The weight 1−κ is the rate of the shift at fixed label. By Hardy's theorem on Weierstrass functions (quoted from memory, text not opened) this function is nowhere differentiable if λ ≥ 1−κ. So it is not of bounded variation on any interval. For λ < 1−κ it is C¹.
- The response is M ~ r^{1−λ}. The criterion needs r^{1−λ} ≥ r^s with s < κ, so λ > 1−κ. **The two ranges are complementary.**
- This is a model and no theorem on the field equations. It agrees with Proposition 2, whose conclusion is that V is not of bounded variation.
- All known leading rates (2.27 to 3.29) lie in the range where (b) fails in the model. So (b) must come from a sign that prevents the oscillation. This is the analog of step 5 of [D].

---

## 5. Attempts to refute Theorem 1, and the controls

| family | in the scope? | M | agrees? |
|---|---|---|---|
| collapsing homogeneous universes with curvature k ∈ [−½,½], all singular, K = 1/3 at k = 0 [closed form, num] | yes: smooth data, V smooth, a C¹ curve. It tests a **nonlinear** family, which the report lacks (its weak point 7) | M/r^{1/3} between 0.074 and 0.084, one sign. ∫M dk = 1.697·10⁻², ∫∂_cm dV = −1.697·10⁻² at r = 10⁻². The sum equals [G] at four radii, with an error below 10⁻⁹ of the shift term | yes: M → 0. The cancellation with the moving cone is visible |
| self-similar solutions with parameter K | no: the data are rough at C for general K, and smooth only for special K. The identity of step 2 can still be used | at constant V: μ = K/(1+K), so M = ½r·dμ/dK → 0. ℒ = 1+K, equal to 1+κ−0 | yes |
| h(s·), h echoing | yes, as a C¹ curve. V(s) = V/s | M = (c m_c+r m_r−m)/s² at (V,sr): size r plus r^κf. Mean → 0 | yes |
| time shift of an echoing solution | a change of the data cone; same form | r plus r^κf | yes |
| model: G = (r/4)(1+cos(p r^{−λ})), V constant, each p singular | model only | size r^{1−λ}, unbounded for λ > 1, both signs, mean O(r) | yes: the sign cannot be dropped |
| moving bumps of Section 2 | model only | nonnegative, limsup 1, mean → 0 | yes: liminf cannot be replaced by limsup |
| example of 4.2 | model only | ≥ 3/4 | (b) fails |

**Reruns.** `check.py` and `flux.py` reproduce the stored logs without a difference (below 1 second each).

**K = 1/3.** M = ¼r^{1/3} for the shift, f = 8/3, ℒ = 2/3 = 2κ: confirmed in closed form.

**The mean of ℒ.** For a mode with rate λ, (log q)′ = 1+a−ℒ and q is periodic up to e^{λt}. So ⟨ℒ⟩ = 1+κ−λ, if q has no zero. `flux.py` *defines* ℒ by 1+a−(log q)′. So its column "mean of ℒ" is the rate written in another way, and the agreement to four digits tests only the quadrature.
- I computed ℒ independently from δζ, with ζ = −∫₀¹Bθdx/x (`loss.py`). The means agree to 10⁻⁴ on all eleven solutions. The pointwise difference has median at most 1.6·10⁻³ and maximum at most 1.9·10⁻² [num]. **The law (3.1) is confirmed pointwise**, which closes weak point 6.
- *Independent content of the table:* M has one sign at all phases (confirmed on all eleven); the phases and shares with ℒ > ζ²; the size of the temporary falls. The comparison of ⟨ℒ⟩ with 2κ is only λ > 1−κ.
- The "only trend" toward a uniform statement is a trend of five zero-drift solutions. It is not evidence for an unknown solution.

**Border 2κ.** ⟨(log|M|)′⟩ = −κ for the shift is exact. ℒ has a pole at each zero of f. For zero drift f has zeros, so ⟨ℒ⟩ = 2κ holds only as a principal value. It is an ordinary mean for K = 1/3 and for solutions with f > 0.

---

## 6. The other statements

**Theorem 2.** d(D/E)/dr = ½(1−μ_f)(ζ_g²−ζ_f²)/E is correct. (i) needs |D| ≤ r/2 and E ≥ 1. (ii) is positive because μ_f(r_h) < 1. (iii) D ≥ ηD(r₀) gives r > 2ηD(r₀) while μ_g < 1. If the singular label of g is not smaller than the label of the ray, the ray can end only at the center or at μ = 1, so it meets a marginal sphere. **All hold.**
- The short form in the summary ("If the excess outflow is smaller, the ray meets a marginal sphere") omits two conditions: the inequality at *all* radii with a fixed η, and the alternative of an earlier singular ray.
- It is the variation of constants formula for (1.1). It gives trapping only if the outflow of g is known in the nonlinear range. No case is given.

**Proposition 5.** I derived the formulas again. The evolution at the plateau is δθ_t = δθ+δa+δζ. Its kernel is 3e^s ≥ 0. So the cone δθ ≥ 0 is invariant without use of R1. The condition δa+4δζ ≥ 0 has the kernel 12(e^s−e^{2s}) ≥ 0. Correct. It holds on a state without center, and it gives no bound on the passage.

**Proposition 2.** The sets A_{n,k} are closed because V is continuous on 𝒪. Correct. This is the most useful form: *growth of one sign at every datum of an open set forces V to have unbounded variation on every segment parallel to W in some open subset.*
A countable family of W is permitted. To obtain it from "some W_h for each h" by density is not permitted: a small change of W can have a larger late response.

### Status of (MR)
1. *As stated,* (MR) contains three parts: a one-sided response with (7.1); uniformity on an open subset; bounded variation of V.
2. *(MR) ⇒ M4′* holds. With Theorem 1′, hypothesis (c) is not needed.
3. *M4′ ⇒ (MR)* holds only for the parts quantified over open sets of P_R; they are then empty. The first sentence ("for each h in P_R there is W") has content at each single h and does **not** follow from M4′. So "equivalent" is correct for the version on open sets only. This version is a restatement in the logical sense, like "each attractor satisfies (H1)" ([RD] 6).
4. *Against the cone field (H1).* **Not comparable by a known argument.** (H1) does not imply (MR): it gives a dominant direction, but no sign of its mass response and no bounded variation of V. (MR) does not imply (H1): it concerns one perturbation. So "weaker than a strictly invariant cone field" must not be said.
5. *For one echoing orbit,* (7.1) is the criterion of [NM] Theorem 1 (b). It is stronger than "a mode with rate > 1−κ exists", because it also asks for one sign of M.

### What is gained over Theorem A and [D] Theorem 1

| | Theorem A, [D] Theorem 1 | Theorem 1 with Section 3 |
|---|---|---|
| limit set | compact, smooth, regular centers | not used |
| perturbations | all in a cone field | one direction W |
| growth of δlog(1+a) needed | above rate 1, obtained as a conclusion in [D] | above 1−κ |
| singular time or label | monotone: **proved** from the cone and the scale | bounded variation: **assumed** |
| conclusion | the data that approach S are meagre | no interval of singular data |

The gain is real in the first three rows. The price is the fourth row.

---

## 7. Prior work

| text | opened | contains Theorem 1, Theorem 2, or the border 2κ? |
|---|---|---|
| Christodoulou 1999, math/9901147 | yes (PDF; Sections 1, 2, 4 read in part, theorems read) | no. It contains (1.1), the law for a on C, (2.9), and the mass difference of two *rays of one solution*. All perturbations in Theorem 4.1 vanish inside C |
| Christodoulou 1991 | **no** (publisher refuses access; no open copy listed). Its criterion was read as quoted in the 1999 paper and in 1710.02422 | no in the quoted theorem; the full text was not checked |
| Li, arXiv:2508.07655 | yes (source; all theorem statements, Sections 1, and parts of the proofs) | no. Fatou's lemma is used, but for the blueshift integral along a *sequence of cones* of one solution. WHY_GROWTH should mention this. No derivative in a parameter |
| An–Tan, arXiv:2402.16250 v2 | yes (source; main theorem and trapping criterion read, the rest by keyword) | not found. Method: trapping criterion with blueshift, exterior perturbations |
| Li–Liu, arXiv:1710.02422 | yes (source; main theorems read, the rest by keyword) | not found |
| Li–Liu, arXiv:2609.15107; An–Wu, arXiv:2609.04723 | yes (source; theorem statements read, the rest by keyword) | not found |

- *Correction to the table in 2.2 of the report.* Theorem 1.3 of 2508.07655 gives perturbations that differ from the datum in the interior region. Its author says after the theorem that he does not pursue perturbations supported totally in the original interior region. Theorem 1.1 has such a support.
- *Search:* two web searches, no nearer text. This is a limited search. **No claim of novelty.** No copy of a paper is stored.

---

## 8. Decision

**May later work build on Theorem 1? Yes**, in the form of Section 2 or, after a second reading of Lemma A, in the form of Theorem 1′. Each use must state (b) as an assumption.
**May later work build on Theorem 2? Yes**, as an exact identity and as a conditional trapping statement with all alternatives of (iii).

**Corrections required.**
1. Replace "does not tend to 0" by "has a positive lower limit (times r^s)" in the summary and in 7.
2. Define M as the response at the *fixed ray* c = V(p), and give the formula for G′.
3. State in the summary that bounded variation of V is an unproved hypothesis. Remove "the open step is now one inequality for one perturbation". There are two open steps, and a uniformity condition.
4. Separate the label V from the central time u_\*. Remove the suggestion that [D] steps 4 and 5 give (b). Correct the exponent in weak point 3 to (1−κ)/λ.
5. Say that (MR) and (H1) are not comparable, and restrict "equivalent to M4′" to the version on open sets.
6. State ⟨ℒ⟩ = 2κ as a principal value if f has zeros.
7. Say that the column "mean of ℒ" is 1+κ−λ by construction of the script.
8. Complete the short form of Theorem 2 in the summary.
9. Mention the use of Fatou's lemma in 2508.07655, and correct the description of its Theorem 1.3.

**What may be said.** "In this model, an interval of untrapped singular smooth data along which the singular label is continuous and of bounded variation cannot have a mass response on the past cone that has one sign and, multiplied by r^{−s}, a positive lower limit, for s below the mean blueshift rate."
**What may not be said.** That instability is reduced to one scalar inequality; that the criterion is weaker than the cone criterion; that the numbers of Table 4.5 support more than the known rates and the one sign of M.

**Next steps, in order.**
1. Find a sign condition that gives bounded variation of V, in the label frame. A natural candidate is a length on the ray c, before it reaches the center, that decreases in p.
2. Decide whether the field equation excludes the oscillation of the example in 4.2. There ∂_cm must be correlated with V at every scale. In the field equation ∂_cm = ½(1−μ)f r_v depends on the background only, and (1.1) is an additional constraint.

## 9. What was and was not checked
- *By reading:* WHY_GROWTH and ROUND_SMOOTH in full; NO_MODE, DOMINATION, and REVIEW_DOMINATION almost in full; parts of OPEN_PROBLEM, GROWTH_A (Sections 3 to 5), NOLIMIT (3.1 to 3.3), and RETURN_MAP (2.1). ESTABLISHED_2 by keyword only.
- *By computation:* the identity of step 2 on the curved family; law (3.1) on eleven solutions; the example of 4.2 at three scales; Lemma A on eleven solutions; both scripts of the report.
- *Not checked:* Section 6 of the report (vacuum), except that step (1.1) has no analog there; the rows of the control table on the sigma model, the trapped solution K = 0.576, the 28 systems, and the loops; the proofs of [GA] Theorem 2 and [NL] 3.1; the statement that no mode with a neutral multiplier is known.

**Files** (`review_why_growth/`; run inside with `../.venv/bin/python`): `families.py`, `loss.py`, `cone_bound.py` (the last two with the names of `loss.log`), and their logs. Each run takes at most 2 seconds. `families.py` uses 0.25 GB. My first run of it used a grid eight times finer, and its memory was not measured; it may have exceeded the limit of 1 GB for about one second. Its results agree with the stored log to two digits. No existing file was changed. No git command was run.
