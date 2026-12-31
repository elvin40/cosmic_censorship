# Referee report on the cone chain (THREE_INPUTS, CONE_UNIFORM, CORE_REFLECTION, FRONT_PASSAGE, CORE_RESPONSE) (2027-01-01)

**Link to WCC/SCC:** both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. It is open even in the spherically symmetric Einstein-scalar model. An invariant cone for the linearized half-period map is the one candidate method. This review decides whether later work may build on it.

**Overall result.**
1. *Theorem 1 of CORE_RESPONSE is empty as printed.* Hypothesis (K1) cannot hold at t = t₀. With the core bound that is constant in x, the norm ‖K₀(t₀)‖ is infinite. The statement "all hypotheses hold numerically" is therefore false for (K1). The grid value is finite only because the grid stops at a smallest x.
2. *The defect can be repaired.* The divergence is logarithmic and integrable in t. With (K1) replaced by (K1′) of Section 2, the proof goes through. The numerical margins change by at most 10⁻⁴.
3. *The cone survives an independent test.* My own code evolved perturbations in the final cone for all seven solutions. Every image lies in the cone, and the growth exceeds the claimed bound. I found no counterexample.
4. *The theorem is a numerical verification criterion for one solution at a time.* It is not a reduction of the open problem to properties of the background. (K1) and (K2) are hypotheses on the flow of perturbations in the core.

**Implication:** later work may use the corrected theorem to verify a growing mode of a single, given solution. It may not cite the chain as "background conditions imply a growing mode", and it may not cite it for an infinite family.
**Verdict: good for the method, neutral for the conjecture.**

One referee (AI). No enclosure. Scripts and logs: `review_cone_chain/`. Marks: [R] checked by reading and derivation, [C] checked by computation, [N] not checked.

---

## 1. Status of each statement

| statement | verdict | check, correction |
|---|---|---|
| **THREE_INPUTS 3**: failure of the cone δθ ≥ 0 | not checkable here | logic holds [R]; the eigenvector data [N] |
| bound with I₀ on a plateau | holds | [R] |
| criterion 3.2 | holds | [R], Section 3 |
| table of invariant cones | not checked | [N] |
| **CONE_UNIFORM** Lemma 1: 2θτ = N + a·JN, and (ii) to (iv) | holds | [R], [C] `symb.py` |
| Theorem 1 (limit operator, Bessel) | holds for (2.1) | [R]. It concerns the formal limit operator only |
| criterion of Section 3 | holds | [R]. State also that some element of K\* has q > 0 |
| table for K\*; Proposition 2 | not checked | [N] |
| **CORE_REFLECTION** Lemma 1, (1.1) | holds | [R] |
| Lemma 1, (1.2) | holds | [C] symbolic |
| Proposition 2 | holds | [R] |
| "S ≥ 0 implies θτ ≥ 0 and m ≥ 0" (2.2) | holds with correction | false for θ < 0. Correct: e₀θτ ≥ 0 and e₀m ≥ 0, e₀ = sign θ. The kernel and Theorem 3 already use this sign |
| Theorem 1 (core cone) | holds with the same correction | [R]; the kernel was checked for λ = 0 only. The numerical test of (H2) [N] |
| Theorem 2 (exact front) | holds | algebra and W equation [R]; (3.1) [N] |
| Lemma 4 | holds | [R] |
| Theorem 3 | logically valid, but empty for zero drift with a negative multiplier | [R], by Theorem A below. The author's withdrawal is correct |
| **FRONT_PASSAGE** Theorem A | holds | [R]. (H4) and the sign are numerical |
| Lemma 1, (2.1) to (2.9) | holds | [R], [C] symbolic. No coefficient contains 1/θ, so θ = 0 is a regular point |
| label rule, equation for c | holds | [R]. x_g may be any piecewise continuous function of the background |
| Theorem B | holds | [R]; the three deviation equations [C] symbolic |
| **Theorem C** | **fails as printed (empty)** | (J6) is never true for the K written there: V lies in the closure of K, because K contains all multiples of V. (C2) is false for narrow perturbations. Both are superseded by CORE_RESPONSE |
| **CORE_RESPONSE** Lemma 1 | holds with correction | the problem (2.1) to (2.5) is correct [R]. K₀(t) is not bounded in the norm sup\|τ\| at t = t₀; it is O(1+log(1/(t−t₀))) for t > t₀ |
| **Theorem 1** | **fails as printed (empty hypothesis); holds with (K1′)** | Section 2 |
| Lemma 2 | holds | [R] |
| Proposition 3 | holds | [R] |
| Lemma 4 | holds | [R]. It is not applied to anything |
| "all hypotheses hold numerically" | holds with correction | false for (K1) at t₀. For (K1′) consistent with my tests |
| finite systems and K = 1/3 violate (K4) | holds | logic [R]; numbers [N] |
| 6.1 to 6.4 (dependence on the period) | not checked | [N] |

