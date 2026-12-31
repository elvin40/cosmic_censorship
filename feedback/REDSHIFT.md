# Monotonicity of the redshift factor and of the arrival time along amplitude lines (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, Bondi coordinates. One author, no second reader. Scripts, tables, and logs: `redshift/`.
Labels: PROVED, PROVED UNDER ASSUMPTIONS, NUMERICAL ONLY (floating point, not certified), REFUTED.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | (M1) and (M2) have no resolved counterexample. | NUMERICAL ONLY (Section 6) |
| 1.2 | (M2) says exactly that the mean of ḡ along each ingoing ray, in central time, increases with s. (M1) is about the maximum of ḡ. Neither is shown to imply the other. | identity PROVED (2.3) |
| 1.3 | Both the arrival time and the order of the rays follow from one statement on the blueshift integral K of an ingoing ray: **(M3) K(v;s) is nondecreasing in s.** (M3) implies (M2). | PROVED (2.4) |
| 1.4 | **(M3) implies that the dispersing set on each line is an interval (0, s_R).** The input is a published extension theorem (arXiv:2610.20469, Theorem B). The naked and threshold cases need no separate argument. | PROVED UNDER ASSUMPTIONS (M3) and that theorem (3.2) |
| 1.5 | (M1) does not give this by the same argument. ḡ stays bounded inside the past cone of a self-similar or echoing singular point. | PROVED for those solutions (3.5) |
| 1.6 | Stronger statement found here: **(E) (1 − ½U′(v;s))/s² is nondecreasing in s.** Here U′ = dU/dv = 2e^{−K}. (E) implies (M3) and (M2). | (E) itself NUMERICAL ONLY; the implications are PROVED |
| 1.7 | (E) implies: exactly one end point s_R for each line and each domain radius R; an explicit bound on K for s < s_R; and the criterion "s²K₂(v) ≥ 1 for one v excludes dispersal", K₂ explicit. | PROVED UNDER ASSUMPTIONS (E) and the theorem in 1.4 (3.3) |
| 1.8 | (M1), (M2), and (M3) hold for all s below some s₀(h₀) > 0. | PROVED (5.1) |
| 1.9 | Exact formula for the first variation in s, with the terms that have no sign isolated. | PROVED (4.2), checked numerically |
| 1.10 | Order in s at each point of ḡ, g, μ, and m, in each of three ways to match points. | REFUTED numerically (6.1) |
| 1.11 | "e^{−2K} is concave in s²", and its fourth-order form K₄ ≥ K₂². | REFUTED numerically (5.3). It was my first conjecture |
| 1.12 | (M3) for all s. | Not proved. First failing step: 4.4 |

1.13 **Plain meaning.** More amplitude makes every ingoing ray reach the center earlier and with more blueshift, in all resolved tests. If this is proved, then weaker data of the same shape always disperse when stronger data disperse. This still permits an interval of naked singularities just above the threshold. So it is not a proof of censorship.

## 2. Definitions and exact relations

2.1 **Notation.** u = central proper time, r = area radius. h = ∂_r(rφ), θ = h − φ, g = exp∫₀^r θ²dr/r, ḡ = (1/r)∫₀^r g dr. a = g/ḡ − 1 = μ/(1−μ), μ = 2m/r. The label v of an ingoing ray is its radius at u = 0. r(u,v) solves ∂_u r = −ḡ/2, r(0,v) = v. U(v;s) = time when the ray v reaches the center. Data s·h₀.

2.2 **Blueshift integral.** k = (g − ḡ)/(2r) ≥ 0, K(u,v) = ∫₀^u k du along the ray v. K(v) = K at the arrival. Since ∂_rḡ = (g − ḡ)/r:
 (2.1) λ := ∂_v r = e^{−K} ≤ 1, dU/dv = 2e^{−K(v)}.
- Proof of the second: r(U(v),v) = 0 and ḡ = 1 at the center. [PROVED]
- With t = −log r on the ray, k du = a dt. So K is the function γ of Christodoulou (1999, equation 2.1) [read]. There γ is taken on the past cone of the singular point.

