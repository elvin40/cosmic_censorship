# The sharp transition from order along amplitude lines only (2026-12-30)

> **Lean note (2026-12-30, LEAN_COUNTABLE.md).** Theorem 1 is proved in Lean (lean/Countable/Echoing.lean, no sorry) after one repair: the ordering hypothesis gives K_c(y;s) ≤ K_c(y;s′) only where K_c(y;s) ≥ 0; in Theorem 1 a larger n repairs it. Lemma 1 OVERCLAIMS: right continuity of v_* does not follow from the extension theorem and the ordering alone (counterexample proved in Lean); it needs a stability input (rays still arrive for nearby amplitudes). Theorem 1 does not use Lemma 1; Theorem 3 does. Not needed: v_* ≤ R, C¹ profiles, separability of C(I). Needed: the same (ρ, β) for the two amplitudes compared.

> **Referee note (2026-12-30, REVIEW_SIX.md).** Theorem 1 correct; 'asymptotic' must include convergence of the additive constant and phase of K_c. Section 1.6 is WRONG (the threshold is continuous under (X) and (E_c) alone, so continuity gives nothing on naked intervals; 7.4 closes). Theorem 7 needs the last-cone extension theorem (arXiv:2612.33501), exponent only below the stated value. Hypothesis (L) must exclude v_* = R. Table value for solution 1 decrease: 0.244, not 0.18.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, Bondi form, smooth data. Notation of SHARP.md and ANALYTIC.md. One author, no second reader. Scripts and logs: `sharp2/`.
Labels: PROVED, PROVED UNDER ASSUMPTIONS, FORMAL (argument with a gap), NUMERICAL (double precision, not certified), OPEN, REFUTED, CITED (statement read, proof not checked).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem 1.** On each line s·h through 0, the amplitudes whose first singular point is asymptotic to an echoing solution with *non-monotone central blueshift* form a **countable** set. No convexity, no concavity, no count of growing modes, and no exterior information is used. | PROVED UNDER (X), (E) at arrival |
| 1.2 | **The three known echoing solutions have non-monotone central blueshift**, with a large margin. All self-similar solutions tested, and the first central singularity inside a black hole, have monotone blueshift. So the theorem does not apply to them, as it must. | NUMERICAL (Section 4); black hole case PROVED |
| 1.3 | If every naked datum is of the type in 1.1, then on each line N is closed and countable. All amplitudes just above a naked one are trapped, except a closed countable set. N is nowhere dense in the data space, and the threshold is a continuous function of h (C^k topology). | PROVED UNDER ASSUMPTIONS (Theorems 2, 6) |
| 1.4 | If the approach to the echoing solution is locally uniform, the naked amplitudes of this type are isolated. | PROVED UNDER ASSUMPTIONS (Theorem 3) |
| 1.5 | (E) implies transversality: the amplitude direction is never tangent to a C¹ stable set of any codimension. This replaces the convexity in SHARP.md Theorems 4 and 5. | PROVED UNDER ASSUMPTIONS (Theorem 4) |
| 1.6 | A discontinuity of the threshold at h₀ is equivalent, on that line, to an interval of naked data above the threshold. So "no dense spikes" and "no interval at the threshold" are the same question. | one direction PROVED UNDER star shape (7.2) |
| 1.7 | Every naked amplitude, also beyond the first one, is the end of dispersal of a smaller domain. So star shape does give information on the further walls. | PROVED UNDER (X), (E) (7.4) |
| 1.8 | **Smooth form of Christodoulou 1999:** every smooth naked datum is a limit, in the BV norm, of smooth data that agree with it up to the past cone and form trapped spheres. This does not hold in C¹ by this argument. | PROVED, given the 1999 theorem and (X) (Theorem 7) |
| 1.9 | Countable sets on all lines through 0 do **not** imply measure zero for Gaussian measures. | PROVED (8.2) |
| 1.10 | Race test above naked amplitudes, 14 of 15 lines at two resolutions: the trapped sphere always comes first, at 2 % to 55 % of the available interval. Smoothed weak self-similar data return to the known threshold behavior, and show no interval. | NUMERICAL (Sections 6, 10) |

1.11 **Plain meaning.** If the amplitude s grows, each ray reaches the center with more blueshift. If two nearby amplitudes were both naked with the same limit pattern, the second pattern would be a shifted copy of the first. For an echoing pattern the blueshift goes up and down along the center. So a shifted copy has less blueshift at some rays. This contradicts the order. So only countably many amplitudes are possible.

1.12 **What stays open.** (i) A proof of (E). (ii) A proof that every smooth naked singularity approaches an echoing solution. (iii) Non-monotone blueshift for echoing solutions that are not known yet. Without (ii) this is not a proof of censorship.

## 2. Definitions, assumptions, and a correction of the record

2.1 **Definitions.** Cone label y, ray label v, F(y,v;s) = ∂_v r = e^{−K(y,v;s)}. K_c(y;s) = K(y,y;s) is the blueshift of ray y at its arrival at the center. v_*(s) = first label whose ray does not arrive at a regular center. X = C^k([0,R]), k ≥ 1. D (dispersal), B (trapped), and N (the rest) as in SHARP.md 2.2. N is closed; D and B are open. s_R(h) = end of dispersal on the line s·h.

2.2 **Assumptions.**
- **(X)** If sup_{y<V}K_c(y;s) < ∞ with V = v_*(s), the solution extends beyond V. This is a contradiction, so the supremum is ∞. [CITED]
- **(E_c)** For fixed y, (1 − e^{−K_c(y;s)})/s² is nondecreasing in s on {s : v_*(s) > y}. This is (E) **at arrival only**. Every theorem in Sections 3, 5, and 7 uses only this.
- **(E)**, **(A)**: the same at all labels (y,v), and F concave in s on lines through 0. Used only in Section 6.
- ORDER_PROOF.md (same day, another author) states a stronger inequality (F), which would imply the order and the strict monotonicity of v_*. That is all that Lemma 1 and Theorem 1 use. I read only its results section.
- None of (E_c), (E), (A) is proved. Evidence: 2002 runs (RATIO.md 5.4), 124 lines at arrival (REDSHIFT.md 3.3).
- Convexity in general directions is not used. Where a statement needs more, I say so (assumption (S) in 8.4).

2.3 **The two preprints.** I opened both abstract pages. Both numbers are correct. They are two different theorems by the same authors (An, Chen, and He).

