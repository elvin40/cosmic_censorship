# Feedback mechanism: what extends beyond the k-family (2026-12-28)

Labels: [RV] read verbatim at the source; [D] derived in this note, one author, no second reader; [N] numerical, floating point; [U] unverified.
System: Ric = 2 dφ dφ, μ = 2m/r, κ₀ = 1/(1−μ) on the cone, ζ = r ∂_uφ/∂_u r, θ = r ∂_vφ/∂_v r, t = −log r on the past cone of the singular point O (coordinator's x). q = 1 − k², κ = k²/q. "THEOREM" is ../k_selfsimilar/THEOREM.md.

## 1. Result in short

1.1 k-family [D]: an admissible growing mode with real σ* > −1 exists for every 0 < k² < 1/3. The proof has no computer cover and uses no SZ estimate (Section 3).
1.2 General singular points [D]: Theorem A (Section 5). If the blueshift average on the past cone is γ̄ in (0,1), then exterior perturbations λ x₊^α of the outgoing datum θ produce trapped spheres at O for every λ ≠ 0 and every α < γ̄/(1−γ̄). This covers self-similar and echoing singularities that satisfy H1–H3.
1.3 The rate formula "rate = average of 2μ/(1−μ) on the cone" is refuted numerically for the threshold solution: 0.78 against 2.67 [N].
1.4 Level 3 (smooth data) is not reached. Exterior perturbations cannot give it when γ̄ < 1/2, and the threshold solution has γ̄ ≈ 0.388 [N]. A smooth instability must come from a global interior mode, and no general argument for that mode was found.

## 2. Literature

2.1 Christodoulou, Annals 149 (1999) 183 (../papers/, math/9901147) [RV].
- 2.1.1 Cone equations (1.20): "dκ₀/dt = κ₀(κ₀ − 1 − ζ₀²)", "dθ₀/dt = (κ₀ − 1)θ₀ + ζ₀". With κ₀ = 1/(1−μ) the first is dμ/dt = μ − (1−μ)ζ₀². So observation 1 is known; the "twist" θ(x) is his ζ₀.
- 2.1.2 Blueshift (2.1): γ(t) = ∫₀ᵗ (κ₀ − 1) dt′. Observation 2 is known up to the factor 2: the amplification rate of θ₀ is κ₀ − 1 = μ/(1−μ), and the loop gain 2μ/(1−μ) is twice that rate.
- 2.1.3 Integral J of the CQG paper: (2.9) "θ₀(t) = e^{γ(t)}(θ₀(0) − I(t))", I(t) = −∫₀ᵗ e^{−γ(t′)} ζ₀(t′) dt′. Resonance condition: lim I(t) = θ₀(0). It says that the outgoing datum at the cone is the one value that the blueshift does not amplify.
- 2.1.4 Theorem 2.1: if γ is unbounded and I has no limit equal to θ₀(0), the apparent horizon and the noncentral singular boundary both issue from O. Theorem 3.1: under resonance the same holds if limsup h(s)/g(s) = ∞, where h² (s) = (1/s)∫₀ˢ (e^{s′}θ(0,s′) − θ(0,0))² ds′ and g(s) = e^{−γ/4} at s = e^{−t−5γ}. Theorem 4.1: two-dimensional planes of data meet the exceptional set in one point.
- 2.1.5 All his perturbations vanish on s < 0, so they do not change the interior.
2.2 Christodoulou, CQG 16 (1999) A23 [RV].
- 2.2.1 p. A32: "If the dimensionless mass ratio µ tends to zero as we approach a point of [the center] from its causal past, then, provided that the boundary of the causal past of the point in question intersects C0+ in a sphere corresponding to a point of continuity of α0, the solution extends, as a regular solution". The text gives no numerical constant and no proof (it cites his 1993 paper, which I did not read).
- 2.2.2 p. A34: "I first show that the hypothesis that I is a convergent integral implies that µ tends to zero as we approach O along C0−, contrary to the result quoted earlier." The criterion asks for μ → 0 from the causal past. Convergence on the cone alone gives μ → 0 on the cone only. Cicortas names this step as unpublished (2.4).
- 2.2.3 p. A33: the line α₀ + c f lies in the trapped set for both signs of c. Consequence: Section 6.3.
2.3 Li, arXiv:2508.07655 [RV]. Theorem 1.2: "For any p∈(0,k²), the k-self-similar solutions of naked singularities are unstable under C^{p/(1−p)} exterior perturbations, so that a black hole forms preceding the singularity." Theorem A reproduces this exponent and extends it. His Theorem 1.3 gives interior BV instability of general naked singularities. He writes: "It is not known whether dispersive perturbations exist for continuously self-similar naked singularity solutions of scalar field even in numerical level."
- Correction (2026-12-29, REVIEW_A.md 5.1; ../PRIOR_WORK_2.md 8.1): Theorem A overlaps Li more than this paragraph says. Li's Theorem 3.2 does not assume self-similarity and also gives trapped spheres from rough exterior data. Cite it together with Theorem 1.2. Under H1, H3, and his bound abs(ζ) ≤ 1, it gives Theorem A up to constants for γ̄ < 1/3; a footnote claims γ̄ < 1/2 without proof. Theorem A adds the range up to γ̄ < 1, no bound abs(ζ) ≤ 1, and the formulation with γ̄. It is a modest extension.
2.4 Cicortas, arXiv:2605.19143 [RV]. On the 3+1 theorem: "there is no published account of this part of the proof" (infinite blueshift). On smoothness: "the different scaling in our setting and the quantitative lower bound (1.15) allow us to use the blueshift instability in the class of C^k solutions, for any k≥2." The bound is b(u) ≥ 2 log(u₀/u). In 2+1 the blueshift therefore beats every power of v. In 3+1 this needs γ̄ ≥ 1. Lemma B excludes γ̄ > 1, not γ̄ = 1. Correction (2026-12-29, REVIEW_A.md 6.1): the old text said that Lemma B excludes γ̄ ≥ 1.
2.5 An–Chen–He, arXiv:2610.20469, Theorem B [RV statement, proof not checked]: with no trapped spheres and sup over the whole triangle of γ₀ = ∫ (−∂_u r/r) μ/(1−μ) du finite, the solution extends as a regular C¹ solution. The supremum is over all incoming cones, not only the past cone of O. The abstract quotes An–Chen–Singh for the criterion μ < 3/8.
- Correction (2026-12-29, REVIEW_A.md 5.3.2; ../papers/gemini/TWO_PREPRINTS.md 2.3): the later paper arXiv:2612.33501, Theorem 1.1, needs a finite blueshift on the past cone of O only. So γ is unbounded on the past cone of every first singular point, for absolutely continuous data. The full proof is not checked.
2.6 Gundlach–Martín-García, arXiv:0711.4620 [RV]. Section 3.4: "the instability of the naked singularity found by Christodoulou is not differentiable on the past light cone. This is unnatural in the context of critical collapse ... It is therefore not clear how this theorem relates to the numerical and analytical results strongly indicating that naked singularities are codimension-1 generic within the space of smooth initial data." Open problem (Section 2.5): "in order to talk about attractors and repellers on the phase space we need to define a norm on a suitable function space which includes both asymptotically flat data and data for the exact critical solution." I found no statement that relates the unstable exponent to μ.
2.7 Martín-García–Gundlach, gr-qc/0304070 [RV]. Their analysis of an echoing light cone gives the first non-integer power |y|^ε with ε = 2V̄₀²/(1 − 2V̄₀²). In the present units 2V̄₀² is the average of ζ², so ε = γ̄/(1−γ̄). The exponent of Theorem A is therefore known in that role. For the past cone they write "ǫ < 0 there (because the null data U0 on the past lightcone are large, U0² > 1/2)" and that the coefficient of the singular term vanishes by analyticity. **This conflicts with my measurement γ̄ ≈ 0.388 (ε ≈ +0.63) and with Lemma B.** I did not find the cause; it can be a different normalization or an error in the remark.
- Correction (2026-12-29, REVIEW_A.md Section 4): the conflict is resolved. The remark "ǫ < 0" in gr-qc/0304070 is wrong. The table of Fourier modes in the same paper gives γ̄ = 0.38614 and ε = +0.62905 on the past cone, which agrees with our measurement and with Lemma B. The definitions do not differ.
2.8 Reiterer–Trubowitz and the computer-assisted Choptuik claims: not reread. arXiv:2612.15843 [abstract]: first locally naked singularities on the threshold in 2+1. Echoing exterior regions that are smooth on the past cone, arXiv:2412.09540 [abstract]: it "remains an open problem to smoothly attach interior fill-ins".
2.9 Search for prior art (arXiv API, 7 queries; web, 4 queries; Zenodo, 5 queries of which 2 gave irrelevant lists; Hexagon query API, 5 queries: 0 hits for naked singularity, Choptuik, and critical collapse; 9 for cosmic censorship and 1 for blueshift, none on this question by title). I found no "feedback", "Lyapunov exponent", or "mode from symmetry defect" argument for this model. Observation 3 looks new. This is a short search, not a proof of novelty.

## 3. The k-family: a growing mode for every 0 < k² < 1/3

**Theorem K [D].** Let 0 < k² < 1/3. There is a real σ* > −1 and a nonzero solution (ρ, w, n) of the mode equations of THEOREM 2.4 that is analytic at the center, satisfies the u-mass equation, and has ρ_z, w_z continuous up to the cone (both ingoing amplitudes vanish). It is not pure gauge.

3.1 Dependencies: background system THEOREM B3 and mode system A.2 (exact computer algebra there); Lemma U (one reader); the functionals of Lemma K, A.5.2; the local expansions in THEOREM 4.2. Not used: SZ Proposition 5.26, SZ (5.110), any certificate, any float computation.

3.2 **Lemma 1: c > 0 for every 0 < k² < 1/3.**
- 3.2.1 Put w = kH, p = −ρ_b > 0, ′ = −t d/dt (toward the cone), a = 1/k². The background system is w′ = κ(1−w) + p w(a w² + 2w − 1), p′ = −p − p²(1 + 2w + a w²).
- 3.2.2 Put I = 2w(1+w)p − κ(1−w). On I = 0 the exact identity holds: I′ = −κ(1−2κ)(1−w)(1+2w)/(1+w)². It is negative exactly when κ < 1/2, that is k² < 1/3. (check_c_sign.py)
- 3.2.3 At the center w = k²x/(2q) + …, p = 1/x + …, and I = −k²(1−3k²)x/(3q²) + O(x²) < 0.
- 3.2.4 The set {w > 0, p > 0, I < 0} is forward invariant: I′ < 0 on I = 0; w′ = κ > 0 on w = 0; p = 0 is invariant. In the set, w < 1. Then p′ ≤ −p, so p → 0, and w′ = κ(1−w) + O(p) gives w → 1. So the orbit reaches the cone node with H < 1/k on the whole way. Hence c ≥ 0.
- 3.2.5 If c = 0, the orbit is the analytic curve of the node: 1 − w = p(1+k²)q/(k²(1−2k²)) + O(p²). On it I/p → 3(1−3k²)/(1−2k²) > 0, against I < 0. So c > 0. ∎
- 3.2.6 At k² = 1/3 the curve I = 0 is an exact orbit (the collapsing homogeneous scalar-field solution), and c = 0. This explains the numerical c → 0 in scan.csv.
- 3.2.7 This replaces the four certificates for c > 0 in THEOREM 2.3 B2.

3.3 **Mode function on the whole half-line.** Let columns 1 and 2 be the center-regular solutions with data (r, W) = (x, 0) and (0, x) to first order. With J, K of A.5.2 put Ẽ₁ = (1+σ)θr − ρJ, Ẽ₂ = (q+σ)(θW − θr/k) − ρK, e₁ = −(σ+k²)/q, e₂ = −σ/q.
- 3.3.1 The equations of A.5.2, multiplied by (1+σ) and (q+σ), have forcings F̃₁, F̃₂ that are regular in σ. Near the cone F̃₁ = O(t^{1+m₁} L) and F̃₂ = O(t^{1+m₁} L), m₁ = min(e₁, 1) − 0 (arbitrarily small loss), L a power of log. Since e₂ − e₁ = κ < 1/2 and e₂ ≤ 1 + κ for σ ≥ −1, the limits β̃ = lim t^{−e₁}Ẽ₁ and γ̃ = lim t^{−e₂}Ẽ₂ exist, locally uniformly for σ in a complex neighborhood of [−1, ∞). So they are holomorphic there and real for real σ.
- 3.3.2 By the constraint (Lemma U and SMALL_K 2.1) J vanishes at the cone at σ = −1, so β̃(−1) = 0 and β = β̃/(1+σ) is holomorphic near −1.
- 3.3.3 Put F(σ) = β₁γ̃₂ − β₂γ̃₁ = (q+σ)D(σ). F is real and continuous on [−1, ∞). F(σ) = 0 exactly when some center-regular solution has both amplitudes zero. At σ = −q the condition γ̃ = 0 removes the term t log t, so the solution is still C¹.
- 3.3.4 **Left end.** At σ = −1 the columns are (S − φ̊(−1)T)/a and T/a. THEOREM 4.2 gives β_T = −2kλ₀, γ_T = 0, γ_S = c (the functional multiplies γ by 1+κ). So F(−1) = −k²(1+κ)·2kλ₀c/a² < 0 by Lemma 1.
- 3.3.5 **Right end.** For σ → ∞, D(σ) → A∞ > 0, with A∞ = lim_{t→0} t^κ exp((1/q)∫_t¹ g(1−qρ_b) dt′/t′). Argument: write E = t^{−σ/q}, θr = p. (a) r = −(q/σ)p + r̂ with θr̂ = X/σ, X the sum in A.2.2. The initial value of r̂ is O(1/σ) and does not grow like E, so σgρr̂ contributes O(σ^{−1} log σ) relative to E. (b) The leading transport is qθA = −g(1−qρ)A for p = −E A. (c) |W| ≤ C min(x, 1/σ)·sup|θW| and m ≤ C x²(1+σx)^{−1} E near the center, so the terms with m and W contribute ∫ dx/(1+σx) = O(σ^{−1} log σ). (d) Near the cone every remaining coefficient is O(t), so all integrals converge there. A Gronwall estimate then gives β₁ → −A∞, β₂ = O(log σ/σ), γ₂ → −1, γ₁ = O(1). So F > 0 for large σ (the threshold depends on k).
- 3.3.6 F is continuous, F(−1) < 0, F > 0 for large σ. So F(σ*) = 0 for some σ* > −1. ∎
- 3.3.7 Not gauge: a gauge solution with this time dependence is G_σ (THEOREM 6.6). Its ingoing amplitude is β = qλ₀·(factor e₁) ≠ 0 if σ ≠ −k², and at σ = −k² its second amplitude is proportional to c ≠ 0. So G_σ is never admissible for σ > −1.

3.4 Float checks [N].
- 3.4.1 F on [−0.99, 80] at k² = 0.02, 0.1, 0.2, 0.3 changes sign once on the sampled points, near −1 + 2k² (large_sigma.json).
- 3.4.2 A∞ = 0.9391, 0.7316, 0.5362, 0.3926; D(80) = 0.9388, 0.7301, 0.5340, 0.3901.
- 3.4.3 D(−1) from the solver converges to the formula as the cone cutoff goes to 0: at k² = 0.1, 1.1285 against 1.1282; at k² = 0.3, 0.1211 against 0.1193 (endpoint_checks.log). At k² = 0.33 the value is not converged (0.0148 against 0.0118, still falling with the cutoff).
3.5 What Theorem K does not give: the rate 2k² (numerical, 2.002 to 2.106 times k²), uniqueness, an upper bound for σ*. The step to "SZ and Z theorems fail for all small k" also needs Lemma L4 for the actual σ* (its proof covers e₂ < 1, and I expect the same argument for 1 < e₂ < 1 + κ) and, for the nonlinear theorem, assumption D.
3.6 Weakest steps: 3.3.1 and 3.3.5 are written as short arguments, not with explicit constants. A second reader must check them.

## 4. Numerical experiment

4.1 Method. evo.py: characteristic evolution with h = ∂_r(rφ) and central proper time u. The outer edge of the domain is one ingoing ray, x = r/R(u), Chebyshev collocation, RK4. No boundary condition is needed. The domain is cut to an inner ray only when the last Chebyshev coefficients exceed a tolerance.
4.2 Controls (controls.json).
- 4.2.1 The code does not use the u-mass equation. Its residual on the outer ray falls from 2.7e−2 (N = 32) to 3.4e−5 (N = 96). Time order: 3.99.
- 4.2.2 Threshold, φ = p r² exp(−((r−1)/w)²), N = 200:

| quantity | w = 0.35 | w = 0.6 | literature |
|---|---|---|---|
| curvature scaling exponent | 0.3750 | 0.3749 | 0.374 |
| echo period, from extrema of φ at the center | 3.444 to 3.448 | 3.443 to 3.446 | 3.445 |
| echo period, from the modulation of the scaling law | 3.471 | 3.470 | 3.445 |

- 4.2.3 The exponent uses the maximal central gradient of subcritical runs, not black hole masses. Files: analysis_*.json, crit_*.npz.
4.3 Past cone of the accumulation point (cone.py). The cone is traced backward in time, which contracts errors at rate 1 − γ̄. Averages over one half echo, for the tracing start nearest to the periodic orbit:

| quantity | w = 0.35 | w = 0.6 |
|---|---|---|
| ⟨μ/(1−μ)⟩ | 0.387, 0.388, 0.392 | 0.387, 0.388, 0.391 |
| ⟨ζ²⟩ | 0.388, 0.389, 0.392 | 0.387, 0.390, 0.393 |
| range of μ | 0.213 to 0.338 | 0.213 to 0.338 |
| max abs ζ | 0.88 | 0.88 |

- 4.3.1 The equality of the two averages is an exact consequence of (1.20a) for a periodic solution, so it is a control.
- 4.3.2 Third check: two neighboring rays separate at rate 0.612, 0.610, 0.604. The prediction is 1 − γ̄ = 0.612.
- 4.3.3 So γ̄ = 0.388 ± 0.005 (spread of these values, not a rigorous error).
- 4.3.4 Correction (2026-12-29, REVIEW_A.md 4.8): use γ̄ = 0.38614, from the published table in gr-qc/0304070. Then 1 − γ̄ = 0.61386, the exponent limit is 0.629, 2γ̄ = 0.7723, and the ratio in 4.6 is 3.45. No conclusion changes.
4.4 Growth of differences (growth.py): φ at the center, p* ± 1e−9 and p* ± 1e−7, as a function of T = −log(u* − u). Rates per unit T over one half echo: 2.614 and then 2.665. The value from the scaling exponent is 1/0.3750 = 2.667.
4.5 Normalization. T = −log(u*−u) and t = −log r on the cone both advance by the echo period per echo, so rates per unit T and per unit t agree on average. For the k-family r = e^{−s} on the cone, and the growth relative to the background is σ + 1.
4.6 **Test of the rate formula.**

| solution | 2⟨μ/(1−μ)⟩ | measured growth rate | ratio |
|---|---|---|---|
| k-family, k² = 0.01 to 0.33 | 2k² | scan.csv | 1.001 to 1.053 |
| threshold solution | 0.776 | 2.667 | 3.4 |

 The formula is refuted as a general law. Even in the k-family it is not exact. In both cases the rate is larger than 2⟨μ/(1−μ)⟩; two examples support this inequality and do not establish it.
4.7 k-family, nonlinear (existing nonlinear_check.py, 24 nodes, output k_family_nonlinear.log). The background residual is subtracted, so this is weak evidence. Rates: 0.211 at k² = 0.1 and 0.514 at k² = 0.25, equal to σ* + 1 (0.2104, 0.5136). At k² = 0.25 one sign drives μ on the cone to 0.9 above its background value, the other sign drives it from 0.20 to about 0. NOTES.md 5.3 already suggested this; it needs a converged run.

## 5. General statement

**Setting.** O is a first singular point at the center. Coordinates (t, s) of C99: s = 0 is the past cone, r = e^{s−t} up to scale. F(t) = t − γ(t). Hypotheses:
- H1: κ₀ ≤ K (μ stays below 1 − 1/K on the cone).
  - Correction (2026-12-29, REVIEW_A.md 2.3.1; ../papers/gemini/TWO_PREPRINTS.md 2.4): H1 is no longer an assumption at a first singular point. arXiv:2612.33501, Proposition 3.3 and Corollary 3.4, prove 1 − μ ≥ g_* near every such point, up to and including the past cone, with a universal g_* > 0. The class is absolutely continuous data without trapped spheres in the past of O. Two readers of this project found no gap in that proof. It is an unrefereed preprint. H2 and H3 remain assumptions.
- H2: |θ| ≤ M on 0 ≤ s ≤ s₁ for all t ≥ 0.
- H3: γ(t) = γ̄t + O(1) with 0 < γ̄ < 1.
Self-similar and echoing solutions with a bounded profile near the cone satisfy H1–H3.

5.1 **Theorem A [D].** Assume H1–H3. Let 0 < α < γ̄/(1−γ̄). Change the initial datum only at s > 0: e^sθ̂(0,s) = e^sθ(0,s) + λ s^α χ(s), with λ ≠ 0 and χ a cutoff equal to 1 near 0. Then for every λ ≠ 0 the new solution has trapped spheres in every neighborhood of O; the conclusion of C99 Theorem 2.1 holds.

Consequence: in any data space for θ that contains s₊^α χ, the set of naked data that satisfy H1–H3 with γ̄/(1−γ̄) > α meets each of these lines in one point. So it has codimension at least one there in the sense of C99.

5.2 Proof.
- 5.2.1 Suppose the claim is false. As in C99 (2.12), η̂ ≤ c₁ s log(1/s) for small s and all t. Label ingoing rays by their value x of s at t = 0, and use (t, x). Put E = e^{ν−λ−s} (λ here is the metric function), Θ = e^sθ = θ₀ + e^γψ, J = ∂s/∂x. C99 (2.13) and (3.12c) give dψ/dt = e^{−γ}(ωΘ + ξ), J = exp(F − τ), dτ/dt = ω = E(κ−2) − (κ₀−2), ξ = −∫₀ˣ EΘJ dx′.
- 5.2.2 For s ≤ s₂(K, M, c₁), both solutions have κ ≤ 2K and |ω| ≤ C s L, L = 1 + log(1/s). By H3, s(t′) ≤ C e^{−(1−γ̄)(t−t′)} s(t). So ∫₀ᵗ sL dt′ ≤ C s(t)L(s(t)), and s(t) = x e^{F(t)}(1 + small).
- 5.2.3 Fix t and s_*, and let x be the ray with s(t) = s_*. Write Δ for the difference at fixed (t, x), N = sup|ΔΘ|, P = sup|Δ log J|, B(t) = sup_{t′≤t}|Δψ|, suprema over rays up to x. From e^sη = ∫ e^{−s}Θ²κ^{−1}J dx′ and ∫Θ̂²J dx′ ≤ C sL: sup|Δκ| ≤ C s(√L N + P). Then sup|Δω| + sup|Δξ| ≤ C s(√L N + P). Only the background Θ is bounded pointwise in this step.
- 5.2.4 P ≤ ∫ sup|Δω| dt′ and N(t′) = e^{γ(t′)} sup|Δψ(t′)| give P(t) ≤ C s√L e^{γ(t)} B(t).
- 5.2.5 d(Δψ)/dt = ω̂Δψ + e^{−γ}(Δω Θ + Δξ), so |d(Δψ)/dt| ≤ C sL B. Hence |Δψ(t,x′) − λx′^α| ≤ C s_*L(s_*)B, and B ≤ 2|λ|x^α for small s_*.
- 5.2.6 Fix s_* so small that the error is at most 2^{−α−1}|λ|x^α. For x′ in [x/2, x]: |ΔΘ| ≥ 2^{−α−1}|λ|x^α e^{γ(t)} =: Z. Since x ≥ c s_* e^{−(1−γ̄)t}, Z ≥ c exp((γ̄ − α(1−γ̄))t) → ∞.
- 5.2.7 Then η̂(t, s_*) ≥ c s_*(Z − M)² → ∞ at fixed s_*. But η̂ < 1 without trapped spheres. Contradiction. ∎
5.3 Relation to C99: the literal function g of Theorem 3.1 gives only α < γ̄/(4 + 20γ̄) ≤ 1/24 for γ̄ ≤ 1. For the k-family γ̄ = k², and Theorem A gives exactly the exponent k²/(1−k²) of Li's Theorem 1.2.
5.4 **Lemma B [D].** Assume H1, H3 with any γ̄, |κ − κ₀| ≤ C|s|^δ near the cone on the inner side (some δ > 0), and that every ingoing ray inside the cone reaches a regular center before O. Then γ̄ ≤ 1. Proof: on the cone ∂β/∂s = 2 − κ₀, so |s| ≤ C|s₀|e^{F(t)} while |s| is small. If γ̄ > 1, F → −∞ exponentially integrable, the bootstrap closes, |s| stays small for all t, and the ray never reaches the center. ∎
 So the 2+1 route (a blueshift that beats all powers) is not available in 3+1 for such singular points.
5.5 Smoothness reached. x₊^α is C^j in θ for α > j. So Theorem A gives instability inside the class θ in C^j if γ̄ > j/(j+1). For θ in C¹ it needs γ̄ > 1/2. The threshold solution has γ̄ ≈ 0.388, exponent ≈ 0.63: exterior perturbations with φ in C^{1,α}, α < 0.63, trap it (given H1–H3 for it), and smoother exterior perturbations decay in the linear analysis on the cone.
5.6 Why the smooth case resists. The j-th transversal derivative of θ on the cone has linear rate γ̄ − j(1−γ̄). The rate at j = 0 is suppressed by the resonance condition. For j ≥ 1 it is negative when γ̄ < 1/2. So a smooth instability has no local source on the cone; it is an eigenvalue of the interior problem. The sign argument of Section 3 uses c ≠ 0, the kink of the background. For a background that is smooth at the cone, S and T are admissible, F(−1) = 0, and the argument is empty. Observation 4 of the brief is correct.
- Correction (2026-12-29, REVIEW_A.md 6.3): the source term for j ≥ 1 is absent only if γ̄ < 1/2. For the smooth self-similar solution at k² = 0.576, 2γ̄ − 1 = 0.152 > 0, and the first transversal derivative has a growing mode on the cone.
5.7 **Conjecture S [U].** Let a non-flat orbit of the rescaled flow be self-similar or echoing, smooth across its past cone, with a regular center. Then the linearized flow on smooth interior perturbations, modulo gauge and the solutions S and T, has top exponent ≥ 2⟨μ/(1−μ)⟩ = 2⟨ζ²⟩ > 0.
- 5.7.1 Evidence: one smooth example (the threshold solution, 2.67 against 0.78), and the k-family if the smoothness hypothesis is relaxed to C^{1,κ}.
- 5.7.2 First test: a second smooth solution, for example an echoing solution with k-twist or the threshold solution in other dimensions with the same cone identity. One example below the bound refutes it.
- 5.7.3 I have no proof and no mechanism that gives the constant 2 beyond small k.
5.8 Conditional route to level 3, and where the classification enters.
- 5.8.1 Theorem A needs no classification, only H1–H3 for the given orbit. That every singular point satisfies H1–H3 is not known.
- 5.8.2 Infinite blueshift for every singular point (An–Chen–He, unchecked) gives γ → ∞, not linear growth and not H1 or H2.
  - Correction (2026-12-29, REVIEW_A.md 2.3.1 and 5.3.2): arXiv:2612.33501 gives γ → ∞ on the past cone and also H1, for absolutely continuous data. It does not give linear growth (H3) or H2.
- 5.8.3 A smooth theorem needs (i) recurrence or a compactness classification of the rescaled orbits, (ii) Conjecture S or a substitute, (iii) a nonlinear step from the growing mode to trapping or dispersal. Steps (i) to (iii) are all open.
- 5.8.4 A stable smooth naked orbit is consistent with everything proved here. Nothing in the cone hierarchy forbids it if γ̄ < 1/2.
5.9 Respect for the threshold set. Data on the threshold do form naked singularities, so no argument may exclude them. Theorem A excludes only λ ≠ 0 on each line, and the resonance condition is the one scalar equation that the threshold data satisfy. Theorem K gives a growing mode, so orbits with zero mode coefficient can still converge to the background.

## 6. Self-attack

6.1 Gauge. γ̄ and ⟨ζ²⟩ use r, μ, φ on the past cone of O and are invariant. The separation rate 1 − γ̄ of rays is a rate of a coordinate-type perturbation (a shift of the cone), not of a physical mode. The rate 2.67 is measured at the center at equal proper time before the background's u*. A shift of the accumulation time alone would grow at rate 1 in T. The measured rate agrees with the independent exponent 1/0.375.
6.2 Shift along the family. In the k-family a change of k grows only linearly in s relative to the background, and S and T are at σ = −1. The mode at σ* > −1 is none of these. For the threshold solution there is no parameter.
6.3 Signs. Exterior perturbations trap for both signs, because η depends on θ² and the interior is unchanged. The interior mode changes μ on the cone at first order, so the two signs can act oppositely (4.7). The two facts do not conflict. The claim "one side traps, the other side disperses" is numerical only.
6.4 Function class. Theorem A uses perturbations of finite regularity. Theorem K gives a mode that is C¹ at the cone, with the regularity of THEOREM L4, for a background that is only C^{1,κ}. Neither is a statement about smooth data.
6.5 Hypothesis H2 is on the exterior of the background. For the threshold solution it is supported by the numerics of others and by smoothness across the cone, not proved here.
6.6 The proof of Theorem A uses H3 for the geometric sum in 5.2.2. If γ grows sublinearly or irregularly, the exponent must be replaced by limsup conditions; I did not write this version.
6.7 Rough data. The conclusion for low α agrees with Christodoulou and Li. With dust, stable naked singularities exist (Christodoulou, quoted by Cicortas). The argument uses θ² in the mass flux and the linear amplification of θ, which dust does not have, so it does not claim anything for dust.
6.8 Numerical limits. One code, double precision, three usable echoes. The value of γ̄ depends on the start of the backward tracing: starts farther from the periodic orbit give 0.29 to 0.38 in the last window, before the contraction acts. I selected the start for which the windows agree; the averages from the other starts approach 0.38 backward in time.
6.9 The conflict with the remark in gr-qc/0304070 (2.7) is not resolved. If U̅₀² > 1/2 in the same normalization were right, γ̄ would exceed 1, against Lemma B and three measurements.
- Correction (2026-12-29, REVIEW_A.md Section 4): this conflict is now resolved. The remark is wrong; see the correction in 2.7.

## 7. Not verified

- 7.1 Sections 3.2–3.3, 5.2, 5.4: one author, no second reader, not machine-checked, except the identities in check_c_sign.py.
- 7.2 Lemma U and the mode system are taken from THEOREM.md.
- 7.3 Explicit constants in 3.3.1 and 3.3.5.
- 7.4 Extension of Lemma L4 to 1 < e₂ < 1 + κ, and the resulting statement about SZ and Z for all small k.
- 7.5 Uniqueness of σ* and the bounds 2k² ≤ σ* + 1 ≤ 2.11k² (numerical).
- 7.6 H1–H3 for the threshold solution; H1–H3 for general singular points.
  - Correction (2026-12-29, REVIEW_A.md 6.4): H1 is no longer open for first singular points. H3 is open for general singular points.
- 7.7 The proof of An–Chen–He; Christodoulou 1993 (proof and constant of the extension criterion); Liu–Li; An–Zhang; Dafermos's survey: not read.
- 7.8 The dispersal side for the k-family (low resolution).
- 7.9 Conjecture S.
- 7.10 Novelty: short searches only; Zenodo coverage is weak.

## 8. Files

evo.py (evolution), controls.py/.json, critical.py (threshold search), analyze.py, cone.py, growth.py, check_c_sign.py/.log, large_sigma.py/.json, endpoint_checks.py/.log, k_family_nonlinear.log. ops_*.npz are cached matrices. Run with .venv/bin/python; order: critical.py 200 0.35 3 1e-6, analyze.py (same arguments), cone.py 200_0.35_3.0, growth.py 200 0.35 3 1e-6 2.792084830493039.