2.3 **(M1) and (M2).**
- (M1): 𝓡(s) = sup_u ḡ(u, r(u,R)) is nondecreasing on the dispersing part of the line. SCAN.md calls it G(s). At fixed r, ḡ du is the retarded time at that ray, if the vacuum outside is matched there without further delay. So ḡ is the ratio of outer time to central time.
- (M2): U(v;s) is decreasing in s.
- Integrate ∂_u r = −ḡ/2 along the ray: (2.2) ∫₀^{U(v)} ḡ du = 2v. So **U(v) = 2v/(mean of ḡ over the life of the ray)**, and 𝓡 ≥ 2R/U(R). [PROVED]
- So (M2) is a statement about a mean and (M1) about a maximum.

2.4 **One statement for the causal structure.** U(v) = 2∫₀^v e^{−K}dv′. So (M3) implies (M2), and it says more: the map v ↦ U(v) has a derivative that is monotone in s. If K(u,v;s) is monotone at all fixed (u,v), then r(u,v;s) decreases in s, since r = ∫λdv over the rays that have not arrived, and more rays have arrived. [PROVED]

## 3. From monotonicity to one end point of dispersal

3.1 **Extension theorem [read: statement only].** An, Chen, and He, arXiv:2610.20469, Theorem B: C¹ data with ∂_v r = 1/2 on the first cone and μ < 1 there. Let the solution be regular in the past triangle of the central point v_*, with μ < 1 and sup K < ∞ over the triangle. Then it extends as a regular C¹ solution beyond v_*. The proof is not checked here. The paper states that Cicortas and collaborators have a related independent result. Christodoulou (1999), after Lemma 2, assumes the corresponding fact.
- The label normalization differs by a factor 2 and does not change K. K increases along each ray, so the supremum over the triangle is the supremum of K(v), v < v_*.

3.2 **Theorem A [PROVED UNDER ASSUMPTIONS: 3.1 and (M3)].** Let h₀ be C¹. Let v_*(s) ∈ (0,∞] be the first label at which the ray does not reach a regular center. Assume (M3): K(v;s₁) ≤ K(v;s₂) if s₁ < s₂ and all rays up to v arrive regularly for both. Then v_*(s) is nonincreasing. So the set D_R of s for which all rays v ≤ R arrive regularly is empty, all of (0,∞), or an open interval (0,s_R).
- Proof. Let s₁ < s₂ and suppose v_*(s₁) < v_*(s₂). For v < v_*(s₁), K(v;s₁) ≤ K(v;s₂). The right side is continuous on [0, v_*(s₁)], so it is bounded. By 3.1 the solution s₁ extends beyond v_*(s₁). This is a contradiction. D_R is open by continuous dependence, and it contains small s (SCAN.md 5.1). ∎
- This contains "if s disperses then every smaller s disperses" and "if s collapses then no larger s disperses". It has no reduction of the domain, and it needs no fact about naked data: 3.1 replaces "the redshift factor is infinite on naked data".

3.3 **Theorem B [PROVED UNDER ASSUMPTIONS: 3.1 and (E)].** W(v;s) = 1 − e^{−K(v;s)} = 1 − ½U′(v;s) ∈ [0,1). (E): W/s² is nondecreasing in s where all rays up to v arrive. Let K₂(v) = lim_{s→0} K/s² (5.1). Then
- 3.3.1 v_*(s) is **strictly** decreasing where it is finite.
- 3.3.2 W(v;s) ≤ (s/s₂)² if s < s₂ < s_R and v ≤ R. So K(v;s) ≤ −log(1 − (s/s_R)²) for s < s_R.
- 3.3.3 If s²K₂(v) ≥ 1 for one v ≤ R, then s is not in D_R. So 0 < s_R < ∞ on every line for which h₀ is not constant on [0,R].
- Proof. For 3.3.1, suppose s₁ < s₂ and v_*(s₁) ≤ v_*(s₂) < ∞. For v < v_*(s₁), W(v;s₁) ≤ (s₁/s₂)²W(v;s₂) < (s₁/s₂)² < 1. So K(·;s₁) is bounded, and 3.1 gives a contradiction. 3.3.2 is the same inequality with s₂ → s_R. For 3.3.3: W/s² ≥ its limit K₂ at s = 0, and W < 1. ∎
- Equivalent differential form of (E), κ = s∂_sK: **κ ≥ 2(e^K − 1)**. Any inequality κ ≥ F(K) with ∫^∞dK/F < ∞ gives 3.3.1.
- Test of 3.3.3: s_R² max_v K₂ is between 0.275 and 0.438 on 124 lines. The criterion holds with a margin and is not sharp.

