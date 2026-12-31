# Strong cosmic censorship: exploratory attack (2026-12-30)

> **Prior-work note (2026-12-30, PRIOR_WORK_4.md F).** Luk–Oh arXiv:1501.04598, Theorem 1.10, already proves (linear case) that regularity on one ray at the Cauchy horizon implies polynomially weighted decay on the event horizon. Only the exponential rate and the nonlinear setting of Theorem 1 remain candidates for novelty; the novelty statement in 1.8 must change. Kehle–Van de Moortel arXiv:2105.04604 (oscillating horizon data) is relevant to Theorem 2 and is not cited here.

One author (AI), no second reader. Scripts and results: `scc/`.
Labels: PROVED (every step is here; checked by the author only), CITED (opened = I read the statement in the source), NUMERICAL (double precision, not certified), REFUTED, HEURISTIC, CONJECTURE, UNVERIFIED (not opened, or seen only as an abstract or title).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem 1.** Spherical Einstein–Maxwell–real scalar field, charge not zero. If the scalar field has finite transversal energy at **one** point of the Cauchy horizon, then the field on the event horizon decays **exponentially** in L². No lower bound on the tail is assumed. | PROVED (Section 4) |
| 1.2 | **Corollary.** The polynomial lower bound (5.15) in Luk–Oh Theorem 5.5 can be replaced by "the field on the event horizon does not decay exponentially in L²". The blow-up conclusions (5.18) and (5.19) then hold. | PROVED from 1.1 and cited inputs (4.9) |
| 1.3 | **Theorem 2.** On fixed Reissner–Nordström there are solutions with polynomial decay on the event horizon and infinite transversal energy at every point of the Cauchy horizon, but with φ **constant along the Cauchy horizon**. So a lower bound on the size of the horizon field does not give conclusion (2) of Luk–Oh–Shlapentokh-Rothman Theorem 4.1. | PROVED, linear, C¹ at the event horizon (Section 5) |
| 1.4 | Nonlinear evolution shows the same effect. Slow and oscillating data with equal envelopes both give strong transversal blow-up. The mass function reaches 25.2 for slow data and 1.0002 for oscillating data at the same place. | NUMERICAL (5.6) |
| 1.5 | "Mass inflation is monotone, or convex, in the amplitude of the horizon data" is **false** for large oscillating data. The mass on one fixed ray falls by a factor of about 10⁵ while the amplitude grows by 3.3. | REFUTED, NUMERICAL (Section 6) |
| 1.6 | If the mass stays bounded and the horizon field does not decay exponentially, then φ and r are constant along the Cauchy horizon. | PROVED (4.10); essentially known |

1.7 **Plain meaning.** A charged spherical black hole can have a regular inner horizon only if its outer horizon becomes quiet exponentially fast. Real tails are polynomial, so a regular inner horizon needs very special data. The mass is a different question: rapidly oscillating radiation can make the inner horizon singular without making the mass infinite.

1.8 **Novelty.** Generic C² censorship and generic mass inflation in this model were already known (Section 2.2). Theorem 1 does not prove a new generic statement. It removes the tail lower bound from the interior step. I found no earlier statement of Theorems 1 and 2 in 8 web searches, 3 arXiv queries, 3 Zenodo queries, 1 GitHub query, and 2 citation lists (one returned empty). This search is not complete.

## 2. The frontier

### 2.1 Formulations
"The maximal development is future-inextendible" in one of these classes:
- **C⁰**: no extension with a continuous metric.
- **Christodoulou's class**: no extension with a continuous metric and Christoffel symbols in L²_loc. This is the lowest known regularity in which weak solutions are defined.
- **C²**: no extension with a C² metric. Lipschitz (C^{0,1}_loc) lies between them.

### 2.2 Spherical Einstein–Maxwell–scalar field

| result | source | status |
|---|---|---|
| Cauchy horizon exists and is C⁰-extendible, so the C⁰ form is false when the charge is not zero | Dafermos; Dafermos–Rodnianski; stated as Theorem 1.4 in Luk–Oh I | CITED through Luk–Oh I (opened) |
| Mass inflation if abs(∂_vφ) ≥ c v^{−p}, p < 9, on the event horizon | Dafermos; stated as Theorem 1.11 in 2201.12294 | CITED through that paper (opened) |
| C² form true for an open and dense set, two-ended data. Generic condition: 𝔏_{(ω₀)∞} ≠ 0 at both ends. Each datum outside the set lies on a one-parameter family that is generic at every other parameter value | Luk–Oh I, 1702.05715, Theorem 3.14 | CITED, opened |
| 𝔏 ≠ 0 implies ∫v^α(∂_vφ)² = ∞ on the event horizon for α > min(2ω₀+1, 7) | Luk–Oh I, Theorem 6.1 | CITED, opened |
| (5.15), a polynomially weighted integral of (∂_vφ)² on the event horizon is infinite, implies ∫(∂_Vφ)²/Ω² dV = ∞ and ∂_Vr/Ω² → −∞ at the Cauchy horizon | Luk–Oh I, Theorem 5.5 | CITED, opened |
| Mass inflation under averaged upper and lower bounds and a better bound for T²φ | Luk–Oh–Shlapentokh-Rothman, 2201.12294, Theorems 1.12 and 4.1 | CITED, opened |
| The needed exterior decay holds for compactly supported data, hence generic mass inflation | Gautam, 2412.17927 | CITED, introduction opened |
| Charged field: C² inextendibility and classification into static and dynamical Cauchy horizons, under decay assumptions | Van de Moortel, 2001.11156, Theorems A–C | CITED, opened |
| Christoffel symbols in L^s, s > 1, spherical extensions | Cameron–Sbierski, 2609.05167 | abstract only |
| The same without symmetry of the extension | Zenodo 25084916 | probably AI-assisted according to LIT.md; abstract only |

