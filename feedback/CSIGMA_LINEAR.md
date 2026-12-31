# Linear version of (C_σ) on a homothetic vacuum vertex (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `csigma_linear/` (`sep.py`, `checks.py`).
Levels: **PROVED** (argument here, not refereed); **CITED**; **SYMBOLIC**; **NUMERICAL**; **OUTLINE**; **OPEN**; **REFUTED**.
[RT] = REVIEW_TOWERS.md, [Rate] = RATE_ONE.md, [Mod] = MODULI.md, [KM] = KASNER_MODE.md, [Cat] = EXACT_CATALOGUE.md, [TD2] = TOP_DOWN_2.md.
Conventions: L_Kg = 2g, K points away from O. s = scale, τ = −log s. h has rate λ if it is of size s^{−λ} relative to g. ω = frequency in the frame of a K-invariant observer, sω = normalized frequency.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** On a homothetic vacuum vertex with (H1), (H2) of Section 1, every *smooth* linearized vacuum solution is, on the tower, gauge + a finite sum of smooth modes + a part that tends to 0 in every H^k. So the linear (C_σ) holds **for every σ ≥ 0, modulo a finite-dimensional space of smooth modes** | PROVED |
| 0.2 | (H1) and (H2) hold together if N is smooth, the mean rate on N satisfies **κ < 1 for every invariant measure of the generator flow**, and no null geodesic is trapped inside P | PROVED (Lemma 1) |
| 0.3 | **The direction of the threshold in the task text must be reversed.** For the evolution toward O, H^k is controlled for k *above* a threshold. "Only below a threshold" is true for a fixed rough self-similar solution, which lies in H^k only for small k | PROVED |
| 0.4 | **Theorem 2.** For data that are only in H^{2+σ}, the bound (modulo finite dimension) **fails** if σ < σ_c = κ̄/(1−κ̄) − ½, κ̄ = the largest mean rate on N. In wave gauge it holds if σ > (1+2\|κ\|)/(1−κ) − 3/2 for every mean rate κ on N (11/2 at Kasner (−1,2,2)/3) | failure: PROVED for scalar waves on Kasner, OUTLINE for gravity (constraint correction of packets); second part PROVED |
| 0.5 | **κ̄ = 2/3 exactly, for Kasner (−1,2,2)/3 and for the exact family g_ε**, all ε with regular N. So σ_c = 3/2. **The norm with σ = 1, used in [RT], is below the threshold in both** | PROVED (Section 2.4), geodesic formula SYMBOLIC |
| 0.6 | (H1), (H2) hold at every nonflat Kasner vertex, also when N has finite smoothness. There 1−κ̄ = 1/(1+u+u²), σ_c = u+u²−½ | PROVED |
| 0.7 | Read literally ("for nonmeagre many smooth data"), the linear (C_σ) is **false** at each vertex with a physical growing mode: the good data are a closed subspace of finite positive codimension. This holds at Kasner and g_ε | PROVED |
| 0.8 | For *all* smooth data, without removal of modes: ∫∫\|P_{>M}B\|² → 0 if M = s^{−ε}, any ε > 0. The linear evolution sends no curvature to high normalized frequency | PROVED |
| 0.9 | Nonlinear consequence: near a set of vertices that satisfy (H1), (H2) uniformly, closeness in a weak norm gives boundedness in every H^k. So (C_σ) holds for ends that stay close to such vertices | OUTLINE |
| 0.10 | (C_σ) for general data | **not closed** |

**Plain meaning.** On a fixed self-repeating background, a smooth small disturbance never becomes rough: light on the past cone gains frequency, but the collapse zooms in faster. Only finitely many smooth shapes can grow. This solves the easy half of the assumed estimate. The hard half, strong waves at every scale that build the background themselves, is not touched.
**Implication:** the first test theorem of [TD2] 7.2, row M2, holds in corrected form. A proof of the full estimate cannot use the norm with one extra derivative alone, because that norm is not preserved even at the simplest vertex. **Verdict: good for the linear statement, neutral to bad for (C_σ) itself.**