3.4 **What is still open after Theorem B.**
- 3.4.1 For each R there is one end point s_R of dispersal. The set of the other s is [s_R,∞). It is the union of the open set T of trapped data and a closed set N, and N contains the naked data. s_R is in N.
- 3.4.2 T can have gaps. Theorems A and B do not say that s′ > s collapses if s collapses. They say that s′ does not disperse. So N need not be an interval [s₋,s₊] with this input only. For that, T must be an up-set, and this is an additional statement.
- 3.4.3 Strict decrease of v_* does not exclude an interval of naked data. In such an interval the singular point would move to an earlier ray as s grows, and it would stay naked. Only a statement about data just above s_R excludes this. That is the instability statement of SCAN.md 5.3 and 5.4. I found no argument that avoids it.
- 3.4.4 What strict decrease does give: for each ray R, at most one s has its first singular point on the ray R.

3.5 **Role of the redshift factor 𝓡.**
- 3.5.1 *Collapse.* If a trapped sphere forms on a ray v < R, then 𝓡 = ∞ (contrapositive of SCAN.md 5.5.3). PROVED there.
- 3.5.2 *Singular point on v_* < R, not trapped.* Let the solution extend to the outgoing cone u = u_* of the singular point for r > 0. ḡ(u,r₀) = exp∫₀^{r₀}a dr/r. By Fatou's lemma, liminf_{u→u_*} ḡ(u,r₀) ≥ exp∫₀^{r₀}a(u_*,r)dr/r. So 𝓡 = ∞ if the last integral diverges. PROVED.
- 3.5.3 It diverges if the cone u_* is self-similar near the point: scale invariance of the cone makes a and θ constant, and r∂_r log(1+a) = θ² − a gives a = θ² = k². If the cone is periodic in log r and φ is not constant there, the mean of a equals the mean of θ² (over log r), and it is positive. So 𝓡 = ∞ for the k-family with a self-similar exterior and for an exactly echoing threshold solution. PROVED for those.
- 3.5.4 *Gap.* The integral in 3.5.2 depends on the data outside the past cone, v > v_*. I have no proof that it diverges for every such exterior.
- 3.5.5 Inside the past cone ḡ gives no signal. For a self-similar or echoing interior, ḡ on the past cone is constant or periodic, while K on the past cone is ⟨a⟩t and diverges. So bounds on ḡ over the past triangle do not imply regularity. This is why (M1) cannot replace (M3) in 3.2.
- 3.5.6 *Threshold runs* (`near.log`; 2000 and 4000 rays; two families; ε = 1 − s/s*):

| −log₁₀ε | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| log 𝓡, family 1 | 0.518 | 1.079 | 1.399 | 1.466 | 1.723 | 1.759 |
| max_v K, family 1 | 0.629 | 1.363 | 2.201 | 2.548 | 3.272 | 3.599 |

 - Both grow without a visible bound. log 𝓡 grows in steps. Between the steps its slope in log(1/ε) falls to 0.0047, and it stays positive. K has the smallest slope 0.058. So K is the better indicator.

## 4. First variation

4.1 **Labels.** Use pairs (y,v): the outgoing cone that starts when the ray y arrives, and the ray v ≥ y. All functions below are at fixed (y,v). K_c(y) = K(y,y). avg F(v) = (1/r)∫_y^v Fλdw. A dot is s∂_s. κ = K̇, κ_c(y) = κ(y,y). Then du = 2e^{−K_c}dy, and
 (4.1) K_y = (e^{−K_c(y)}/r²)∫_y^v θ²gλ dw, h_y = K_yθ.

4.2 **Exact linear system [PROVED; checked in `var.log`].** Write ḣ = h + κθ + f. Then f = 0 at y = 0, and
 (4.2) θ̇ = (1+κ)θ + 𝒟, 𝒟(v) = f − avg f + avg_w[κ(w)(φ(w) − φ(v))],
 (4.3) f_y = K_y𝒟 + κφ_y,
 (4.4) (log g)˙ = ∫_y^v [θ²(2 + κ + avg κ) + 2θ𝒟] λdw/r,
 (4.5) κ_y = K_y(2 − κ_c + 2avg κ) + (e^{−K_c}/r²)∫_y^v [θ²(κ + (log g)˙) + 2θ𝒟] gλ dw.
