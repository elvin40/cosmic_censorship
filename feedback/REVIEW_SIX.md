# Referee report on SHARP2, LIMITS, and Theorem A of ROUTE_TRAP (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, smooth data. Scripts and logs: `review_six/`. All numerics are double precision and not certified. "Author" = the author of the document under review. Notation as there. (X) = extension theorem. (E_c) = order of the blueshift at arrival, with rate. Labels in this report: PROVED means that a proof is given here or was rederived here.

## 1. Main results

1.1 **SHARP2 Theorem 1 is CORRECT.** I rederived each step. It uses no convexity, no mode count, no uniqueness of the echoing solution, and no regularity in s. The hypothesis "asymptotic" is stronger than the words suggest (2.2).

1.2 **The three known echoing solutions have non-monotone central blueshift.** An independent method gives the same minima: −1.041, −1.222, and −1.25 to −1.29. The order needs values ≥ 0. A fourth-order evolution of smooth data shows the same decrease of K_c.

1.3 **LIMITS Theorems 1 to 4 are CORRECT.** Rough self-similar limits do not occur for smooth data, in the precise sense of 4.3. Smooth self-similar limits are trapped. One domain restriction is missing (v_* < R, 2.4).

1.4 **Hypothesis (H2) of LIMITS is not needed. It always holds.** The author calls it open. It follows from the universal lower bound for 1−μ in arXiv:2612.33501, Proposition 3.3, already recorded in our notes. I rederived it (4.2). So the row "(H2) fails" of LIMITS Section 11 is empty.

1.5 **The threshold s_R(h) is continuous under (X) and (E_c) alone** (3.3). So SHARP2 1.6 is WRONG as interpreted: continuity of the threshold and absence of a naked interval are different questions. The OPEN item in SHARP2 7.4 also closes.

1.6 **SHARP2 Theorem 7 cites the wrong extension theorem.** It needs the last-ray form (arXiv:2612.33501), not the form (X) of SHARP2 2.2. CORRECT AFTER REPAIR.

1.7 **ROUTE_TRAP Theorem A is CORRECT.** The test on the periodic cone of echoing solution 2, at two resolutions, confirms the threshold exponent 1.95 from both sides.

1.8 **Plain meaning.** The new links of the chain are sound under their stated hypotheses. They remove self-similar limits. They do not prove censorship: the order (E_c) is not proved, and nobody can show that every smooth naked point approaches a self-similar or echoing solution.

## 2. SHARP2 Theorem 1

2.1 **Verdict by step.**

| item | verdict | remark |
|---|---|---|
| Lemma 1, strict decrease and right continuity | CORRECT | If (E_c) is given only as the differential inequality, use the repair of REVIEW_FOUR.md 7.2 |
| Step 1, choice of η₀, τ₀, c, n, g | CORRECT | n must also satisfy η₀ρⁿ < v_*(s). The index is countable |
| Step 2, contradiction | CORRECT | y = V − ρ^mη₀, V′ − y = ρ^m(η₀−τ̂) > 0. The difference is ≥ 4c − c − c = 2c |
| Step 3, countability | CORRECT | Labels in one class are separated by τ₀ρⁿ, and v_* is injective |
| 3.4 (families with d parameters) | CORRECT | On labels only |
| 3.5, formula (3.4) | CORRECT | – |

- 2.1.1 *Why countable.* One class has finitely many labels in [0,R]. There are countably many classes, because rational numbers and a countable dense subset of C(I) are used. Separability is used only there, and correctly.
- 2.1.2 *Use of (E_c).* The rate is used only in Lemma 1. Step 2 uses only K_c(y;s) ≤ K_c(y;s′). Only arrival enters.
- 2.1.3 *Regularity of k.* C¹ is not needed. A continuous profile that is not nonincreasing is sufficient: take η₀ at the first maximum of k on an interval with k(η₁) < k(η₂).
- 2.1.4 *Monotone cases.* If k is nonincreasing, no pair (η₀,τ₀) satisfies (3.2). So self-similar interiors, k = β log(1/η), and the interior of a black hole, β = ½, are not covered. This is necessary, because ordinary collapse gives open sets of amplitudes.