---

## 1. Formulation

**Background.** g smooth, vacuum, homothetic on a neighborhood of P̄∖O. Coordinates (τ,y), y ∈ D/K, with ∂_τ = −K. Then g = e^{−2τ}ĝ, and ĝ does not depend on τ.

> **(H1)** *There is a K-invariant neighborhood D of P̄∖O with a compact spacelike section Σ (a closed ball, smooth at the center), D ≅ ℝ×Σ, whose lateral boundary is spacelike and outgoing toward O.*
> **(H2)** *Let 𝒯 be the set of null covectors (up to positive factors) whose complete null geodesics stay in D. For each probability measure on 𝒯 that is invariant under the flow, the mean of d log(sω)/dτ is negative. Let −ϱ < 0 be the maximum of these means.*

- The maximum exists: 𝒯 is compact and the rate is continuous. If 𝒯 = ∅, put ϱ = ∞.
- p·K is constant on null geodesics ([Rate] Proposition 5). If p·K ≠ 0 on an orbit of 𝒯, sω is bounded below, and the mean is not negative. So (H2) implies p·K = 0 on the support of each invariant measure. In particular it excludes geodesics that are trapped where K is timelike. **For them the rate is exactly 0 for sω, at the border.**

> **Lemma 1 [PROVED].** *Let N be a smooth null hypersurface, K-invariant, N/K compact, P̄/K a compact ball with spacelike section. For a generator let κ = −d log ω/d log s. Suppose (a) the mean of κ is < 1 for each invariant measure of the generator flow on N/K; (b) the only complete null geodesics in P̄ are generators of N. Then arbitrarily small D satisfy (H1), (H2), with ϱ = 1−κ̄, κ̄ = maximal mean.*

*Proof.*
1. Let w be K-invariant, w = 0 on N, dw ≠ 0, w > 0 outside P. Since N is null, ĝ⁻¹(dw,dw) = 2aw+O(w²). L = −ĝ-grad w is the future generator, and ∇̂_LL = −aL. So the conserved covector is p = φL♭ with L(log φ) = a. Null geodesics as unparametrized curves, and their covectors, are the same for g and ĝ. The normalized frequency is ~ φ. So with b = dτ(L) > 0: **d log(sω)/dτ = a/b = −(1−κ)** along generators.
2. Replace w by e^fw. Then a becomes e^f(a−Lf). By (a) all means of a/b for V = L/b are negative, so for large T the average F_T of a/b along V over time T is negative everywhere. f = −(1/T)∫₀^T(T−t)(a/b)∘V_t dt gives Vf = a/b−F_T > a/b. So after the change a < 0 on N/K.
3. Then dw is timelike on {w = ε} for small ε > 0, and w increases to the future. So this boundary is spacelike and outgoing.
4. As ε → 0 the sets 𝒯 decrease to the set of (b). Conormals of N are the only directions there. Maximal means are upper semicontinuous, and for w = ε small only geodesics near these conormals remain. If ϱ were not 1−κ̄ in the limit, a limit measure on conormals of N would contradict (a). ∎

- *Condition (a) is also necessary for step 2.* If some mean of κ is ≥ 1, no function f works, and nearby ingoing cones do not separate from N.
- **Corollary (towers) [PROVED].** *Under (H1) the sections H_{θ^j}Σ form a tower in the sense of [RT], for θ near 1, for every σ.* The lateral boundary is strictly spacelike, so H_θΣ lies in D⁺ of a smaller concentric ball with a margin. This proves the criterion of [RT] 3.3 from κ̄ < 1.
- **(H1), (H2) are open** under C² changes of (g,K) in the class of homothetic metrics [PROVED: strict spacelike boundary; upper semicontinuity of 𝒯 and of the maximal mean]. So they hold for F(ε,c) with small c.