- Proof. λ̇ = −κλ, ṙ = −r avg κ, φ = avg h. So φ̇ = avg ḣ − avg(κh) + φ avg κ. Insert ḣ = h + κθ + f, and θ(w) = h(w) − φ(w). This gives (4.2). (h_y)˙ = K_yθ̇ + κ_yθ, and (κθ)_y = κ_yθ + κ(K_yθ − φ_y). This gives (4.3). (4.4) and (4.5) are derivatives of log g = ∫θ²λdw/r and of (4.1). ∎
- Check: finite differences in s and y. Errors at s = 0.7s*, 1000, 2000, 4000 rays: 2.4e−5, 5.9e−6, 1.5e−6 for (4.2); 4.3e−5, 1.2e−5, 4.4e−6 for (4.3); 2.0e−4, 5.2e−5, 1.3e−5 for (4.5). At s = 0.95s* the errors are at most 0.0020 for terms of size 14 to 17, and the last refinement does not reduce them (the step in s is fixed).

4.3 **Signs.** All terms are nonnegative when κ ≥ 0, with two exceptions:
- 4.3.1 −κ_cK_y. More amplitude slows the central clock: du/dy = 2e^{−K_c} is smaller. So a ray spends less central time on a given range of labels.
- 4.3.2 the terms with 𝒟. They come from κφ_y, the change of φ along the ray (outgoing radiation).
- For fields with wavelength much shorter than r, φ and φ_y tend to 0, so f and 𝒟 vanish formally. 4.3.1 remains. So also in this limit κ ≥ 0 is not immediate. This limit is the simplest model for a proof. It is not treated rigorously here.

4.4 **First failing step.** The argument "κ ≥ 0 up to y, so κ_y ≥ 0" needs
 2 + 2avg κ + (weighted mean of κ + (log g)˙ + 2𝒟/θ) ≥ κ_c.
 Near the threshold κ_c grows without bound, and rays far outside have smaller κ. The inequality for κ_y is false: at s = 0.95s* on the control line the minimum of κ_y is −0.042, at 1000, 2000, and 4000 rays. So the order of K holds only after integration along the ray. A proof must integrate in y first, and I did not find an identity that does this with a sign.
- The comparison of two solutions fails in the same way. At fixed (u,v), larger s means smaller r, which helps. It also means that more rays have already arrived. These rays no longer contribute to ∫θ²gdr. So ḡ and g at (u,v) decrease at some points (6.1).

## 5. Weak field

5.1 **Theorem C [PROVED].** Let h₀ be C¹ and not constant on [0,v₁], v₁ ≤ R. Then there is s₀ > 0 such that for 0 < s < s₀: K(v;s), W(v;s), 2v − U(v;s), and sup_u ḡ on the ray v are strictly increasing in s for all v ∈ [v₁,R].
- Proof. Let σ = s², and H = h/s. H solves the same equations with g = exp(σ∫Θ²dr/r), Θ = θ/s. So the solution is a C¹ function of σ near σ = 0 on the compact triangle, uniformly. θ₀ = flat solution, r = v − y. From (4.1), K = σK₂ + O(σ²) in C¹ of σ, with
 (5.1) K₂(v) = ∫₀^v (v−y)^{−2}∫_y^v θ₀(y,w)²dw dy, θ₀(y,w) = h₀(w) − (w−y)^{−1}∫_y^w h₀.
 K₂ is positive for v ≥ v₁ and continuous, so it is bounded below there. This gives the claim for K, W, and 2v − U = 2∫₀^vW.
- For ḡ: log ḡ(y,v) = σQ(y,v) + O(σ²), Q = ∫_y^v θ₀²[(w−y)^{−1} − (v−y)^{−1}]dw ≥ 0. Let Q* = max_yQ > 0. At a maximum point y₁ for σ₁, Q(y₁) ≥ Q* − Cσ₁. So log ḡ(y₁,v) increases on [σ₁,σ₂] if σ₂ is small. The maximum for σ₂ is at least that. ∎
- s₀ depends on h₀ and v₁. No explicit value is computed.