2.2 **The hidden part of the hypothesis.** "Asymptotic" means: K_c(v_*(s)−η;s) − k(η) → 0, uniformly on (0,η₀ρⁿ], along the center only, with η measured in the initial label.
- 2.2.1 Convergence of the rescaled solution on each cone is **not** sufficient. K_c is a time integral. The errors of the rate and of the phase must have convergent sums. Exponential convergence (a hyperbolic limit solution) is sufficient.
- 2.2.2 All summaries must say "asymptotic with convergent additive constant and phase".
- 2.2.3 *What survives without it* [FORMAL, short argument]. Suppose that the error of the constant and of the phase per period only tends to 0. Then the number of histories up to level M, with accuracy c, is e^{o(M)}. Step 2 applies inside one class. So the labels v_*(E) are a countable union of sets, and their Hausdorff dimension is 0. This excludes an interval on which v_* is continuous. It does not give countability of amplitudes.

2.3 **Numerical property** (`diagk.py`). I integrate rays backward from the center to the cone and take the label there. I compute K_c from the center only, e^{−K_c} = e^{−T}G(T,0)·dT/dp. The integral of K along a ray, which the author uses, does not enter. S = −ηk′(η).

| solution | S: min, mean, max | share with S < 0 | largest decrease of K_c | author: min, decrease |
|---|---|---|---|---|
| 1 | −1.041, 0.629, 2.247 | 0.354 | **0.244** | −1.041, 0.18 |
| 2 (48 and 64 harmonics) | −1.222, 1.950, 4.608 | 0.197 | 0.196 | −1.221, 0.20 |
| 3 (32 harmonics) | −1.247, 3.304, 7.461 | 0.113 | 0.122 | −1.271, 0.12 |
| 3 (40 harmonics) | −1.289, 3.304, 7.475 | 0.113 | 0.123 | – |

- 2.3.1 400 and 800 rays agree to 3e−4. For solution 3 the uncertainty is 3 %, from the background.
- 2.3.2 **Error in SHARP2 4.2:** the decrease for solution 1 is 0.244 and not 0.18. The author's stored data also give 0.244.
- 2.3.3 *Smooth data* (`evol.py`, code `refcode/ref.py`, 801 and 1601 rays, 1e−13 below threshold). The minimum of S per unit of −log(V−y) is −0.75 to −0.95 in the resolved range. The largest decrease of K_c is 0.235 and 0.237. So this does not depend on the defect of `review_scan/dn.py`.
- 2.3.4 *Overclaim.* SHARP2 1.2 says "black hole case PROVED". Only the exact homogeneous solution is proved. That a general first singular point in a black hole approaches it is numerical.

2.4 **Hypothesis (L) is false as written, in a harmless way.** The data space is C^k([0,R]). If v_*(s) = R exactly, there is no exterior, so s is in N also for ordinary collapse, with a monotone profile (ANALYTIC.md 7.1).
- Repair: require (L) only for v_*(s) < R. v_* is injective, so at most one amplitude per line is lost. Theorem 2, 7.3, and the measure statements stay correct.
- The same repair is needed in LIMITS Theorems 3 to 5 and 4.6. "Trapped, so in B" needs v_* < R.

## 3. SHARP2: consequences

3.1 **Verdicts.**