| number | date | statement |
|---|---|---|
| arXiv:2610.20469 | 14 October 2026 | extension if the blueshift exponent is bounded **uniformly on the whole triangle**; proves a uniform bound on the derivative of ∂_v(rφ)/∂_v r. C¹ data according to our notes |
| arXiv:2612.33501 | 20 December 2026 | extension for **absolutely continuous** data if the exponent is finite **on the last incoming cone only** |

- *Correction.* SHARP.md 2.3 uses the second one (last ray). REDSHIFT.md, PAIRING.md, and ATOMS.md 5.6 use the first one, and that is correct for their statements. **The form (X) of 2.2 needs only the first one**, because K(y,v) ≤ K_c(v), so sup_{y<V}K_c(y) is the supremum over the triangle.
- Both are preprints. The abstracts mention an independent result by Cicortas and collaborators for the uncharged field.

2.4 **Lemma 1 [PROVED UNDER (X), (E_c)].** v_* is strictly decreasing where it is finite, and right continuous.
- *Proof.* Let s₁ < s₂ and V = v_*(s₁) ≤ v_*(s₂). For y < V, 1 − e^{−K_c(y;s₁)} ≤ (s₁/s₂)² < 1. So K_c(·;s₁) is bounded on [0,V). This contradicts (X). Right continuity: rays v ≤ y < v_*(s₀) also arrive for s near s₀. ∎

## 3. The main theorem

3.1 **Echoing profiles.** Fix a ratio ρ in (0,1) and β > 0. A profile is a C¹ function k(η), η > 0, with
 (3.1) k(ρη) = k(η) + β·log(1/ρ).
 It describes K_c at distance η = V − y before the singular ray. For an echoing solution with half period H and cone mean ⟨a⟩: β = ⟨a⟩/(1−⟨a⟩) and ρ = e^{−(1−⟨a⟩)H}. K does not change under φ → −φ, so half a period is sufficient.
- k is **monotone** if k′ ≤ 0, that is, K_c increases toward the singular ray. It is **non-monotone** if k′(η₀) > 0 for some η₀. Then this holds at all scales ρ^mη₀.
- s is **asymptotic to k** if K_c(V−η;s) − k(η) → 0 as η → 0, V = v_*(s). A change of the length scale or of the additive constant gives another profile with the same ρ and β. So this includes all phases, scales, and normalizations of one echoing solution.

3.2 **Theorem 1 [PROVED UNDER (X), (E_c)].** Let h₀ be in X. Fix ρ and β. The set E of all s with v_*(s) ≤ R that are asymptotic to a non-monotone profile with these ρ, β is countable. So the same holds for countably many pairs (ρ,β).
- *Proof.* **Step 1, data of s.** Let k_s be the profile of s. It has k_s′ > 0 on some interval. So there are rational numbers η₀ > τ₀ > 0 and c > 0 with
 (3.2) k_s(η₀−τ) ≤ k_s(η₀) − 4c for all τ in [ρτ₀, τ₀].
 There is n with
 (3.3) |K_c(v_*(s)−η;s) − k_s(η)| ≤ c/2 for 0 < η ≤ η₀ρⁿ.
 Let I = [η₀−τ₀, η₀]. Choose g from a countable dense subset of C(I) with |k_s − g| ≤ c/2 on I. So E is a countable union of sets E_j, with (η₀,τ₀,c,n,g) fixed on each E_j.
 **Step 2, two points of E_j.** Let s < s′ be in E_j. Put V = v_*(s), V′ = v_*(s′). By Lemma 1, τ := V − V′ > 0. Suppose τ ≤ τ₀ρⁿ. Choose m ≥ n with ρ^{m+1}τ₀ < τ ≤ ρ^mτ₀, and put τ̂ = τρ^{−m}, which is in [ρτ₀,τ₀]. Let y = V − ρ^mη₀. (For m = n small one can enlarge n so that y > 0.) Then V′ − y = ρ^m(η₀−τ̂) > 0. So ray y arrives for both amplitudes, and (E_c) gives K_c(y;s) ≤ K_c(y;s′).
 With T = mβ·log(1/ρ), (3.1) to (3.3) give
 K_c(y;s) ≥ k_s(η₀) + T − c/2,
 K_c(y;s′) ≤ k_{s′}(η₀−τ̂) + T + c/2 ≤ k_{s′}(η₀) − 4c + T + c/2.
 Also |k_s(η₀) − k_{s′}(η₀)| ≤ c. So K_c(y;s) − K_c(y;s′) ≥ 4c − 2c = 2c > 0. This is a contradiction.
 **Step 3.** So two different labels v_*(s), s in E_j, have distance above τ₀ρⁿ. They are in [0,R], so there are finitely many. v_* is injective by Lemma 1. So E_j is finite. ∎

3.3 **Remarks.**
- 3.3.1 *Nakedness is not used.* The theorem counts all first singular points of this type.
- 3.3.2 *Consistency test.* The first singular point inside a black hole occurs for an open set of amplitudes. So its profile must be monotone, or (E_c) is false. It is k = ½·log(1/η) + const, monotone.
- 3.3.3 *Why the count of modes does not enter.* The shift by τ is the direction of time translation. Convergence to the profile at both amplitudes forces the amplitude change to act as a shift at each scale η with τ/η fixed. The order of K excludes this shift.
- 3.3.4 *Relation to SHARP.md 3.4.4 and 6.3.3.* The remaining case there was weak blueshift with an amplitude direction that acts like a translation. For echoing limits this case is now excluded, up to countable sets.
- 3.3.5 *The function (5.1) of ANALYTIC.md* has K_c = −log(1−(y/V)²), which is monotone. So there is no conflict with that counterexample.

3.4 **Continuous families of periods [PROVED UNDER THE SAME].** Suppose that the profiles form a family with d real parameters (ρ, β, phase, constant, …) and Lipschitz dependence. Then the labels v_*(E) are a countable union of sets of box dimension 0.
- *Proof.* After M periods, a parameter error δ gives a profile error at most C·M·δ. So at most C·M^d classes give closeness c at **all** levels m ≤ M. Inside one class, Step 2 excludes distances in (τ₀ρ^{M+1}, τ₀ρⁿ]. So C′M^d intervals of length τ₀ρ^M cover the labels of a set E_j. ∎
- This is a statement on labels. For amplitudes it excludes an interval on which v_* is continuous. It does not exclude a set of positive measure on which v_* has derivative 0.

3.5 **No limit solution assumed [PROVED UNDER (E_c)].** Let J = v_*(I) for an interval I of amplitudes on which v_* is finite, continuous, and strictly decreasing. Put G(η;V) = K_c(V−η;s(V)). For 0 < τ < η:
 (3.4) G(η;V) ≤ G(η−τ;V−τ), so ∫_J G(η−τ;V)dV ≥ ∫_J G(η;V)dV − 2τ·sup G.