**The generic condition.** 𝔏 = 0 is one real equation at each end. So the possible exceptional set in Luk–Oh is given by one equation per end (codimension one). Theorem 1 replaces it by exponential decay on the horizon. In linear theory I expect that this needs every coefficient of the late-time expansion to vanish (HEURISTIC).
- **Conjecture 2.1.** In this model, the data with a regular Cauchy horizon at one end lie in a set of infinite codimension. CONJECTURE. The missing part is in the exterior.

### 2.3 One-ended collapse, charged scalar field
- Van de Moortel, 1912.10890, Theorem A (opened): if the Hawking mass blows up on one trapped cone and φ and Q are bounded there, the Cauchy horizon attached to i⁺ cannot close the spacetime. Theorem C of 2001.11156 (opened): C² inextendibility if CH_Γ, the Cauchy horizon that starts at the center, is empty.
- 2504.12370 and 2510.07431 (abstracts): spacelike and null singularities coexist, in local and in asymptotically flat examples.
- **Open:** CH_Γ is empty for generic data.

### 2.4 Vacuum, asymptotically flat
- C⁰ stability of the Kerr Cauchy horizon: Dafermos–Luk, 1710.01722, stated as Theorem 1.7 in 2201.12294 (that statement opened). With exterior stability for the full subextremal range (Hintz, 2606.28253, preprint, UNVERIFIED), the C⁰ form is false.
- Conditional blow-up near i⁺: Gurriaran, 2603.17911 (Lipschitz, abstract), and Luk–Sbierski, 2604.04877 (title and LIT.md).
- Lipschitz inextendibility of weak null singularities without symmetry: Sbierski, 2409.18838 (abstract).
- Generic result in Christodoulou's class near one fixed Kerr spacetime: openai/math family 264, an AI preprint without a verdict (from LIT.md, not opened here).
- UNVERIFIED here (titles only): Schwarzschild is C⁰-inextendible (Sbierski 1507.00601). Linear theory on Kerr and Reissner–Nordström interiors (Hintz 1512.08003; Luk–Oh 1501.04598; Kehle–Shlapentokh-Rothman 1804.05438; also Franzen, Luk–Sbierski, and Dafermos–Shlapentokh-Rothman).

### 2.5 Cosmological constant and extremality
- Λ > 0: the linear criterion for finite energy is β = α/κ₋ > 1/2 (Hintz–Vasy 1512.08004; Cardoso et al. 1711.10502). Near-extremal Reissner–Nordström–de Sitter violates the Christodoulou form at the linear level. Kerr–de Sitter does not (Dias et al. 1801.09694). Rough data restore it at the linear level (Dafermos–Shlapentokh-Rothman 1805.08764). A nonlinear spherical version is Rossetti 2506.08075, conditional on Price-law bounds. All from abstracts, titles, or LIT.md.
- Zenodo 25663791 (2026-12-26) claims failure for an open set of smooth Einstein–Maxwell data with Λ > 0. UNVERIFIED. Several Zenodo and GitHub items of November and December 2026 claim certified linear results for Reissner–Nordström–de Sitter and Kerr–de Sitter. UNVERIFIED.
- Λ < 0: Kehle 1812.06142 (boundedness and continuity on Reissner–Nordström–AdS). For Kerr–AdS a Diophantine condition is reported. UNVERIFIED.
- Extremal formation and critical behavior: Kehle–Unger 2211.15742 and 2402.10190 (titles and LIT.md).
- S³ Gowdy, C², residual set: 2612.31023 (abstract; 12 days old).

### 2.6 Open problems, closest first (my order)
1. Conjecture 2.1. The interior part is Theorem 1.
2. Mass inflation for data that satisfy only size bounds. Theorem 2 shows that a frequency condition is necessary, at least in linear theory.
3. Christodoulou's form for this model without symmetry of the extension (claimed, UNVERIFIED).
4. The quantitative horizon assumptions for the charged and massive field, for large data.
5. Nonlinear failure, or not, for Λ > 0 (claimed, UNVERIFIED).
6. Kerr: a nonlinear Price law with lower bounds, or a method without it. Then a global statement.
7. CH_Γ is empty for generic one-ended data.

## 3. Setting for the proofs

3.1 Metric −Ω²dU dv + r²dσ², charge e ≠ 0, normalization of Luk–Oh. Write λ = ∂_vr, ν = ∂_Ur, 1−μ = −4λν/Ω², ϖ = (r/2)(1 − (1−μ) + e²/r²), κ = −Ω²/(4ν). So λ = κ(1−μ).

3.2 **Identities.** All are verified symbolically from the field equations (`scc/ident.py`). With α = rφ_v, β = rφ_U, Z = φ_U/ν, F = 2κ(ϖ − e²/r)/r²:
- (3.1) ∂_Uα = −λβ/r, ∂_vβ = −να/r.
- (3.2) ∂_U log κ = rφ_U²/ν, ∂_vϖ = α²/(2κ), ∂_Uϖ = (1−μ)β²/(2ν).
- (3.3) ∂_v log|ν| = F, ∂_v(rν) = (Ω²/4)(e²/r²−1), ∂_U(rλ) = (Ω²/4)(e²/r²−1).
- (3.4) ∂_v(λ/Ω²) = −rφ_v²/Ω².
- (3.5) ∂_U∂_v log Ω² = Ω²/(2r²) − Ω²e²/r⁴ + 2λν/r² − 2φ_Uφ_v.
- (3.6) ∂_vZ = −(F + λ/r)Z − φ_v/r.
- (3.7) ∂_v log Ω² = F + D, D = ∂_v log κ, ∂_UD = ν[λZ² + 2rZ∂_vZ + rZ²F].