| item | verdict |
|---|---|
| Theorem 2: N on a line closed and countable; trapped above except a closed countable set | CORRECT AFTER REPAIR (2.4) |
| Theorem 3, 5.4 | CORRECT |
| Theorem 4, transversality | CORRECT. (H2) of SHARP2 is a strong hypothesis. It is not proved for any solution |
| Theorem 5 (i), (ii) | CORRECT. It needs concavity in s at interior labels, up to the first trapped sphere |
| 6.2, tangent bound below exponent 1 | CORRECT |
| 6.3, exponent 0.144 | CORRECT (3.4) |
| Theorem 6 | CORRECT, but (ii) never occurs under (X), (E_c) (3.3) |
| 1.6, "the same question" | **WRONG** (3.3) |
| 7.3, N nowhere dense | CORRECT AFTER REPAIR (2.4) |
| 7.4 | CORRECT; its OPEN item closes (3.3.3) |
| 8.2, counterexample for Gaussian measure | CORRECT |
| Theorem 8 | CORRECT, if E lies in a Borel set with the same property; measurability is not discussed |
| 8.5, 8.6 | CORRECT in the parts marked PROVED |
| Theorem 9 and the remark for m ≥ 2 | CORRECT |
| Theorem 7 | CORRECT AFTER REPAIR (3.5) |
| Section 12, repairs of SHARP Theorems 3 to 5 | CORRECT. Theorem 3 for Gaussian measures stays conditional on (S) |

3.2 **Counterexample 8.2.** The set {lim n⁻¹Σξ_i² = 1} has full measure by the law of large numbers. On a ray the limit scales with s². So each ray has at most one point. A compact subset of positive measure exists, its radial function is continuous, and it extends. So countable on lines through 0, together with a continuous threshold, does not give Gaussian measure zero.

3.3 **Continuity of the threshold [PROVED under (X), (E_c)].**
- 3.3.1 *Statement.* s_R is continuous at every h that is not constant. (L) is not needed. The argument is in AUDIT_ASTRA.md 2.5. I checked it.
- 3.3.2 *Proof.* Lower semicontinuity: D is open. For the upper side, let s_R(h_j) > t > s > s_R(h) for infinitely many j. By (E_c) on the line of h_j, 1 − e^{−K_c(y;sh_j)} ≤ s²/t² for all y ≤ R. Let j → ∞ for fixed y < v_*(sh). So K_c(·;sh) is bounded up to v_*(sh) ≤ R. This contradicts (X). ∎
- 3.3.3 *The OPEN item of 7.4.* s_{R′}(h) is monotone in R′. It is continuous in R′, because v_* is strictly decreasing. It is continuous in h by 3.3.2. A function that is monotone in one variable and separately continuous is jointly continuous. So (h,R′) ↦ s_{R′}(h) is continuous.
- 3.3.4 *Consequence.* A naked interval above the threshold does not cause a jump. The example (5.1) of ANALYTIC.md has a continuous threshold and an interval. So continuity gives **no** information on intervals. Item 13.11 of SHARP2 needs only 13.1 and 13.2.

3.4 **Exponent 0.144** (`slope.py`, ref.py). The slope of K over the first half echo on the critical ray is 0.150 (pulse) and 0.144 to 0.148 (pair, 1601 rays), and over the second one 0.151 to 0.158. The theory is 0.386/2.674 = 0.144. Later half echoes give more (up to 0.18), because the critical ray is known only to about 1e−3. So 0.144 is supported to about 5 %, and 0.374 is excluded.

3.5 **Theorem 7 and Christodoulou 1999** [local copy read: pp. 183–197, Theorem 3.1, Section 4].
- 3.5.1 The description is accurate: two parameters, f₁ with a jump, f₂ absolutely continuous, g = e^{−γ/4} at s = e^{−t−5γ}, disjoint families. The base datum may be smooth. So the smooth naked data are in his space if they are integrable and of bounded variation.
- 3.5.2 **Repair.** His theorems need γ unbounded on the past cone C. The form (X) of SHARP2 2.2 gives only sup K_c = ∞ on the triangle. The needed statement is the last-ray theorem, arXiv:2612.33501.
- 3.5.3 "Open in BV plus density" is invalid, as the author says. Openness in L² is correct: r ≥ r(y₁,V) > 0 on the relevant region, and the constraint contains only ∫(∂_vφ)².
- 3.5.4 *Hölder exponent.* The function f₂ is not exactly a power if a varies on C. Claim every exponent **below** ⟨a⟩/(8(1+5⟨a⟩)), with f₂ equal to that power.
- 3.5.5 *Stronger form, from ROUTE_TRAP Theorem A.* For an echoing limit, take the perturbation v₊^α, α < e = ⟨a⟩/(1−⟨a⟩), and then the L² step. This gives smooth trapped data that tend to h₀ in C^{0,α′} of θ for every α′ < e if e ≤ 1, and in the corresponding C^{j,β} for larger e. For solution 2 this is C^{1,β}, β < 0.95. PROVED given its hypotheses.