- So on an interval of naked data the **average over V** of the blueshift must be monotone in η, up to 2τ·sup G/|J|. Each single profile need not be. For echoing profiles this is possible only if the phase changes by order one when V changes by η, at every scale η. Convergence to a profile excludes this. This is the exact gap for naked singularities that approach no limit solution.

## 4. Which solutions have non-monotone blueshift

4.1 **Method.** S(p,q) = |p|(∂_p+∂_q)K* on the exact limit solution, with p = y − V and q = v − V ≤ 0. At p = q this is −ηk′(η). Order needs S ≥ 0. On an echoing solution with t = −log r_C, x = r/r_C, G = g/ḡ_C, B = ḡ/ḡ_C, a ray satisfies
 (4.1) dx/dt = x − B, dK/dt = (G−B)/x,
 and its label is −(1−x)·r_C/(∂_v r)_C at early times. I integrate this through the stored solutions (`diag.py`).

4.2 **Results [NUMERICAL].**

| solution | ⟨a⟩ | S at the center: min, mean, max | part of the log-period with S < 0 | largest decrease of K_c | min S on all interior labels |
|---|---|---|---|---|---|
| echoing 1 (known threshold solution) | 0.386 | **−1.041**, 0.628, 2.247 | 0.36 | 0.18 | −3.8 |
| echoing 2 | 0.661 | **−1.221**, 1.949, 4.608 | 0.20 | 0.20 | −5.2 to −5.6 |
| echoing 3 | 0.768 | **−1.271**, 3.309, 7.451 | 0.11 | 0.12 | −5.2 to −5.5 |
| self-similar, k² = 0.05, 0.1, 0.2, 0.3, 0.4, 0.576 | k² | constant, equal to k²/(1−k²) | 0 | 0 | positive |
| homogeneous, k² = 1/3 (inside black holes) | 1/3 | ½ | 0 | 0 | positive |

- Two resolutions and two start distances agree to 1 % in the center column. The mean must be ⟨a⟩/(1−⟨a⟩) = 0.629, 1.950, 3.304. It is. The last column is less accurate, and it is not used.
- The third solution is taken with 32 harmonics (THIRD.md 2.2).

4.3 **Homogeneous case [PROVED].** With conformal time, r = (−(p+q))^{1/2}(q−p) up to constants. With a = −p ≥ b = −q: ∂_q r ∝ (a+3b)/(a+b)^{1/2}, and S/|p| = 4/(a+3b) − 1/(a+b) = (3a+b)/((a+3b)(a+b)) > 0. The code agrees with this to 6e−4.

4.4 **Independent check by evolution of smooth data** (`direct.py`, scheme of `review_scan/dn.py`, 600 and 1200 rays). At the threshold of the line control, the minimum of S per half log-period falls from −0.10 to −0.98, and the maxima approach 2.2 to 2.4. Line pair: minimum −0.99. So smooth data show the same sign change. On these lines K_c(y;s) increases with s at every ray on both sides of the threshold, although K_c(y) is not monotone in y.

4.5 **What a proof needs.** One inequality k′(η₀) > 0 at one phase, with margin of order one. For solution 1 it can be certified with the published enclosures of the background. For an unknown echoing solution it is OPEN. I have no argument that every smooth echoing solution has this property.

## 5. Consequences on one line

5.1 **Hypothesis (L).** Each naked datum on the line is asymptotic to a non-monotone echoing profile, and countably many pairs (ρ,β) occur.

5.2 **Theorem 2 [PROVED UNDER (X), (E_c), (L)].** N ∩ {s·h} is closed and countable. So it has measure zero, no interior, and isolated points. For each s₀ in N, every s in (s₀,∞) outside a closed countable set gives a trapped sphere.
- *Proof.* Theorem 1 and N closed. s > s₀ is not in D by Lemma 1. A nonempty closed countable set has an isolated point (Baire). ∎

5.3 **Theorem 3 [PROVED UNDER (X), (E_c)].** Let s₀ be asymptotic to a non-monotone profile. Let U be a set of amplitudes near s₀, asymptotic to profiles with the same (ρ,β), such that (3.3) holds with one n for all s in U ∪ {s₀}, and k_s → k_{s₀} uniformly on compact sets as s → s₀ in U. Then s₀ is not a limit from above of points of U.
- *Proof.* For s in U near s₀, both are in one set E_j. For s ↓ s₀, v_*(s) → v_*(s₀) by right continuity. Step 2 excludes small distances. ∎
- So if N near s₀ consists of such a set U, then (s₀,s₀+ε) ⊂ B for some ε > 0.

5.4 **What is not excluded.** Naked amplitudes can accumulate at s₀ if they follow the solution at s₀ only down to a scale that shrinks, and then approach *another* naked solution. This is the example of ANALYTIC.md 6.3. The set stays countable. Excluding it needs the exits of the neighborhood of the echoing solution, hypothesis (H3) in 9.1.

5.5 **Transversality without convexity.** Let 𝒰 be a neighborhood of h* = s₀h, V = v_*(h*), and k* a non-monotone profile. Hypotheses:
- (H1) c : 𝒰 → ℝ^m is C¹, and {c = 0} is the set of data in 𝒰 whose solution stays near the echoing solution at all late scales. There K_c is asymptotic to profiles, uniformly.
- (H2) If ḣ is in the kernel of dc(h*), then the derivative of K_c satisfies
 ∂K_c(V−η)[ḣ] = ν·k*′(η) + o(1/η) as η → 0, where ν is the derivative of the singular label. If ν = 0, the derivative is bounded.
 (For a hyperbolic limit solution this says: perturbations tangent to the stable set are translations of the singular ray, plus parts that do not grow.)

 **Theorem 4 [PROVED UNDER (E_c), (H1), (H2)].** dc(h*)h* ≠ 0. So s₀ is isolated in {s : c(sh) = 0}. The set {c = 0} lies, near h*, in a C¹ hypersurface that is transversal to the line.
- *Proof.* The derivative form of (E_c) is κ_c = s∂_sK_c ≥ 2(e^{K_c}−1), and K_c → ∞. Suppose dc(h*)h* = 0. If ν ≠ 0, then κ_c(V−η) = ν k*′(η) + o(1/η). ηk*′ is periodic in log η, takes positive values, and has mean −β < 0, so it takes both signs. So κ_c < 0 for some small η. If ν = 0, κ_c is bounded. Both cases contradict the lower bound. For the hypersurface take ℓ∘c with a linear form ℓ, ℓ(dc(h*)h*) ≠ 0. ∎
- The codimension m can be any number: 1, 3, 5, ….