**Linear operator.** Solve □X = (source) once, so that h is in wave gauge: □h+2Rm·h = 0. S(T) = evolution from τ₀ to τ₀+T, followed by the homothety and multiplication by e^{2T}. It acts on data (h,∂_τh) in E_k = H^k×H^{k−1}(Σ). The equation is stationary in τ, so S(T) is a strongly continuous semigroup. Data that satisfy the constraints and the gauge condition form a closed invariant subspace V_k. 𝒢_k ⊂ V_k is the closure of pure gauge solutions L_Xg, □X = 0.

**Linear (C_σ).** A solution h satisfies it if there is a vector field X, smooth in D, and at each stage j a change L_{Y_j}g with Y_{j+1}−Y_j bounded (choice of slices and parametrizations, permitted in [RT] 2.1), such that the rescaled data of h−L_Xg−L_{Y_j}g on H_{θ^j}Σ are bounded in H^{2+σ}×H^{1+σ}. The other parts of a tower ((T2) to (T4)) are open conditions on the background, so to first order they give no further condition.

---

## 2. High frequency

### 2.1 The essential spectral radius
> **Proposition 2 [PROVED].** *Let (H1), (H2) hold. For k ≥ 1*
>  (2.1) r_ess(S(T);E_k) ≤ e^{Tγ_k}, γ_k = sup_μ{1+2|κ_μ|−(k−½)(1−κ_μ)},
> *μ over invariant measures on 𝒯, 1−κ_μ = −(mean of d log(sω)/dτ). So γ_k → −∞ for k → ∞, at least like −kϱ.*

*Proof.*
1. *Outflow boundary.* Extend data by a fixed extension operator, solve on a slightly larger slab, and restrict. By (H1) the result on Σ does not depend on the extension. The operator is a restriction of a Fourier integral operator. Only null geodesics that lie in D̄ for the whole time contribute, up to compact operators. The norm of the extension is one constant, independent of T. It does not change an exponential rate.
2. *Symbol.* For geometric optics solutions the photon number is conserved: |h|²ω·(proper volume) = const, in a parallel frame. Rescaled volume is s⁻³ × proper volume. So the squared H^k norm changes by the factor
  (2.2) s^{−3}ω^{−1}(sω)^{2k} = **s^{−2}(sω)^{2k−1}**.
 With sω ~ s^{1−κ} the norm grows at the rate 1−(k−½)(1−κ).
3. *Frame.* The parallel frame along p differs from the invariant frame by a boost e^{±∫κ} and null rotations. This is a triangular cocycle with exponents ±κ, 0. A symmetric 2-tensor gives at most 2|κ|.
4. The essential norm of S(nT) is at most C·sup of the symbol over orbits that stay in D for the time nT. The limit n → ∞ of (1/nT)log is the maximum over invariant measures (semi-uniform subadditive ergodic theorem, Schreiber; Sturman–Stark; from memory). ∎
- *This method is known:* for advective equations Vishik's formula states r_ess = e^{tμ}, μ = the maximal exponent of the bicharacteristic amplitude system (Shvydkoy, math-ph/0412019, Section 7 here).
- *Exact check.* On Kasner, plane waves are exact. The rescaled squared norm is t^{−Σ(1−p_i)}(tω)^{2k−1} = t^{−2}(tω)^{2k−1}, which is (2.2). NUMERICAL, from the ordinary differential equation, u = 1, 3/2, 2 and k = 1 to 8: predicted and measured rates agree within 2·10⁻⁵ (`checks.log`). At u = 1 the rate is zero at k = 3.5.

### 2.2 The two directions of the threshold
- *Forward, all data of class H^k:* bounded modulo finite dimension for k large.
- *One rough self-similar solution* |w|^P of rate 0: it stays bounded, but it is in H^k only for k < P+½. It is the reason that S on H^k, k < P+½, has infinitely many neutral or growing solutions. So the two statements are one fact. **For smooth data only the first is relevant, and there is no upper limit for σ.**