**Law L5.** I checked the argument again [R]. All terms except the transport are compact on L^p, since (G−B)/x = O(x). The transport has the rate κ+(1−κ)/p at C. Rates above it give eigenvectors in every C^j on [0,1]. It depends on κ < 1 and on "all rays inside C reach the center". Both rest on R2 Corollary 4, which I did not check.

## 2. The failing hypothesis and its repair

**Counterexample to (K1).** At t₀ the cone K′ bounds τ[Ξ] by βw₀m_i on (0,x_i), with no decay at x = 0. But
> B_iκ̂_i = ∫₀^{x_i}B(τ−(1+a)κm) dy/y

contains ∫τ dy/y. Take τ[Ξ] = βw₀m_i on (ε, x\*) and −βw₀m_i on (x\*, x_i), smoothed below ε, with x\* fixed by m_i[Ξ] = 0. This is smooth and lies in the cone. It gives δχ_i(t₀) = βw₀(B(0)/B_i) log(1/ε)+O(1). So the supremum over the cone is infinite, and no finite w_χ(t₀,x_i) satisfies (K1).

*Check [C].* (a) `logdiv.py` (own code): δχ_i/w₀ grows by 0.126 per decade of ε for solution 3. The formula gives 0.5·2.303·0.109 = 0.126. (b) `theirK0.py` (their kernel code, only the number of core nodes changed): ‖K₀(t₀)‖ = 2.028, 2.179, 2.330, 2.480 when the innermost node is divided by 4 each time. The step 0.151 equals log 4·B(0)/B_i. Solution 4 behaves in the same way (1.948 to 2.358).

*Origin.* FRONT_PASSAGE used the weight x/x_i, for which the integral converges, but then (C2) is false. CORE_RESPONSE repaired (C2) with a constant weight and lost (K1) at t₀. No power weight solves both, since Proposition 3 excludes each weight that tends to 0 at x = 0.

> **(K1′).** w_χ(t,x_i) is continuous on (t₀,t₀+H], with w_χ(t,x_i) ≤ C(1+log⁺(1/(t−t₀))), and satisfies the inequality of (K1) for t₀ < t ≤ t₀+H. In (J1) to (J3), w_χ and w_η may be unbounded in the same way at t₀; w_ρ stays bounded.

**Why the proof then works [R].**
1. *Bound of K₀(t).* From |τ| ≤ 1 at t₀: |ψ(t₀,y)−ψ̄(t₀,x_i)| ≤ C(1+log(x_i/y)). Rays still present at time t started at y ≥ c(t−t₀), since B(t,0) > 0. The Volterra equation of Lemma 1 then has data and sources bounded by C(1+log⁺(1/(t−t₀))), which is integrable. So ‖K₀(t)‖ has the same bound.
2. *Integrals.* Γ and the integral of (J3) along rays contain w_χ only under ∫dt. They are finite.
3. *Comparison.* Replace εe^{Ct} by ε exp(CΛ(t)), Λ(t) = ∫_{t₀}^t(1+w_χ(s,x_i))ds. The additional terms in (J3) are at most C₁(1+w_χ,i)ε exp(CΛ), and the left side gains CΛ′ = C(1+w_χ,i). For C > C₁ the inequality is strict. Since Λ(t)−Λ(s) ≥ t−s and no atom lies at s = t, the kernel integrals are still o(1) exp(CΛ(t)).
4. *Start.* For one smooth ψ′, δχ_i is bounded near t₀, while w_χ → ∞ there or is finite and large enough. The first-contact argument begins at t₀ with |δρ| ≤ w₀ < w₀+ε.

*Effect on the numbers [C].* With 100, 200, 400, and 800 core nodes, (K3) is 0.1045 to 0.1046 and (K2) is 0.1166 for solution 3; 0.0657 to 0.0658 and 0.0528 for solution 4. A verified computation must treat the logarithm analytically.