## 6. The exterior and the race above a naked amplitude (assumption (A))

6.1 **Exact formulation.** For s₀ in N and y < V = v_*(s₀) put s_y = inf{s > s₀ : v_*(s) ≤ y} and m_y(s) = inf_{V′∈[y,R]}F(y,V′;s). Under (A), m_y is an infimum of concave functions, so it is concave where it is positive. Let t_y ≤ s_y be its first zero (t_y = s_y if there is none before s_y). Then [t_y,s_y) ⊂ B, and an interval (s₀,s₀+ε) is naked exactly if t_y = s_y for all y near V. As s ↑ s_y, m_y tends to 0 in any case, at r = 0. **So the question is only whether m_y reaches zero at r > 0 first.**

6.2 **Lemma 2 [PROVED]: concavity and an exponent below 1 on the critical ray decide nothing.** If F(s) = C(s*−s)^γ, 0 < γ < 1, the tangent at s reaches zero at s + (s*−s)/γ > s*. So the tangent bound on the critical ray never gives a zero before s*. For s > s* the cone y ≥ v_*(s) does not exist, so concavity in s says nothing there. One needs a ray V′ at which F(y,V′;s₀) > 0 and s₀∂_sF is large.

6.3 **Correction of the exponent [NUMERICAL, `expo.py`].** On the critical ray λ = ∂_v r behaves as (1−s/s*)^{**0.144**}, not 0.374. Slope of K per half echo on the critical ray: 0.143, 0.147, 0.152 (control), 0.131, 0.145, 0.149 (pair). Theory: ⟨a⟩/2.674 = 0.144. On the ray of largest K the slope starts at 0.25 and falls to 0.147. The number 0.374 is the exponent of the length scale. The quick test did not cover a whole half echo.

6.4 **Integration of (E) alone.** (E) gives a trapped sphere at s₁ = s₀(1−m_y(s₀))^{−1/2}, so s₁−s₀ is of size (V−y)^{⟨a⟩/(1−⟨a⟩)} = (V−y)^{0.63}. But s_y−s₀ is of size (V−y)^{4.36}. So (E) alone misses by a power, as in ANALYTIC.md 7.2.

6.5 **Theorem 5 [PROVED UNDER (X), (A)].** Let P(y) = sup_{V′∈[y,R]}κ(y,V′;s₀)(s_y−s₀)/s₀.
- (i) If liminf_{y→V}P > 1, amplitudes just above s₀ are trapped (ANALYTIC.md Theorem 6; its proof uses lines only and stays correct).
- (ii) If **limsup**_{y→V}P(y;s₀) > 1 for almost every s₀ in N, then N ∩ line has measure zero.
- *Proof of (ii).* Let P(y_j) ≥ 1+δ, y_j → V. The tangent gives t_{y_j}−s₀ ≤ (s_{y_j}−s₀)/(1+δ). By Lemma 1, s_{y_j} → s₀: for each s > s₀, v_*(s) < V, so s_y ≤ s for y ≥ v_*(s). So N has relative measure at most 1/(1+δ) in (s₀,s_{y_j}), and s₀ is not a density point of N. Almost every point of a measurable set is a density point. ∎
- **The one additional estimate** is P > 1 (or t_y < s_y) at a sequence of cones.

6.6 **Test** (`race2.py`, 400 and 800 rays clustered at V; s_y by bisection of the data cut at y; t_y by bisection for μ ≥ 0.995). ρ_t = (t_y−s₀)/(s_y−s₀). A value below 1 means that the trapped sphere comes first.

| line | V−y | ρ_t at 400 | ρ_t at 800 | smallest P (400, 800) |
|---|---|---|---|---|
| control | 0.40 to 0.004 | 0.082 to 0.206 | 0.075 to 0.183 | 2.68, 2.62 |
| pair | 0.40 to 0.009 | 0.085 to 0.232 | 0.076 to 0.189 | 2.63, 2.60 |
| inner | 0.31 to 0.003 | 0.085 to 0.217 | 0.076 to 0.184 | 2.47, 2.45 |
| echoing 1, two phases | 0.40 to 0.003 | 0.079 to 0.214 | 0.074 to 0.181 | 2.40, 2.51 |
| echoing 2, three phases | 0.40 to 0.007 | 0.034 to 0.230 | 0.020 to 0.190 | 2.18, 1.12 |
| echoing 3, phase 0 (*) | 0.40 to 0.003 | 0.213 to 0.250 | 0.205 to 0.249 | 2.98, 3.00 |
| echoing 3, phase 48 | 0.16 to 0.002 | 0.037 to 0.234 | not resolved | 1.91, – |
| two pulses, first naked amplitude | 0.40 to 0.004 | 0.077 to 0.196 | 0.070 to 0.181 | 2.49, 2.54 |
| two pulses, **second naked amplitude** | 0.40 to 0.004 | 0.087 to 0.235 | 0.077 to 0.191 | 2.34, 2.50 |
| k-family interiors, constant exterior, k² = 0.1, 0.2, 0.3 (*) | 0.40 to 0.003 | 0.061 to 0.548 | 0.059 to 0.552 | 1.13, 1.16 |

- (*) Here the first singular ray is at, or near, the end of the data for echoing 3 (phase 0) and k² = 0.2, 0.3. There K_c = ½log 1/(V−y), and ρ_t → ¼ or larger. These are not echoing thresholds. For k² = 0.1 the first singular ray is at 1.97 and behaves as a normal threshold.
- **No cone without a trapped sphere before s_y was found on any resolved line.** The third echoing solution at 800 rays (phase 48) failed because the grid center jumped to the end ray.
- The first trapped ray has (v−V)/(V−y) mostly between −0.3 and 1.6. So it is not always outside the critical ray. The exterior is not special for echoing limits.
- Lines through a slice of solution 2 or 3 leave it early and end at solution 1, since one amplitude cannot tune three or five modes. So these rows test neighborhoods, not the second and third solutions as end states.
- The minimum 1.12 at 800 rays is the last cones of one line, at s_y/s₀−1 near 1e−12. ρ_t is 0.19 or less there.

6.7 **Exact weak self-similar data, rough at the cone** (`krace.py`, s₀ = 1, V = 1, exterior chosen so that no trapped sphere exists up to 1−y = 1e−3). Computed thresholds of [0,1]: 1.0075, 1.0082 (k² = 0.1), 0.9997, 1.0000 (k² = 0.2).