3.3 **Hypotheses (H).** The solution is C² on [0,U₀]×[V₀,∞), with r > 0 and ν < 0. U = 0 is the event horizon, with κ(0,v) = 1. As v → ∞, r(0,v) → r₊ and ϖ(0,v) → ϖ₊ > |e|, where r_± = ϖ₊ ± (ϖ₊²−e²)^{1/2}. The horizon field f(v) = α(0,v) satisfies |f| ≤ Cv^{−p} for some p > 1. Take p < 2 without loss of generality.
- k_± = (r₊−r₋)/(2r_±²). Then k₊ < k₋ and r₋ < |e| < r₊.
- This v is half of the usual advanced time t + r*. So the rate k₋ below is the rate k₋/2 in usual time, that is β = 1/2.

3.4 **The Reissner–Nordström problem.** λ₀(r) = 1 − 2ϖ₊/r + e²/r², ρ′(s) = λ₀(ρ(s)), p₀ = −λ₀(ρ)/ρ > 0. Label ingoing positions by w so that r = ρ(v−w). Put b = rφ_U·|dU/dw|. Then (3.1) is
- (3.8) ∂_wα = −p₀(v−w)b, ∂_vb = p₀(v−w)α.
- p₀ ≤ Ce^{2k₊s} for s ≤ 0, and p₀ ≤ Ce^{−2k₋s} for s ≥ 0.
- For α = e^{zv}Φ(s), b = e^{zv}Ψ(s), s = v−w: Φ′ = p₀Ψ, Ψ′ + zΨ = p₀Φ, with Φ(−∞) = 1 and Ψ(−∞) = 0. Define **T(z) = Φ(+∞)** and **R(z) = lim_{s→∞} e^{zs}Ψ(s)**.
- With G = e^{zs}Ψ: Φ′ = p₀e^{−zs}G, G′ = p₀e^{zs}Φ. For real z = −a with 0 ≤ a < 2k₊, the coefficients p₀e^{as} and p₀e^{−as} are integrable (a < 2k₊ < 2k₋). So the iteration converges.
- The iteration has nonnegative kernels and is invariant under translation in (w,v). So T(z) = 1 + ∫₀^∞k(t)e^{−zt}dt for Re z > −2k₊, with k ≥ 0 and ∫k e^{at}dt = T(−a) − 1 < ∞ for 0 ≤ a < 2k₊.

3.5 **Lemma 1 [PROVED].** |T(z)| ≥ 1 for Re z ≥ 0.
- *Proof.* By the equations in 3.4, d/ds(|Φ|² − |Ψ|²) = 2Re(p₀ΨΦ̄) − 2Re(Ψ̄(p₀Φ − zΨ)) = 2Re(z)|Ψ|² ≥ 0. The value at s = −∞ is 1. So |Φ(∞)|² ≥ 1. ∎
- On the imaginary axis |T|² = 1 + |R|². This is a known conservation law. Remark 1.5 of 2201.12294 uses it at zero frequency.

3.6 **Lemma 2 [PROVED].** Let 0 < a < 2k₊ with C_a := sup{1/|T(z)| : Re z > −a} < ∞. Let 0 ≤ V < N and f ∈ L²(V,N). Then ‖f‖ ≤ C_a‖f + k∗f‖ in the norm (∫_V^N e^{2av}|·|²dv)^{1/2}. The condition on C_a holds for all small a.
- *Proof.* Let g = f + k∗f on [V,N] and g = 0 for v > N. Solve f̃ + k∗f̃ = g on [V,∞). By causality and uniqueness f̃ = f on [V,N]. For large B, ∫k e^{−Bt} < 1, so e^{−Bv}f̃ ∈ L², and its Laplace transform on Re z = B is ĝ/T. The function ĝ is entire, because g has compact support. T is analytic with |1/T| ≤ C_a on Re z > −a. So ĝ/T lies in the Hardy space H² of this half-plane, with norm at most C_a times the norm of ĝ. The Paley–Wiener theorem gives the estimate.
- Small a: for −a ≤ x ≤ 0, |T(x+iω) − T(iω)| ≤ ∫k(e^{at}−1)dt → 0 as a → 0. With Lemma 1, |T| ≥ 1/2 there. ∎

3.7 **Lemma 3 [PROVED].** Let (𝒦₀g)(w,v) = ∫_w^∞dw″p₀(v−w″)∫_V^vdv′p₀(v′−w″)g(w″,v′). In the norm ‖g‖_X = (∫_V^N e^{2av}sup_w|g(w,v)|²dv)^{1/2}, for 0 ≤ a < 2k₊, 1−𝒦₀ is invertible, and the norm of the inverse is at most T(−a).
- *Proof.* The kernel is nonnegative. Let ḡ(v) = sup_w|g(w,v)|. Then |Σ𝒦₀ⁿg|(w,v) is at most Σ𝒦₀ⁿḡ at w = −∞, which is at most ḡ + k∗ḡ. Young's inequality in the weighted space gives the factor 1 + ∫k e^{at}dt = T(−a). ∎

## 4. Theorem 1

4.1 **Theorem 1 [PROVED].** Assume (H), inf_v r(U₀,v) > 0, and ∫^∞φ_v²/Ω² dv < ∞ on the ray U = U₀. Then there is a > 0 with **∫^∞e^{2av}f(v)²dv < ∞**. Every a < min(k₋, 2k₊) with C_a < ∞ in Lemma 2 is allowed.
- NUMERICAL: for e/M = 0.6, 0.8, 0.9, 0.95, 0.99, and 0.999, a root search found no zero of T with −0.99·2k₊ < Re z < 0 (`scc/linear.json`).

Constants: C depends on the parameters and p. C_δ depends also on δ. C₀ depends on the solution. First choose δ small, then v₁ large, then U₁ ≤ U₀ small.