### 2.3 Data of finite regularity
> **Theorem 2.** *Let κ̄ be attained at an invariant measure μ on N. (a) If 2+σ < ½+1/(1−κ̄), that is*
>  (2.3) **σ < σ_c = κ̄/(1−κ̄) − ½,**
> *then the rescaled solutions are not bounded in H^{2+σ}×H^{1+σ} for all data in any closed subspace of finite codimension modulo gauge. (b) If 2+σ > ½+(1+2|κ_μ|)/(1−κ_μ) for all μ, they are bounded modulo a finite-dimensional space.*

*Proof.* (b) is Proposition 2 with γ_k < 0. (a) If all data in such a subspace had bounded orbits, Banach–Steinhaus would give a uniform bound of S(T) on it, so on the quotient r_ess ≤ 1. For fixed T take a packet with frequency N₀ → ∞ and covector conormal to N at a point of the support of μ, polarization transverse and trace-free. (2.2) gives growth at the rate 1−(2+σ−½)(1−κ̄) > 0. This growth is not gauge: the leading part of the linearized curvature is ω²h_AB with boost weight zero for h_AB, and L_XRm is of lower order in frequency. ∎
- *Level.* For the scalar wave equation on Kasner: PROVED. For gravity the packet must be corrected to satisfy the constraints. This is standard, with an error O(1/N₀) and finitely many obstructions, but I did not write it: OUTLINE.
- *Consistency with the ledger 2.1:* a function with |w|^{1+e}, e = κ/(1−κ), is in H^{2+σ} exactly for σ < e−½. So (2.3) is the known exponent. It also agrees with the published threshold α = 1/(1−k²) for scalar waves with κ = k² (Singh, Section 7).
- *Gap.* Between (a) and (b) nothing is decided. The term 2|κ| comes from gauge components in wave gauge. I expect that σ_c is the true border.

| σ | condition so that the norm of (C_σ) can propagate by itself (necessary) |
|---|---|
| ½ | κ̄ < ½ |
| 1 | κ̄ < 3/5 |
| 3/2 | κ̄ < 2/3 |
| any | κ̄ < (2σ+1)/(2σ+3) |

### 2.4 Known backgrounds

| background | (H1), (H2) | κ̄ on N | σ_c | linear (C_σ) for smooth data |
|---|---|---|---|---|
| Kasner (−1,2,2)/3 | yes | **2/3** (equator; poles −1/3) | 3/2 | every σ, modulo finite dimension |
| Kasner, parameter u | yes (N not smooth for u > 1) | p₃ = (u+u²)/(1+u+u²) | u+u²−½ | every σ, modulo finite dimension |
| g_ε, 0 < ε < 3√3 | (H2) yes; (H1) proved for small ε, and by Lemma 1 where P̄ has a spacelike section | **2/3** (equator; poles −1/3) | 3/2 | the same |
| F(ε,c), small c | yes, by openness | 2/3+o(1) | 3/2+o(1) | the same |
| F(ε,c), other c below the threshold of regular N | not proved. Finite windows give κ up to 0.774 ([Rate] 6.4) | – | about 2.9 if κ̄ = 0.774 | conditional on (H2) |
| echoing scalar solutions, κ = 0.386 to 0.859 (analog) | (H2) needs no trapped rays, [Rate] 3.3 | κ | 0.13 to 5.6 | analog with a period, for a test field |

*Kasner [PROVED].* Take D = {Σ(x_i/(Lt^{c_i}))² ≤ 1}, c_i = 1−p_i, L > 1/min c_i. For the function f in this definition, at t = 1 and f = 1: |f_t| = 2Σc_ix_i²/L² ≥ 2 min c_i, and |∇f| ≤ 2/L. So the boundary is spacelike, and f increases toward t = 0. A null geodesic is x = x₀+∇_cE(c,t), and it stays in D only if x₀ = 0. Its normalized frequency is t(Σc̃_i²t^{−2p_i})^{1/2}, c̃ the constant momentum. The invariant measures sit on the axes (or the equator), with exponents 1−p_i. So ϱ = 1−p₃. No smoothness of the surface N is used.

