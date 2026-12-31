# Referee report on four claimed results: CSIGMA_NEAR, CSIGMA_LINEAR, EXTREMAL_FIRST, GAS_LIMIT (2026-12-31)

One referee (AI), one session. The referee did not write the four files, but this is one reading, not two.
Verdicts per step: **holds**; **holds after repair** (repair given here); **fails** (line named); **not checked**.
Scripts: `review_claimed/`. Repairs in this file are new and have themselves no second reader.

---

## 1. CSIGMA_NEAR.md

### 1.1 Table of steps

| step | verdict | reason or repair |
|---|---|---|
| Section 1, average of w over 𝒢 | holds after repair | "The conditions are convex" is true for the timelike cone. But at a point where the average lies in [0,2w₀] some w∘R can be negative, and there dw need not be timelike. Average φ(w∘R) with φ = 0 on (−∞,0], φ smooth, φ′ > 0 on (0,∞). The gradient is then a sum of future timelike covectors with nonnegative weights, not all zero where the average is positive. The coordinate τ must be averaged also, since an isometry that commutes with K can have the form (τ,y) ↦ (τ+f(y),Ry) |
| (N2) | assumption | 𝒢 must be compact. This is a hypothesis, or take a compact subgroup |
| 2.1 equation | holds | Γ(g₀) does not depend on τ, F(y,0,0) = 0 because g₀ is vacuum |
| Lemma 1, steps 1 to 3 | holds | Rederived: H log m = r−r̃+(1/T₁)∫r̃. Beyond the collar the flow must be extended |
| Lemma 1, step 4 | holds | Hβ+βB+B\*β = −4cβ+e^{4cT₁}\|P_{T₁}v\|²−\|v\|² rederived. The uniform exponent has now a source that I read: Morris, [1109.4615](https://arxiv.org/abs/1109.4615), appendix (quotation in 1.5). Submultiplicativity extends it from 𝒯 to orbit segments in D |
| (1.1), exponent k\* | holds | rate 1−(k−½)(1−κ) of (2.2) in [Lin], plus at most 2\|κ\| from the frame, rederived |
| (2.3) | holds | rate c+(s−s₁)ϱ′, and −2e² with the correct sign, since Hw > c′ and χ′ ≤ 0 |
| "(2.2) is stable, error C₀ηs against gain ϱ′s" | holds | this is the central idea, and it is correct. H log m is of degree 0, its change is ≤ C₀η |
| **Lemma 2, range s ≥ s₁+½** | **fails as stated, trivial repair** | 2.6 uses it at s = k₀−1, so it needs k₀ ≥ s₁+3/2 > k\*+½. For Kasner k\* = 7.5, k₀ = 8: no s₁ exists. Repair: nothing in the proof uses s₁+½. Read "s ≥ s₁". Then k₀ = 8 is correct |
| **Lemma 2, the calculus cited** | **citation insufficient, holds after repair** | The quoted theorem has ρ ∈ [0,1]. For [Op(q),T_λ], order s+1, it gives an error of order s, thus an error of order 2s in dV_s/dτ. This is the size of the main term, without small factor. The composition theorem with ρ = 2 is necessary, and λ, β allow it (the coefficients are C³, since k₀ > 5). Source and text in 1.5 |
| Lemma 2, boundary terms | holds, **now written** | 1.2 |
| 2.4 domains | holds after repair | c′T must cover the complete chain of lower orders in 2.6. Take c′T = w₀/2 and build the weights on Σ_{7w₀/4} (1.2, item 6) |
| 2.5, items 1, 3 | holds | ∂_τg_{0a} is an algebraic matrix symbol of degree 0 applied to the other data. Its factor is bounded by the condition number of β, and β does not depend on s. (2.5) is a sum of squares because χ_new ≠ 0 only where χ_old = 1 |
| 2.5, item 2 | holds | G_j must exist a little beyond T. (N1) gives T+1 |
| **2.6, item 2, "C₀ does not contain T"** | **holds after repair** | The formula for ∂²Ψ needs ‖Ψ−R_j‖_{C⁰}. (N2) compares consecutive charts of (N), but Ψ compares *G_j* with chart j+1. The wave coordinates of G_j can drift from chart j over the slab by C(T)(…). Repair in 1.3 |
| 2.6, item 2, bound of ∂Ψ | gap, filled | the Lorentz group is not compact. A large ∂Ψ is excluded, because geodesics go to geodesics: a short geodesic would have an image of coordinate length ≥ const, against C⁰ closeness. Then ‖∂(Ψ−R)‖ is absorbed by interpolation |
| 2.6, items 3 to 5 | holds after 1.3 | order g₀ → k₀,c,ϱ′ → C₀ → T → c′,δ → ε |
| 2.7 all orders | holds | C₀e^{C₀sη−(c+(s−s₁)ϱ′)T} ≤ ¼ for all s ≥ s₁ if it holds at s₁ and C₀η ≤ ϱ′T. **So ε does not depend on k** |
| 2.8 tower | holds | (T1) to (T5) of REVIEW_TOWERS follow. The timelike center line is part of "regular center" |
| 2.9 | not checked | outline |
| **Theorem 2, item (a)** | **holds after a stronger (N2)** | m_z, β_z depend on ĝ_z on [0,T₁]. (N2) controls the overlap on [0,1] only. Two members of Λ can have equal germs on [0,1] and different coordinates later. Then m_z, m_{z′} differ by a factor that is not close to 1, and its power 2s is not absorbed. "Replace Λ by the set of germs" does not repair this. Repair: require (N1) on [0,T+T₁+1] and (N2) on [0,T₁+1]; T₁ depends on Λ only. For S^r = 1 (vertices) no change is needed |
| Theorem 2, item (b), Corollary 1 | holds | invariant measures project to invariant measures |
| Proposition 3, Corollary 2 | holds | rederived |
| Kasner check of (H2) | holds | for c_i = 1−p_i > 0 each ergodic measure has a rate −(1−p_i). (H1) for Kasner: the ellipsoid of [Lin] 2.4, inequality rederived, and P̄ ⊂ D since \|x\| ≤ ∫₀¹t^{−p_max}dt |
| Theorem 3, steps 1, 2 | holds | (3.2), (3.4), L_Kg = 2g rechecked symbolically with my own code (`near.log`) |
| Theorem 3, steps 3, 4 | holds | G ≥ 0 by Lyapunov, kernel argument rederived; 20,000 parameters, no failure |
| Theorem 3, steps 5, 6 | holds | also on a neighborhood of P̄ (1.4) |
| κ̄ table | holds | (3.3), k\*, σ_c recomputed for all rows. The correction 0.774 → 0.6800 is right |
| **(H1) for F(ε,c)** | **gap, closed here** | The file uses [Lin] Lemma 1, which needs N = ∂P to be a C² hypersurface. FAMILY 3.1 has this only NUMERICALLY ("A separate global test for crossings was not made"), and the function f in Lemma 1, step 2, is only C⁰ when N is C². Direct proof in 1.4, which does not use N |
| Proposition 4 | holds | 1.6 |
| transfer to homothetic metrics | not checked | outline |
| Proposition 5 | holds | rederived. For the last claim Ŝ must be Lipschitz along the ray (true on a compact smooth set) |
| "net rate 1−(ν₁+ν₂)", harmful trapped rays | not checked | outline, the factors σ = 2τ and ½ are right |
| Proposition 6 (i) / (ii) | holds / not checked | (ii): the growth condition of the cited theorem is open, so it is not a result |
| Theorem 4 | holds | consequence of Theorems 1 and 2, with the stronger (N2) |

### 1.2 The boundary terms, written out
Fix a slab, write τ for τ−τ_j. Put Ω_a = {(τ,y): w < a+c′τ}, 0 < c′ < inf Hw. The function w−c′τ is increasing along every future causal curve near ∂Ω_a. So past causal curves from Ω_a stay in Ω_a, and u in Ω_a is determined by u(0) on {w < a}.

1. *Localization.* For given s choose a_s < a_s+d_s < b < b′ < a_{s−½}. Let χ be the cutoff of (2.3), supported in Ω_{a_s+d_s}. Let ζ = 1 on Ω_b with support in Ω_{b′}, and ζ̃ = 1 on supp ζ with support in Ω_{a_{s−½}}. Both depend on w−c′τ only. Let v = ζu, extended by 0 to ℝ³. Put G^{ab} = ĝ^{ab}(y,ζ̃u), extended to ℝ³ as a Lorentz metric. Then
 (B1) G^{ab}∂_a∂_bv = ζF(y,u,∂u)+ϱ, ϱ = 2G^{ab}∂_aζ∂_bu+G^{ab}(∂_a∂_bζ)u, supp ϱ ⊂ supp dζ.
 With n = ‖u‖_{H^{s+½}×H^{s−½}(Ω_{a_{s−½}})}: ‖ϱ‖_{H^{s−½}} ≤ C_sn. **This is the only term that the localization creates. No boundary integral occurs, because all functions have compact support inside Ω.**
2. *Paralinearization on ℝ³.* G∂²v = T_G∂²v+T_{∂²v}(G−ĝ₀)+R(G−ĝ₀,∂²v)+(smoothing). ∂²v ∈ L^∞ and G−ĝ₀ ∈ H^{s+½}, so the last terms are in H^{s+½} with norm ≤ C_sn. ζF is treated in the same way with ζF(y,ζ̃u,∂(ζ̃u)). The remainder is in H^s since ∂u ∈ C²∩H^{s−½}.
3. *Half-waves.* λ_± ∈ Γ¹₂ are distinct. The usual diagonalization, with one correction of degree −1, gives for U = (U₊,U₋), of the size of ∂v,
 (B2) ∂_τU_± = iT_{λ_±}U_±+T_{B_±}U_±+f_±+Λϱ, ‖f_±‖_{H^s} ≤ C_sn,
 Λ a paradifferential matrix of degree 0.
4. *The source ϱ.* The weight q_s is built from g₀ only. **It is a smooth symbol, and Op(q_s) is a classical pseudodifferential operator**; only λ_±, B_± are rough. So the calculus of rough symbols, which is not pseudolocal to infinite order, is not needed for the cutoff. dist(supp q_s, supp ϱ) > 0. To pass Λ, choose ζ₁ = 1 near supp ϱ with support away from supp χ: Op(q_s)Λϱ = Op(q_s)ζ₁Λϱ+Op(q_s)(1−ζ₁)Λϱ. The first term is smoothing. In the second (1−ζ₁)Λϱ = [Λ,ζ₁]ϱ has one order less, so it is in H^{s+½}. Result: ‖Op(q_s)Λϱ‖_{L²} ≤ C_sn.
5. *Energy.* Op(q_s) = T_{q_s}+(smoothing). By the composition theorem with ρ = 2, [T_{q_s},iT_λ] = T_{{λ,q_s}} (sign as in the Hamilton flow) up to order s−1, and the adjoint of T_λ gives a term of degree 0, included in B. So
 dV_s/dτ = Re⟨T_{H(q²)+q²B+B\*q²}U,U⟩+O(C_s‖U‖²_{H^{s−½}}+C_sV_s^{½}n).
 By (2.3) the symbol equals −2(c+(s−s₁)ϱ′)q_s²−2e²−p². Here p = χ·(positive matrix of degree s), after c is replaced by c/2, and e = (−χχ′)^{½}·(positive matrix). Both are smooth up to the C² coefficients. Two applications of the theorem with ρ = 1 give ⟨T_{e²}U,U⟩ = ‖T_eU‖²+O(‖U‖²_{H^{s−½}}). This is (2.4), with the last norm on Ω_{a_{s−½}}. ∎
6. *Lowest orders.* In 2.6 no earlier induction supplies n on the slab. Use the same argument at orders s₀−½, s₀−1, …, 1, with an arbitrary growth constant and domains a_{s₀−½} < a_{s₀−1} < … ≤ 5w₀/4. End with the classical energy inequality in Ω_{5w₀/4}, whose lateral boundary is spacelike and outgoing, so its flux has the good sign. This gives sup_slab n ≤ C(T)n_j, with n_j on {w < 5w₀/4}. At the end of the slab N^{end} is known on {w < a_{s₀}+c′T} ⊃ {w < 3w₀/2} if c′T = w₀/2. This covers the start domain of the next n_{j+1} and the shift C₀η+δ.

**So the point that the author called weakest is correct.** The two actual defects were the value of ρ and item 2 of 2.6.

### 1.3 Repair of 2.6, item 2 (drift of the wave coordinates)
Let Φ_j be the transition from G_j to chart j of (N), e_j = ‖Φ_j−id‖_{C¹} at the start of slab j.
1. In the slab both metrics are close to ĝ₀. The equation for ∂²Φ_j is an ordinary differential equation along τ for (Φ_j,∂Φ_j). So ‖Φ_j−id‖_{C¹} ≤ C(T)(e_j+n_j+ε) on the slab (n_j controls C¹ of the metric).
2. With (N2): ‖Ψ−R_j‖_{C⁰} ≤ C(T)(e_j+n_j+ε). In ∂^{k₀+1}Ψ the top-order terms have the constant C₀, the rest is interpolated. So
 ‖Ψ−R_j‖_{H^{k₀+1}} ≤ C₀N_j^{end}+C(T)(e_j+n_j+ε).
3. The new chart is Ψ̃ (to first order at the slice), and Ψ̃−Ψ is a mollification error: e_{j+1}+n_{j+1} ≤ C₀ε+C₀δ^{½}[N_j^{end}+C(T)(e_j+n_j+ε)].
4. N_{j+1} ≤ C₀κ₁N_j+C(T)(e_j+n_j+ε), C₀κ₁ ≤ ¼. Choose T, then δ(T), then ε(T,δ). By induction e_j+n_j ≤ 2C₀ε, N_j ≤ C(T)ε. The conclusion of 2.6 is unchanged. ∎

### 1.4 (H1) and (H2) for F(ε,c), 0 ≤ c < c\*, without the past cone N
Let A₋, A₊ be the matrices of [Fam] Theorem 1, G = A₊−A₋ > 0, A_t = A₋+tG, Δ(A) = A+εM−(A+JM)ᵀ(A+JM).
1. Δ(A_t) = t(1−t)G² > 0 for 0 < t < 1. Identity [SYMBOLIC, `near.log`]: for f_A = r−xᵀAx, **D·g⁻¹(df_A,df_A) = −4(f_A+xᵀΔ(A)x)**. So f_A is a time function on {f_A ≥ 0} minus the line r = x = 0.
2. Fix 0 < t″ < t′ < 1, f = f_{A_{t″}}, D = {r > xᵀA_{t′}x, |σ| < Lf²}. On the closure f ≥ (t′−t″)xᵀGx ≥ 0. {f = 1} is compact in (r,x), and D ≠ 0 there. As in [FS] Lemma 6 (c), |dσ| ≤ Cf|df| on causal curves. For 2L > C the functions ±σ−Lf² increase to the future. So all three parts of the lateral boundary are spacelike and outgoing. Smooth the edges with the function φ of 1.1. The section {f = 1} is a closed ball. P̄∖O ⊂ D, since r ≥ u₊ > xᵀA_{t′}x (for x = 0 one has r > 0) and |σ| ≤ ½Cf². **This is (H1).**
3. (H2) on this D: in Theorem 3, step 5, replace u₊ by u′ = xᵀA_{t′}x. A ray with a V₋ part has r−u′ ~ −t′xᵀGx < 0, a contradiction. The case |ℓ| → ∞ gives r = u₋ < u′. So the same rays remain. ∎

So Theorem 3 and its application are independent of the regularity of N, and hold for ε ≥ 0, 0 ≤ c < c\*(ε) (c = ε = 0 is Kasner).

### 1.5 Theorems read for this section
- Alazard–Burq–Zuily, On the water waves equations with surface tension, [0906.4406](https://arxiv.org/abs/0906.4406), Theorem "Composition": *"Let m ∈ R and ρ > 0. If a ∈ Γ^m_ρ(R^d), b ∈ Γ^{m′}_ρ(R^d) then T_aT_b − T_{a#b} is of order ≤ m+m′−ρ where a#b = Σ_{|α|<ρ} (1/(i^{|α|}α!)) ∂_ξ^α a ∂_x^α b."* They take it from Métivier. This replaces the citation in CSIGMA_NEAR Section 6.
- Morris, [1109.4615](https://arxiv.org/abs/1109.4615), appendix: for a subadditive sequence of upper semicontinuous functions on a compact space *"β[(f_n)] = sup_{μ∈E_T} inf_{n≥1} (1/n)∫f_n dμ = inf_{n≥1} sup_{x∈X} (1/n)f_n(x)"*, and the infimum may be replaced by the limit. He attributes the continuous case to Schreiber and to Sturman–Stark. Apply it to log‖P_n‖.

### 1.6 The static ball with a closed null orbit
Correct. The optical radius of a circle z = 0 is ρe^{−2U}, so the condition is 2ρU_ρ = 1. On the middle segment of the axis k is constant and can be put to 0, so the metric is smooth there (U is even and analytic in ρ). ρU_ρ → 0 at both ends and is near 1 for a ≪ ρ ≪ 1. V = 2U−log ρ is harmonic, which proves V_ρρ = −V_zz at the circle exactly. The ball is a thickened disc around the origin that avoids the rods. *Scope:* "a static vacuum ball contains a closed null orbit" means: such balls exist. The complete solution has a strut on the outer axis; only the ball is used. "Closed" refers to the orbit in space.

### 1.7 What I sign
> **Theorem A (signed).** *Let g₀ be a nonflat homothetic vacuum metric with regular timelike center line, with (H1), (H2), and 𝒢 a compact group of isometries that commute with K. Let k₀ be the smallest integer > max(k\*,5), k\* from (1.1). There are T, ε > 0 and C_k that depend on g₀ (and 𝒢) only: if g is a smooth vacuum solution with charts Ψ_j on [0,T+1]×Σ_{2w₀} that satisfy (N1) in C^{k₀} and (N2) in C⁰, then after a change of charts ‖û_j‖_{H^k×H^{k−1}} ≤ 2^{−j}A_k+C_kε for all k, j. The same holds with a compact set Λ in place of g₀ if (H1_Λ), (H2_Λ) hold, (N1) holds on [0,T+T₁+1], and (N2) on [0,T₁+1].*
> *(H1), (H2) hold for every Kasner vertex with all p_i < 1 and for every F(ε,c), ε ≥ 0, 0 ≤ c < c\*(ε), with κ̄ = p₃ and κ̄ = 1/3+1/(3Re μ_min).*

*Not signed:* 2.9, the transfer of Proposition 4 to homothetic metrics, the statements on harmful trapped rays, Proposition 6 (ii).
*Content for (C_σ):* the author's scope is right. No unenclosed end is known to satisfy the hypotheses.
**May enter the ledger as "reviewed":** yes, in the form above.

**Implication:** near a good self-repeating pattern, closeness at one order gives bounds at all orders. **Verdict: good.**

---

## 2. CSIGMA_LINEAR.md

### 2.1 Table of steps

| step | verdict | reason or repair |
|---|---|---|
| Lemma 1, steps 1 to 4 | holds | L(log φ) = a, d log(sω)/dτ = a/b = −(1−κ), and a → e^f(a−Lf) rederived. N smooth is used: with N only C² the function f is only C⁰ (replace a/b by a smooth approximation; then f is C¹ and the inequality survives) |
| Corollary (towers), openness | holds | the lateral boundary is strictly spacelike |
| (2.2), rate 1−(k−½)(1−κ) | holds | \|h\|²ω·vol constant and rescaled volume s^{−3} give s^{−2}(sω)^{2k−1}. The script values agree |
| Proposition 2, steps 1, 4 | holds after repair | "The operator is a restriction of a Fourier integral operator", "compact remainder", and the ergodic theorem are quoted without text. Shorter proof in 2.2 |
| Proposition 3 | holds | the essential radius is < 1, eigenvalues with \|z\| ≥ e^{−δT} are isolated and finite in number; generalized eigenvectors do not depend on k by density |
| **quotient by gauge: closure of 𝒢_k, and arbitrary Y_j** | **gap, closed in 2.3** | the author lists it as weak point 1 |
| Theorem 1 (i) to (iii) | holds after 2.2, 2.3 | |
| Theorem 2 (a), scalar | holds | Banach–Steinhaus and a packet conormal to N |
| Theorem 2 (a), gravity | outline in the file, **completed in 2.4** | |
| Theorem 2 (b) | holds | γ_k < 0 |
| arithmetic of σ_c | holds | 2+σ < ½+1/(1−κ̄) ⇔ σ < κ̄/(1−κ̄)−½. **κ̄ = 2/3 gives 3/2**; κ̄ = p₃ = (u+u²)/(1+u+u²) gives u+u²−½; upper value 7.5−2 = 11/2 |
| κ̄ = 2/3 on g_ε | holds | the separated equations rederived for l ≠ 0, α = 0, α ≠ 0; the case c = 0 of (3.3) in CSIGMA_NEAR gives the same number by a different method |
| (H1) for g_ε, F(ε,c) | in the file for small ε, c only | now for all 0 ≤ c < c\*, by 1.4 above. The restriction ε < 3√3 is not needed |
| 0.7 / Consequence 1, "literal form false" | holds | 2.5 |
| 0.8, M = s^{−ε} | holds | for one fixed gauge (wave gauge of the solution) |
| Consequence 3 (trapped rays) | holds as a statement on packets | gives no theorem on modes |
| 5.1, "a proof that propagates only σ = 1 fails in the linear theory" | holds | 1 < 3/2; now also for gravity |
| Proposition 4 and the last item of 5.2 | superseded | by Theorem A of Section 1, which needs C^{k₀} and not C². The C² version is not proved |
| 5.3 | consistent, no new claim | |

### 2.2 Proposition 2 without Fourier integral operators
Use the weights of CSIGMA_NEAR Lemma 1 with −2c replaced by any number > sup_μ{1+2|κ_μ|−(k−½)(1−κ_μ)} = γ_k. For the linear equation the energy inequality of 1.2 has the form dV/dτ ≤ 2(γ_k+δ)V+C‖h‖²_{k−½}. At the start of the slab the cutoff is supported inside Σ, and at the end it equals 1 on Σ, because it moves outward with speed c′. So no extension operator is necessary, and
 ‖S(T)h‖_{E_k} ≤ C₀e^{(γ_k+δ)T}‖h‖_{E_k}+C(T)‖h‖_{E_{k−½}}, C₀ independent of T.
E_k ⊂ E_{k−½} is compact. So the seminorm of S(T) modulo compact operators is ≤ C₀e^{(γ_k+δ)T}, and with S(nT) and Nussbaum's formula r_ess(S(T)) ≤ e^{(γ_k+δ)T}. δ is arbitrary. ∎

### 2.3 The gauge quotient
1. The operator Y ↦ L_Yg is of finite type: ∇∇Y = Rm·Y+∇(L_Yg). So ‖Y‖_{H^{k+1}} ≤ C(‖L_Yg‖_{H^k}+‖Y‖_{L²}) on a compact slab with smooth boundary, and the range is closed. In particular limits of gauge solutions are gauge solutions.
2. If h is in wave gauge and h = L_Yg, then □Y = 0. So "gauge" with arbitrary Y and with □Y = 0 are the same subspace of the solutions.
3. So h ↦ inf_Y‖h−L_Yg‖ is a norm on the finite-dimensional space (range of Π_k in V_k)/(gauge). The same is true for the data (h̄,k̄) on a section: the map (lapse, shift) ↦ (δh̄,δk̄) is also of finite type. A component with Re λ > 0 therefore grows in this norm, for every choice of Y_j. This is the step "unbounded in every H^{2+σ}" in Theorem 1 (ii). ∎

### 2.4 Theorem 2 (a) for linearized gravity
Let k = 2+σ < ½+1/(1−κ̄).
1. *Uniform bound.* Suppose all h in a closed subspace W ⊂ V_k of finite codimension have sup_j inf_Y‖S(jT)h−L_Yg‖ < ∞. The sets where this is ≤ n are closed (2.3). By Baire's theorem there is one constant B for all h ∈ W, ‖h‖ ≤ 1.
2. *Approximate packets.* Take coherent states h_N at (y₀,Nη₀), (y₀,η₀) conormal to N over a point where the time average for μ converges, unit norm in E_k, polarization transverse to p and trace-free, on one characteristic root. By Egorov's theorem for a system with scalar principal part, ‖S(jT)h_N‖² is the symbol of the transported square plus o(1), for fixed j and N → ∞. No phase function is used, so focal points do no harm. The component h(m,m), m transverse, has boost weight 0 and is not changed by null rotations about p. So the norm is ≥ c·exp(jT[1−(k−½)(1−κ̄)]−o(jT)).
3. *Exact solutions.* The gauge vector v = div h−½d tr h and ∂_τv on Σ are O(N^{−1}) in the relevant norms, since the principal part vanishes. v = 0 is solved for ∂_τh_{0a}. Then ∂_τv = 0 is the linearized constraint operator 𝒫 on (h̄,k̄). Its adjoint is of finite type, so its extension to distributions supported in Σ̄ is injective (a solution that vanishes on an open set is 0) and has closed range. So 𝒫 has a bounded right inverse on Σ without boundary condition. The correction has norm O(N^{−1}).
4. *Projection to W* changes h_N by o(1), since h_N → 0 weakly.
5. *Gauge.* If ‖h−L_Yg‖ ≤ b for h = S(jT)h_N, then microlocally at frequency ~N the transverse trace-free part of L_Yg is of relative order N^{−1}. So b ≥ c‖h‖−o(1).
6. For j large and then N large this contradicts the bound B. ∎

So the failure below σ_c holds for gravity, at the same level as for scalar waves.

### 2.5 "The literal form is false wherever a growing mode exists"
Correct with these words: *the smooth linearized solutions that satisfy the linear (C_σ) form the kernel of finitely many continuous functionals. If one physical mode with Re λ > 0 exists, this kernel is a proper closed subspace, thus nowhere dense.* The mode itself is a smooth solution, so the functional is not zero. At Kasner (−1,2,2)/3 the mode h = 2nt^{−2/3}y dx dz has the gauge-invariant component δR_{txyz} ≠ 0. For g_ε, ε ≠ 0, the scalar identity (4.1) of FAMILY proves that the mode is physical.
*Limit:* this is a statement on the linear equation on a fixed background. It says nothing against (C_σ), as the author writes.

### 2.6 What I sign
> **Theorem B (signed).** *Let g be a homothetic vacuum vertex with regular center, (H1), (H2). For k > ½+sup_μ(1+2|κ_μ|)/(1−κ_μ) each linearized vacuum solution with data in H^k×H^{k−1}, thus each smooth one, is the sum of gauge, finitely many smooth modes of rate ≥ −δ, and a part that decays like s^δ in H^k. For smooth data the last statement holds for every k (δ and the mode space fixed).*
> *If κ̄ < 1 is the mean rate of an invariant measure on conormals in 𝒯, the bound in H^{2+σ} fails on every closed subspace of finite codimension, modulo gauge, for σ < κ̄/(1−κ̄)−½. This is 3/2 for Kasner (−1,2,2)/3 and for all g_ε.*
> *Orders between σ_c and k\*−2 (3/2 and 11/2 at κ̄ = 2/3) are undecided.*

**May enter the ledger as "reviewed":** yes. The gravity case of Theorem 2 (a) rests on 2.4, which is new here and has one reader.

**Implication:** the norm used in the definition of towers at σ = 1 cannot be propagated by itself at the simplest vertex. **Verdict: good for the linear theorem, bad for a proof that uses only σ = 1.**

---

## 3. EXTREMAL_FIRST.md

### 3.1 Table of steps

| step | verdict | reason or repair |
|---|---|---|
| Lemma 1, step 1 (hyperboloidal slice) | holds | Kerr end, explicit slice; for d_ε ∈ X_{4r₀} take a slice that agrees with Σ in B_{4r₀+1} |
| **Lemma 1, step 3 (Cauchy stability up to null infinity)** | **holds, but not by citation** | No printed statement for a non-Minkowskian background was found by me either (3.2). Proof in 3.2 |
| Lemma 1, step 4 | holds | |
| Lemma 2, openness | holds | strict inequalities on a compact conformal region |
| Lemma 2, disjointness | holds | the argument reviewed in REVIEW_EXTREMAL 1.2, with an inner part of the slice that is bounded. m_B(u) ≥ M_f is a part of the definition of ℰ |
| Step 1 (path of the pulse) | holds | near null infinity the ingoing rays converge to generators, uniformly on u₀ ≤ u ≤ u₁, because the completion is smooth there |
| Lemma 3 | holds | (i) data of the Hertz field solve the linearized constraints with support in B; only the exact Kerr metric near B is used. (iii) leading curvature k∧A∧k is transported by a nonzero factor and is 0 only for pure gauge. Level: named methods, no printed statement for this combination |
| Lemma 4 | holds | Chruściel–Delay, Theorem 6.9 (labels of their source) with Corollary C6.11, whose text I read: *"(δK,δg) can be smoothly extended by zero across ∂M"*. Precision: their neighborhoods depend on the number of derivatives. So d_ε = d+εh+O(ε²) holds in C^k for ε < ε_k. This is sufficient for d_ε → d in C^∞ and for all later steps, which use finitely many derivatives |
| 2.4, θ = −ε²F, area 8πM²+O(ε²) | holds | the section S_{v₂} is unperturbed, σ = O(ε), θ = O(ε²) |
| 2.5, items 1, 2 | holds | d Area/dr = 4π·2r = 8πM at r = M rederived |
| 2.5, item 4 (adjoint kernel) | holds | rederived: for F = r−M−sG, g^{rr} = O(s²), so KG = O(s); the area of sections is constant to first order in s because ∂_r(area element) is axisymmetric; so ∫𝓛g dA = 0 |
| (2.2), (2.3) | holds | no first-order term: 𝓛1 = 0 and θ(𝓗_ε) = O(ε²). Solvable for each x, small x is sufficient |
| **(2.4), gain 8πMxε** | **holds** | x_max = 2M^{3/2}F̄^{1/2} gives 16πM^{3/2}𝓔^{1/2}, equal to the exact value for near-extremal Kerr |
| **2.6, δm_B = O(ε²)** | **holds** | second argument rederived: on a slice from S_{v₂} to the cut u₂ > u₁ the background is Kerr, the flux form of ∂_t is closed, h = 0 at S_{v₂}, and the background news is 0 at the cut. The first argument (sign of h) is independent |
| 2.7 slice | holds | norm at p = 1: a²sin²θ−a²−r²−2Mr < 0; ∂_rD > 0 for r ≥ M |
| end of proof | holds | the boundary of an open set is closed with empty interior, also in the topology of X_∞ |
| 3.1, second condition weakened to "≪ ε" | holds as a conditional remark | comparison of areas |
| 3.2 to 3.5 | not checked | the author marks them heuristic |

### 3.2 Friedrich's theorem on a non-Minkowskian background: what is needed
*Sources read.* Friedrich, [1709.07709](https://arxiv.org/abs/1709.07709): *"Smooth hyperboloidal Cauchy data develop into a solution to the vacuum equations which admits a smooth conformal extension J′⁺ in the future of S whose null generators have past end points on the boundary of S"*, with *"no `smallness condition' required here"*. The stability theorem quoted there is for *"a smooth Minkowskian hyperboloidal initial data set"*. [2104.14948](https://arxiv.org/abs/2104.14948), Section "Cauchy stability for the characteristic initial value problem", is also for a Minkowski background. **So the step cannot be cited. It is nevertheless sound, because it is a finite-time statement.** What is needed is only this:

> **Lemma 1′.** *Let v̊ be a smooth solution of the reduced conformal field equations (symmetric hyperbolic for given gauge source functions) on a compact region 𝒦 = ∪_{0≤t≤t₁}𝒦_t of a conformal spacetime with boundary part 𝓘 = {Ω̊ = 0}, dΩ̊ ≠ 0, and suppose that the inner lateral boundary is spacelike and outgoing or absent. Then data close to v̊(0) in H^m, m large, that solve the conformal constraints give a solution on a region close to 𝒦, close in H^m, with smooth 𝓘.*

*Proof.*
1. Each 𝒦_t is compact with smooth boundary. Extend v̊(t) through the boundary by one bounded extension operator (Seeley), uniformly in t. The hyperbolicity (positivity of the matrix A⁰) holds for v̊ and extends to a neighborhood.
2. The norms of the extended data are uniformly bounded. So there is **one** time step h > 0 for the local existence theorem of quasilinear symmetric hyperbolic systems, for all start times t and all data δ₀-close to v̊(t), with difference estimate ‖v−v′‖_{H^{m−1}} ≤ C‖v(t)−v′(t)‖_{H^{m−1}} (Kato).
3. In the set {Ω > 0} constraints and gauge propagate, since the subsidiary system is homogeneous. {Ω = 0} is a null hypersurface of the conformal metric when the constraints hold on it. So past causal curves from {Ω ≥ 0} do not leave it, and the solution there does not depend on the extension. The set {Ω = 0} stays transversal, since Ω is close to Ω̊ in C¹.
4. After the step, restrict to {Ω ≥ 0}. Its boundary has moved by O(δ). Straighten it by a diffeomorphism close to the identity, and extend again. After t₁/h steps the constant is C^{t₁/h}, a finite number that depends on v̊ only. ∎

For a family with d_ε = d+εh+O(ε²) in H^m the same estimate, applied to the difference quotient, gives v_ε = v̊+εv₁+O(ε²) in H^{m−2}. This is all that 2.4 to 2.6 use.
*Hypotheses that must be stated in Theorem 1:* the completion is smooth *slightly beyond* u₂ (true here, Kerr); 𝒦 is compact, so u₂ and T are finite. No global statement, no decay, and no smallness of the background enters.

### 3.3 Is the class ℰ′_ex empty for smooth data?
Three separate questions.
1. **Σ with an inner boundary, or incomplete inside the hole.** Then the class is not empty: a slice of exact extremal Kerr that crosses the horizon belongs to it. The proof uses nothing inside S_{v₂}. "Smooth vacuum data on Σ (one end considered)" does not exclude it. The theorem should say this.
2. **Σ complete.** No smooth member is known, as the author says. Czimek's preprint gives finite regularity and no radiation.
3. **Members that radiate** ("arbitrary earlier radiation", the new content against REVIEW_EXTREMAL S2). **At the linear level there is an obstruction that the file does not see.** The end is exactly Kerr for u ≤ u₀ and the solution is exactly Kerr again for u ≥ u₁, at all large v. Outside flat space a compactly supported radiation field leaves a tail, and the tail must vanish to all orders in 1/v.

> **Proposition 1 (new).** *Let ψ_{uv} = −Vψ in {u₀ ≤ u ≤ u₁, v ≥ v_R}, V a function of ρ = v−u with an expansion V = m₀/ρ³+O(ρ^{−4}log ρ), m₀ ≠ 0, in powers of 1/ρ and logarithms, homogeneous when m₀ has the dimension of a length. (Spherical waves on Schwarzschild or extremal Reissner–Nordström, tortoise coordinate.) If ψ = 0 on u = u₀ and on u = u₁, then the radiation field φ(u) = lim_{v→∞}ψ is identically 0.*

*Proof.* ψ has an expansion in v^{−k}(log v)^i, determined recursively by φ. The coefficient of v^{−k} at u = u₁ is ∫φ(s)p_k(s)ds. By dimension each further factor m₀ lowers the degree in s by one. The term linear in m₀ has degree k−2 and coefficient ∝ m₀(k−1)/2 ≠ 0. So all p_k, k ≥ 2, have exact degree k−2, and ∫φ p_k = 0 for all k. All moments of φ vanish. By Weierstrass φ = 0. ∎

*Higher angular numbers* (V = ℓ(ℓ+1)/r²+…, this includes the Regge–Wheeler equation of linearized gravity). At order m₀⁰ only ℓ conditions occur (Huygens). A pure m₀/ρ³ term adds none for k ≥ ℓ+2, since it is a translation of ρ. The term m₀ log ρ/ρ³, which comes from the tortoise coordinate with coefficient ∝ ℓ(ℓ+1) ≠ 0, gives a kernel of exact degree k−2 again. Its leading coefficient is nonzero for all ℓ ≤ 6 and all k from ℓ+2 to 30 (exact rational recursion with a difference quotient, `strip2.py`, `strip2.log`). For all k this is not proved. If it holds, the same proof gives φ = 0 for each ℓ.

*Meaning.* On a Schwarzschild end, linear radiation that is preceded and followed by an exactly unperturbed solution does not exist (ℓ = 0: proved; ℓ ≤ 6: 24 or more of the infinitely many moment conditions checked). So one must expect that **smooth members of ℰ′_ex with exact Kerr ends and nonzero news are very exceptional, or do not exist**. This is not a proof for the nonlinear equations, for rotating ends, or for coupled angular modes. It does not touch the correctness of Theorem 1. It touches its content: the words "with arbitrary earlier radiation" may describe an empty addition to the earlier class without radiation. In 𝒟, with ends that are not Kerr, the argument does not apply, but there openness of 𝒪_B is conditional.

### 3.4 What I sign
> **Theorem C (signed).** *Let d be smooth vacuum data that are Kerr outside a compact set, with a development whose exterior is isometric to extremal Kerr of mass M in {v ≥ v₁, u ≥ u₁}, horizon included, and whose null infinity is smooth from the Kerr region near i⁰ up to u₁. Assume d ∈ ℰ (one final hole, complete null infinity, complete horizon generators, areas → 8πM², M ≤ m_B(u)). Then there are d_ε → d in C^∞, Kerr outside a larger fixed ball, with an outer trapped sphere S_ε that bounds a mean-convex foliation up to null infinity, Area(S_ε) = 8πM²+8πMxε+O(ε²), x > 0, and m_B(u₂)² = M²+O(ε²) for u₂ > u₁. So d_ε ∈ 𝒪_B, 𝒪_B is open and disjoint from ℰ, and such d form a nowhere dense set in X_∞.*
> *No smooth example on a complete Σ is known, and none that radiates.*

**May enter the ledger as "reviewed":** yes, as Theorem C *with its last sentence* and with Proposition 1 as a warning on content. Do not write "extended to arbitrary earlier radiation" without this warning.

**Implication:** the area argument is sound after earlier radiation, but the class may contain no radiating solution. **Verdict: good for correctness, bad for content.**

---

## 4. GAS_LIMIT.md, Theorems 1 and 2

Only Theorem 1, Lemma 2, Corollary 3, and Theorem 2 were refereed. All other statements of the file (Sections 1, 2.4 to 5) were **not checked**.

### 4.1 Theorem 1 (trapped balls), step 4 first

| step | verdict | reason or repair |
|---|---|---|
| **4, boundary terms** | **holds** | On the top {z = −σ′} the outward normal is N_n, flux ν_n·N_n−1 ≤ 0. On the bottom v̄_n it is −ν_n, flux −1+N_n·ν_n ≤ 0. ν_n is smooth inside and continuous up to the bottom by the uniform Hölder bound. The divergence uses the volume of h_n |
| **4, weak limit** | **holds** | div ν_n is never passed to the limit; it is replaced by its lower bound (2.2) for each n. Only θ⁺_n[{z = const}] is passed to the limit. It is linear in (∂h_n,k_n) with coefficients that converge uniformly, and 1_{G_n} → 1_G in L¹. So no trace of a weak limit on a surface occurs |
| **4, limit inequality** | **holds** | On G: −Kz ≥ Kσ′, β−B₀ ≥ −C₁σ. For fixed σ′ the inequality 0 ≥ ∫_G(Kσ′−C₁σ−C\|ν−N\|) holds. For σ′ ↑ σ, G shrinks to the minimum set of v_∞, where ν = N, and ν is continuous. K = 3C₀/ε > C₁ is chosen before n → ∞ |
| coordinates | holds after repair | "normal coordinates of h" lose one derivative if h is only C² (h is then only C⁰ in them, and ∂h_n is not controlled). Use any smooth tubular coordinates with S = {z = 0}. No property of normal coordinates is used |
| 1 | holds | signs of E_n(±ε) rederived; strong maximum principle for each fixed n, since h_n, k_n are smooth |
| 2 | holds | f = B_n−β+Kv is bounded by 5C₀ independently of ε. The coefficients are uniformly close to a continuous function, so the W^{2,1}_p estimate with one p > 4 is uniform |
| 3 | holds | E_n ≥ 0 on leaves gives (2.2). Hölder bound of ν_n: a nonnegative C^{1,α} function w satisfies \|∇w\| ≤ Cw^{α/(1+α)} |
| 5 | holds | θ⁺_n[v̄_n] = β−Kv̄_n ≤ −δ+K·o(1), K fixed |

*Own numerical test* (`gas.py`, `gas.log`): v_t = v″−cos(phase)+2v−10v, with a term −2v that acts like B₀ ≠ const. From above, min v̄ ≥ −0.034 at λ = 0.04 and ≥ −0.009 at λ = 0.005, monotone in time. **From below** the minimum stays near −0.1 for all λ when the phase is constant on the leaves. So the choice "from above" is essential, as the author says, and the statement is false for an arbitrary solution of the equation.

### 4.2 Lemma 2 and Corollary 3

| step | verdict | reason |
|---|---|---|
| Lemma 2 | holds | N Ric_h, ∇∇N, ℒ_Xk are derivatives of bounded functions plus bounded functions. ∫k_nψ is Lipschitz in t, uniformly in n; the limit is k₀(t) for every t, since k₀ is continuous. Add the hypothesis that the slices are uniformly spacelike |
| Corollary 3 | holds, conditional on (E′) | (E3), acausality of the compact balls in M, is a hypothesis and not a consequence |

### 4.3 Theorem 2 (focal points)

| step | verdict | reason or repair |
|---|---|---|
| first part: limits of boundary curves are g₀-null geodesics in ∂J⁺(A) | holds | the limit curve is not degenerate, since a local time function increases at a uniform rate along g_n-causal curves. The rest uses only openness of timelike curves and J⁺ ⊂ closure of I⁺ |
| **second part, "C⁰ convergence is sufficient"** | **fails as stated, holds after repair** | The hypothesis is on g₀-geodesics with *starting vector in 𝒱*. Under C⁰ convergence only, starting vectors of η_n need not converge to the starting vector of the limit η: the direction can change by a finite amount on lengths that tend to 0. So η may start outside 𝒱. Repairs, each sufficient: (i) \|∂g_n\| ≤ C, then η_n converge in C¹; (ii) A is a smooth spacelike surface and the hypothesis is made for all generators of the chosen side; (iii) the hypothesis is made for all starting directions at the points of A∩K |
| exit from K | holds | the limit stays in int K up to length ℓ, so η_n does not reach ∂K before |

In both uses in the file (null dust and the plane waves) |∂g_n| ≤ C holds, so (i) applies. Entry 0.3, "C⁰ convergence is sufficient", must be corrected.

### 4.4 What I sign
> **Theorem D (signed).** *Theorem 1 of GAS_LIMIT as stated (h ∈ C², k ∈ C¹, (h_n,k_n) smooth, h_n → h uniformly, |∂h_n|+|k_n| ≤ C, k_n ⇀ k weakly\*, θ⁺ ≤ −δ on S = ∂Ω): for large n there are smooth S_n near S, graphs of small slope, with θ⁺_n ≤ −δ/2. The surface S itself need not be trapped for h_n. No field equation is used.*
> **Theorem E (signed).** *If g_n → g₀ locally uniformly, g₀ smooth, limits of null generators of ∂J⁺_{g_n}(A) in a compact, strongly causal set are g₀-null geodesics in ∂J⁺_{g₀}(A). If in addition |∂g_n| ≤ C, and all g₀-generators that start in a compact set 𝒱 of vectors leave the boundary within ℓ inside int K, then g_n-generators that start near 𝒱 leave it within ℓ+ε for large n.*

**May enter the ledger as "reviewed":** Theorem 1 yes. Theorem 2 yes, with |∂g_n| ≤ C in the second part. Corollary 3 only as conditional on (E′).

**Implication:** one trapped limit hides the end also when first derivatives converge only weakly. **Verdict: good.**

---

## 5. Final verdicts

| report | verdict |
|---|---|
| CSIGMA_NEAR | **Correct after repairs.** Boundary terms are harmless and now written. Real defects: composition theorem needed with ρ = 2, drift of the wave coordinates, range of s, (N2) for sets Λ, and (H1) for F(ε,c), all repaired. May enter |
| CSIGMA_LINEAR | **Correct after repairs.** σ_c = κ̄/(1−κ̄)−½, 3/2 at Kasner (−1,2,2)/3 and g_ε, now also for gravity. May enter |
| EXTREMAL_FIRST | **Theorem 1 correct.** The step at null infinity has no citation but has a short proof. The class of radiating smooth members may be empty: at the linear level infinitely many moment conditions. May enter with this warning |
| GAS_LIMIT, Theorems 1 and 2 | **Theorem 1 correct. Theorem 2 correct only with bounded first derivatives in its second part.** May enter in this form |

**None of the four closes an assumed statement of TOP_DOWN_4.** The number of assumed statements does not change.

### 5.1 Where this review is most likely wrong
1. 1.3, the chain of constants in the drift repair.
2. 2.4, step 5 (gauge part of a packet) and step 3 (right inverse of the constraint operator without boundary condition).
3. 3.3, Proposition 1: the dimensional argument for the triangular form of the moments with logarithms; for ℓ ≥ 1 the leading coefficients are checked and not proved nonzero.
4. 1.4: the smoothing of the edges of D.

### 5.2 Not checked
Outlines and heuristic parts named in the tables; GAS_LIMIT outside 4.1 to 4.3; the inputs [FS], [Fam], REVIEW_TOWERS, REVIEW_EXTREMAL beyond the lines used here; the printed originals of Kato, Friedrich 1983, Métivier, and Ralston.

### 5.3 Files
`review_claimed/near.py` (Theorem 3 and (H1) for F(ε,c)), `strip.py`, `strip2.py` (moment conditions), `gas.py` (one-sided solutions), with logs. Run in that folder with `../.venv/bin/python`.