4.2 **Step 1: near the event horizon, r ≥ r₊−δ.**
- On U = 0, F + λ/r → 2k₊ > 0 and f = O(v^{−p}). So (3.6) gives |Z(0,v)| ≤ Cv^{−p} for large v. Also ϖ₊ − ϖ(0,v) = ½∫_v^∞f² ≤ Cv^{1−2p}.
- Fix v₁. By continuity choose U₁ so that on v = v₁, U ≤ U₁: |Z| ≤ 2Cv₁^{−p}, and r, ϖ, κ are as close as needed to their values at U = 0.
- Let 𝓡 be the set of (U,v), U ≤ U₁, v ≥ v₁, with r(U,v′) ≥ r₊−δ for v₁ ≤ v′ ≤ v. Since ν < 0, it contains (U′,v) for U′ < U. Bootstrap |Z| ≤ 1 there. At fixed v, ∫|ν|dU ≤ 2δ. So by (3.2), |log κ| ≤ Cδ sup Z² and |ϖ − ϖ(0,v)| ≤ Cδ sup Z². By (3.1), |α − f| ≤ ∫|λ||Z||ν|dU ≤ Cδ² sup_{U′≤U}|Z(U′,v)|.
- For small δ, F + λ/r ≥ k₊. With 𝒵(v) = sup|Z(·,v)|, (3.6) gives 𝒵(v) ≤ Cv₁^{−p}e^{−k₊(v−v₁)} + C∫_{v₁}^ve^{−k₊(v−v′)}(v′^{−p} + δ²𝒵(v′))dv′. For small δ this gives **𝒵, |α| ≤ Cv^{−p}** in 𝓡, and the bootstrap closes.
- In 𝓡, |ν| grows at least like e^{k₊(v−v₁)}. So every ray 0 < U ≤ U₁ leaves 𝓡.

4.3 **Step 2: r₋+δ ≤ r ≤ r₊−δ.** Here λ₀ ≤ −c(δ).
- Bootstrap κ ≥ ½ and ϖ near ϖ₊. Then λ ≤ −c(δ)/4, and a ray crosses the region in time at most C_δ. Let Y(q) = sup of v^p|Z| over points with r ≥ q. For q₁ > q₂, (3.6) and |α − f| ≤ C sup|Z| (sup over the same v and larger r) give Y(q₂) ≤ C_δY(q₁) + C_δ(q₁−q₂)(1 + Y(q₂)). Finitely many small steps give **|Z|, |α| ≤ C_δv^{−p}**, |κ−1| ≤ C_δv^{−2p}, and |ϖ−ϖ₊| ≤ C_δv^{1−2p}. The bootstrap closes for large v₁.
- So each ray 0 < U ≤ U₁ meets Γ = {r = r₋+δ} at exactly one time w(U). On Γ, dw/dU = −ν/λ < 0. The map w sends (0,U₁] onto [w₁,∞). Use w as the label of rays. Put n = |ν||dU/dw|, b = β|dU/dw|, and ω² = Ω²|dU/dw| = 4κn. On Γ, n = |λ| ≤ Cδ.
- From (3.7) and D(0,v) = 0: |D| ≤ C_δv^{−2p} for r ≥ r₋+δ.

4.4 **Step 3: the blue-shift region 𝓑 = {w₁ ≤ w ≤ v}.** Fix ε > 0 and c = 2k₋ − ε. Claim: for δ small (depending on ε) and v₁ large,
- (4.1) |α| ≤ Kv^{−p}, r ≥ ¾r₋, ω²(w,v) ≤ Cδe^{−c(v−w)}, |λ| ≤ Cδe^{−c(v−w)} + CK²v^{−2p}.

*Signs.* λ < 0 on Γ. By (3.4) λ/Ω² is nonincreasing in v, so λ < 0 in 𝓑. Since r < |e|, (3.3) shows that r|ν| is nonincreasing in v, and that rλ is nondecreasing in U. So, with the bootstrap bound on r, n ≤ Cδ and |λ| ≤ Cδ in 𝓑.

*Bootstrap* on w₁ ≤ w ≤ v ≤ v\*: |α| ≤ Kv^{−p} and r ≥ r₋/2.
- (a) ∂_vb = nα/r, and |b| ≤ C_δw^{−p} on Γ. So |b(w,v)| ≤ C_δw^{−p} + CδK min((v−w)w^{−p}, w^{1−p}).
- (b) Integrate (3.5) in U from Γ. The sum of the Ω² terms is negative, because e²/r² > 1. The term 2λν/r² contributes at most Cδ∫n dw′ ≤ Cδ. The last term contributes at most CKv^{−p}∫_{w₁}^v(C_δ+CK)w′^{1−p}dw′ ≤ C_δ(1+K)²v^{2−2p}. This is small for v₁ large, because p > 1. On Γ, ∂_v log Ω² = F + D = −2k₋ + O(δ) + o(1). So **∂_v log Ω² ≤ −c in 𝓑**. This gives the bound for ω².
- (c) From (3.4), |λ|(w,v) = |λ|(w,w)Ω²(w,v)/Ω²(w,w) + ∫_w^v(α²/r)(w,v′)Ω²(w,v)/Ω²(w,v′)dv′ ≤ Cδe^{−c(v−w)} + CK²v^{−2p}. Integrate in v: r ≥ r₋ + δ − Cδ − CK²w₁^{1−2p} ≥ ¾r₋.
- (d) α(w,v) = α(v,v) + ∫_w^v(|λ|/r)b dw′. Insert (a) and (c). The part with e^{−c(v−w′)} is at most Cδ(C_δ+CδK)v^{−p}. The part with K²v^{−2p} is at most C_δK²(1+K)v^{−2p}·v^{2−p} = C_δK²(1+K)v^{2−2p}·v^{−p}. So |α| ≤ (C′_δ + Cδ²K + o(1))v^{−p}. Take δ with Cδ² ≤ ¼, then K = 4C′_δ, then v₁ large. All bootstrap bounds improve strictly. ∎(4.1)