*g_ε [PROVED from the Hamiltonian, SYMBOLIC].* In (2.1) of [Cat] with S = ερ², r = η², momenta q = p_σ, l = p_φ (`sep.log`; the sign of W was fixed by Ric = 0):
 (2.4) D·H = −4r p_r²+4p_r(qr²−εl)+p_ρ²+(l/ρ+εqρ³)², η′² = α²+(qη³−εl/η)², ρ′² = α²−(l/ρ+εqρ³)², dλ = D dλ′ (λ′: parameter after division of H by D; α: separation constant).
1. A geodesic that stays in P̄ up to O has ρ ≤ Cη → 0. For l ≠ 0 the second equation keeps ρ away from 0. So l = 0.
2. α ≠ 0: η′ → −|α| and ρ/η → 1 when η → 0, so it ends at O and tends to the equator. D ~ η⁴, so λ ~ η⁵ ~ s^{5/3}. **κ = 2/3, for every ε.** sω ~ s^{1/3}.
3. α = 0: ρ = 0. Two null lines, σ = 0 and σ = −r²/2. λ ~ s^{2/3}, κ = −1/3, sω ~ s^{4/3}. ∎
- The values 0.634 to 0.689 of [Rate] 6.4 for c = 0 are not converged values of the number 2/3.
- *Remark on [Cat] 2.3:* the line x = y = σ = 0 is null (g_rr = 0). It is a pole of N. The timelike center is ρ = 0, σ = −r²/4.

---

## 3. Low frequency

> **Proposition 3 [PROVED].** *Let γ_k < −δ < 0. (i) S(T) on E_k has only finitely many eigenvalues with |z| ≥ e^{−δT}, each of finite multiplicity. (ii) The generalized eigenvectors are smooth on D and are the same for all larger k. (iii) Smooth solutions satisfy*
>  (3.1) h = Σ_i s^{−λ_i}Σ_m τ^m h_im(y) + h_∞, ‖h_∞(τ)‖_{E_k} ≤ C e^{−δτ}, Re λ_i ≥ −δ,
> *with the components written in the invariant frame.*

*Proof.* (i) definition of the essential radius, and the resolvent is analytic for large |z|. (ii) Let k′ > k. The Riesz projection Π_k agrees with Π_{k′} on the dense subspace E_{k′}. The range of Π_k has finite dimension, so it equals Π_k(E_{k′}) ⊂ E_{k′}. (iii) The range is invariant under the semigroup, which acts there as the exponential of a matrix. The rest is (1−Π_k). V_k and 𝒢_k are invariant under Π_k ([Mod] Theorem 2, step 3). ∎
- This proves (B) of [KM] (rates of smooth modes are bounded above) under (H1), (H2), so at every nonflat Kasner vertex and at g_ε for small ε.
- **How modes enter.** Let 𝒰 = the span, in (range of Π_k in V_k)/(gauge part), of generalized eigenvectors with Re λ > 0, together with those with Re λ = 0 that grow like a power of τ and whose growth is not of the form L_Yg.
 - *Gauge modes.* The shift of O has rate 1. It is removed by one fixed X, that is by the tower at the shifted vertex. Other growing gauge modes are removed in the same way.
 - *Neutral modes* are bounded. Change of Kasner exponents gives 2δp_i(log t)t^{2p_i}dx_i². This grows like τ, but τ-growth is L_{Y_j}g with Y_j = jδp_i(log θ)x_i∂_i, a rescaling of coordinates with bounded steps. So it is bounded in the sense of Section 1. It is the direction of nearby vertices.
 - *Growing modes* are exact first-order nearby solutions that leave the background.