5.2 **Next order.** K = s²K₂ + s⁴K₄ + O(s⁶). With P = ∫_y^vθ₀², G₂ = ∫_y^wθ₀²dw′/(w′−y), K₂(y,v) the integral (5.1) up to y, and θ₁ the first correction of Θ:
 (5.2) K₄(v) = ∫₀^v (v−y)^{−2}{−K₂(y,y)P + 2P(v−y)^{−1}∫_y^vK₂dw + ∫_y^v[θ₀²(G₂ − K₂) + 2θ₀θ₁]dw} dy.
- Check: K₄ = 35.628 from (5.2) and 35.623 from the evolution code (`quartic2.py`).

5.3 **Sign of K₄.** Numerical minimization over up to 24 modes:
- 5.3.1 min K₄/K₂² = 0.930 (161, 321, 641 nodes: 0.935, 0.930, 0.929). So K₄ > K₂² is REFUTED numerically. It would be the case s → 0 of "e^{−2K} concave in s²".
- 5.3.2 (E) at this order needs K₄ ≥ ½K₂². This holds with a margin in all minimizations. NUMERICAL ONLY. I have no proof that K₄ > 0, because of the terms −K₂(y,y)P and 2θ₀θ₁.
- 5.3.3 For rays outside the support of the data, min K₄/K₂² is larger: 3.6, 14.5, and 99 at 1.5, 3, and 8 times the support radius.

## 6. Numerical tests

6.1 **Pointwise order in s** (`order.py`, `order.log`). 24 lines: L1 to L14 of SCAN.md 1.5 (two and three pulses, opposite signs, oscillating tail, far shell, slices of the threshold run, random fields) and 10 random lines. 12 values of s from 0.1 to 1.7 s*, neighboring pairs, 1000 and 2000 rays. A violation counts if it is above 1 % of the largest change at both resolutions and agrees within a factor 2.

| quantity | fixed (u,v): pairs with violation | fixed labels (y,v) | fixed (u,r) |
|---|---|---|---|
| K (equivalently ∂_v r) | **0 of 258** | **0 of 257** | not tested |
| r | **0 of 258** | **0 of 257** | not applicable |
| ḡ | 120 of 258 | 2 of 257 | 107 of 258 |
| g | 121 of 258 | 3 of 257 | 111 of 258 |
| μ | 146 of 258 | 6 of 257 | 136 of 258 |
| m | 151 of 258 | 22 of 257 | 130 of 258 |

- 6.1.1 U(v) and K(v) at the arrival: 0 violations. 𝓡: 0 of 168.
- 6.1.2 Counterexample for ḡ at fixed (u,v): random line R5, s/s* = 0.95 and 0.99, u = 7.230, v = 6.27: ḡ falls from 1.224 by 0.218 (1000 rays: 0.220).
- 6.1.3 Counterexample at fixed labels, where the order is nearly true: L7, s/s* = 0.95 and 0.99, y = 1.73, v = 2.49: ḡ falls from 1.0149 by 0.0102 (1000 rays: 0.0105).

6.2 **Searches for a violation.** The slope of a quantity X is d log X/d log s at the worst ray. It is 2 for weak fields. A value below 0 is a refutation. The searches minimize it over the amplitudes of 12 to 18 basis functions (random steps, 1500 evaluations per chain).
- 6.2.1 Bases: pulses at log-spaced centers 0.25 to 12, 16 narrow pulses, oscillating packets, steep fronts, narrow shells, a core with outer pulses at 3 to 6, powers and log-periodic functions of the distance to one ray. Signs are free in all of them.
- 6.2.2 X = K, 2v − U, and log of sup_uḡ on the ray, for every ray above a floor (0.02 in `search.log`, 1e−4 in `search4.log`). All chains end at slope 2.00 or above when they are evaluated at 1800 and 3600 rays, or they approach 2 from below as the resolution grows (table).
- 6.2.3 Chains with values below 2, all evaluated again without change of the data:

| basis, X | 900 rays | 1800 | 3600 |
|---|---|---|---|
| shell, K | −4.19 | 1.48 | 2.017 |
| shell, 2v−U | 0.61 | 1.79 | 1.967 |
| core and outer, K | 1.907 | 1.996 | 2.021 |
| core and outer, 2v−U | 1.788 | 1.975 | 2.001 |
| log-periodic, K | 1.905 | 1.987 | 1.998 |
| log-periodic, 2v−U | 1.890 | 1.985 | 1.998 |

 - The −4.19 is a discretization error at a ray with K about 1e−4 and unresolved shells. It is not a violation. An unresolved search can report false counterexamples, so every value must be refined.