| k² | 1−y | (V−y)κ | P | ρ_t |
|---|---|---|---|---|
| 0.1 | 1e−2 to 1e−6 | 6e−2 to 3e−5 | 4.2 to 1.09 | 0.14 to 0.54 |
| 0.2 | 1e−2 to 1e−6 | 1.4e−1 to 1.2e−3 | 9.7 to 2.05 | 0.05 to 0.28 |

- **(V−y)κ tends to 0.** So this is the case that SHARP.md Theorem 2 cannot treat: growth slower than a translation. A trapped sphere still comes first. The singular ray moves only as V−v_* ~ (s−s₀)^{power above 1}, so the slow growth has enough room.
- For k² = 0.3 the exterior tried here is trapped earlier, so this value says nothing about naked data.

6.8 **Trapped-surface criteria.** I made no new test. SHARP.md 5.2 stays: the best ratio is 0.18 to 0.33, so the 1991 criterion can act only after the growing part is of order one. The race test needs no such criterion.

## 7. Continuity of the threshold

7.1 For h ∈ X not constant, 0 < s_R(h) < ∞ (REDSHIFT.md 3.3.3). By Lemma 1, D ∩ line = (0,s_R(h)).

7.2 **Theorem 6 [PROVED UNDER one end point of dispersal per line].** Topology: C^k, k ≥ 1.
- (i) s_R is lower semicontinuous. So it is continuous on a dense G_δ set.
- (ii) If s_j = limsup s_R(h_j) > s_R(h₀) for h_j → h₀, then the whole interval [s_R(h₀), limsup s_R(h_j)) is naked for h₀.
- (iii) If N ∩ {s·h₀} contains no interval that starts at s_R(h₀), then s_R is continuous at h₀. So under (L) on every line, or if data just above s_R are trapped, s_R is continuous everywhere.
- *Proof.* (i) D is open. (ii) Let s_R(h₀) ≤ s < limsup. For infinitely many j, sh_j is in D. B is open, so sh₀ is not in B. It is not in D. So it is in N. (iii) follows. ∎
- So upward jumps of the threshold near h₀ exist only if h₀ has an interval of naked amplitudes. Downward jumps do not exist.

7.3 **Corollary [PROVED UNDER (X), (E_c), (L) on every line].** N is closed and has empty interior in X. So N is nowhere dense, and in particular meager. *Proof.* A ball contains a segment of a line through 0. ∎

7.4 **The further naked amplitudes.** Let s in N, V = v_*(s) < R. By strict monotonicity, v_*(s′) > V for s′ < s. **So s = s_V(h), the end of dispersal of the domain [0,V].** More generally s = s_{R′}(h) for all R′ in [V, v_*(s−)).
- Theorem 6 holds for each domain [0,R′]. So each function h ↦ s_{R′}(h) is continuous under the same hypothesis.
- If v_* jumps at s (the inner region disperses just below s, as for the second amplitude of two-pulse lines), then a fixed R′ can be used. The wall continues for nearby h as the graph of the continuous function s_{R′}. It stays naked in the domain [0,R] as long as no trapped sphere forms outside before the arrival of the singular ray.
- If v_* is continuous at s, then R′ = V must move with h. Continuity of (h,R′) ↦ s_{R′}(h) in both variables is then needed. OPEN. It is also not known whether this case occurs for echoing limits.
- So the statement that star shape gives nothing beyond the first naked amplitude is not correct.

## 8. Which notion of "thin" is reached

8.1 **Summary.**

| notion | reached under (X), (E_c), (L)? | what more is needed |
|---|---|---|
| closed, nowhere dense, meager | **yes** (7.3) | – |
| countable on each line through 0 | **yes** (Theorem 2) | – |
| probability zero for s·h, s with a density, h random and independent of s | **yes** (Fubini) | – |
| Gaussian measure zero, shy (prevalence) | no, by 8.2 the lines through 0 are not sufficient for Gaussian measure | (S) in 8.4, or a C¹ stable set (8.5) |
| finite-dimensional probe that works for every translate | no | as above |
| porous | no | 8.6 |
| countable union of C¹ submanifolds of codimension 1, 3, 5, … | no | (H1), (H2) at each limit solution (8.5) |

8.2 **Counterexample [PROVED].** There is a compact set A in an infinite-dimensional separable Banach space that meets each line through 0 in at most two points (each ray in at most one), with positive Gaussian measure.
- *Proof.* Write the Gaussian vector x with independent standard coordinates ξ_i. The Borel set {x : lim n^{−1}Σ_{i≤n}ξ_i² = 1} has full measure and meets each ray in at most one point, because the limit scales as s². Take a compact subset of positive measure. ∎
- The radial function of A is continuous on its compact set of directions, and it extends to a continuous positive function of the direction. So **continuity of the threshold does not give Gaussian measure zero either.**
- A compact set is shy in infinite dimensions. So this example does not refute "countable on lines implies shy". I know no proof of that implication, and I do not expect one.

8.3 **Prevalence: the exact requirement.** N is shy if one finite-dimensional space Q exists such that for **every** x in X, x + q ∉ N for almost every q in Q. The amplitude line uses the direction x itself, which changes with x. So Theorem 1 gives no probe. For a fixed smooth p one needs, on each line x + tp, the order used in Step 2 of Theorem 1: if t, t′ are naked and v_*(t′) < v_*(t), then K_c(y;t) ≤ K_c(y;t′) for y < v_*(t′).

8.4 **Theorem 8 [PROVED UNDER (X) and (S)].** (S): for each y, {v_* > y} is convex, and e^{−K_c(y;·)} is concave on it. This concerns arrival only, and it is **not** refuted by ATOMS.md. It is an extra assumption and is not used elsewhere. Then the set E ⊂ X of data asymptotic to non-monotone profiles (countably many (ρ,β)) is shy and has measure zero for every nondegenerate Gaussian measure. Near h* ∈ E the probe is the line spanned by h*.
- *Proof.* Let B(0,ε) ⊂ D. For z ∈ E ∩ B(h*,ε), the line z + ℝh* contains b = z − h* ∈ D. All points of E ∩ B(h*,ε) on this line are on one side of b (take t > t_b). There v_* is nonincreasing by convexity. It is strictly decreasing: if v_*(t) = v_*(t′) = V, t < t′, concavity gives e^{−K_c(y;t)} ≥ (1−θ)e^{−K_c(y;b)} with θ < 1 fixed, against (X). K_c(y;·) is convex. K_c(y;b) is bounded in y. Near V, K_c(y;t) is larger than this bound. A convex function with g(t) ≥ g(b) is nondecreasing after t. So the order of 8.3 holds for y near V, uniformly on each set E_j after n is enlarged. Steps 2 and 3 of Theorem 1 apply. So E ∩ B(h*,ε) is countable on each line with direction h*, and also with each direction in a small ball around h*. This ball contains a direction of the Cameron–Martin space. X is separable, so countably many balls suffice, and countable unions of shy sets are shy. ∎
- A weaker form of (S) is sufficient: the same properties on the lines that meet a small ball around 0.