**Other corrections to Theorem 1.**
- *An unlisted hypothesis.* ψ₀ is defined by N[ψ₀] = X²/(1+X²), so τ = (N+am)/(2θ). This needs θ ≠ 0 on (0,1] at t₀ and h_x(t₀,0) ≠ 0. It holds numerically for all seven solutions. Add it.
- *The exact background.* The theorem needs an exact echoing solution. For solutions 2 to 5 and the drift solutions, existence is not proved. In D = 4 it is proved only for solution 1, and solution 1 is not covered by the cone.

## 3. The criterion "invariant cone, growth of a functional, L5" [R]

- *Is the functional bounded?* Yes. m(1) = ∫₀¹2θτB dx is bounded on L^p/constants for p > 1 (Hardy).
- *Interior, closedness.* Neither is needed. The proof does not use Krein-Rutman. One smooth element whose iterates have ‖·‖ ≥ δG₀^j gives the spectral radius. (K5) uses the L^p closure of K′ only to obtain δ > 0. That argument needs no compactness, and it is correct.
- *Rate above 1 implies physical.* Correct here. In these coordinates (area radius, outgoing cones, fixed label of C) the coordinate modes are the constant (rate 0), the phase (rate 0), and the shift (rate 1−κ < 1). At fixed singular time the shift has rate exactly 1, which is still not above 1. The statement is not general: in wave gauge for vacuum, coordinate modes with rates 5/3 and 2 exist (OPEN_PROBLEM 8). An extension to vacuum must work modulo gauge.
- *Multiplier.* The spectral radius may be attained by a complex multiplier. "Mode" then means a real two-dimensional invariant space. The theorem gives no sign and no simplicity.

**The shift through the chain.**

| report | treatment | consistent? |
|---|---|---|
| THREE_INPUTS, CONE_UNIFORM | fixed label, no quotient; the rate above 1 excludes the shift | yes |
| CORE_REFLECTION Theorem 3 | quotient cone; ℓ(V) = 0 and ℓ ≥ 0 | yes |
| FRONT_PASSAGE Theorem C | K is a quotient cone, but (J6) is stated for its closure | **no**; (J6) is then never true |
| CORE_RESPONSE Theorem 1 | K = K′+ℝV; (K5) is stated for K′ | yes; this is the correct reading |

## 4. Independent numerical test [C]

**Code** (`flow.py`). Unknown ψ on ingoing rays, fourth-order Runge-Kutta in t, integrals over the rays by the trapezoidal rule, background fields computed again from h by my own quadrature. Only the stored h(t,x) and its interpolation in time are shared. I checked these backgrounds with the equations for θ and log(1+a): median residuals 5·10⁻⁶ to 6·10⁻⁵ and at most 3·10⁻⁶; largest 4.7·10⁻³ (solution 5) (`check_bg.log`). The computed rates are 2.875, 3.092, 3.213, 3.290, 2.559, 2.316, 2.275. The value 3.290 for solution 5 replaces 3.15 in OPEN_PROBLEM 4, CONE_UNIFORM, and CORE_REFLECTION, which used a background that was not converged.

**Data.** 274 perturbations per solution, w₀ = 0.05, β = 0.5: random functions with widths 1 to 0.01 in log x; random signs on each ray; bumps of relative width 0.1 to 0.001, jumps, and steps at twelve positions from x = 0.001 to 1−10⁻⁵, which include the core, x_i, and C; constant extreme values; data displaced toward the shift; the counterexample of Section 2. Then the linearized supremum over *all* grid data, and the worst sign patterns at w₀ = 0.05.

| solution | supremum over all data, outer (theirs) | core (theirs) | largest outer image/bound at w₀ = 0.05 | largest core image/bound | smallest rate of m(1) found | claimed bound |
|---|---|---|---|---|---|---|
| 2 | 0.0334 (0.0338) | 0.0313 (0.0314) | 0.102 | 0.284 | 2.866 | 2.84 |
| **3** | 0.0098 (0.0097) | 0.0119 (0.0120) | 0.058 | 0.184 | 3.086 | 3.04 |
| **4** | 0.0049 (0.0049) | 0.0057 (0.0058) | 0.028 | 0.155 | 3.208 | 3.14 |
| 5 | 0.0034 (0.0034) | 0.0045 (0.0042) | 0.017 | 0.264 | 3.286 | 3.19 |
| (3,2) | 0.0001 (0.0001) | 0.0002 (0.0002) | 0.004 | 0.419 | 2.555 | 2.55 |
| (5,1) | 0.0056 (0.0055) | 0.0086 (0.0084) | 0.110 | 0.648 | 2.310 | 2.30 |
| (6,1) | 0.0071 (0.0071) | 0.0111 (0.0111) | 0.149 | 0.817 | 2.270 | 2.26 |