3.6 **The two extension theorems** [arXiv pages opened: abstracts and theorem statements; proofs not read].

| number | assumes | gives |
|---|---|---|
| 2610.20469, Theorem B (real field) | C¹ data; no trapped spheres; exponent bounded on the **whole triangle** | C¹ extension |
| 2612.33501, Theorem 1.1 | absolutely continuous data; no trapped spheres; exponent bounded on the **last cone** only | absolutely continuous extension |

- SHARP2 2.3 is CORRECT. The second theorem does not state C¹ persistence. For C¹ data both must be combined. Our notes say how: the second paper bounds the exponent on the triangle, and then the first applies.

3.7 **Race test.** Two lines with ref.py, 1601 rays, V−y from 0.40 to 0.006 (pulse) and to 0.026 (pair): ρ_t = 0.071 to 0.158 on all 12 cones. The author has 0.075 to 0.189. CORRECT on these two lines. With 801 rays the last cones are not resolved. The other 13 lines are UNCHECKED.

## 4. LIMITS

4.1 **Verdicts.**

| item | verdict |
|---|---|
| (2.1) to (2.4), 2.4, (3.1) and the structure of F_m | CORRECT, rederived |
| Criterion 2.2 | CORRECT quotation (Theorem*, pp. 192–193). The 1991 original is UNVERIFIED |
| Lemmas 1 and 2 | CORRECT |
| Theorem 1, interior collar | CORRECT |
| Theorem 2, exterior collar | CORRECT |
| Theorem 3, constant cone data | CORRECT, for v_* < R |
| Theorem 4, self-similar limits | CORRECT, for v_* < R |
| Theorem 5, one sequence of scales | CORRECT; (H2) can be deleted (4.2), (H3) not |
| 4.6, amplitudes in B | CORRECT AFTER REPAIR (2.4 and 4.3.4) |
| 4.8, echoing cone data | CORRECT (short check) |
| 5.1, 5.2, exit time | CORRECT |
| 6.1.4, 6.2, 6.3, 6.5 | CORRECT as stated |
| 6.4, rigidity statement probably false | argument plausible; FORMAL is the correct label (4.6) |
| Theorem 6, weak singularities | CORRECT (4.5) |
| Theorem 7, flat perturbations | CORRECT |
| 1.10 and Section 11, "(H2) fails: OPEN" | **WRONG**, the case does not occur (4.2) |
| Section 8 | 8.1 and 8.3 CORRECT; 8.2 UNCHECKED |