- 6.2.4 (E): smallest value of κ/(e^K − 1), floor K > 0.02, 6 bases: 2.007 to 2.022 at 900 rays and 2.019 to 2.023 at 3600 rays, all at the floor, where the weak-field value is 2. No violation.
- 6.2.5 Stronger form κ ≥ c(e^{2K} − 1): c = 1 is REFUTED. Data with steep fronts, near their threshold, give 0.38 to 0.67 (700 to 2800 rays, not fully converged).

6.3 **All rays, 124 lines** (`mono2.py`; L1 to L14 and 110 random lines; 19 values of s up to 1.7 s*). W/s², K/s², (2v−U)/s², and (log sup ḡ)/s² are nondecreasing for all rays and all neighboring pairs at 2000 rays. At 1000 rays there are 4 lines with steps of −2e−5 to −7e−4. They are absent at 2000 rays.

6.4 **Difference from the task.** I did not build data by hand from the kernel (4.1) of ECHOING2.md 4.3. The searches minimize the slope directly over free amplitudes, which includes such data in the span of the bases. Data near a double threshold are represented by L14 and by the basis "core and outer". A dedicated scan of double thresholds for K was not made.

## 7. Literature

- 7.1 Christodoulou, Ann. of Math. 149 (1999) [read: Sections 1 and 2, first part]: γ = ∫μ/(1−μ)dt on the past cone; Lemmas 1 and 2 relate γ to μ. No comparison in the amplitude in the part read.
- 7.2 An, Chen, and He, arXiv:2610.20469 [abstract; Theorem B through an automatic reading of the HTML text]. arXiv:2612.33501 [through ../papers/gemini/TWO_PREPRINTS.md]: a finite K on the past cone is enough for extension, for absolutely continuous data. Theorem A needs only the first.
- 7.3 Gundlach and Martín-García, arXiv:0711.4620 [through SCAN.md 4.1]: one crossing per family is called an empirical fact.
- 7.4 Christodoulou 1986 to 1993 [memory]: smallness and trapping criteria. I recall no monotonicity in the amplitude. These papers were not opened.
- 7.5 One web search for monotonicity or comparison in a parameter for this system found nothing relevant. This is not a complete search. No novelty is claimed.

## 8. What a proof needs next

- 8.1 Prove (M3), or (E), for all s. The smallest first targets: K₄ ≥ ½K₂² from (5.2), a statement about one quartic form; and κ ≥ 0 in the short-wavelength limit, where 𝒟 = 0 and only −κ_cK_y has the wrong sign.
- 8.2 Theorem A needs (M3) only at the arrival of the rays, not at all points.
- 8.3 For censorship, a separate statement about data just above s_R is still necessary (3.4.3).

## 9. Not checked

- 9.1 No second reader. Read first: 3.2, 3.3, and 4.2.
- 9.2 The proof of the extension theorem 3.1. Its statement was read by an automatic tool, not in the PDF.
- 9.3 (M3) and (E) between sampled values of s, for rays with K below 1e−4, and for rough data.
- 9.4 One evolution scheme only. The time step and the ray number were refined together.
- 9.5 The searches are local, with one or two starting points per basis. The searches at the largest K (floor 1.5) mostly did not find an admissible start. So (E) at large K rests on 6.3 and on the runs with steep fronts.
- 9.6 The identification of ḡ on the outer ray with the total redshift to infinity (2.3) is exact only if no matter is outside the ray.

## 10. Files (`redshift/`, run inside the folder with `../.venv/bin/python`)

red.py (evolution with records; run directly for its checks), order.py (6.1), search.py, search2.py, search3.py (stopped before the end), search4.py (6.2), look.py (6.2.5), mono2.py (6.3, 3.3), near.py (3.5.6), var.py (4.2), quartic.py, quartic2.py, quartic3.py (Section 5), shell.py (single narrow shells, slopes 2.000 or above). Tables: order.csv, mono2.csv, s2_*.csv, s4_*.csv, search_*.csv.