- *Kasner (−1,2,2)/3:* physical growing modes 2/3, 1/3, 1/3 ([KM] 0.3, whose condition (B) is now supplied). NUMERICAL check with the twist equation ω_ηη+5ω_η/η = Δω on ρ ≤ (1+ε₀)η, no boundary condition at the outflow boundary: rates 2/3 (m = 0), 1/3 (m = ±1), 0 (m = ±2) and then −1/3, −2/3, …. They do not change with the grid or with ε₀ = 0.1, 0.3. No other rate ≥ 0 appears for |m| ≤ 2. This sector is x-independent only.

---

## 4. The theorem

> **Theorem 1 [PROVED, given the standard facts named in Section 2.1].** *Let g be a homothetic vacuum vertex with regular center and (H1), (H2). (For a metric with smooth N: Lemma 1, that is κ̄ < 1 on N and no other complete null geodesic in P̄.) Then there is a finite-dimensional space 𝒰 of smooth non-decaying modes modulo gauge (Section 3), and continuous linear functionals ℓ_i on smooth data, such that for each smooth linearized vacuum solution h:*
> *(i) h = (element of 𝒰 given by ℓ_i(h)) + L_Xg + L_{Y_j}g + (bounded neutral part) + (part of size O(s^{δ}) in every H^k).*
> *(ii) h satisfies the linear (C_σ) for one σ ≥ 0 ⇔ for every σ ≥ 0 ⇔ its component in 𝒰 is zero.*
> *(iii) The bound uses the norm of the data in H^k, k > ½+(1+2|κ|)/(1−κ) (sup over μ), and not the norm in H^{2+σ}. By Theorem 2 this loss cannot be avoided for σ < σ_c.*

*Proof.* Choose k ≥ 2+σ with γ_k < −δ. Use (3.1). A nonzero component in 𝒰 grows in L² of a gauge-invariant quotient norm on a space of finite dimension, where all norms are equivalent. So it is unbounded in every H^{2+σ}. ∎

**Consequences.**
1. *Literal form.* (C_σ) says "for nonmeagre many data". If 𝒰 ≠ 0, the linear good set {ℓ_i = 0} is closed with empty interior. So the literal linear form is false at Kasner and g_ε. This is no evidence against (C_σ): an orbit in a growing direction leaves the region where the linear equation is valid, after log time ~ λ⁻¹log(1/size).
2. *Row M2 of [TD2] 7.2.* The statement "smooth data ⇒ liminf ∫∫|P_{>M}B|² < ∞ for one M" is
 - true if the component in 𝒰 is zero. The part h_∞ tends to 0;
 - for other data equal to s^{−2λ}·‖P_{>M}B_mode‖². It is finite only if P_{>M}B_mode = 0. Smoothness gives only ‖P_{>M}B_mode‖ ≤ C_jM^{−j}. At Kasner, in homogeneous charts, B of the 2/3 mode is constant, and P_{>M} annihilates it. In general charts, or for general vertices, there is no reason for this;
 - **true for all smooth data if M = M(s) = s^{−ε}** [PROVED: C_js^{εj−λ} → 0 for j > λ/ε, with polynomial factors harmless].
3. *Without (H2).* If a null geodesic is trapped where K is timelike, (2.2) gives growth at the rate 1 for packets in every H^k, whatever k is. Then Theorem 1 needs a spectral gap: spreading of the trapped set at a rate larger than this growth. **First failing line for a general smooth vertex: "no null geodesic is trapped in the rescaled interior".** It is proved for Kasner and g_ε, and OPEN in general.
4. *κ̄ ≥ 1.* Lemma 1 fails. By [Rate] Theorem 4 the corrected rate κ\* is ≤ 1 at attracting generators. The case κ̄ ≥ 1 > κ\* needs norms with direction-dependent weights and is not treated.

---

## 5. Consequences for the nonlinear (C_σ)