4.2 **(H2) holds for every first singular point [PROVED here; the statement is 2612.33501, Proposition 3.3].** There is a universal g > 0 with 1−μ ≥ g at all points v ≤ V, u before O. So a_C ≤ 1/g − 1.
*Proof.* Write N = 1−μ and ν = −∂_ur. Fix P = (u₀,v₂), v₂ ≤ V, of radius R. Let v₁ < v₂ be the ray with r(u₀,v₁) = (1−δ)R. It arrives at a regular center.
- 4.2.1 ν and ν/N increase with v. So r₂−r₁ decreases in u. Hence r₂ reaches (1−δ/2)R at some u₁ before ray v₁ arrives. On [u₀,u₁], δR/2 ≤ r₂−r₁ ≤ δR and r₁ ≥ (1−3δ/2)R.
- 4.2.2 ∂_v(rν) = r_vν/N. Integrate from v₁ to v₂: ν₁/N₁ ≤ (2/δ)ν₂.
- 4.2.3 ∂_v(r∂_uφ) = ν∂_vφ, and ∫Nθ²dr ≤ R on the cone. So (r∂_uφ)₂² ≤ 2(r∂_uφ)₁² + Cδν₂²/N₂. Also (r∂_uφ)₁² = 2P₁ν₁/N₁ with P₁ = −∂_um₁, and ∫P₁du ≤ R/2.
- 4.2.4 On ray v₂, ∂_uN = (ν/r)(Nζ² − 1 + N). By 4.2.2 and 4.2.3, ∂_uN₂ ≤ A(u)N₂ − (1−Cδ)ν₂/r₂, with ∫A du ≤ C/δ. Take Cδ ≤ ½. N₂(u₁) ≥ 0. Integrate back to u₀: N₂(P) ≥ ½e^{−C/δ}log(1/(1−δ/2)). ∎
- 4.2.5 So the only hypothesis of the collar theorem is **(H3)**. This is a real restriction. No universal c exists, since ⟨a⟩ grows along the known echoing solutions. (H3) does not hide the conclusion: in Theorems 3, 4, and 6 it is derived from the convergence hypothesis or from weakness. Only Theorem 5 and Proposition 6.1.4 assume it.

4.3 **Precise content of "self-similar limits of smooth data are smooth".**
- 4.3.1 *Convergence assumed.* μ(t,σ) → μ_K(σ) for almost every σ in some (−d*,0), for the **full** limit t → ∞, with a fixed K in (0,1). This is a weak assumption. Nothing is assumed near the center or on φ.
- 4.3.2 *What is excluded.* The k-family with K < 1/3, and all rough interiors with K > 1/3, as such limits.
- 4.3.3 *What is not excluded.* (i) A rough limit along a sequence of scales without (H3) at all late times. (ii) A slow drift of a_C without a limit. (iii) Long but finite approach to a rough interior, for a time of at most (1/(1−K)+ε)log(1/w)+C. So "rough limits do not occur" must always carry the words "as full limits near the cone".
- 4.3.4 *Two notions of limit.* SHARP2 uses convergence of K_c along the center. LIMITS uses convergence of μ near the cone. Neither implies the other. The combined statement LIMITS 11.1 must assume, for each naked datum with v_* < R, **one** of: (4.1) with 0 < K < 1, or SHARP2 3.1 with a non-monotone profile.

4.4 **The proof steps that the author asks to check.**
- 4.4.1 *Late bounds do not depend on the data.* Correct. The collar width depends on m, A, c, C₀, and the constants of the criterion. It does not depend on U_m, because a−a_C is controlled by ∫θ² ≤ Cℓlog(1/ℓ). The data enter only through M₀e^{−ν(t−t₀)}. A bound in C^m passes to weak limits.
- 4.4.2 *3.3.3.* The power is (m−1)/m, because each monomial has at most m−1 derivatives in total. The factor 1+abs(ζ_C) is integrable on windows by (2.4). The integral inequality closes, because G is sublinear.
- 4.4.3 *3.4.2.* The Taylor coefficients of R up to order m−1 use only jets up to that order, since 1−Ŵ = O(σ). They vanish. Correct.
- 4.4.4 *4.3, Steps 4 and 5.* A bounded solution on ℝ of θ_j′ = ((j+1)K−j)θ_j + F_j is constant if the coefficient is not zero. If it is zero, boundedness needs F_j = 0, which COUNTING.md 4.1 excludes. In Step 5 the weight p = m−2 > κ gives decay, and the bound is uniform on ℝ. So θ_∞ = θ_K. Correct.
- 4.4.5 *Exterior.* The separate proof is necessary, and it is complete. It does not assume absence of trapped spheres outside C.
- 4.4.6 *Input 4.2.* I integrated the smooth exterior for nine values of K (`sskc.py`). All are trapped, with s* = 0.0427, 0.0711, 0.0844, 0.08495, 0.0782 at K = 0.1, 0.2, 0.3, 1/3, 0.4, equal to LIMITS 8.3 (0.0785 to 0.0787 there at K = 0.4). For K < 1/3 this input enters Theorem 3 only.
- 4.4.7 *Constant cone data alone suffice* (Theorem 3): correct, with a_C → K in (0,1) and the mean of ζ_C tending to ∓√K. The second condition is necessary for this proof.
- 4.4.8 *Consistency.* Theorem 5 uses SS_EXTERIOR.md 4.2 with order m−1 > κ. This is inside the scope that REVIEW_THREE.md 5.4 and 5.5 accept. There is no conflict: rough exteriors of order ≤ κ stay open there, and Theorem 2 excludes them for smooth data.