- **Every image is in the cone, and m(1) keeps its sign.** "Bound" is 1. The images include the return defect of the comparison function.
- *My larger core values are discretization error near the center.* They come from the defect of the comparison function and not from the perturbation. Under refinement the defect falls: 0.42, 0.12, 0.024 for (3,2); 0.187, 0.119, 0.104 for solution 3 (theirs 0.084); 0.149, 0.093 for solution 4; 0.65, 0.18 for (5,1); 0.82, 0.23 for (6,1) (`defect_where.log`, `defect.log`).
- *Narrow perturbations:* one ray changes the image by at most 4·10⁻⁴ of the bound.
- *The counterexample of Section 2 does not leave the cone.* Its effect on χ_i is independent of ε after a time of order ε.
- *Near the shift:* ψ′+cV with c = 10² and 10⁴ (in units of m_i) gives the same image modulo V.
- *Core response* (`resp_cmp.py`): the true supremum of |δχ_i(t)| is at most 0.93 (solution 3) and 0.85 (solution 4) of the majorant at 40 times. So the majorant is an upper bound where I compared, and it is not far from the true value.
- *Not tested independently:* the widths of (J1) to (J3). I read the code that integrates them and found it consistent with the formulas.

## 5. Reduction or restatement?

| hypothesis | what it uses |
|---|---|
| (J0) | background only |
| (J1), (J2), (J3) | background, and one computed perturbation ψ\* on all of (0,1] |
| **(K1), (K2)** | **the solution operator of the linearized equations on the core, for all boundary and initial data: a hypothesis on the flow of perturbations** |
| (K3) | widths, and the return of ψ\* under the full flow |
| (K4) | the growth of ψ\* under the full flow |
| (K5) | background, and ψ\* at one time |

**In plain words.** The background determines the kernels, but it also determines the full half-period map. In that sense the sentence "the half-period map has a multiplier above e^H" is also a condition on the background. So the phrase "background hypotheses only" is misleading.

The theorem says the following. *If one computed perturbation nearly reproduces itself with rate above 1, and if errors around it shrink, then an exact growing mode exists.* The perturbation ψ₁ is one step of the power method, and it reproduces itself after one half period up to 7·10⁻⁴ to 10⁻² in ρ. So the mode is removed from the statement, but an approximate mode with rate above 1 remains an input through (K3) and (K4).

**Decision: it is neither a restatement nor a reduction of the open problem.** It is not a restatement, because the outer region is controlled by true pointwise inequalities (Theorem B). It is a sufficient criterion that can be verified for one solution. It is not a reduction, because no hypothesis is derived from a property that all echoing solutions share. The gain depends on x_i. It is real for solutions 4 and 5 (x_i ≤ 0.27). It is small for solution 2 (x_i up to 0.73), and very small for the drift solutions (x_i up to 0.95).

## 6. Prior work

**J. Li, arXiv:2508.07655.** The identifier exists. Title: "Interior instability of naked singularities of a scalar field", Junbin Li, 11 August 2025. Read in TeX: introduction, Theorems 1.1 to 1.3, the proof of Theorem 1.1, and Case 1 of Theorem 1.3. The estimates were read in part.
- Theorem 1.3: for a singular solution there are data that differ in the interior, form a trapped surface, and converge in BV; the difference is absolutely continuous. The use in CORE_RESPONSE 11 is correct. Two precisions: Li writes that for Theorem 1.3 the support need not lie totally in the interior; and for the k-self-similar solutions a remark says that a cutoff gives smooth perturbations, still small only in C^{p/(1−p)}.
- It contains no linearized mode, no growth rate of a mode, and no cone. It neither proves nor refutes a smooth growing mode for echoing solutions.
- Li writes that a rigorous construction of the smooth critical solution "is still open". Reiterer and Trubowitz prove existence near the past light cone. Do not copy the sentence.

**Liu and Li, arXiv:1710.02922.** Read: introduction, the main theorem, the statements of the estimates and of the instability theorems. A direct proof of instability in BV by exterior perturbations. No mode, no linearization, no cone. The statements in the chain are correct.