4.5 **Step 4: from U₀ back to U₁.** Consider the strip U₁ ≤ U ≤ U₀, v ≥ w₁. Here r ≤ r₋+δ < |e| and r ≥ inf r(U₀,·) > 0.
- |ν| ≤ C₀, since r|ν| is nonincreasing in v. By (3.4) and the hypothesis, |λ| ≤ XΩ² on U₀ for some X. By (3.4), λ changes sign at most once on that ray, and r is bounded, so ∫|λ|(U₀,v)dv < ∞.
- rλ is nondecreasing in U. So L(v) := sup_{strip}|λ| ≤ C₀(|λ|(U₁,v) + |λ|(U₀,v)), and L ∈ L¹(dv) by (4.1).
- Let A(v) = sup_{strip}|α|. By (3.1), |β| ≤ C₀(1+∫^vA) and A ≤ |α(U₁,v)| + C₀L(v)(1+∫^vA). Gronwall's lemma gives A ∈ L¹(dv), and β is bounded.
- By (3.5), ∂_v log Ω²(U,v) ≤ −c + C₀(L + A)(v). So Ω² ≤ C₀e^{−cv} in the strip.
- So |λ|(U₀,v) ≤ C₀e^{−cv}. Integrate ∂_U(rλ) backward from U₀: |λ| ≤ C₀e^{−cv} in the strip, and in 𝓑
 (4.2) |λ|(w,v) ≤ C₀e^{−cv} + Cδe^{−c(v−w)}.
- Finally ∫e^{cv}φ_v(U₀,v)²dv ≤ C₀∫φ_v²/Ω²dv < ∞, and |α(U₁,v) − α(U₀,v)| ≤ C₀e^{−cv}. So h(v) := α(U₁,v) satisfies ∫e^{2av}h² < ∞ for a < c/2.

4.6 **Step 5: comparison of kernels.** Let P = −λ/r and Q = n/r as functions of (w,v), w ≥ w₁, on both sides of Γ. For V ≥ w₁ and v ≥ V, (3.1) gives
 (4.3) α = f + B + 𝒦α, (𝒦g)(w,v) = ∫_w^∞dw″P(w″,v)∫_V^vdv′Q(w″,v′)g(w″,v′), B(w,v) = ∫_w^∞P(w″,v)b(w″,V)dw″.
Let c₊ = 2k₊−ε and 0 < a < min(c/2, c₊).
- *Bounds.* For w ≥ v′: Q(w,v′) ≤ C_δe^{−c₊(w−v′)}, since n = |λ| ≤ Cδ on Γ, ∂_v log n = F ≥ c₊ in 𝓡 (δ small), and the crossing time of 4.3 is at most C_δ. For w ≤ v′: Q ≤ C. For w ≥ v: |P| ≤ C. For w ≤ v: (4.2). The kernels p₀(v−w) and p₀(v′−w) satisfy the same bounds without C₀.
- *Convergence.* Normalize ρ(0) = r₋+δ. For each S, P − p₀(v−w) and Q − p₀(v−w) tend to 0 uniformly on |v−w| ≤ S as v → ∞. For −S ≤ v−w ≤ 0: κ → 1 and ϖ → ϖ₊ uniformly by 4.3. So r and log n solve ordinary differential equations in v that converge to those of ρ and log|λ₀(ρ)|, with the same limits on Γ. For 0 ≤ v−w ≤ S: ∂_v log(rn) = −κ(e²/r²−1)/r ≥ −C, so n ≥ c_S > 0, and |b| ≤ C_Sw^{−p}. Then (3.2) gives κ → 1 and ϖ → ϖ₊ there also, and the same argument applies.
- *Operator norm.* Let k̃(v,v′) = ∫_{w₁}^∞|P(w,v)Q(w,v′) − p₀(v−w)p₀(v′−w)|dw for v ≥ v′ ≥ V. The part with |v−w| ≤ S and |v′−w| ≤ S has weighted size at most C_S·o(1). By the bounds, the rest is at most C_δ(1+v−v′)e^{−a′(v−v′)}e^{−ε′S} + C₀(1+v)e^{−cv}, with some a < a′ < min(c,c₊) and ε′ > 0. The Schur test with weight e^{a(v−v′)} gives ‖𝒦 − 𝒦₀‖_X ≤ ε(V), independent of N. Choose S, then V: ε(V) → 0.
- *The term B.* |b(w,V)| ≤ C_Ve^{−c₊(w−V)} for w ≥ V, since b = rZ·(−n) there, and b(w,V) is bounded for w₁ ≤ w ≤ V. With (4.2), |B| ≤ C_V(1+v)e^{−min(c,c₊)v}. So ‖B‖_X ≤ C_V, independent of N.

4.7 **Step 6: conclusion.** Restrict to V ≤ v ≤ N, so that all norms are finite. All operators are causal in v.
- (4.3) reads (1−𝒦₀)α = f + B + (𝒦−𝒦₀)α. For ε(V)T(−a) ≤ ½, Lemma 3 gives ‖α‖_X ≤ 2T(−a)(‖f‖ + ‖B‖_X).
- Evaluate α = (1−𝒦₀)^{−1}f + (1−𝒦₀)^{−1}(B + (𝒦−𝒦₀)α) at w = w₁. The first term is f + k∗f, except for the contribution of w″ < w₁. That contribution has a kernel of size at most Ce^{−2k₋(v+v′−2w₁)}, and its operator norm tends to 0 as V → ∞. So
 ‖f + k∗f‖ ≤ ‖h‖ + C(‖B‖_X + ε′(V)‖f‖), with ε′(V) → 0.
- Lemma 2 gives ‖f‖ ≤ C_a(‖h‖ + C‖B‖_X + Cε′(V)‖f‖). Choose V with C_aCε′(V) ≤ ½. Then ‖f‖ ≤ 2C_a(‖h‖ + C‖B‖_X). The right side does not depend on N. Let N → ∞. ∎

4.8 **Where the hypotheses are used.** p > 1: steps 4.4(b) and 4.4(d). Regularity at U₀: only in 4.5. Smoothness across the event horizon (Z bounded): the decay of b(w,V).