4.5 **Theorem 6.** The estimate TV → 0 as ε → 0 is correct, because B_* and d are universal.
- 4.5.1 Input 7.2 is quoted correctly [Luk–Oh, Theorem 5.12, read]: λ = ½ on the first cone and small total variation of ∂_v(rφ) give completeness, 1/3 ≤ λ ≤ 1/2, and 1−μ ≥ 2/3. The proof of the 1993 theorem was not read.
- 4.5.2 With λ ≥ 1/3 the exponent is bounded on the whole triangle. So the **first** extension theorem (2610.20469) is sufficient. Since μ ≤ 1/3 < 3/8, the older criterion of An, Chen, and Singh may also be sufficient [its abstract description only, UNVERIFIED].
- 4.5.3 ε_* is not explicit. The theorem says nothing about solutions of moderate size.

4.6 **Rigidity (6.4).** The argument is a limit of data that approach solution 2 and leave to solution 1. It needs the unstable manifold and a bounded transit time. It is plausible and not proved. The one-line statement in 6.3, that no strictly monotone scale-invariant quantity exists on a class with an echoing solution, is correct.

4.7 **Theorem 7.** All steps hold with q = 1, p = 5: the record condition gives σ ≤ Cσ_n at all earlier times; Δlog λ = O(t^{1+2q−p}); the change of w is O(t^{2+q−p})A_n. The bound on a_C in (A1) is automatic by 4.2. No solution with (A4) is known. So it is not a link of the chain at present.

4.8 **Numerics 8.1.** The slopes 1.254 and 1.35 (1.18 without the last width) are reproduced from the table. For K = 0.1 the deviation comes only from the changing exit label. The slope of r_C against the **exit label** is 1.099 (prediction 1.111), and for K = 0.2 it is 1.243 (1.250). So the disagreement for K = 0.1 is explained. As the author says, this tests domain of dependence and not the upper bound 5.1.

## 5. ROUTE_TRAP Theorem A

5.1 **CORRECT.** Step 1: the criterion with S₁ on the cone gives ∫θ₁² ≤ Cσlog(1/σ); the bound of a₁ needs μ ≤ const < 1 on N, which (A1), or 4.2, gives. Step 3: by (A2) all time integrals are bounded by their last value, and the term σlog(1/σ)·sup ℓ is absorbed. Step 5: 2/(2α+1) < s < 1/α is a nonempty interval for each α > 0. Existence up to t_n uses the standard fact that the solution continues while r > 0 and no sphere is marginal. The text should say this.
- For smooth backgrounds (A3) follows from LIMITS Theorem 2 if (H3) holds.
- 4.2.1, 4.2.3, and the classes in 4.3 are CORRECT. 4.4 and all statements without symmetry are UNCHECKED.

5.2 **Test on the periodic cone of echoing solution 2** (`grow.py`). The background is the smooth naked exterior from `second/exterior.py`, as Chebyshev and Fourier series. I evolve the difference of two solutions with exact difference formulas, on 0 < σ ≤ 0.35. e = 1.950. "Trapped" = a exceeds 200.