**Christodoulou, Ann. of Math. 149 (1999), math/9901147.** The PDF opened. Read: introduction, Theorems 2.1 and 3.1, all of Section 4; the proofs in part. The perturbations f₁, f₂ vanish on (−∞,0), and "the corresponding solutions coincide in the interior of C₀⁻". FRONT_PASSAGE quotes this correctly. The proof is by contradiction and case distinction. No linearized mode, no cone.

**Gundlach and Martín-García, Living Review, arXiv:0711.4620.** Read: phase-space picture, the paragraph on cosmic censorship, and the search hits for growing modes. The single growing mode is a definition or a numerical finding. The review says it is "not clear how this theorem relates" to critical collapse, because Christodoulou's instability is not differentiable on the past light cone. No proof of a mode, no cone. It mentions a conjectured countable family of echoing solutions with n unstable modes in vacuum with extra dimensions (Bizoń, Chmaj, Schmidt).

**Reiterer and Trubowitz, arXiv:1203.3766.** Read: abstract, the remarks on perturbations, and a word search. "We do not study perturbations about the Choptuik spacetime." The use in the chain is correct.

**Missing in the five reports: growing mode of solution 1.** Gonçalves, Zenodo 25547669 (version 3, 2026-12-22), claims a computer-assisted proof that the solution of Reiterer and Trubowitz has exactly one unstable mode modulo gauge in spherical symmetry, with rate in [2.674040, 2.674115]. I read the introduction. It uses an operator form of Rouché's theorem and Newton-Kantorovich enclosures. "Perron" there means a norm criterion for block matrices and not an invariant cone. It is a preprint without peer review and declares AI assistance. Matuzas, Zenodo 25566023, claims a local mass law for the same solution (record page read only). The project already lists both in papers/ZENODO_THRESHOLD.md and LIT.md; the five reports do not cite them.
- *Consequence.* "Open even in the spherically symmetric model" is right for the general statement. It should be qualified: for solution 1 a computer-assisted proof is claimed. The same technique is a competitor of the cone for single solutions. The cone would be new in content only if it covers a family.

**Which statements of the chain are known?** The linearized equations, Volterra and Müller-type comparison, L^p essential-rate arguments, and the Bessel solutions of Y_UV = cY are standard. I found no invariant cone for linearized critical collapse in the texts above or in two web searches. This search is short. It supports no claim of novelty.

**Not opened:** Christodoulou's papers of 1986 to 1994; Li-Liu on perturbations without symmetry; Singh; Frolov. FRONT_PASSAGE and CORE_RESPONSE cite none of these for a proof.

## 7. Overall verdict

**May later work build on the final theorem? Yes, under these corrections:**
1. Replace (K1) by (K1′), and permit integrable logarithmic widths at t₀ in Theorem B. As printed, the theorem is empty.
2. Add: θ ≠ 0 on (0,1] at t₀, h_x(t₀,0) ≠ 0, and the existence of the exact background.
3. Do not cite Theorem 3 of CORE_REFLECTION (empty for zero drift) or Theorem C of FRONT_PASSAGE (empty). Correct the sign statement in CORE_REFLECTION 2.2.
4. Replace "background hypotheses only" by "verifiable conditions for one solution, including the linear flow in the core".
5. A certified computation must enclose the existence of the background, ψ\* over two half periods, and the logarithm at t₀.
6. Do not use it for an infinite family. No hypothesis is proved for one.

*Better target.* For a statement on all long-period solutions, the two missing bounds of CORE_RESPONSE 9 remain. This review does not change their status.

## 8. Limits of this review
- One reader. Double precision. The stored backgrounds are shared with the chain.
- (K1′) and its proof are mine and need a second reader.
- I did not repeat the tables of THREE_INPUTS, CONE_UNIFORM, and CORE_REFLECTION, the label scans, or the finite-dimensional controls.
- The supremum over "all grid data" is first order in w₀. The values at w₀ = 0.05 are exact ratios for selected data.

## 9. Files (`review_cone_chain/`; run with `../.venv/bin/python`)
`flow.py` (own linearized flow, cone, membership test), `check_bg.py`, `base.py`, `defect_where.py` (return defect), `attack.py` (Section 4), `logdiv.py`, `theirK0.py` (Section 2), `resp_cmp.py` (core response against the majorant), `symb.py` (exact identities). Logs have the same names.