8.5 **Layers [PROVED UNDER (H1), (H2) at each limit solution, and countably many limit solutions].** Let the n-th echoing solution have 2n−1 growing modes, not counting time translation, and let dc be onto ℝ^{2n−1}. Then the data asymptotic to it lie in a countable union of C¹ submanifolds of codimension 2n−1. So the union over n is contained in a countable union of C¹ hypersurfaces. It is meager, and it has measure zero for each nondegenerate Gaussian measure.
- *Proof.* {c = 0} is a C¹ submanifold by the implicit function theorem. X is separable. For the measure: at each point choose a Cameron–Martin direction f with ℓ(dc·f) ≠ 0. Then the hypersurface meets each parallel line locally once. ∎
- Without "dc onto", Theorem 4 still gives one hypersurface. dc is onto if the linear flow from data at y = 0 to data on a later cone has dense range. This is expected, since the central field on the earlier part is free [FORMAL].
- The counts for the first three solutions are 1, 3, 5 [NUMERICAL]. The formula 2n−1 for all n is a claim of others (THIRD.md 3.2).

8.6 **Porosity.**
- *Boundary of a convex open set: porous [PROVED].* At a boundary point x take a supporting hyperplane. The ball of radius r/4 around a point at distance r/2 on the other side misses the closure.
- *Boundary of an open set D that is star-shaped about each point of B(0,δ): porous [PROVED].* For x ∈ ∂D and t > 0, the points x + t(x−b), b ∈ B(0,δ), are not in D. (If one were in D, the segment from b, together with nearby b, would put a neighborhood of x in D.) They contain a ball of radius tδ at distance t|x| from x.
- *Star-shaped about 0 with a continuous threshold: not uniformly porous in general.* In the plane, a uniformly porous set has dimension below 2, but graphs of continuous functions of dimension 2 exist. Whether σ-porosity (with upper limits) can fail for such a boundary was not decided here.
- For N itself: under (S), the part of N at which v_* jumps lies in the union over rational R′ of the boundaries of the dispersing sets of [0,R′]. So this part is σ-porous. For the part without a jump the union is uncountable, and this gives nothing.

8.7 **Strongest statement for the assumptions of this task:** N is closed, nowhere dense, and countable on each line through 0 (given (L)). It is not a statement on prevalence or Gaussian measure.

## 9. Growing modes: the cleanest conditional theorem

9.1 **Theorem 9 [PROVED UNDER (X), (E_c), (H1), (H2), (H3)].** Let h* = s₀h be naked, with an echoing limit solution with non-monotone profile and m growing modes besides time translation. (H1), (H2) as in 5.5. (H3): data in 𝒰 with c ≠ 0 are in D ∪ B. Then, in a small neighborhood:
- (i) N = {c = 0}. If dc(h*) is onto, N is a C¹ submanifold of codimension m. In every case it lies in a C¹ hypersurface transversal to the amplitude line.
- (ii) s·h is trapped for s slightly above s₀. (So (i) to (iii) are for m = 1, or for walls where (H3) holds; see below.)
- (iii) If s₀ = s_R(h), s·h disperses for s slightly below s₀. For a further wall, the domain [0,v_*(s₀)] disperses for s < s₀, and the whole solution is in B or D.
- *Proof.* (i) (H1), (H3), Theorem 4. (ii) c(sh) ≠ 0 for s near s₀, s ≠ s₀, so sh ∈ D ∪ B, and D is excluded by Lemma 1. (iii) Lemma 1 and 7.4. ∎
- **For m ≥ 2, (H3) cannot hold if h* is at the end of dispersal and dc(h*) is onto.** Reason: a ball minus a submanifold of codimension at least 2 is connected. It would be the union of the disjoint open sets D and B, and both contain points of the line near h*. So near data with 3 or 5 growing modes there are always *other* naked data, on the boundary between D and B. For m ≥ 2 use instead (H3′): data with c ≠ 0 are in D ∪ B or are naked with a limit solution that has fewer growing modes. Then (ii) holds up to a closed countable set, by Theorem 2, if these limits are also non-monotone.

9.2 **Status for the first solution in 3+1** [CITED, trusted for this task, computer-assisted, unrefereed; PRIOR_WORK_2.md, LIT.md 3.2, papers/ZENODO_THRESHOLD.md]. Existence, one growing mode (Gonçalves, Hernanz, Matuzas, Kuang), the threshold hypersurface, and trapped or dispersing sides (Kuang, C^k, k ≥ 3; Matuzas for given pulses).
- Given these, near this solution all of 9.1 is claimed without (E_c). Theorem 4 adds transversality of the amplitude line at **every** datum in the stable set, not only near the exact solution, if (E_c) holds.
- *Not covered by the citations as read here:* (H2) in the label form of 5.5 for smooth data far from the exact solution, k*′ > 0 with a certified bound (4.2 is floating point), and the global exit statement (H3).

9.3 **Not covered at all.** Second and third solutions: existence and modes are numerical. Naked singularities that approach no self-similar or echoing solution: only (3.4) and Theorem 5 apply.

9.4 **Which limits are possible for smooth data?** Smooth self-similar interiors are k² = 1/3 and a sequence with k² > 1/2; with smooth exterior they are not naked (SS_EXTERIOR.md, REVIEW_THREE.md 5.5). Rough limits are not expected for smooth data (SECOND.md 2.6, FORMAL). So among self-similar and echoing limits only smooth echoing ones remain, and the three known ones are non-monotone.

## 10. Smooth analog of Christodoulou 1999

10.1 **His statement [read: Theorems 2.1 and 4.1 and Section 4].** Data: θ of bounded variation and integrable. For each ϑ in the exceptional set E there is a **2-dimensional** linear family Π = {ϑ + λ₁f₁ + λ₂f₂} with (Π∖{ϑ}) ∩ E = ∅. Two such families do not meet. f₁ and f₂ vanish inside the past cone. f₁ jumps from 0 to 1 at the cone. f₂ is absolutely continuous, with mean square of size g(s) near the cone, g = exp(−γ/4) at s = exp(−t−5γ). For (λ₁,λ₂) ≠ 0 the apparent horizon starts at the singular point O.
- "His form does not apply to smooth data" is correct for the perturbations. The base datum may be smooth.