| α | rate expected | rate, 2000 and 4000 rays | trapped at t, sign + | trapped at t, sign − |
|---|---|---|---|---|
| 1.0 | 0.3220 | too short to measure | 6.14, 6.15 | 8.33, 8.33 |
| 1.5 | 0.1525 | 0.1526, 0.1525 | 20.96, 20.96 | 17.84, 17.85 |
| 1.8 | 0.0508 | 0.0509, 0.0508 | 60.35, 60.35 | 56.78, 56.81 |
| 2.1 | −0.0509 | −0.0508, −0.0509 | none up to 60 | none up to 60 |
| 2.5 | −0.1865 | −0.1864, −0.1864 | none up to 60 | none up to 60 |

- So the proposed check of ROUTE_TRAP 6.4 is done, with the expected result. The background is not trapped on its own.

## 6. What is safe to place in the chain

6.1 **Statements and exact inputs.**

| statement | external inputs |
|---|---|
| 1−μ ≥ g on the past triangle | none (proof in 4.2) |
| Collar bounds, given (H3) | criterion of 1991 |
| Full self-similar limits near the cone, 0 < K < 1: smooth at the cone, and trapped (v_* < R) | criterion of 1991; exterior classification (Christodoulou 1994; SS_EXTERIOR.md); COUNTING.md 4.1; k_selfsimilar/SECOND_READ.md 3.3 |
| Weak singular points do not occur | criterion of 1991; small-variation theorem of 1993; 2610.20469 |
| Strict decrease and right continuity of v_*; continuity of the threshold in C^k, k ≥ 1 | 2610.20469; **(E_c), unproved** |
| Countability on lines for non-monotone echoing profiles with convergent constant and phase | the same |
| N closed, nowhere dense, countable on lines | the same, and **(L), unproved**, for v_* < R |
| Smooth naked data are BV limits of smooth trapped data | 1999 theorem; criterion of 1991; 2612.33501 (last ray) |
| Trapping by v₊^α, α < e | criterion of 1991; (A2), (A3) for the background |

6.2 **Not safe.** Any statement on Gaussian measure zero or prevalence without (S). "The threshold is continuous, so there is no interval." "Rough limits never occur" without the words of 4.3. Applying Theorem 1 to a solution that is only known to approach an echoing one on each cone. The non-monotone property for unknown echoing solutions.

6.3 **Overclaims.**
- SHARP2 1.2 (black hole case) and 1.6; the value 0.18 in 4.2; 13.11 lists an unnecessary hypothesis.
- SHARP2 10.2: "his theorem and (X)" with the wrong form of (X); the end point value of the Hölder exponent.
- LIMITS 1.2 and 1.11, "do not occur": true for full limits only. The table entry in Section 11 says this; the summary does not.
- LIMITS 1.10, 3.5, 11, and 12 on (H2).
- LIMITS 4.6: two notions of limit are combined as if they were one.

6.4 **Weakest point.** The chain needs (E_c) and the statement that every smooth naked point has a limit of one of the two types. Neither has a proof. The second one is the weakest: for a singular point without a limit, only (3.4) and the dimension bound apply. Among the parts that I call correct, the largest dependence is on the 1991 criterion, used at all scales and on all cones, and quoted from the 1999 paper only.

## 7. Not reached

- 7.1 LIMITS 8.2 (`leave.py`): no repetition. Its own grids disagree for several entries.
- 7.2 SHARP2 4.2 last column, 6.7, and Section 11: only the logs were compared with the tables.
- 7.3 The proofs of the two extension preprints, of the 1993 theorem, and of the 1991 criterion.
- 7.4 ROUTE_TRAP Sections 2, 3, 4.4 to 4.6, and 5.
- 7.5 No new search for a violation of (E_c).
- 7.6 The solutions 2 and 3 are taken from stored files. Their existence is numerical.

## 8. Files (`review_six/`, run inside after `. ./env.sh` with `$PY`)

diagk.py (2.3), evol.py (2.3.3, 3.7), slope.py (3.4), sskc.py (4.4.6), grow.py (5.2; arguments 2000 .01 gives grow_a.log, 4000 .005 gives grow_c.log). Exponent fits printed in the evol logs use a single fit over an incomplete number of half echoes and are not used; slope.py replaces them. The code `refcode/ref.py` was used while its author's report was not yet available.