**5.1 What does not survive.** For a general end write one stage as S_j, the evolution on the metric of the solution itself.

| step | linear, fixed vertex | nonlinear |
|---|---|---|
| boundary | (H1) | assumed in (C_σ) as nested collar (T2) |
| frequency loss ϱ > 0 | from (H2), by compactness of 𝒯 | needs null geodesics of the solution, uniform over all j. **Fails first here:** it needs ∂g bounded in L^∞ at each scale, which is part of the conclusion |
| remainder S_j − (geometric optics) compact | the coefficients are smooth and fixed | the coefficients are as rough as the solution. With moderate waves at every scale the remainder has size (strain)×(norm), with no small factor ([Rate] 3.4) |
| finitely many modes | Riesz projection | no fixed operator, no projection |
| end of growth | modes grow for all time | orbits leave, and nothing is known on the next state |

So the middle zone is untouched. In addition 0.5 gives one negative fact: **a proof that propagates only the norm with σ = 1 from scale to scale fails already in the linear theory at Kasner and g_ε.** A proof must carry more than 7/2 derivatives at these vertices, and an unbounded number over the Kasner circle (σ_c = u+u²−½). It uses smooth data and not only data of class H³. The definition in [RT] is not affected, since n may depend on x. But the closed set F with fixed n cannot be shown invariant by estimates in that norm.

**5.2 Orbits near a vertex.**
> **Proposition 4 [OUTLINE].** *Let 𝒵 be a compact set of homothetic vertices with (H1), (H2) and uniform ϱ. If the rescaled pieces of a smooth vacuum solution, in a common gauge, stay ε-close to 𝒵 in C², ε small, for all late τ, then they are bounded in every H^k. So this end satisfies (C_σ) for every σ.*

*Reason.* Sum over a long block of stages. For k large the top-order part contracts, by Proposition 2, and a C²-small change of the metric changes the frequency rate little. So ‖h_{j+1}‖_{H^k} ≤ ½‖h_j‖_{H^k}+C_k, with C_k from lower norms and interpolation. *Not written:* the tame estimate with the contraction constant (quasilinear loss of one derivative, treated with an energy norm adapted to the symbol), and the gauge for all τ.
- This includes data on the center-stable manifold of a hidden vertex, and a threshold solution, if it stays near one vertex. For an echoing threshold solution replace the homothety by the discrete one; Proposition 5 of [Rate] is then not available, and (H2) must be checked.
- *Existence* of a center-stable manifold of finite codimension is not proved here. It is not needed for the statement above.
- **Weakening of the assumed statement [OUTLINE].** For ends with all limits near vertices of class (H1), (H2), (C_σ) is equivalent to compactness of the rescaled solutions in C² (with (T2)). For such ends the parameter σ is irrelevant. For general ends there is no change.

**5.3 Oscillating ends with u → ∞ ([RT] 3.2).** The linear picture agrees with "no tower":
1. *Loss of the gap.* ϱ = 1/(1+u+u²) → 0, and the necessary number of derivatives is u+u²+3/2 → ∞. So no fixed k serves all epochs.
2. *Width.* P has half width s/(1−p₃) = (1+u+u²)s, and |E|t² = 0.544, 0.362, 0.133, 0.0141 at u = 1, 3, 10, 100 (≈ √2/u). So a tower at u needs radius n ≳ u² and non-flatness m ~ u. No 𝐩 works for unbounded u.
3. *Limit.* At the exponents (0,0,1), K does not contract x₃. P̄/K is not compact and (H1) fails. t = 0 is a regular null surface of flat space. A unit box cannot contain the past set, and its limit is flat. This is Lemma A (i) of [RT].
- Each finite part of the sequence with u ≤ U has uniform (H1), (H2). So the obstruction comes only from u → ∞. The growing rate 2|p₁| = 2u/(1+u+u²) → 0 also: such an epoch is left slowly.
- *Limit of this test:* it uses fixed Kasner backgrounds, not the transitions. The proof for the stated class is [RT] Proposition 6. **The claim is confirmed, not re-proved.**

