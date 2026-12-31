# (C_σ) near vertices of the class: nonlinear theorem, trapped rays, and what remains (2026-12-31)

One author (AI), one session, no second reader. Script, log: `csigma_near/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, not refereed); **CITED**; **SYMBOLIC**; **NUMERICAL**; **OUTLINE**; **OPEN**; **REFUTED**.
[Lin] = CSIGMA_LINEAR.md, [RT] = REVIEW_TOWERS.md, [Rev] = REVERSE_ORDER.md, [Fam] = FAMILY.md, [FS] = FAMILY_SPHERES.md, [Rate] = RATE_ONE.md.
Conventions of [Lin]: K points away from O, ∂_τ = −K, s = e^{−τ}, g₀ = e^{−2τ}ĝ₀(y), ω = frequency for a K-invariant observer, sω = normalized frequency, 𝒯 = null covectors of complete null geodesics that stay in D. Mean rates are with respect to τ.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** Let g₀ satisfy (H1), (H2). There are k₀, ε > 0, T, which depend on g₀ only, such that each smooth vacuum solution whose rescaled pieces stay ε-close to g₀ in C^{k₀} is bounded in H^k on the tower **for every k**. After a time that depends on the data the bound is C_kε, with C_k independent of the solution. So the end satisfies (C_σ) for every σ, and (C_∞) | PROVED, given the cited calculus; boundary terms are described, not written in full (Section 5) |
| 0.2 | ε does not depend on k. The finitely many growing modes are not used: closeness for all late times already excludes them. Existence of a center-stable manifold is neither used nor proved | PROVED |
| 0.3 | **Theorem 2.** The same holds near an echoing orbit, and near any compact invariant set Λ of rescaled solutions, if (H1), (H2) hold uniformly on Λ. **No hyperbolicity of the dynamics on Λ is needed.** (H2) must hold only for invariant measures, so only on the recurrent part of Λ | PROVED |
| 0.4 | **Weight lemma.** If X is Killing, [K,X] = −cX, then for each ergodic invariant measure on 𝒯: p·X = 0, or the mean rate of log(sω) is exactly −c | PROVED |
| 0.5 | **(H2) holds on the whole family F(ε,c), 0 ≤ c < c\*(ε)**, with the exact value κ̄ = 1/3+1/(3Re μ), formula (3.3). κ̄ → 1 for c → c\*. This removes the entry "not proved" of [Lin] 2.4 | PROVED; ray check NUMERICAL, relative error ≤ 8·10⁻¹⁰ |
| 0.6 | "No ray of P ends at O except the generators of N" is **not** a consequence of vacuum and a regular center: a static vacuum ball with regular axis contains closed null orbits | PROVED and NUMERICAL for static; transfer to homothetic metrics OUTLINE |
| 0.7 | On a trapped ray with p·K ≠ 0 the rate is 0, and such rays violate (H2). In vacuum, if the ray has no conjugate points, spreading satisfies ν₁+ν₂ ≤ 1, with equality only if the tidal tensor vanishes along it. So spreading never beats the growth 1 | PROVED; the resulting growing modes OUTLINE |
| 0.8 | Where K is timelike, a trapped ray leaves the boundary of the future of each of its points after a bounded log time. If no null geodesic of P has conjugate points, there is no trapped ray | first part PROVED; second part CITED theorem, hypotheses not checked in detail |
| 0.9 | No trapped ray for a general smooth vertex | **OPEN** |
| 0.10 | (C_σ) | **does not close.** It is a theorem for the ends of Section 4. All *known* vacuum members of this class are hidden, so (C_σ), which speaks about unenclosed ends, gains no known example |

**Plain meaning.** If a collapse stays close to one of the good self-repeating patterns, then it stays smooth at every order, with bounds that forget the initial data. The reason is that fine ripples lose frequency in the zoomed picture. We proved this for the full nonlinear equations. We also found that light could in principle circle inside a collapse and end at the singular point, and nothing known forbids this in general.
**Implication:** near good patterns the assumed estimate is now a theorem. Far from all patterns nothing changes. **Verdict: good for the structure, neutral for the conjectures.**

---

## 1. Statement

**Neighborhoods.** By (H1) there is a function w on a neighborhood of P̄/K, smooth, invariant under K, such that {w < 0} ⊃ P̄/K, the levels {w = a}, 0 ≤ a ≤ 2w₀, are spacelike and outgoing, and D = {w < 2w₀}. (Lemma 1 of [Lin] gives this for each small w₀.) Let 𝒢 be the compact group of isometries of g₀ that commute with K. Average w over 𝒢; the conditions are kept, since they are convex. Σ_a = {w < a} in a section τ = const.

**(N) Closeness.** *A solution (M,g) is ε-close to g₀ at its end if there are s_* > 0 and embeddings Ψ_j: [0,T+1]×Σ_{2w₀} → M, j ≥ 0, with*
*(N1) ‖(s_*e^{−jT})^{−2}Ψ_j\*g−g₀‖_{C^{k₀}} ≤ ε;*
*(N2) Ψ_j^{−1}∘Ψ_{j+1}(τ,y), 0 ≤ τ ≤ 1, is ε-close in C⁰ to (τ+T,R_jy), R_j ∈ 𝒢, where it is defined.*
P = ∪_jI⁻(Ψ_j(0,center)). One global chart is the case R_j = 1. No gauge condition is assumed.

**Threshold.** With κ_μ = 1+mean of d log(sω)/dτ, (2.1) of [Lin]:
 (1.1) k\* = ½+sup_μ(1+2|κ_μ|)/(1−κ_μ), μ over invariant measures on 𝒯. **k₀ = the smallest integer > max(k\*,5).**
Kasner (−1,2,2)/3 and g_ε: k\* = 7.5, k₀ = 8.

> **Theorem 1 [PROVED].** *Let g₀ be a homothetic vacuum vertex with regular center, not flat, with (H1), (H2). There are T, ε > 0, and C_k, dependent on g₀ only, with this property. Let g be a smooth vacuum solution with (N). Then there are embeddings Ψ̂_j as in (N), on Σ_{w₀}, for which û_j = (s_*e^{−jT})^{−2}Ψ̂_j\*g−g₀ satisfies*
>  (1.2) *‖û_j‖_{H^k×H^{k−1}} ≤ 2^{−j}A_k+C_kε for every k and j, A_k < ∞ dependent on g.*
> *So P has a tower with bounds of all orders, (C_σ) holds for this end for every σ, and every limit of the rescaled pieces is C^∞ with bounds C_kε.*

*What was adjusted against the task text.* (a) Closeness is needed at one order k₀ > k\*, and not only in C². (b) "Center-stable" is only a name for the hypothesis (N). (c) The final bounds do not depend on the data, only the time after which they hold.

## 2. Proof of Theorem 1

Notation: s = k−1; U = (∂u in a half-wave decomposition), so u ∈ H^{s+1} ⇔ U ∈ H^s. C₀ = constants that depend on g₀ only and **not on k and not on T**. C(T), C_k as indicated.

**2.1 Equation.** In wave gauge relative to g₀, u = ĝ−ĝ₀ satisfies
 (2.1) ĝ^{ab}(y,u)∂_a∂_bu = F(y,u,∂u), F(y,0,0) = 0,
with smooth coefficients that do not depend on τ, because the connection of g₀ is invariant under K. The principal part is scalar. {τ = const} is spacelike.

**2.2 Weights.** For η ∈ T\*Σ∖0 let λ_±(y,η) be the two roots of the characteristic equation, and H_± the Hamilton fields of the corresponding flows. A root and a covector η give one future null covector, up to sign. So all statements on 𝒯 apply to both flows. Let B_± be the zeroth-order matrix symbols of the half-wave equations (gauge components and L²(dy) density included).
> **Lemma 1 [PROVED].** *Fix s₁ with k\* < s₁+1 < k₀. There are c > 0, ϱ′ > 0, a positive symbol m of degree 1, and a positive matrix symbol β of degree 2s₁, both smooth and 𝒢-invariant, on Σ̄_{3w₀/2}, with*
>  (2.2) *H log m ≤ −ϱ′, Hβ+βB+B\*β ≤ −2cβ.*

*Proof.*
1. The lateral boundary is outflow. So a null geodesic that is in D now was in D at all earlier times. By compactness, for each neighborhood 𝒪 of 𝒯 there is T₀ such that a geodesic segment in D is in 𝒪 except in the last time T₀ before its exit.
2. The mean of r = H log m₀ (m₀ any elliptic symbol of degree 1) over segments of length t that stay in D is ≤ −ϱ+δ+C/t (invariant measures are the weak limits of time averages, and (H2)). Change r beyond {w = 3w₀/2} to a large negative constant r̃. Orbits do not return from there.
3. Put f(z) = −∫₀^{T₁}(1−t/T₁)r̃(Φ_tz)dt, log m = log m₀−f. Then H log m = (1/T₁)∫₀^{T₁}r̃∘Φ_t dt on Σ_{3w₀/2}. This is ≤ −ϱ′ for T₁ large.
4. β: the cocycle of the weighted system (m₀^{s₁} times half-wave amplitude) has maximal exponent sup_μ{1+2|κ_μ|−(s₁+½)(1−κ_μ)} < −2c, uniformly for long times (semi-uniform subadditive ergodic theorem, Section 6). Put β[v] = ∫₀^{T₁}e^{4ct}|P_tv|²dt, P_t the cocycle, extended by strong decay beyond the boundary. Then Hβ[v] = −4cβ[v]+e^{4cT₁}|P_{T₁}v|²−|v|² ≤ −4cβ[v]. The integrals are finite, so β is smooth. Average over 𝒢. ∎

For s ≥ s₁ put q_s² = χ²m^{2(s−s₁)}β, χ = χ(w−a_s−c′(τ−τ_j)), χ = 1 for argument ≤ 0, 0 for argument ≥ d_s, √(−χχ′) smooth, c′ smaller than the outflow speed H w. Then
 (2.3) H(q_s²)+q_s²B+B\*q_s² ≤ −2(c+(s−s₁)ϱ′)q_s²−2e², e² = −χχ′(Hw−c′)m^{2(s−s₁)}β ≥ 0.
**(2.2) is stable:** if ĝ is η-close to ĝ₀ in C³, it holds for the symbols of ĝ with c, ϱ′ replaced by c−C₀η, ϱ′−C₀η. **The error in the rate is proportional to s, and so is the gain. This is the reason why ε does not depend on k.**

**2.3 Energy inequality.** Let V_s(τ) = Σ_±‖Op(q_s)U_±‖².
> **Lemma 2 [PROVED].** *Let u solve (2.1), η-small in H^{k₀}, η ≤ η₀(g₀). For s ≥ s₁+½*
>  (2.4) *d/dτ V_s ≤ −(c+(s−s₁)ϱ′)V_s+C_s‖u‖²_{H^{s+½}×H^{s−½}(supp χ)}.*
> *C_s depends on a bound for u in H^{s+½}∩H^{k₀}.*

*Proof.* Paralinearize (2.1) (Bony). ĝ^{ab}∂²u = T_{ĝ^{ab}}∂²u+T_{∂²u}ĝ^{ab}+remainder. Since ∂²u ∈ L^∞ and ĝ−ĝ₀ ∈ H^{s+½}, the last two terms are in H^{s+½} ⊂ H^s. For F: ∂u ∈ H^{s−½}∩C², so F(y,u,∂u) = T_{F_{∂u}}∂u+T_{F_u}u+(term in H^s). So U solves a paradifferential system with symbols of class C² in y, modulo H^s errors that are bounded by C_s‖u‖_{H^{s+½}×H^{s−½}}. λ₊ ≠ λ₋, so it is diagonalized into half-waves; the coupling has degree −1 after one more step. By symbolic calculus (Section 6, ρ = 1) the derivative of V_s is the quadratic form of (2.3) with an error of order 2s−1, that is ‖U‖²_{H^{s−½}}. The first term on the right of (2.3) is strictly negative: write the excess as the square of a positive matrix symbol. The term e² is an exact square. So no sharp Gårding inequality is needed. Cutoffs: errors of the calculus are supported in supp χ up to smoothing terms; these are controlled by lower norms on a slightly larger set, which is included in the choice of d_s below. ∎

**2.4 Domains.** All orders use the *same* moving margin: on slab j the order-s estimate is on {w < a_s+c′(τ−τ_j)}, a_s = w₀(1+2^{−2s}), and its error needs order s−½ on {w < a_{s−½}+c′(τ−τ_j)}, d_s < a_{s−½}−a_s. At the end of the slab the domain is larger by c′T. The change of chart moves points by ≤ C₀η, and C₀η ≤ c′T/4. So the domain at the start of the next slab is covered. *The loss from the change of chart is paid by the outflow, for each order again. The loss a_{s−½}−a_s may tend to 0.*

**2.5 Change of chart.** At the end of slab j let G_j be the solution in wave gauge, with deviation u_j, and Ψ = the transition from G_j to the chart of (N), Ψ ≈ R_j. Let Ψ̃ = R_j+(mollification of Ψ−R_j at scale δ).
1. New data: pull back by Ψ̃, take h, k, lapse, and shift from it, and **choose ∂_τg_{0a} such that the wave gauge condition holds at the start.** This is an algebraic expression in first derivatives of the metric. So no derivative is lost. (Correction of the whole metric by a new gauge map would lose one derivative.)
2. The new slice is slightly tilted. Deform the slices in the last unit of time by a diffeomorphism that joins 1 to Ψ̃. The pulled-back equation has scalar principal part and η-close coefficients, so Lemma 2 applies during the deformation.
3. Top order: m and β are 𝒢-invariant, and Ψ̃ is C₀η-close to R_j in C². So
  (2.5) V_s(new start) ≤ C₀e^{C₀sη}V_s(old end)+C_{s,δ}(order s−½).
 C₀ in front is independent of s, because an algebraic matrix commutes with Op(q_s) up to lower order.

**2.6 The base order k₀.** N_j, N_j^{end} = deviation in H^{k₀}×H^{k₀−1} at start and end of slab j; n_j = the same in H^{k₀−½}.
1. Lemma 2 and (2.5): N_j^{end} ≤ κ₁N_j+C(T)n_j, κ₁ = C₀e^{−cT/2}.
2. ∂²Ψ = Γ(G_j)∘Ψ·∂Ψ∂Ψ−∂Ψ·Γ(Ψ\*G_j) and (N1), (N2) give ‖Ψ−R_j‖_{H^{k₀+1}} ≤ C₀(N_j^{end}+ε). C₀ does not contain T.
3. Mollification is bounded on H^{k₀+1}, so N_{j+1} ≤ C₀(N_j^{end}+ε). *No negative power of δ occurs here.*
4. Ψ\*G_j is ε-small by (N1), so n_{j+1} ≤ C₀ε+C₀δ^{½}(N_j^{end}+ε).
5. Choose T with C₀κ₁ ≤ ¼, then δ with C₀δ^{½}C(T)² ≤ small, then ε. By induction N_j ≤ C(T)ε and n_j ≤ 2C₀ε for all j. So η = C(T)ε in all steps, and G_j exists on the whole slab (well-posedness in H^{k₀}, small data, fixed time). ∎

**2.7 Higher orders.** Suppose sup_j(order s−½) < ∞. Then (2.4), (2.5) give
 (2.6) V_s^{(j+1)} ≤ C₀e^{C₀sη}e^{−(c+(s−s₁)ϱ′)T}V_s^{(j)}+C_s·sup_{i ≤ j}(order s−½)² ≤ ¼V_s^{(j)}+…,
if C₀η ≤ ϱ′T/2 and T is as in 2.6. **T and ε are fixed before s.** The start value is finite because g is smooth. So sup_j(order s) < ∞. Go up in steps of ½ from k₀. All errors are at least linear in u. So the same recursion, with n_j ≤ 2C₀ε at the bottom, gives (1.2) (after a renumbering of constants; the factor 2^{−j} may be j^{C_k}2^{−j}, which is absorbed in A_k by a contraction ¼). ∎

**2.8 Tower.** Take U_i⁺ = sections τ = i log(1/θ) of the charts G_j over a ball in Σ_{w₀}. (T1): (1.2). (T2): the lateral boundary is strictly spacelike and outgoing for g₀ ([Lin], Corollary to Lemma 1), and this is stable for small η. (T3): the center line is timelike. (T4): g₀ is not flat. (T5): shift the start. ∎

**2.9 First failing line if (N) holds only in C².** For k < k\* the norm is not contracted, so step 1 of 2.6 fails, and n_j is not controlled uniformly over slabs. If the charts of (N) satisfy the wave gauge condition themselves, no step 2.6 is needed. Then C² closeness is probably sufficient, by interpolation in (2.4) [OUTLINE].

## 2A. Periodic orbits and compact invariant sets

**Setting.** Λ = a compact metric space with a continuous flow S^r. For z ∈ Λ a smooth metric ĝ_z(τ,y) on ℝ×Σ_{2w₀} is given, continuous in z in C^∞_loc, e^{−2τ}ĝ_z vacuum, ĝ_{S^rz}(τ,y) = ĝ_z(τ+r,y). Echoing solution: Λ = a circle. Compact set of vertices: S^r = 1.
- **(H1_Λ)** one function w as in Section 1 for all ĝ_z, with uniform constants.
- **(H2_Λ)** the null flows of all ĝ_z form one flow on a compact subset 𝒯_Λ of Λ×S\*Σ. For each invariant probability measure on it the mean of d log(sω)/dτ is negative.

> **Theorem 2 [PROVED].** *Theorem 1 holds with Λ in place of g₀: in (N1) the chart j is ε-close to ĝ_{z_j} for some z_j ∈ Λ, and in (N2) R_j = 1. The constants depend on Λ only.*

*Proof.* The weights of Lemma 1 are integrals over a finite time T₁. So m_z, β_z are smooth in (y,η), uniformly in z, and continuous in z. They depend only on ĝ_z on [0,T₁]. Two points are new.
(a) *z_{j+1} is not S^Tz_j.* The two germs are C(T)ε-close by (N1), (N2). By uniform continuity on Λ the weights differ by a factor e^{±η′}, η′(ε) → 0. In (2.5) this gives e^{2sη′}, which is absorbed for all s if η′ ≤ ϱ′T/8. (Two germs that are equal have equal weights. If two points z have one germ, replace Λ by the set of germs.)
(b) *Coefficients depend on τ.* The factor in Lemma 1 uses H = ∂_τ+(Hamilton field), and nothing else changes. ∎

- **What the tower theory needs from the dynamics on Λ: nothing except (H1_Λ), (H2_Λ).** Hyperbolicity of Λ is relevant for M4, not for this bound.
- **Corollary 1 [PROVED].** *(H2_Λ) holds if it holds over the closure Λ_rec of the union of supports of S-invariant measures on Λ,* since invariant measures of the null flow project to S-invariant measures. *Example:* let Λ be a finite union of vertices and orbits that connect them. Then only the vertices must be tested. The golden-ratio Bianchi II solution with its Kasner states is of this type: (H2_Λ) follows from [Lin] 0.6. (H1_Λ) through the transition was not checked.
- *Uniformity.* If (H1), (H2) hold at each point of a compact set of vertices, they hold uniformly (openness, [Lin] Section 1).
- *Echoing solutions:* p·K is not conserved. (H2_Λ) must be checked for rays inside P, not only on N.
- **Λ of finite smoothness [OUTLINE].** Let Λ be a limit set that is known to be bounded only in H^{k₀+2}, with (H1_Λ), (H2_Λ) and k\*(Λ) < k₀. Use smooth approximations of m_z, β_z (the inequalities (2.2) are strict), and run 2.7 for the metric itself in place of u. Result: *one* bound above threshold gives all orders. Not written: 2.6 at order k₀ with coefficients of finite smoothness.

---

## 3. Trapped null geodesics

### 3.1 The correct formulation
Let γ be a null geodesic in P that stays in a compact set 𝒬 of the rescaled picture up to O. dλ ~ s²dτ/(sω).
- *Rays that end at O always exist:* the generators of N. They are harmless if their mean rate κ is < 1. So "no ray ends at O" is the wrong condition. (b) of [Lin] Lemma 1, "only the generators of N", is sufficient and not necessary.
- *What the linear and the nonlinear theorem need is exactly (H2)*: negative mean of d log(sω)/dτ for each invariant measure on 𝒯. No statement on single rays and no statement on the center is needed.
- *If γ is in a region where K is timelike,* p·K ≠ 0, C^{−1} ≤ sω ≤ C, and |λ| is comparable to s² ([Rate] Proposition 5). So γ has finite affine length and ends at O. A "trapped ray" inside P is the same as a ray that ends at O.

> **Proposition 3 (weight lemma) [PROVED].** *Let X be a Killing field, [K,X] = −cX. Let μ be an ergodic invariant measure on 𝒯. Then p·X = 0 μ-almost everywhere, or the mean of d log(sω)/dτ is exactly −c. For X = K (homothety, c = 0): p·K = 0, or the mean is 0.*

*Proof.* X = e^{cτ}X̂, X̂ independent of τ. p·X = q is constant on each geodesic. Write p = (sω)p̂ in rescaled components, p̂ in a compact set. So log(sω) = log|q|−cτ−log|p̂·X̂|. {p̂·X̂ = 0} is invariant. If it has measure 0, log|p̂·X̂| is finite almost everywhere, and by recurrence its growth along almost every orbit is zero on a sequence of times. So the mean, which exists by Birkhoff's theorem, is −c. ∎

> **Corollary 2 [PROVED].** *(H2) holds if and only if (i) no invariant measure on 𝒯 has p·K ≠ 0, and (ii) the means are negative on 𝒯∩{p·K = 0}. In addition, a measure with p·K ≠ 0 has p·X = 0 for every Killing field X with weight c ≠ 0.*

*Check on Kasner.* X_i = ∂_i has c_i = 1−p_i. If all p·X_i = 0, p is proportional to dt, which is not null. So each ergodic measure has the rate −(1−p_i) for some i: κ ∈ {p₁,p₂,p₃}. This is [Lin] 0.5, 0.6 without integration of the geodesics.

### 3.2 Exact families
- **Kasner, all nonflat vertices:** (H2) by the check above. PROVED.
- **g_ε = F(ε,0):** [Lin] 2.4. It is also the case c = 0 of the next theorem.

> **Theorem 3 [PROVED].** *Let 0 ≤ c < c\*(ε) (the threshold of [Fam], below which O has a past cone). Then (H2) holds for F(ε,c). The mean rates of log(sω) are −4/3 and −(2/3−1/(3Re μ)), μ the roots of*
>  (3.1) *det[μ(μ−1)−2εμJ−(ε−J)M] = 0 with Re μ > ½.*
> *With ν = μ−½:*
>  (3.2) ν⁴−(½−2ε²)ν²+(¼+ε²)²−c²(1+ε²) = 0,
>  (3.3) **κ̄ = 1/3+1/(3Re μ_min) < 1.** *For ε ≥ ½: Re μ = ½+√((R+¼−ε²)/2), R = √((¼+ε²)²−c²(1+ε²)).*

*Proof.* Weights: r 2/3, x 1/3, σ 4/3. M = diag(ε+c,ε−c), S = xᵀMx, W = J∇S·dx, F = r+εS as in [Fam].
1. If p_σ ≠ 0 almost everywhere, Proposition 3 with X = ∂_σ gives −4/3.
2. Let p_σ = 0. Then D·g^{−1}(p,p) = |p_x−p_rW|²−4Fp_r² [SYMBOLIC]. With H = half of this and parameter ℓ: p_r′ = 2p_r², so p_r = −1/(2ℓ) (p_r = 0 gives p = 0), x′ = p_x−p_rW, and
 (3.4) x″ = (2ε/ℓ)Jx′+ℓ^{−2}(ε−J)Mx, r = ℓ²|x′|²−εS.
 This is an equidimensional *linear* system: x = Σℓ^{μ_i}v_i with (3.1). (3.2) is the determinant.
3. A root with Re μ = ½ exists if and only if the symbol ω²+ε²+¼−√(4ε²ω²+c²(1+ε²)) of [Fam] (2.3) vanishes for a real ω, so not for c < c\*. The set of roots is symmetric under μ → 1−μ̄. So two roots have Re μ > ½ (space V₊) and two have Re μ < ½ (V₋).
4. Solutions in V₊ satisfy ℓx′ = C₊x and lie on r = u₊(x); solutions in V₋ lie on r = u₋(x), u_± = xᵀA_±x, C_±ᵀC_± = A_±+εM ([Fam] Theorem 1). G = A₊−A₋ is positive definite: it is ≥ 0 (limit A → A₋ in [FS] Lemma 6), its kernel is invariant under C₊ and C₋, which agree there, and they have no common eigenvalue.
5. Let a ray with p_σ = 0 stay in P̄ up to O. P̄ ⊂ {r ≥ u₊} ([FS] Lemma 6). x and r tend to 0. *ℓ → 0:* if the V₋ part is not zero, it dominates, and r−u₊(x) ~ −xᵀGx < 0. Contradiction. *|ℓ| → ∞:* the V₊ part must vanish, and then r = u₋(x) < u₊(x). Contradiction; x ≡ 0 gives r = 0, where the metric is singular. So the ray is in V₊, with ℓ → 0.
6. There s^{1/3} ~ |ℓ|^{Re μ} (up to bounded factors in the mean) and sω ~ r|p_r| ~ s^{2/3}/|ℓ|. So the mean rate is −(2/3−1/(3Re μ)) < 0. ∎

| ε | c/c\* | Re μ (V₊) | κ̄ | k\* | σ_c = κ̄/(1−κ̄)−½ |
|---|---|---|---|---|---|
| any | 0 | 1 | 2/3 | 7.5 | 1.5 |
| 1 | 0.424 (c = 0.3) | 0.9614 | 0.6800 | 7.9 | 1.63 |
| 2 | 0.6 | 0.9044 | 0.7019 | 8.6 | 1.85 |
| 1 | 0.9 | 0.7424 | 0.7824 | 12.3 | 3.10 |
| 0.3 | 0.95 | 0.7007, 1.0289 | 0.8090 | 14.2 | 3.74 |
| 1 | 0.999 | 0.5258 | 0.9673 | 90 | 29 |
| 1 | 1.05 | all ½ | – | – | no past cone |

- *Check:* the explicit rays were compared with the integration of the full four-dimensional Hamiltonian over a factor e⁶ in ℓ (`checks.log`).
- **Correction to [Lin] 2.4:** the value 0.774 at (1,0.3) is a mean over one short window. The limit is 0.6800.
- **(H1) for F(ε,c), c < c\*:** by Lemma 1 of [Lin]. Its condition (a) is Theorem 3, and P∩Σ is relatively compact ([FS] Lemma 6). In step 4 of that lemma use "means on 𝒯(P̄) are negative" in place of (b). N is at least C². For a w that is only C², smooth it: all conditions are strict.
- **So Theorem 1 applies to every Kasner vertex and to every F(ε,c), c < c\*. The frequency-loss hypothesis fails exactly where the past cone ceases to exist.** There k₀ → ∞.

### 3.3 General vertices: what vacuum and the center do not give
> **Proposition 4 [PROVED].** *There is a static vacuum metric on ℝ×(closed ball), smooth, with K₀ = ∂_t timelike, that contains a closed null orbit which does not come near the axis.*

*Proof.* Weyl metric −e^{2U}dt²+e^{−2U}(e^{2k}(dρ²+dz²)+ρ²dφ²), U = potential of two rods of mass 1 on a < |z| < a+2. The axis |z| < a is regular with k = 0 there (the conical singularities are put on the outer parts). By reflection symmetry a circle z = 0, ρ = ρ₀ is a null geodesic if and only if 2ρU_ρ = 1. ρU_ρ → 0 for ρ → 0 and for ρ → ∞. For a ≪ ρ ≪ 1 it is close to 1, since U ~ log ρ there. So there are at least two circles, and a ball around the origin that avoids the rods contains the inner one. ∎
NUMERICAL: inner circle at ρ₀ = 1.0915, 0.5611, 0.1748 for a = 0.5, 0.3, 0.1; none for a = 1.

- *Transfer [OUTLINE].* In a region that is small against s, a homothetic vacuum metric is a small perturbation of a static one (L_Kg = 2δg, δ → 0). The circle is nondegenerate, so it persists. Not written: solution of the boundary value problem with the gauge condition.
- **Consequence.** "A ray in P reaches N or comes near the center again and again" does not follow from local hypotheses. A proof that trapped rays do not exist must use the smooth past cone N, or the size of the whole P. *No vertex with a trapped ray is known, and none is excluded.*

**Raychaudhuri and vacuum.**
> **Proposition 5 [PROVED].** *Let γ be a trapped ray with sω bounded above and below, λ → 0 at O. Jacobi fields j = |λ|^{½}y satisfy, with σ = −log|λ|, y″ = (¼−Ŝ)y, Ŝ = λ²(tidal matrix), bounded, tr Ŝ = 0 in vacuum. If γ has no conjugate points (in the sense that the unstable Riccati solution is global and bounded), the sum of its positive exponents satisfies*
>  (3.5) **ν₁+ν₂ ≤ 1, and equality implies that the mean of |Ŝ|, and of |W−½|², is zero.**

*Proof.* W′+W² = ¼−Ŝ, W symmetric. Bounded W gives mean tr W² = ½. So mean tr W ≤ (2·mean tr W²)^{½} = 1. Equality forces W = ½ in the mean square. Then Ŝ = ¼−W²−W′ has mean zero against test functions; for an invariant measure, W = ½ on its support, so W′ = 0 and Ŝ = 0. ∎
NUMERICAL: 1,745 disconjugate systems of 3,000 random ones; largest sum 1.00000 (to the digits shown), no violation.

- *Meaning.* y is the rescaled deviation (j/s). A wave packet on γ grows at the rate 1 ([Lin] (2.2) with κ = 1). Spreading in the transversal directions reduces the rate for smooth solutions by half the sum of positive exponents per unit τ, and σ = 2τ. So the net rate is **1−(ν₁+ν₂) ≥ 0**. Focusing by vacuum curvature therefore makes trapped rays *more* harmful, not less, as long as there are no conjugate points.
- *Consequence [OUTLINE; the known gap theorems are not proved for this operator].* A hyperbolic trapped ray without conjugate points and with nonzero tidal tensor gives infinitely many growing smooth modes. Then "modulo finitely many modes" fails in Theorem 1 of [Lin]. If ν₁+ν₂ > 1, which needs conjugate points or elliptic phases, the ray is probably harmless for smooth data although (H2) fails. Constant Ŝ with eigenvalues ±q: harmful for 0 < q < ¾, harmless for q > ¾.
- *Circles as in Proposition 4* have one stable and one unstable direction with equal rates, V_ρρ = −V_zz (checked to 3·10⁻⁶). This is tr Ŝ = 0.
- **So the weakest hypothesis for the linear theorem is probably:** (H2) on {p·K = 0}, and ν₁+ν₂ > 1 on the trapped set with p·K ≠ 0. For Theorem 1 I need (H2) itself.

> **Proposition 6.** *(i) [PROVED] Let 𝒬 be a compact connected set in {K timelike}/K. There is C such that for each trapped ray γ over 𝒬, γ(τ) ∈ I⁺(γ(τ₀)) for τ ≥ τ₀+C. (ii) [CITED theorem, its growth condition not checked] If P is contractible and no null geodesic in P has conjugate points, no ray is trapped over a set as in (i).*

*Proof.* (i) From γ(τ₀) a timelike curve reaches the orbit of K through γ(τ) within bounded log time: follow orbits of K toward O and drift slowly in 𝒬. Then go along this orbit. (ii) Apply Uhlenbeck's Morse relation to the point γ(τ₀) and the orbit through γ(τ): with no conjugate points all null geodesics have index 0, and a contractible space gives N₊−N₋ = 1. So there is exactly one. A first arrival exists and is a null geodesic, so it is γ. But γ(τ) ∈ I⁺(γ(τ₀)) is not a first arrival. ∎
- A trapped ray thus needs strong focusing somewhere in P. Vacuum with a regular center does not exclude strong focusing. **This is where the proof stops.**

**First failing line for a general vertex [OPEN].** *"A homothetic vacuum metric with regular center and smooth past cone has no invariant measure on 𝒯 with p·K ≠ 0."* Known: false without the past cone in the static limit (Proposition 4); true for all exact members of 3.2. Also needed: κ̄ < 1 on N ([Rate] Theorem 4 gives κ\* ≤ 1 only).

---

## 4. Consequences for (C_σ)

> **Theorem 4 [PROVED, from Theorems 1 to 3].** *Let 𝒪 ⊂ X be open. If nonmeagre many x ∈ 𝒪 have a finally unenclosed singular TIP with compact trace that is close in the sense of (N) to a compact invariant set Λ (depending on x) with (H1_Λ), (H2_Λ) and no flat germ, then the conclusions of (C_σ), for every σ, and of (C_∞) hold on 𝒪.*

*Ends for which bounds of all orders are now a theorem:*

| limit set | status |
|---|---|
| one Kasner vertex, or a compact set of nonflat Kasner vertices (u ≤ U) | theorem |
| F(ε,c), c < c\*, and compact sets of these | theorem |
| any other homothetic vertex with κ̄ < 1 on N and no trapped ray with p·K ≠ 0 | theorem; hypotheses open in general |
| echoing vertex, connecting orbits, chaotic compact sets | theorem **if** (H1_Λ), (H2_Λ); not verified for any nonhomothetic vacuum example |
| oscillation with u → ∞ | no tower ([RT] Proposition 6). Not covered: k₀ → ∞, ε → 0 |

**Honest scope.** All members of the first two rows are hidden. For their ends (C_σ) has nothing to say, since it treats finally unenclosed ends. The theorem has content for (C_σ) only at unenclosed limit sets, for example threshold solutions, and no exact one is known in vacuum.

**Remaining content of (C_σ).** For nonmeagre many data one unenclosed end must satisfy:
1. **(R1) Compactness.** In suitable charts the rescaled pieces, with width and nested collar, stay near one compact set Λ in C^{k₀}, k₀ > k\*(Λ). This contains the bounded width, no flat germ, and the middle zone (strong waves at every scale with no compactness). *No method.*
2. **(R2) Frequency loss.** (H1_Λ), (H2_Λ) for this Λ: collar cones separate, and no invariant measure on trapped null geodesics has mean blueshift rate ≥ 1. For homothetic germs this is Corollary 2. *Open in general.*

(R1) and (R2) imply all orders. So for the hierarchy (C_σ), σ ≥ σ₁ > k\*−2, only one order is an assumption when (R2) holds. (R2) is not known to follow from (R1), and (C_σ) does not logically require (R2): an end can have bounds without it.

- *Effect on [Rev] Theorem 3.* For ends near Λ with (H1_Λ), (H2_Λ), (C_∞) costs nothing more than (R1). Then M4 is needed only for C^∞-compact limit sets.
- *Gap.* A bound at σ = 1 is below threshold at all known vertices (k = 3 < 7.5 in wave gauge; the necessary value is σ_c = 1.5). So the tower at σ = 1 alone does not start the argument. Orders between 2+σ_c and k\* are undecided, as in [Lin] 2.3.

**One line: does not close (C_σ). Weakened: for ends near compact limit sets with frequency loss, (C_σ) for all σ is a theorem given compactness at one order k₀; unconditional hypotheses hold for all nonflat Kasner vertices and all F(ε,c), c < c\*.**

---

## 5. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 5.1 Change of chart (2.5, 2.6): constants that depend on k or T in a circular way, or loss of a derivative | ε would depend on k, or the induction would not close | Order of choice: g₀ → k₀, c, ϱ′ → C₀ → T → δ → ε → s. The rough norm of Ψ is bounded by C₀ times the *contracted* top norm, so no negative power of δ occurs. A first version with a negative power of δ did not close. The gauge is restored through ∂_τg_{0a}, not through a new map |
| 5.2 Theorem 3: sign of W, exponents, and rays of V₋ | a wrong sign changes κ̄, or a ray with κ > 1 is missed | (3.4) against the 4-dimensional Hamiltonian: the correct sign agrees to 8·10⁻¹⁰, the other sign fails; c = 0 gives 2/3; threshold = c\* of [Fam], derived there by a different method; V₋ rays run into O with κ > 1 (for Re μ > 0) but lie outside P̄, by G > 0 |
| 5.3 Proposition 5: factor between σ and τ, and the growth rate 1 | the sign of 1−(ν₁+ν₂) | Ŝ = 0 gives ν₁ = ν₂ = ½ and net rate 0, the border value; random test; trace condition on the Weyl circles |

Other weak points: (1) boundary terms of the paradifferential calculus in 2.3 and 2.4 are described, not written in full; (2) the uniform exponent of the matrix cocycle uses a cited theorem whose text I did not see; (3) (N2) excludes drift along isometries that do not commute with K; (4) [FS] Lemma 6 is used as stated there; (5) the constant C₀ in (2.5) must not depend on s: this uses that s enters only through a scalar factor of the symbol.

## 6. Theorems used, and prior work
- **Paradifferential calculus** (Bony), as stated in Alazard–Burq–Zuily [1212.0626](https://arxiv.org/abs/1212.0626), Theorem 2.6 (text read), ρ ∈ [0,1]: *"If a ∈ Γ^m_ρ(R^d), b ∈ Γ^{m′}_ρ(R^d) then T_aT_b − T_{ab} is of order m+m′−ρ"*, also for adjoints; Theorem 2.9 for products. They refer to Métivier's lecture notes, which I could not download.
- **Uhlenbeck**, Topology 14 (1975) 69, as stated in Hasse–Perlick [gr-qc/0511135](https://arxiv.org/abs/gr-qc/0511135), Theorem 1 (text read): *"Consider a globally hyperbolic spacetime (M,g) that admits an orthogonal splitting … satisfying the metric growth condition"*; then N_k ≥ B_k and Σ(−1)^kN_k = Σ(−1)^kB_k. For contractible M: *"N₊−N₋ = 1"*. They state it for past-pointing geodesics; I use the time reversal.
- **Gap for hyperbolic trapping:** Nonnenmacher–Zworski [1302.4483](https://arxiv.org/abs/1302.4483), Theorem 2 (text read): resolvent bounds for *"z ∈ [−δ+ε₀, δ−ε₀]−ih[0, λ₀/2−ε₀]"*, λ₀ = *"the minimal transverse unstable expanding rate"*. This is the source of "half the sum of positive exponents". It is used only in OUTLINE statements.
- **Semi-uniform ergodic theorems:** Sturman–Stark, Nonlinearity 13 (2000) 113. Only secondary descriptions were found. For additive cocycles (all of 𝒯 and m) weak limits of time averages suffice, and no citation is needed.
- **Linear scalar analog:** Singh [2402.00062](https://arxiv.org/abs/2402.00062), see [Lin] Section 7.
- *Search:* six web searches and the texts above. Found: codimension-one stability results for *semilinear* wave equations in similarity coordinates ([2209.07905](https://arxiv.org/abs/2209.07905), [2211.13699](https://arxiv.org/abs/2211.13699)), trapped rays in self-similar dust collapse (1503.08344). Not found: a quasilinear or Einstein version of Theorem 1, Theorem 3, Proposition 5. Zenodo was not used. The search is short. **No claim of novelty.**

## 7. Files
`csigma_near/checks.py` (3.2, 3.3), `checks.log`. Run in that folder with `../.venv/bin/python`, about three minutes.