4.9 **Corollary [PROVED from Theorem 1 and cited inputs].** Take a two-ended admissible solution of Luk–Oh with ω₀ > 2 and e ≠ 0, and one of its Cauchy horizons. If ∫e^{2av}f² = ∞ for every a > 0, then (5.18) and (5.19) of Luk–Oh I hold at every u < u_CH.
- Inputs: Theorem 4.4 of Luk–Oh I (opened) gives |∂_vφ| ≤ Bv^{−min(ω₀,3)+η}, so p > 1. The change to the gauge κ = 1 is comparable. Subextremality is in their Section 4.1 (I saw the section title, not the statement). Theorem 5.5 there gives the continuous extension of r; I use r > 0 on the Cauchy horizon away from its end point.
- (5.18) is the negation of the hypothesis of Theorem 1. (5.19) follows from (5.18) by (3.4).
- For generic data this gives nothing beyond Luk–Oh. The gain is for data with 𝔏 = 0.

4.10 **Proposition 3 [PROVED; essentially known].** Assume (H), inf r(U₀,·) > 0, ϖ(U₀,·) bounded, λ(U₀,v) < 0 for large v, and f not exponentially decaying in L². Then φ and r are constant along the Cauchy horizon for 0 < U ≤ U₀.
- *Proof.* By Theorem 1 and (3.4), x := −λ/Ω² → ∞ on every ray 0 < U ≤ U₀. By (3.2), ϖ(U₀,v) − ϖ(U,v) = ∫_U^{U₀}2xβ²dU′. The left side is bounded. By 4.5, which holds here with L ∈ L¹ because r is bounded and λ(U₀,·) has one sign for large v, α ∈ L¹(dv) and β converges. By Fatou's lemma the limit of β is 0. So φ is constant along the Cauchy horizon. Then |β| ≤ C₀|ν|∫_v^∞A, because r|ν| is nonincreasing in v. By (3.2), log(1/κ) → 0 as v → ∞, so κ ≥ ½ for large v. Then |ν| = Ω²/(4κ) → 0, and r is constant. ∎
- This is the "static" Cauchy horizon of Van de Moortel 2001.11156. It is also described in the introduction of 2201.12294.

4.11 **Numerical checks** (`scc/nl.py`, `exps.py`, `exps2.py`). The code evolves the full nonlinear system.
- Reissner–Nordström: r at the Cauchy horizon is correct to 8e−7. Slope of log x for f ~ v^{−2}: 1.142. Expected 2k₋ − 2p/v: 1.160.
- Threshold test, e = 0.995, f ~ e^{−qk₋v}. Two step sizes agree to the digits shown:

| q | x at v = 30, 50, 70, 90 | slope of log x / k₋ | linear value |
|---|---|---|---|
| 0.6 | 1.205, 6.849, 47.27, 337.9 | 0.798 | 0.8 |
| 0.8 | 0.737, 1.904, 5.089, 13.68 | 0.401 | 0.4 |
| 1.0 | 0.476, 0.679, 0.895, 1.118 | 0.09 | 0 (linear growth of x) |
| 1.2 | 0.359, 0.396, 0.412, 0.419 | 0.007 | bounded |

- For e = 0.95, where 2k₊ < k₋, even f ~ e^{−1.6k₋v} gives blow-up. The field on the inner ray decays only like e^{−2k₊v}. Measured slope of log x: 0.594. Expected 2k₋−4k₊: 0.595. So exponential decay is necessary but not sufficient.

## 5. Theorem 2: singular Cauchy horizon with a constant field on it

5.1 **Theorem 2 [PROVED].** Fix 0 < |e| < M and p > 0. There is a spherically symmetric solution of □φ = 0 on the interior of Reissner–Nordström near i⁺ (all w ∈ ℝ, v ≥ V), C¹ up to the event horizon, such that
- (i) on the event horizon |f| ≤ Cv^{−p}, and ∫v^qf²dv = ∞ for q ≥ 2p−1;
- (ii) ∫e^{2k₋v}φ_v²dv = ∞ on every ray, that is, infinite transversal energy at every point of the Cauchy horizon;
- (iii) φ is constant along the Cauchy horizon.

5.2 **Lemma 4 [PROVED].** R continues to −4k₊ < Re z < 2k₋ with at most a simple pole, at z = −2k₊. On compact sets of Re z in (−4k₊, 0], |R(z)| ≤ Ce^{−θ|Im z|} for |Im z| ≥ 1, with some θ > 0.
- *Proof.* ρ is an analytic function of e^{2k₊s} near s = −∞ and of e^{−2k₋s} near s = +∞. So p₀ is analytic in a strip |Im s| ≤ θ with the same exponential bounds, and p₀ = c₁e^{2k₊s} + O(e^{4k₊s}) for Re s ≤ s₀.
- For Re s ≤ s₀ look for Φ = 1 + O(e^{4k₊s}) with G(s) = c₁e^{(2k₊+z)s}/(2k₊+z) + ∫_{−∞}^se^{zσ}(p₀Φ − c₁e^{2k₊σ})dσ and Φ = 1 + ∫_{−∞}^sp₀e^{−zσ}G dσ. The first integral converges for Re z > −4k₊. For s₀ negative enough this is a contraction, uniformly for |Im z| ≥ 1. It agrees with the solution of 3.4 for Re z > −2k₊, and it is analytic in z ≠ −2k₊. For Re s ≥ s₀ solve the linear system with integrable coefficients.
- For Im z > 0 use the line Im s = θ, for Im z < 0 the line Im s = −θ. The integrands decay at both ends, so the limits at +∞ are the same as on the real line. On these lines |e^{zs}| = e^{Re z·Re s}e^{−θ|Im z|}. So Ĝ = e^{θ|Im z|}G and Φ satisfy a system with bounds that do not depend on Im z. Hence |R| ≤ Ce^{−θ|Im z|}. ∎