---

## 6. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 6.1 The exponent in (2.2) | a wrong power of the volume or of ω moves σ_c | exact Kasner formula; ODE for u = 1, 3/2, 2 agrees within 2·10⁻⁵; Minkowski: threshold k = 3/2, equal to the border of the solution y log y of [Mod] (1.2); agrees with Singh's α = 1/(1−k²) |
| 6.2 Boundary and corners (Prop. 2, step 1): modes created by the choice of D | false modes, or missing ones | twist sector: the same rates for ε₀ = 0.1 and 0.3 and two grids; growing rates agree with the algebraic list of [KM] |
| 6.3 κ̄ = 2/3 on g_ε, and no trapped geodesics | a wrong sign in the metric, or geodesics with l ≠ 0 | Ricci = 0 at a rational point for one sign of W, nonzero for the other; (2.4) contains l; [Rate] 6.4 values lie on both sides of 2/3 |

Other weak points: (1) the closure of gauge solutions in the quotient ([Mod], point 2); (2) at non-gauge neutral modes a true Jordan block is not excluded, also at Kasner. It would belong to 𝒰; (3) Theorem 2 (a) for gravity (constraints); (4) the ergodic theorem in 2.1 is cited from memory; (5) Lemma 1, step 4 is short.

---

## 7. Prior work (short search, 31 December 2026)
Six web searches, arXiv records, text of two papers. Zenodo not used.
- **Singh, [2402.00062](https://arxiv.org/abs/2402.00062)** (abstract and Proposition 1.1 read): scalar waves on k-self-similar interiors: *"Above a threshold regularity set by the k-self-similar scalar field, solutions are shown to always obey self-similar bounds"*. Proposition 1.1: data |v|^α across the cone; bounds for α ≥ 1/(1−k²), instability for 1 < α < 1/(1−k²). This is the scalar case of Section 2, with the same threshold.
- **Shvydkoy, [math-ph/0412019](https://arxiv.org/abs/math-ph/0412019)** (introduction read): *"for the essential spectral radius r_ess(G_t) of the semigroup operator G_t the following formula holds: r_ess(G_t) = e^{tμ}, where μ is the maximal Lyapunov exponent of the amplitude"* (Vishik), also with constraints and in Sobolev spaces, on the torus and for advective equations. Not for wave equations with an outflow boundary. The proof in 2.1 uses the same method.
- Vasy, [1012.4391](https://arxiv.org/abs/1012.4391) (abstract): Fredholm framework for non-elliptic problems, the usual tool for Proposition 3. Not used as an input.
- Singh–Zheng [2605.16095](https://arxiv.org/abs/2605.16095), Zheng [2605.16235](https://arxiv.org/abs/2605.16235) (abstracts): stability of C^{1,α} self-similar scalar solutions at the regularity of the background.
- *Not found:* linearized vacuum gravity on homothetic vertices with a regular center; Lemma 1; κ̄ = 2/3 on g_ε. The search is short. **No claim of novelty.**

## 8. One line
**Linear (C_σ) is proved for smooth data on homothetic vacuum vertices with κ̄ < 1 on N and no trapped null geodesics (all nonflat Kasner vertices, g_ε and F(ε,c) for small parameters), for every σ, modulo finitely many smooth modes; it fails for data of class H^{2+σ} only, σ < κ̄/(1−κ̄)−½ (gravity: outline). It does not close (C_σ). Weakened: row M2, first part, is done in corrected form; (B) is a theorem under (H1), (H2); (C_σ) itself is weakened only near such vertices, to C² compactness (outline).**

## 9. Files
`csigma_linear/sep.py`, `sep.log` (metric check and (2.4)); `checks.py`, `checks.log` (growth of H^k norms; twist spectrum; large u). Run in that folder with `../.venv/bin/python`.