10.2 **Theorem 7 [PROVED, given his theorem and (X)].** Let h₀ be a smooth naked datum, V = v_*(h₀). For each δ > 0 there is a **smooth** h with h = h₀ on [0,V], ‖h−h₀‖_BV < δ, and a trapped sphere on a cone before the first singular point. If the blueshift on the past cone is ⟨a⟩t + O(1), h can also be chosen with ‖h−h₀‖ < δ in C^{0,α}, α = ⟨a⟩/(8(1+5⟨a⟩)).
- *Proof.* Step 1. Take λf (f = f₁ or f₂) with λ small. By his theorem the solution has a trapped sphere on a cone y₁ < V at a ray v₁ > V. Since the condition ∂_v r < 0 is open, it holds in a neighborhood.
 Step 2. Let p_ε be smooth, zero for v ≤ V, with total variation at most that of f (up to a factor 2), and p_ε → f in L². (Mollify with a kernel supported on one side, after a small shift outward and a cutoff.)
 Step 3. The perturbation does not change the region v ≤ V. So on y ≤ y₁, v ≥ V, we have r ≥ r(y₁,V) > 0, and the data on v = V are fixed. There the system is a semilinear characteristic problem without center. Picard iteration in (∂_vφ in L²_v, ∂_uφ in L²_u) gives continuous dependence of r and ∂_v r in C⁰ on the datum in L², because the constraint contains ∂_vφ only through ∫(∂_vφ)². This holds up to and slightly beyond the zero of ∂_v r. So for small ε a trapped sphere still exists.
 Step 4. The BV norm of λp_ε is at most 2λ‖f‖_BV. For the Hölder statement use f₂ alone, with f₂² ~ g(s) = s^{⟨a⟩/(4(1+5⟨a⟩))} near s = 0. This gives f₂ in C^{0,α}, and mollification does not increase the C^{0,α} norm by more than a constant. ∎

10.3 **What the density argument does and does not give.**
- Smooth functions are **not** dense near ϑ + λf₁ in the BV norm: a jump has distance at least its size from each continuous function. So "openness in BV plus density" is not a valid argument. It must be replaced by openness in L², Step 3, and this works because the trapped sphere forms at positive distance from the center.
- Result: **N has empty interior in the space of smooth data with the BV norm, and with the C^{0,α} norm above.** It does not give empty interior in C¹ or C^k: p_ε has derivative of size λ/ε.
- There is no uniformity. ε depends on y₁, and so on λ. As λ → 0, ε → 0.
- For ⟨a⟩ < 1/2 this limit is real at the linear level: exterior perturbations that vanish at the cone as s^m grow only for m < ⟨a⟩/(1−⟨a⟩). This bound is 0.63, 1.95, and 3.30 for the three echoing solutions. So for the second and third solutions one-sided perturbations of class C^{1,0.9} and C^{3,0.2} still grow [linear statement; the nonlinear step is FORMAL]. C^∞ perturbations that vanish inside the cone do not grow at the cone, by this mechanism.

10.4 **Candidates for a finite-dimensional smooth family through h₀.**

| family | what holds | label |
|---|---|---|
| h₀ + t·h₀ (amplitude) | all t not naked, except a closed countable set | PROVED UNDER (X), (E_c), (L) |
| same, with uniform approach and (H3) | all small t ≠ 0 not naked | PROVED UNDER ASSUMPTIONS (9.1) |
| h₀ + t(rescaled copy − h₀), or a time-translated copy | useless: to first order it follows a symmetry orbit, and all members of the exact orbit are naked | PROVED for the orbit |
| a sequence h₀ + λ_jp_j of smoothed jump data | all members trapped, limit h₀ in BV and C^{0,α}, not in C¹. It is not a linear family | PROVED given 1999 (10.2) |
| h₀ + Σt_ip_i, p_i smooth with dc(p_i) independent, i ≤ m | only t = 0 has the same limit solution, for small t | PROVED UNDER (H1), dc onto |

10.5 **A smooth form of his Theorem 4.1 [PROVED UNDER (X), (E_c), (L)].** For each smooth naked h₀, the 1-dimensional linear space ℝh₀ meets N in a closed countable set, and two such spaces for h₀, h₁ that are not proportional meet only at 0, which is not in N. So the disjointness property also holds. "Exactly one point" is false for this family, because of two-pulse lines.
- Li, arXiv:2508.07655 [abstract opened now; statements through UNIFORM.md 6.1 and PRIOR_WORK_3.md 4.4]: interior perturbations below a regularity threshold for the k-family, and small in BV for general naked singularities. It is also a rough class. No smooth version is claimed there, as far as I read.

## 11. Search for an interval among smooth data

11.1 **Design.** The most favorable case is weak growth. So I take the interior with k² = 0.1 or 0.2 (rate 2k² per unit of t against 1−k² for the translation), an exterior without early trapped spheres, and smooth it with width w (`kmol.py`). If smooth data could stay near this solution, amplitudes in a wide interval would be singular at small scales.

11.2 **Result [NUMERICAL].** Slope = fitted d log(s_y−s₀)/d log(V−y) for V−y below 0.2. The weak solution would give 0.22 (k² = 0.1) or 0.50 (k² = 0.2). The known threshold solution gives 4.36.

| k² | w | s₀ at 500, 1000 rays | V at 1000 | slope at 500 | slope at 1000 | ρ_t at 1000 |
|---|---|---|---|---|---|---|
| 0.1 | 1e−2 | 1.1211, 1.1225 | 1.411 | 4.37 | 4.28 | 0.076 to 0.186 |
| 0.1 | 1e−3 | 1.1031, 1.0757 | 1.186 | 3.30 | 4.50 | 0.079 to 0.268 |
| 0.1 | 1e−4 | 1.1027, 1.0972 | 1.276 | 3.63 | 4.46 | 0.086 to 0.219 |
| 0.2 | 1e−2 | 1.0374, 1.0363 | 1.573 | 4.33 | 4.34 | 0.075 to 0.214 |
| 0.2 | 1e−3 | 1.0163, 1.0005 | 1.256 | 3.05 | 4.41 | 0.074 to 0.217 |
| 0.2 | 1e−4 | 1.0090, 1.0167 | 1.468 | 3.67 | 4.60 | 0.010 to 0.275 |

- The first singular ray moves away from 1, to V between 1.19 and 1.57. So smoothed data do not become singular near the weak solution. They end at the known threshold solution.
- s₀ and V change by up to 3 % and 16 % between the grids for w = 1e−3 and 1e−4. So s₀ is not converged there. The slope at 1000 rays is close to 4.36 in all cases.
- **No candidate for an interval was found.**