5.3 **Lemma 5 [PROVED].** Let f₁ = χ(v)v^{−p}cos(v³), with χ smooth, χ = 0 for v ≤ V+1 and χ = 1 for v ≥ V+2. Its Laplace transform is entire (as a convergent oscillatory integral), and |f̂₁(−a+iω)| ≤ Ce^{C(1+|ω|)^{1/2}}, uniformly for a in compact sets.
- *Proof.* Write the cosine as two exponentials. Take e^{iv³}; the other is similar. Let V₂ = V + 2 + |ω|^{1/2}. On [V,V₂] the integral is at most CV₂e^{|a|V₂}. For the rest rotate to v = V₂ + te^{iπ/9}. There Im v³ ≥ 3V₂²t sin(π/9) + t³sin(π/3), and |e^{−zv}| ≤ e^{|a|(V₂+t)+|ω|t sin(π/9)}. Since V₂² ≥ |ω|, the integrand is at most Ce^{|a|V₂+|a|t−t³/2}. ∎

5.4 **Proof of Theorem 2.**
- Choose μ and a with 2k₊ < μ < a < min(2k₋, 4k₊). This is possible, since k₊ < k₋. Choose ψ ∈ C_c^∞ supported in v > V with ψ̂(−2k₊) ≠ 0, and f_a = f₁ + c₁ψ with f̂_a(−2k₊) = 0.
- Let φ₁ be the solution with α = f_a on the event horizon and b = 0 on v = V. It is smooth up to the event horizon. On the Cauchy horizon its b equals g(w) = (2πi)^{−1}∫R(z)f̂_a(z)e^{zw}dz over Re z = 0. By Lemmas 4 and 5, ĝ = Rf̂_a is analytic for −a ≤ Re z ≤ 0 (the pole is removed) and is O(e^{−θ|Im z|/2}) there. So g = O(e^{−aw}) as w → ∞.
- Let φ₂ have b = g on the Cauchy horizon and α → 0 as w → −∞: α₂ = (2πi)^{−1}∫ĝ(z)e^{zv}Φ₂(v−w;z)dz and b₂ = (2πi)^{−1}∫ĝ(z)e^{zw}G₂(v−w;z)dz, where Φ₂′ = p₀e^{−zs}G₂, G₂′ = p₀e^{zs}Φ₂, G₂(∞) = 1, Φ₂(∞) = 0. These satisfy (3.8).
- Move the line for α₂ to Re z = −μ. At +∞ the coefficient p₀e^{−zs} is integrable, since μ < 2k₋. For s ≤ 0, |G₂| ≤ C(1 + e^{(2k₊−μ)s})(1 + sup_{[s,0]}|Φ₂|), and p₀e^{μs}e^{(2k₊−μ)s} ≤ Ce^{4k₊s}. Gronwall's lemma bounds Φ₂, uniformly in Im z. So **|α₂(w,v)| ≤ Ce^{−μv}** for all w.
- *Regularity at the event horizon.* U = e^{−2k₊w} is a regular coordinate there. b₂e^{2k₊w} = g e^{2k₊w} − ∫_v^∞p₀(v′−w)e^{2k₊w}α₂(w,v′)dv′. The first term tends to 0. The kernel is at most Ce^{2k₊v′} and converges pointwise as w → ∞. Since μ > 2k₊, dominated convergence gives a continuous limit. So φ₂ is C¹ up to the event horizon.
- Put φ = φ₁ − φ₂ (real part). On the Cauchy horizon b = g − g = 0, which is (iii). On the event horizon f = f₁ + c₁ψ + O(e^{−μv}), which is (i).
- (ii): suppose that the integral is finite on one ray w₁. Use 4.6 and 4.7 on the fixed background, with 𝒦 = 𝒦₀ and h ∈ L²(e^{2av}dv) for a ≤ k₋. The term B is controlled, because b(w,V) = O(e^{−2k₊w}) as w → ∞. This gives ∫e^{2a₀v}f² < ∞ for some a₀ > 0, which contradicts (i). ∎

5.5 **Meaning.**
- In Theorem 4.1 of 2201.12294, the lower bound (5) alone does not give conclusion (2). Some bound such as (6) on T²φ is necessary. Their theorem is not contradicted: here ∂_vf is larger than f.
- The mechanism: the reflection coefficient is exponentially small at high frequency. For e = 0.95, |R(iω)| at ω/k₋ = 0, 2, 4, 6, 8 is 0.692, 0.0571, 2.7e−3, 1.2e−4, 5.4e−6. The fitted rate is between 1.51 and 1.57 times |ω|/k₋ for all six charges, near π/2. NUMERICAL.
- **Conjecture 5.1.** There are nonlinear solutions with (H), infinite transversal energy at every point of the Cauchy horizon, and bounded mass. CONJECTURE. By Proposition 3 their Cauchy horizon is static.

5.6 **Nonlinear test** (`scc/static.py`; e = 0.95, envelope 0.1(1+v)^{−2}, ray w = 10, v = 40; steps 0.02 and 0.01 agree to about 1 %).

| data on the event horizon | field along the Cauchy horizon / envelope, near w = 14 and 26 | x | ϖ |
|---|---|---|---|
| no oscillation | 0.86, 0.83 | 7.8e7 | 25.19 |
| cos(k₋v) | 0.18, 0.19 | 2.6e7 | 1.436 |
| cos(3k₋v) | 0.0105, 0.011 | 3.2e7 | 1.0006 |
| cos(v²/8) | 2.3e−3, 1.0e−4 | 2.3e7 | 1.0002 |

- The transversal blow-up x is comparable in all rows. The mass is not. At finite v this shows a strong delay of mass inflation, not its absence.

## 6. Amplitude lines: the ordering fails

6.1 Test: data s·f(v), φ constant on the initial ingoing cone, final mass 1. Quantities at a fixed ray and fixed v.

