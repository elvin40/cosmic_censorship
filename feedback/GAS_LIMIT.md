# The high-frequency gas limit as one object behind (C_σ) and M1′ (2026-12-31)

One author (AI), no second reader. Script: `gas_limit/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, not refereed); **PUB** / **PRE** (published or arXiv / other manuscript); **MODEL**; **OUTLINE**; **CONDITIONAL**; **HEURISTIC**; **NUMERICAL**; **ASSUMED**; **OPEN**.
[T3] = TOP_DOWN_3, [RT] = REVIEW_TOWERS, [Mar] = MARGIN, [P] = M1PRIME, [Sc] = M1_SCENARIOS, [LL] = L2_L3, [CL] = CSIGMA_LINEAR, [Rate] = RATE_ONE, [Red] = FULL_WCC_REDUCTION, [A5]–[A7] = ../astra rounds 5 to 7. "Gas" = the massless Vlasov measure μ of a high-frequency limit. EV = Einstein–massless Vlasov.

## 0. Results

**Neither (C_σ) nor M1′ closes. The number of assumed statements stays 3.**

| no. | statement | level |
|---|---|---|
| 0.1 | **Correction of the observation in the task.** Under L²-curvature bounds the limits of rescalings are **vacuum**, not gas. A gas appears only if the normalized curvature energy is unbounded (M2 fails) and first derivatives stay bounded | PROVED (1.3) |
| 0.2 | **Theorem 1.** Outer trapped balls persist if metrics converge only in C⁰, with bounded first derivatives and k_n → k weakly. The surface must be moved. No field equation is used | PROVED (2.1) |
| 0.3 | **Theorem 2.** Focusing in the limit forces focusing in the approximating metrics. C⁰ convergence is sufficient | PROVED (2.3) |
| 0.4 | So one hidden limit germ hides the end, also if this germ contains gas | PROVED, given (E′) of 2.2 |
| 0.5 | The limit system is **not** easier without symmetry: it contains vacuum. It also has self-similar solutions with **arbitrarily weak** gas at every scale, and static photon shells. Vacuum has no such vertex near flat space | PUB (quoted) + PROVED remark (3.2) |
| 0.6 | **Proposition 4.** Gas with bounded phase-space density cannot stay at every scale if the normalized strain is < ½. So the uncertain case "weak gas at every scale" is excluded in the limit system for smooth data | PROVED for EV; CONDITIONAL for vacuum |
| 0.7 | **Proposition 5 (reason why the route stops).** The limit pair (g₀,μ) does not contain the frequency. (C_σ) and M1′ need exactly the frequency | PROVED |
| 0.8 | Beams that focus every late cone need infinite phase-space density in the gas, or frequency ≥ c·v in vacuum. Free gas with bounded density never does it | MODEL, PROVED there (4.1) |
| 0.9 | (C_σ) can be replaced by a weaker statement (C_w), at the price of a stronger M4 | OUTLINE (3.4) |

**Implication:** the gas limit gives control of trapping and focusing, but not of the creation of high frequency. **Verdict: good for the step "hidden limit ⇒ hidden end"; bad for the hope that one gas theorem removes (C_σ) or scenario 3.**

---

## 1. What is proved about the limit

### 1.1 Forward direction (limits of vacuum are EV)

| source | hypotheses | conclusion |
|---|---|---|
| Huneau–Luk [2403.03470](https://arxiv.org/abs/2403.03470), Theorem 1.5, TeX read | smooth g_n → smooth g₀ on a bounded open set, "\|g_n−g₀\| ≤ λ_n", "\|∂g_n\| ≲ 1, \|∂²g_n\| ≲ λ_n⁻¹", generalized wave coordinates with "\|H_n−H₀\| ≲ λ_n^η, \|∂H_n\| ≲ 1" | "Burnett's conjecture … is true under Assumption": μ ≥ 0, on the light cone, Ric(g₀) = ∫ξξdμ, Vlasov equation. No symmetry |
| Huneau–Luk [1907.10743](https://arxiv.org/abs/1907.10743); Guerra–Teixeira da Costa [2107.00942](https://arxiv.org/abs/2107.00942) | U(1) symmetry, elliptic gauge | the same; the second paper needs no control of higher derivatives (abstract) |
| Luk–Rodnianski [2009.08968](https://arxiv.org/abs/2009.08968), limit theorem (label thm:limit.intro) | double null gauge, regular in the angular directions, characteristic data with uniform bounds | "g_n → g_∞ in C⁰ and weakly in W^{1,2}"; g_∞ solves "the Einstein–null dust system with two families of null dusts which are potentially measure-valued". Uniqueness of the limit from its data |
| Ma–Tao–Zhang, manuscript of 2026-12-20 with Lean code (public repository Oho1e/Burnett-Conjecture-Lean), readme and hypotheses read | smooth vacuum g_n → smooth g₀ locally uniformly, first derivatives bounded on compact sets. No gauge, no symmetry, no bound of second derivatives | μ ≥ 0, null, Einstein equation, transport. "The reverse construction and nonsmooth limits lie outside its scope". AI-assisted; human review "not yet complete" |

**Open** (survey [2404.07659](https://arxiv.org/abs/2404.07659), read): "Does the Burnett conjecture still hold if we only assume g_i → g in C⁰ and weakly in H¹?" The answer is yes only in the angularly regular setting. All theorems outside that setting need a **smooth** limit.

### 1.2 Reverse direction (which gases are limits of vacuum)

| source | limits that are reached |
|---|---|
| Luk–Rodnianski, theorem on approximation by vacuum (label thm:reverse.Burnett) | angularly regular solutions with two null dusts, large data, on a thin strip ū ≤ ū_{**}; the dust avoids an open set of directions; b = 0 on one cone |
| Touati [2402.17530](https://arxiv.org/abs/2402.17530), main theorem | any finite number of null dusts, no symmetry; local in time; background close to Minkowski space (ε ≤ ε₀) |
| Huneau–Luk [2506.21779](https://arxiv.org/abs/2506.21779), Theorem 1.1 | genuine Vlasov fields, U(1) symmetry, small, compactly supported, regular; time interval [0,1] |

**Open** (same survey): global constructions, large data outside the angularly regular setting, a Vlasov field with a density in 3+1 without symmetry, and waves "beyond caustics". The last item is exactly the region at a focus.
A manuscript on Zenodo claims the local reverse statement for smooth Vlasov limits (PRIOR_WORK_5). I did not open it, by instruction.

### 1.3 Which failure of compactness gives a gas
Let G_j be rescaled pieces of one vacuum solution, in charts of unit size, with uniformly Lorentzian metrics.

| bound that holds uniformly | what can be lost | limit | tool |
|---|---|---|---|
| (a) H^{2+σ}×H^{1+σ}, σ > ½ | nothing | vacuum, strong convergence | towers, [RT] |
| (b) L² curvature: g bounded in H² | curvature energy | **vacuum**; the defect is in the Bel–Robinson tensor, and it does not act on the metric | [Mar] Theorem 1; M3A |
| (c) \|∂g\| ≤ n only | energy of first derivatives | **gas**: EV, if 1.1 applies | this file |
| (d) no bound of ∂g | everything | not known | – |

> **Lemma 0 [PROVED].** *In case (b) the limit is vacuum and μ = 0.*

*Proof.* By Rellich ∂G_j → ∂G strongly in L²_loc. Ric is linear in ∂²g and quadratic in ∂g, with coefficients that converge uniformly. So Ric(G) = lim Ric(G_j) = 0 as distributions. μ is the defect of ∂G_j in L², so it is 0. ∎ (The survey states the same for H^{1+ε}.)

So "(T1)–(T3) with L² curvature bounds give a gas" is false. (C_σ) can fail in three ways: (b), (c), (d). **The gas is case (c) only.** In case (c) the normalized curvature energy tends to ∞ ([LL] 4.5 has the same dichotomy).

---

## 2. Persistence (Question A)

### 2.1 Trapped balls
[Mar] Theorem 1 needs weak H²×H¹ convergence. Then ∂h_n → ∂h strongly on surfaces. In the gas limit θ⁺_n − θ⁺ is of size 1 at points, on every fixed surface.

> **Theorem 1 [PROVED].** *Let U be an open neighborhood of a compact ball Ω in a 3-manifold, S = ∂Ω smooth, h ∈ C², k ∈ C¹ on U, θ⁺ ≤ −δ on S. Let (h_n,k_n) be smooth, h_n → h uniformly, |∂h_n|+|k_n| ≤ C, k_n ⇀ k weakly\* in L^∞. Then for large n there are smooth S_n = ∂Ω_n in any given neighborhood of S, graphs over S with small slope, with θ⁺_n ≤ −δ/2 on S_n. Points of int Ω stay in int Ω_n, if the neighborhood is small.*

(∂h_n ⇀ ∂h follows from uniform convergence and the bound.)

*Proof.* Let (x,z) be normal coordinates of h near S, z increasing outward. For a graph z = v(x),
 θ⁺_n[v] = −A_n^{ij}(x,v,∇v)∇²_{ij}v+B_n(x,v,∇v), A_n → A uniformly, |B_n| ≤ C₀ for |∇v| ≤ 1.
For the limit write B₀(x,z) = θ⁺[{z = const}], β(x) = B₀(x,0) ≤ −δ, C₁ = sup|∂_zB₀|. Let also |β| ≤ C₀.
1. *Flow from above.* Fix a small ε > 0 and K = 3C₀/ε. Let v_n(t,x) solve
  ∂_tv = −E_n(v), E_n(v) := θ⁺_n[v]−β+Kv, v(0,·) = ε.
 E_n(ε) ≥ −2C₀+3C₀ > 0. By the comparison principle −ε ≤ v ≤ ε, and by the maximum principle for the linear equation of ∂_tv, ∂_tv < 0 for all t.
2. *Uniform bounds.* First truncate the dependence on ∇v at |∇v| = η, η small. Then the coefficients are uniformly close to A(x,0,0) for ε, η small and n large. The rest is bounded by 5C₀. Parabolic L^p theory (p > 4) bounds v in C^{1,α}(S), uniformly in n, t, and ε. Interpolation gives |∇v| ≤ Cε^{α/(1+α)} < η. So the truncation is not active. For t → ∞ v_n decreases to a smooth solution v̄_n of E_n(v̄_n) = 0. So
  (2.1) θ⁺_n[v̄_n] = β−Kv̄_n.
3. *Foliation.* The leaves v_n(t) foliate {v̄_n < z < ε}. On each leaf E_n = −∂_tv ≥ 0. So the unit normal field ν_n of the leaves satisfies there
  (2.2) div ν_n−tr k_n+k_n(ν_n,ν_n) ≥ β−Kz.
 The leaves are ordered and bounded in C^{1,α}. Hence ν_n is Hölder continuous uniformly in n. (Two ordered graphs at distance d have gradients that differ by ≤ Cd^{α/(1+α)}.)
4. **Claim: liminf min v̄_n ≥ 0.** If not, a subsequence has v̄_n → v_∞ in C¹, ν_n → ν uniformly, and min v_∞ = −σ < 0. Take 0 < σ′ < σ and G_n = {v̄_n < z < −σ′}. G_n tends to an open set G ≠ ∅. Let N_n be the h_n-unit normal of {z = const}. The divergence theorem for ν_n−N_n on G_n: on the top the outward normal is N_n and the flux density is ν_n·N_n−1 ≤ 0. On the bottom it is −ν_n, and the flux density is again ν_n·N_n−1 ≤ 0. So
  0 ≥ ∫_{G_n}(div ν_n−div N_n) ≥ ∫_{G_n}(β−Kz−θ⁺_n[{z = const}]−C|ν_n−N_n|).
 θ⁺_n[{z = const}] is div N_n−tr k_n+k_n(N_n,N_n), linear in (∂h_n,k_n) with uniformly convergent coefficients. So its integral over G_n tends to ∫_GB₀. In the limit
  0 ≥ ∫_G(Kσ′−C₁σ−C|ν−N|).
 For σ′ ↑ σ the set G shrinks to the points where v_∞ is minimal, where ∇v_∞ = 0 and ν = N. So sup_G|ν−N| → 0. Since K > C₁ for small ε, the right side is > 0. Contradiction.
5. So v̄_n ≥ −o(1), and by (2.1) θ⁺_n[v̄_n] ≤ −δ+o(1). ∎

- *Why one side is enough.* The equation can have many solutions, because surfaces can sit in different phases of the wave. The solution reached from above is not below the true position in the limit. So its expansion is not larger than the limit value. It can be smaller.
- *Check [NUMERICAL], one-dimensional model* −v″+cos(phase/λ)+Kv = 0, four phase functions (normal, slowly varying, oblique, two incommensurable waves): min v̄ = −0.034, −0.026, −0.017, −0.004 for λ = 0.04, 0.02, 0.01, 0.005 (worst case). The leaves are monotone to 6·10⁻¹⁶.
- *Bounded first derivatives are used in step 2.* For weak H¹ convergence only, the proof gives nothing.

### 2.2 From spacetime limits to slices, and use at an end
> **Lemma 2 [PROVED].** *Let vacuum metrics g_n → g₀ uniformly on [0,1]×B in fixed coordinates, |∂g_n| ≤ C, g₀ of class C². Then k_n(t) ⇀ k₀(t) weakly\* for* **every** *t.*

*Proof.* In spacetime k_n ⇀ k₀, since k is linear in ∂g with coefficients that converge uniformly. The evolution equation ∂_tk = −∇∇N+N(Ric_h+tr k·k−2k·k)+ℒ_Xk is, for vacuum, a sum of spatial derivatives of bounded functions and of bounded functions. So t ↦ ∫k_n(t)ψ is Lipschitz, uniformly in n. ∎

> **(E′)** = hypothesis (E) of [Mar] 1.3 with the convergence of Theorem 1 in place of weak H²×H¹ convergence.

> **Corollary 3 [PROVED, given (E′)].** *If one limit germ of an end P, with or without gas, contains an outer trapped ball around the base point, then outer trapped balls meet P at scales s_n → 0, and P is not visible from a regular part of null infinity.* (Theorem 1, then [Red] 3.2, as in [Mar] Theorem 2.)

No Burnett theorem is used. The matter of the limit is irrelevant.

### 2.3 Focal points
> **Theorem 2 [PROVED].** *Let g_n → g₀ locally uniformly on M, g₀ smooth, A ⊂ M closed. Let η_n be null curves of g_n in ∂J⁺_{g_n}(A) that start on A and stay in a fixed compact set K, on which g₀ is strongly causal. Then each limit η (exists for a subsequence, uniformly in background arc length) is a g₀-null geodesic in ∂J⁺_{g₀}(A). Hence: if every such g₀-geodesic with starting vector in a compact set 𝒱 leaves ∂J⁺_{g₀}(A) within background length ℓ, inside int K, then for each ε > 0 and large n every g_n-generator with starting vector near 𝒱 leaves ∂J⁺_{g_n}(A) within length ℓ+ε.*

*Proof.* The limit curve is causal for g₀, since the cones converge uniformly. Suppose η(t) ∈ I⁺_{g₀}(A). A compact g₀-timelike curve from A to a point near η(t) is g_n-timelike for large n, and the same holds for all end points in a neighborhood of η(t). So η_n(t) ∈ I⁺_{g_n}(A). Contradiction. A causal curve from A that does not meet I⁺(A) is a null geodesic in ∂J⁺(A) (g₀ smooth). ∎

- *Affine length.* If |∂g_n| ≤ C, the coordinate velocity V satisfies |V̇| ≤ C|V|². So affine and coordinate length are comparable, with factors that depend on C and ℓ only.
- *Weak convergence of ∂g and its lack of sign play no role.* Only causality is used.
- **Test: null dust.** In the beam of [Sc] Proposition 6, all generators of T_v focus within ℓ. So each sequence of vacuum metrics that converges to it in C⁰ on V₀ ≤ v ≤ V₁ has generators that leave the boundary within ℓ+ε. This removes one of the two outline parts in [Sc] 4.3: persistence. Existence of the sequence is Touati's theorem (small, local); the global version stays an outline.
- *Exact vacuum test [NUMERICAL].* −2du dv+F²dx²+G²dy², F″ = hF, G″ = −hG, h = Aν cos νu, A = 1. Focal lengths (F, G) = 2.2049, 2.2030 (ν = 10); 2.2194, 2.2213 (40); 2.2214, 2.2213 (160). Dust limit π/(√2A) = 2.2214.

**Answer to Question A, second part.** Persistence holds in the Burnett setting, for trapped balls and for focal points. The converse direction (approximants trapped ⇒ limit trapped) is not claimed.

### 2.4 Is censorship easier for the limit system? No
1. EV contains vacuum (μ = 0). So each statement for all EV germs contains the vacuum statement. The null energy condition gives Ric(k,k) ≥ 0; vacuum already has Ric(k,k) = 0 and the shear term with the same sign. Raychaudhuri's equation is of the same quality in both systems. The Hawking mass becomes monotone only in symmetry, and vacuum limits have none.
2. EV has bad solutions that vacuum is not known to have (3.2).
3. In spherical symmetry the best known results are those of [A5]–[A7]. They do not decide generic censorship: "The open-ball question for smooth spherical massless gas … remains unresolved" ([A7]).

### 2.5 Question B
Yes. The stable naked vertex of the sigma model is smooth and precompact in every norm. It belongs to row (a) of 1.3. **This route addresses only (C_σ) and M1′, not M4.** M4 must still fail for the sigma model through a line that uses the vacuum equations.

---

## 3. Use for (C_σ)

### 3.1 The dichotomy
Rescalings with |∂G_j| ≤ n are either
- (i) strongly compact in H¹ along every subsequence: all limit germs are vacuum. (This is still weaker than (C_σ): curvature can concentrate, row (b).) or
- (ii) some limit germ has μ ≠ 0.

In case (ii): if one germ contains an outer trapped ball, P is hidden (Corollary 3). Christodoulou's short pulse is the example. The survey says: "in the δ→0 limit, the construction of Christodoulou coincides with the dynamical trapped surface formation scenario with a null dust shell".

### 3.2 Weak gas at every scale: it exists in the limit system
Martín-García and Gundlach [gr-qc/0112009](https://arxiv.org/abs/gr-qc/0112009) (text read; numerical iteration, not a proof): spherical self-similar EV solutions; the particles inside the light cone come in, turn, and leave, so there is no gas near the center. "With very low values of k̄₊ we can form solutions with a metric which is very close to flat spacetime." And: "the Vlasov distribution function can not be bounded."
Rendall–Velázquez [1604.06576](https://arxiv.org/abs/1604.06576) (theorems read): asymptotically flat measure-valued solutions, not geodesically complete, "horizons do not appear at any point". The data are "not smooth".
- So for EV the ledger line 3.3 ("no vertex near flat space") is **false** for unbounded densities. Positive energy alone does not exclude weak gas at every scale. A sign argument is not sufficient.
- *Static photon shells* exist: Andréasson–Fajman–Thaller [1511.01290](https://arxiv.org/abs/1511.01290), Theorem 1: "static, spherically symmetric, asymptotically flat solutions … with compactly supported matter", 4/5 < sup 2m/r < 8/9. These are regular strong objects of infinite lifetime. [P] Section 6 item 1 says that none is known in vacuum. So for scenario 1 of M1′ the limit system is **worse** than vacuum.
- Numerics [1409.5176](https://arxiv.org/abs/1409.5176): "generic type I behaviour at the black hole threshold", with no universal critical solution.

### 3.3 Bounded phase-space density excludes it below strain ½
> **Proposition 4 [PROVED for EV].** *Let f be the density of a smooth EV solution, f ≤ F₀, with momenta E ≤ P₀ on the initial slice. Let T be a unit timelike field near an end, s a time function with ds(T) = −1, s → 0 at the end, and suppose that along the null geodesics that reach the region considered |d log E_T/d log s| ≤ a. Then*
> (3.1) *s²ρ_T ≤ πF₀P₀⁴s₀^{4a}·s^{2−4a}.*
> *So if a < ½, s²ρ_T → 0: every limit germ has zero gas density.*

*Proof.* f is constant along geodesics. E_T ≤ P₀(s₀/s)^a. ρ_T = ∫fE_T d³p ≤ 4πF₀∫₀^{E_max}E³dE = πF₀E_max⁴. ∎

- *Consistency.* The self-similar solutions near flat space have a ≈ 0 and s²ρ constant. So f must be unbounded there, as the authors state. In spherical symmetry [A6] file 61 gives more for smooth data: breakdown needs limsup 2m/r ≥ 3/28 at the center, with no condition on a. (Not reviewed by us: REVIEW_ASTRA_\* do not cover it.)
- *The strong case a ≥ ½ is not excluded.* The bound on N is κ\* ≤ 1 only ([Rate] Theorem 4, valid with the null energy condition), and the exact vacuum family has rates 0.63 to 0.77.
- *Vacuum has a sharper requirement.* A gas at scale s needs normalized frequency sω → ∞. By transport sω ≤ sω₀(s₀/s)^a. **So for finite initial frequency, transported gas needs mean blueshift a ≥ 1.** At homothetic vertices with (H1), (H2) of [CL] this does not occur for linear waves: "The linear evolution sends no curvature to high normalized frequency" ([CL] 0.8, proved there).

> **Corollary [CONDITIONAL on (Tr)].** *If all rays that reach an end have mean blueshift < 1, no limit germ of smooth vacuum data has gas.*
> **(Tr)** *In the nonlinear solution, energy at normalized frequency > M at scale s comes, up to o(1) as M → ∞ and uniformly in s, from energy transported along null geodesics from frequency > M′ at earlier scales or from the initial slice, M′ → ∞ with M.*

(Tr) says that frequency is moved, not created. It is the first failing line, and 3.5 shows why the Burnett theorems do not give it.

### 3.4 A weaker form of (C_σ)
> **(C_w) [ASSUMED].** *As (C_σ) in [RT] 2.6, but the pieces are spacetime boxes in wave coordinates with |g|, |∂g| ≤ n after rescaling, nested as in (T2), (T3), with bounded transition maps, and with C⁰ distance ≥ 1/m from flat metrics.*

- **(C_σ) for σ ≥ 1 implies (C_w)** [PROVED from [RT] Lemma 1: G is bounded in C^{1,α}; the nonflat pieces form a C⁰-compact set]. The converse has no proof: (C_w) permits rows (b) and (c) of 1.3.
- *Theorem L with (C_w)* [OUTLINE]. The state space = sequences of boxes with transition maps, compact in C⁰ (Arzelà–Ascoli). The shift deletes one box. So it is continuous, and **no uniqueness of the evolution of (g₀,μ) is needed.** [RT] Theorem 2′ then applies if the set of towers is closed. This uses: a vacuum solution in wave coordinates with bounded ∂g continues smoothly. *Not written:* the limit charts are only of class C^{1,1}. Step 3 of Theorem L is replaced by Corollary 3.
- *What flatness now costs.* In [RT] Lemma A (i) the condition "not flat" was a theorem. Here it is a part of the assumption: C⁰-flat limits with bounded ∂g do not exclude concentration at one point.
- *Price.* M4 must be read on the larger class of towers: call it M4_w. It includes limit sets with gas. M4_w ⇒ M4. **So (C_w)+M4_w is a different division of the same content, not a smaller total.** ([RT] Proposition 4: Theorem L ⇔ (C_σ) ∧ L_t.)

### 3.5 Why the Burnett theorems do not give (C_σ)
> **Proposition 5 [PROVED].** *There are vacuum sequences with the same limit (g₀,μ), μ ≠ 0, the same bound on ∂g_n, and frequencies ν_n → ∞ of any prescribed growth. So no functional of (g₀,μ) bounds the frequency or any norm of g_n above first derivatives.*

*Proof.* The plane waves of 2.3 with ν = ν_n. The limit depends on A only: F₀″ = −½A²F₀, and μ sits on the single direction du. Curvature is ~Aν_n. ∎

- μ is a measure on **directions** (homogeneous in ξ). The Vlasov equation for μ says: directions and energy are transported. It does not see energy that moves from ν to 2ν in the same direction.
- (C_σ), and the failing line of M1′ ("the transfer of energy to frequency 2ν is summable over dyadic blocks"), are statements on |ξ|. **The gas limit forgets exactly this number.** This is the no-go for the route as a proof of either statement.
- In addition the theorems have no rate, and they need |∂g_n| ≤ C and a smooth limit. A self-similar gas limit is not smooth at O, and near a focus the bound of ∂g fails.

---

## 4. Use for M1′, scenario 3

### 4.1 Gas near null infinity
> **Proposition 6 [MODEL: free particles in Minkowski space; PROVED there].** *Let f ≤ F₀, |x| ≤ R, E ≤ P₀ at t = 0. In the Raychaudhuri equation of T_v, a″ = −Va with V = 16πρ, V ≤ 4π²F₀P₀⁴R²/t². So sup_x(ℓ−x)∫₀ˣV ≤ CF₀P₀⁴R²ℓ²/v², and for fixed ℓ no generator of T_v has a focal point within length ℓ if v ≥ C(F₀)^{1/2}P₀²Rℓ.*

*Proof.* At distance t the directions that come from B_R fill solid angle ≤ πR²/t² (equality on the axis, `checks.py` part 3). So ρ ≤ F₀(P₀⁴/4)πR²/t². Then [P] Theorem 2 (i) with threshold ¼(1−ℓ/v). ∎

- **So yes: dispersion gives the missing statement for a gas, by Liouville's theorem**, because f is constant and momenta are bounded in the far region ([Red] Lemma 3.1: log E is bounded in a regular segment).
- *Nonlinear strip [OUTLINE].* A particle at distance v that was in the strip since v/2 has angle ϑ ≤ C(d/v)^{1/2}, since ∫ϑ²dv ≤ Cd, d now the total retarded length that contains matter. So ρ ≤ CF₀P⁴d/v → 0. This is weaker than v^{−2}, but it is sufficient. Not written: the change of du(k)/dv(k) over one dyadic block.
- *Known global theorems.* Small data: Taylor [1602.02611](https://arxiv.org/abs/1602.02611), Theorem 1: "geodesically complete and possesses a complete future null infinity"; Bigorgne–Fajman–Joudioux–Smulevici–Thaller [2003.03346](https://arxiv.org/abs/2003.03346), without compact support. Large data, spherical symmetry: open sets with complete null infinity ([A5] file 58); generic data: open. In spherical symmetry the region r > 4M+1 causes no loss ([A5] 59.3). Large data without symmetry: nothing found.

### 4.2 Which gas can be a beam
- The beam of [Sc] Proposition 6 has all momenta parallel. Its f is a measure, F₀ = ∞. It violates the hypothesis.
- *Within null dust it is not stable [MODEL].* Change the direction field of the dust by ϑ(x_⊥), smooth and small. The free beam map is x_⊥ ↦ x_⊥+vϑ(x_⊥), so the density falls like (v²|det ∇ϑ|)⁻¹ where det ∇ϑ ≠ 0. This holds almost everywhere for generic ϑ. (Lines where det(1+v∇ϑ) = 0 are caustics; they cross a fixed ray at most twice.) So a parallel beam is an exception of infinite codimension.
- *For the vacuum solution.* A beam of width W on T_v has directions in an angle ≤ CW/v. The uncertainty relation gives ω ≥ cv/W². With one fixed datum and transport only, ω stays bounded. **So scenario 3 needs creation of frequency ≥ c·v, and not transport.** This agrees with [Sc] 4.3, from another argument.

### 4.3 Transfer to vacuum
What 2.3 and 4.1 give together: if late regions of a vacuum solution converge to a gas, and the gas has bounded density in phase space and momenta, then focusing at late v contradicts Proposition 6. But:
1. Convergence on boxes [v_j−A, v_j+A] gives a limit for each j-sequence with its own normalization of ω. The bound "f ≤ F₀ and E ≤ P₀, uniformly in j" is equivalent to no creation of frequency. It is an additional hypothesis, (Tr) for the strip.
2. **First failing line, unchanged in type:** *"the transfer of energy to frequency 2ν within one dyadic block of v is summable over the blocks."* The forward theorems have no rate and do not see the transfer (3.5).
3. *Part that is closed by standard estimates [OUTLINE].* If the scale-invariant sup|∂g−∂g_Mink| in the cells at v = 2^k is a_k with Σa_k < ∞, the usual energy estimate gives the frequency factor exp(CΣa_k) < ∞, and scenario 3 is excluded. For cells without concentration a_k ~ κ_k^{1/2} ~ (E2^{−k})^{1/2} is summable. For the beam a_k ~ (d/ℓ)^{1/2} on a thin tube in every block. So only **concentrated tubes** remain.

---

## 5. Conclusion

| assumed statement | effect of this file |
|---|---|
| M1′ | not weakened. Scenario 3 is excluded in the limit system for bounded phase-space density (model; outline in the strip). Conditional on (Tr) in the strip it is excluded in vacuum [OUTLINE] |
| (C_σ) | can be replaced by the weaker (C_w), but only with the stronger M4_w [OUTLINE]. The gas alternative is hidden if one germ is trapped [PROVED, given (E′)] |
| M4 | not touched |

**Which Burnett-type theorem is assumed?** For Theorems 1, 2 and Corollary 3: **none.** For the reading "limit germs are EV solutions": 2403.03470 under its Assumption (wave gauge, |∂²g| ≤ λ⁻¹), or the unrefereed Ma–Tao–Zhang manuscript (|∂g| bounded); both need a smooth limit. For a proof of (C_σ) or scenario 3 the needed theorem is **not** a Burnett theorem of the present type. It is a quantitative one that keeps |ξ|:
> **(Tr), one statement for both.** *High normalized frequency in smooth vacuum solutions is transported along null geodesics and not created, uniformly over all scales (ends) or all dyadic blocks (late cones).*

If (Tr) holds, gas at an end needs mean blueshift ≥ 1, and scenario 3 does not occur. I do **not** count (Tr) as a replacement of (C_σ): rows (b) and (d) of 1.3 stay, and the case of blueshift ≥ 1 also.

**Count for weak censorship, Definition W: 3 before (M1′, (C_σ), M4), 3 after.** Alternative list with the same count: M1′, (C_w), M4_w.

**Next steps.** (a) A second reader for Theorem 1. (b) (Tr) for one direction: plane-symmetric or U(1) vacuum, one dyadic block, with a rate. This is the smallest case of "energy from ν to 2ν in parallel waves", where the null structure is strongest. (c) Proposition 6 in the strip.

## 6. Three places where an error is most likely

1. **Theorem 1, step 4 and uniformity.** Danger: weak limits on surfaces are not controlled, so a trace argument would be wrong. *Checked:* the proof integrates only over three-dimensional sets G_n; (∂h_n,k_n) enter linearly against functions that converge strongly; the signs of both boundary terms were computed separately; −E_n(v) lowers v and leaves have E_n ≥ 0; K is fixed before n → ∞. The model computation has min v̄ → 0 from below. *Remaining risk:* the parabolic L^p constants for coefficients that are only uniformly close to smooth ones (closeness depends on p, one fixed p = 5 is used). **Holds.**
2. **Lemma 0 against the task's observation.** *Checked:* the plane waves of 2.3 have curvature ~Aν, so the L² curvature norm is unbounded exactly when a gas appears; the survey has the same threshold ("weak convergence in H^{1+ε} … immediately implies that the limit is also vacuum"). **Holds.**
3. **Propositions 4 and 6: is bounded f the right property for a gas that comes from vacuum waves?** For EV yes. For waves f is replaced by energy per phase cell divided by ω⁴, and its bound contains ω. *Checked:* with ω bounded both propositions agree with the uncertainty relation (beam ω ≥ cv/W²) and with [CL] 0.8; and "f can not be bounded" in gr-qc/0112009 agrees with (3.1) at a ≈ 0. *Limit:* the transfer to vacuum is CONDITIONAL on (Tr), and I give no evidence for (Tr) beyond linear theory. **Holds with this restriction.**

*Other limits.* (E′) contains acausality and convergence of slices, not derived. Proposition 6 is flat. Theorem numbers in 1.1 and 1.2 were inferred from the TeX source and may differ in print.

## 7. Prior work
arXiv listing (5 abstract queries), web (2), one public repository. Zenodo skipped. Found: no paper on persistence of trapped surfaces under C⁰ convergence with weakly convergent k; the nearest are [2204.09855](https://arxiv.org/abs/2204.09855) (nonexistence, critical Besov norm) and gr-qc/0512106 (C² convergence). No paper that uses Burnett limits for censorship. The survey 2404.07659, Section 8, names trapped surface formation, anti-de Sitter space, and geons as uses. Weak coverage, **no novelty claim**.

## 8. One line
**Does not close. No assumed statement is removed; (C_σ) is weakened to (C_w) only together with a strengthened M4 (outline), and the step "hidden limit ⇒ hidden end" now holds for gas limits (Theorem 1).**

**Plain meaning.** Very fine gravity waves act together like a gas of light. We asked if this picture settles two open steps. It settles a useful part: if the gas picture shows a trapped region or a focus, the true solution with fine waves has one also. It does not settle the main question, because the gas picture forgets how fine the waves are, and the open steps ask exactly if waves can become finer and finer.
**Implication:** the next target is one estimate on the creation of finer waves in a single direction. **Verdict: neutral for the conjecture, good for one step of the proof, and the shortcut through the gas limit is refuted as a complete proof.**