11.3 **A run that gave no information** (`gap2.py`). With a compact exterior, the first singular ray is the end of the data on all these lines, so the test measures ordinary collapse. I stopped this run. Its control line gave gaps 3.3e−6, 7.9e−8, 4.0e−9 at 500, 1000, 2000 cells, equal to SHARP.md 6.2.

11.4 **Reason [FORMAL].** The weak solution is not smooth at its past cone. Smooth data can follow it only down to the smoothing scale w. After that the rough part is absent. So a counterexample among smooth data needs a *smooth* interior with weak growth. By Theorem 1 it must also have monotone blueshift, or approach no limit solution. No such interior is known.

## 12. SHARP.md checked against the refuted assumption

| statement in SHARP.md | uses | verdict |
|---|---|---|
| Lemma 1 (2.4) | (X), (E) on lines | unaffected; needs arrival only |
| 3.1 divergence at the end point | (E) on lines | unaffected. The bound e^{−K} ≥ 1 − s/s_V needs concavity on lines only: repaired |
| Theorem 1 (3.3) | (X), (E) | unaffected |
| Theorem 2 (3.4), corollary 3.4.4 | (X), (A) on lines | unaffected; improved in 6.5 (ii) |
| Theorem 3 (3.5): Gaussian null, empty interior | (C) in all directions, at interior labels | **lost as stated.** Empty interior: repaired under (L) (7.3). On lines through 0 its measure statement is Theorem 1 of SHARP.md, unaffected. Gaussian null: needs (S) (8.4) |
| 3.6 counterexample | – | unaffected |
| Theorem 4 (4.1) | D⁰ convex or star-shaped about a ball | **lost for star shape about 0 only** (12.1). Repaired by Theorem 4 here |
| Theorem 5 (4.2) | convexity of D | repaired: Theorem 9 with m = 1 |
| 4.3 rates | concavity on lines | unaffected |
| 5, 6, Part 2 | – | unaffected |
| 15.5, 15.6 | convexity of D | no proof depends on interior labels; statement stays conditional |
| ANALYTIC.md Theorem 6 | (A) on lines | unaffected |
| ANALYTIC.md Proposition 5 (i) | convexity of D | lost; replaced by Theorem 4 here |

12.1 **Why the old Theorem 4 fails [PROVED].** In polar coordinates (ϱ,ω) near (1,0) take the curve ω = (ϱ−1)³. It is smooth and tangent to the ray ω = 0 at ϱ = 1. The set ϱ < 1 + ω^{1/3} near this point is star-shaped about 0 with a continuous threshold. So star shape about 0 permits tangency.
12.2 The convexity of D⁰ itself, and of K at arrival, are not refuted by ATOMS.md. Only fixed interior labels are.

## 13. What final censorship for smooth data in this model needs

| no. | item | status | probability that it is closed (my judgment, one to two years) |
|---|---|---|---|
| 13.1 | Extension theorem (X) | ASSUMED-TRUSTED (two preprints; an independent group is announced) | 90 % |
| 13.2 | (E_c): order with rate, at arrival, on lines through 0 | NUMERICAL | statement true 88 %; proved 12 % |
| 13.3 | Countability from order and echoing limits (Theorem 1) | PROVED UNDER 13.1, 13.2 | correct after a second reading 93 % |
| 13.4 | Non-monotone blueshift for solution 1 | NUMERICAL, margin of order 1 | certified proof 85 % |
| 13.5 | The same for solutions 2 and 3 | NUMERICAL | certified, after existence proofs, 45 % |
| 13.6 | The same for every smooth echoing naked solution | OPEN | true 75 %; proved 12 % |
| 13.7 | Every smooth naked singularity is asymptotic to an echoing solution | OPEN, no approach known | true 60 %; proved 2 % |
| 13.8 | Interval excluded without 13.7, by the race estimate P > 1 or by (3.4) | NUMERICAL on tested lines | proved 4 % |
| 13.9 | Trapped for all s just above s₀, near solution 1 | ASSUMED-TRUSTED locally (2026 claims) | 80 % |
| 13.10 | The same near solutions 2 and 3 (exits, (H3′)) | OPEN | 15 % |
| 13.11 | Threshold continuous in the data | PROVED UNDER 13.1, 13.2, and no interval at s_R | follows from 13.7 or 13.8 |
| 13.12 | N of Gaussian measure zero, or shy | OPEN; PROVED UNDER (S) and limits | (S) proved 5 % |
| 13.13 | From a trapped sphere to complete null infinity in spherical symmetry | ASSUMED-TRUSTED (Christodoulou; not reviewed here) | 97 % |

13.14 All items for "N is nowhere dense for smooth data": below 2 %. The decisive items are 13.2 and 13.7.
13.15 **Recommended next steps.** (i) A second reading of Theorem 1. (ii) A certified value of k′ > 0 for solution 1. This is short. (iii) Work on (E_c) at arrival only. (iv) For 13.6, the sign of S for weak echoing interiors at second order in the amplitude; this is an explicit quadratic form.

## 14. Not checked

- 14.1 No second reader. Read first: 3.2, 5.5, 10.2 Step 3, and 8.4.
- 14.2 (E_c) was not tested by a new search. A failure of (E_c) near thresholds would remove Sections 3, 5, 7.3, and 9.
- 14.3 "Asymptotic to a profile" is a statement on K_c. That convergence to an echoing solution at a summable rate implies it is standard, but it is not written here.
- 14.4 S for the three solutions uses stored solutions of other files, with splines in t and x. It is not certified.
- 14.5 The race test uses one scheme, μ ≥ 0.995 as the sign of a trapped sphere, and bisection that assumes one change of outcome.
- 14.6 The 1999 theorem was read for its statements and Section 4, not its proof. The value of g was compared with the project notes.
- 14.7 One web search for the argument of Theorem 1 (order in the amplitude against a shift of an echoing solution) found nothing similar. This is not a complete search. No novelty is claimed.
- 14.8 The probabilities in Section 13 are judgments.

## 15. Files (`sharp2/`, about 6 MB; run inside after `. ./env.sh` with `$PY`)

sample.py (fields of the three echoing solutions), diag.py (4.2), css.py (4.2, 4.3), direct.py (4.4), expo.py (6.3), lines2.py (lines), race2.py and sumrace.py (6.6), krace.py (6.7), kmol.py (11.2), gap2.py (11.3, not informative). Logs have the same names; race2 writes race2_a.log.