6.2 Small data (e = 0.95, at most 4.5 % of the mass falls in, 14 lines, 16 amplitudes each, one step size): on 12 lines x and ϖ − ϖ(0,v) increase with s, and x is convex in s. On these lines log x and log(1/κ) are not convex. Two lines fail: line 7 strongly, line 13 by a relative amount near 1e−4 that I did not check by refinement.

6.3 **Large oscillating data (e = 0.8, up to 17 % of the mass).** Rays are labeled by the area radius r = 1 on the initial cone, which is a geometric label. ϖ at v = 9:

| s/s_max | 0.1 | 0.2 | 0.3 | 0.4 | 0.6 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|---|
| random sum of cosines, step 0.005 | 4.3e15 | 4.0e16 | 8.2e16 | 6.7e16 | 4.5e15 | 4.6e14 | 4.3e11 |
| same, step 0.02 | 4.1e15 | 3.9e16 | 7.9e16 | 6.5e16 | 4.4e15 | 4.5e14 | 4.3e11 |
| e^{−v/2}sin 2v, step 0.005 | 2.2e15 | 2.1e16 | 4.5e16 | 4.2e16 | 4.3e15 | 4.4e14 | 3.1e12 |

- For f ~ (1+v)^{−2} without oscillation, ϖ increases on the first 9 amplitudes. The tenth run overflows.
- So monotonicity and convexity are false in general. REFUTED, NUMERICAL.

6.4 Reason (HEURISTIC). The asymptotic slope 2k₋ depends only on the final mass and the charge. The amplitude changes the time at which a given ray enters the blue-shift region. A delay Δ multiplies ϖ by e^{−2k₋Δ}, and k₋ = 3.75 here. This factor can dominate s².

6.5 Consequence: "the exceptional set is thin, by convexity in the amplitude" is not available in the interior.

## 7. What failed or was not done

1. **Mass inflation from non-exponential decay alone.** The exact failing step: from φ = constant on the Cauchy horizon one must recover f through division by R(iω). The factor 1/|R| grows like e^{(π/2)|ω|/k₋}. Theorem 2 shows that this obstruction is real.
2. **C^∞ version of Theorem 2.** The correction φ₂ contains terms that limit the regularity at the event horizon. I expect that more moment conditions repair this (HEURISTIC).
3. **Nonlinear version of Theorem 2.** Only the test 5.6. A proof needs a backward problem from a singular Cauchy horizon.
4. **Λ > 0.** I did not compute quasinormal modes or β, and I did not run the nonlinear amplitude question. Lemma 1 uses only the equality of the two coefficients in (3.8), so it should hold for Reissner–Nordström–de Sitter interiors. The analog of Theorem 1 would be: a regular Cauchy horizon forces a horizon rate of at least min(k₋/2, k₊) in usual time, unless T has a zero in between. This agrees with β = 1/2. HEURISTIC, not checked.
5. **Charged scalar field.** The transport system gets phases and lower-order terms, and the charge varies. Lemma 1 needs a new proof. Not attempted.
6. **C² inextendibility under the condition of 4.9.** Luk–Oh Theorem 5.7 probably uses (5.15) only through the blow-up statements. I did not check its proof.

## 8. What transferred from the weak-censorship work

- **Transferred:** the pair of first-order transport equations, and the method of random lines with refinement.
- **Exact blueshift formula.** The nearest analog is ∂_v log(r|ν|) = −κ(e²/r²−1)/r with κ = exp(−∫rφ_U²/|ν|dU). So the blueshift along a ray is a mean of an exponential of a transverse integral. But e²/r² − 1 changes sign at r = |e|, and there is no regular center to normalize at. I found no convexity statement from it.
- **Did not transfer:** convexity and amplitude ordering (Section 6). In the weak-censorship work they use the center and the absence of a length scale. The charge introduces a length scale.
- **Collar estimate and CH_Γ** (HEURISTIC). For the uncharged field, LIMITS.md reports that smooth data keep bounded scale-invariant derivatives in a collar around the past cone of the first singular point (no second reader). With a charged field, Q vanishes at the center like r³, so I expect the charge terms to be of lower order there. If the collar estimate survives them, a first singularity at the center of smooth charged collapse would have the same possible self-similar limits as in the uncharged case. This does not show that CH_Γ is empty. That needs the instability of naked singularities in the smooth class, which is open. So problem 2.6.7 is at least as hard as the local part of smooth spherical weak censorship.

## 9. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 has no fatal error | 88 % |
| Theorem 2 has no fatal error | 88 % |
| Theorem 1 is new in this form | 70 % |
| Theorem 2 is new in this form | 75 % |
| Conjecture 2.1 is true / provable with known exterior methods | 85 % / 40 % |
| Conjecture 5.1 is true / provable by a backward construction | 85 % / 55 % |
| Analog of Theorem 1 for a weakly charged field holds | 60 % |
| CH_Γ is generically empty in the smooth class: true / provable now | 85 % / 5 % |

## 10. Next step

**Most promising: Conjecture 2.1.** The interior part is done if Theorem 1 passes review. The exterior statement needed: for compactly supported data, exponential decay on the event horizon forces every coefficient of the late-time expansion to vanish, and these coefficients are independent functionals of the data. First check: compute the second and third linear coefficients on Reissner–Nordström as functionals of the data, and test their independence from 𝔏.

Before that, a second reader should check 4.4(b), 4.4(d), 4.6, 5.2, and 5.4. These steps carry the proofs.

## 11. Files and process notes

- `scc/ident.py` (identities), `linear.py` (T and R), `nl.py` (evolution), `exps.py`, `exps2.py`, `static.py`, `amp.py`, and `ampcheck.py`, with `.json` outputs. `amp.py` was stopped by its time limit after 3 of 16 lines. `ampcheck.py` stopped at an overflow in its last data family.
- The Python environment was deleted to keep the output small. To recreate it in `scc/`: `uv venv .venv && uv pip install --python .venv/bin/python numpy scipy sympy numba`.
- `scc/thm.py` extracts theorem statements. Downloaded papers were deleted.
