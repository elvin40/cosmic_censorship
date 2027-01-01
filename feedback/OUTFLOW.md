# Can the outflow through the past cone be bounded by the added mass? (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every untrapped collapse, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. In the spherically symmetric Einstein-scalar model, `WHY_GROWTH.md` reduces it to one scalar inequality on the past cone for one perturbation (statement (MR)): the Hawking-mass response M stays positive and the averaged relative extra outflow ℒ stays below the border 2κ. K = 1/3 (enclosed, stable) sits exactly at the border. `REVIEW_WHY_GROWTH.md` adds a second open hypothesis: the singular label V has bounded variation along the line of data.

**Result. (MR) is not proved for any untrapped collapse. The missing inequality is now explicit, and it is one scalar recursion.**
1. **Exact scalar law (Theorem 2, PROVED HERE).** Take as perturbation the amplitude of the solution itself. Its mass response satisfies c_{n+1} = G_nc_n+Σ_{m<n}K_{nm}c_m. G_n is the gain of the amplitude over one step. K_{nm} is the later effect of the part that is not an amplitude change. If the negative part of K is small against G (condition (K)), then M > 0 at all later radii, through every zero of θ, and its growth is at least the product of explicit numbers.
2. **The amplitude line is a natural choice (Theorem 3, PROVED HERE).** Along s ↦ s·h₀ the perturbation is the same formula at every datum. On this line, bounded variation of V follows from the open conjecture "more amplitude, more blueshift" (T1 of `ORDER_PROOF.md`). So T1 and (K) together exclude an open set of untrapped collapses on which V is continuous. Both are open.
3. **One number separates the cases (NUMERICAL).** Let ℒ_h be the loss of the amplitude perturbation at the moment of insertion, a functional of one outgoing cone. 2κ−⟨ℒ_h⟩ is **−0.41 for K = 1/3**, +0.10 and +0.41 for the unstable self-similar solutions K = 0.576 and 0.697, and +1.87 to +3.49 for ten echoing solutions. This condition alone does not imply (MR).
4. **(K) on the stored solutions (NUMERICAL).** At one phase rule (0.93 H after the minimum of the core radius), G > 0 and all K_j ≥ 0 for j ≤ 40, for solutions 1 to 6 and six drift solutions. G alone gives the rates 1.88 to 3.24, against the needed 0.12 to 0.61. For K = 1/3 also K_j ≥ 0, and every partial bound stays below the needed 2/3 and tends to it. *Limit:* on a solution with one dominant mode this test contains essentially one number, G/z in (0,1). It is no evidence for a mechanism.
5. **The variance law has the wrong direction (Proposition 4, PROVED HERE).** It bounds the response q_h from above by 2log(1+a). It gives no upper bound of ℒ.
6. **The negative part of f = θ²−ζ² does not control the margin. REFUTED** as a two-sided control: solution (4,1) has f ≥ 0.01 and margin 2.13; K = 0.576 has f > 0 and margin 0.64.
7. **"Can mass added near the center all leave through the past cone?"** Through every ray inside the past cone, all added mass leaves, exactly (Theorem 1, PROVED HERE). Through the past cone itself it can all leave: K = 1/3. What stays equals the extra outflow that the rays just inside concentrate at the tip.
8. **No perturbation has M ≥ 0 on all inner rays, in general (Proposition 5, PROVED HERE).** This closes the simplest way to prove bounded variation of V when the central gradient has zeros.

**Implication:** for the amplitude perturbation, "M stays positive through the passage" follows from a bound of a memory kernel by the gain. The gain is far above the border on all stored echoing solutions. The bound is not derived from the field equation, and "untrapped" does not yet enter.
**Verdict: good for the formulation (one scalar recursion, an explicit perturbation), bad for the variance law and for f < 0 as sources of the inequality, neutral for WCC and SCC (no case is proved).**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **[file]** (project statement, not checked again), **NUMERICAL** (double precision, no enclosure), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `outflow/`. No literature search was made. No claim of novelty.
[WG] WHY_GROWTH, [RW] REVIEW_WHY_GROWTH, [NM] NO_MODE, [OP] OPEN_PROBLEM, [RM] RETURN_MAP, [OPr] ORDER_PROOF, [AMP] AMPLITUDE.

---

## 1. Setting and thresholds

Notation of [WG], [NM]. t = −log r on the past cone C, x = r/r_C, κ = mean of a, γ = ∫a. M = response of the Hawking mass at the **fixed ray** c = V and fixed radius. q = δlog(1+a_C) = 2M/(r(1−μ)).
> (1.1) M′ = ζ²M−r(1−μ)ζδζ, q′ = (1+a)q−ℒq, ℒ = 2ζδζ/q.

| growth rate of q per unit t | meaning |
|---|---|
| **1−κ** | **the threshold of this criterion.** It is the rate of the shift of V. r^{−s}M has a positive lower limit for some s < κ if q ≥ const·e^{(1−s)t} |
| 1 | change of the central singular time. Not needed here |
| 1+κ | above this rate a part of the added mass stays on C for ever (Section 2) |

- ⟨ℒ⟩ = 1+κ−(rate) is an identity for every perturbation with q > 0. So "ℒ below 2κ in the mean" is the statement "rate above 1−κ" and nothing else ([RW] Section 5).
- For the shift, ℒ has poles at the zeros of f, and ⟨ℒ⟩ = 2κ is a principal value for zero drift. **For the amplitude h at insertion there are no poles:** 1−μ_C = ∫₀¹e^{−s²K(x)}dx, K = ∫_x^1θ²dy/y ([OP] 3.8). So q_h > 0 on every nonflat cone.

---

## 2. Where can added mass stay?

On a ray c put E_c(r) = exp∫_r^{r₀}ζ²dx/x.
> **Theorem 1 [PROVED HERE].** *Let V be the first singular label, C untrapped, and take any smooth perturbation. (i) On every ray c < V*
> (2.1) M_c(r₀) = ∫₀^{r₀}(1−μ)ζδζ E_c^{−1}dr: *all added mass leaves.*
> *(ii) On C the limit R = lim_{r→0}M_V/E_V exists if and only if the corresponding integral converges, and then*
> (2.2) R = lim_{ε→0}lim_{c→V−}∫₀^ε(1−μ)ζδζ E_c^{−1}dr.
> *Proof.* (1.1) in r is d(M/E)/dr = (1−μ)ζδζ/E. On c < V the center is regular: ζ = O(r), so E_c is bounded, and M_c = O(r³). This is (i). For fixed ε the quantities on [ε,r₀] are continuous in c up to V. So the integral over (0,ε) on the ray c tends to M_V(r₀)−∫_ε^{r₀}(C) = M_V(ε)/E_V(ε). Let ε → 0. ∎

- R is the mass that stays on C, weighted. E_V ~ r^{−κ}. So R ≠ 0 needs a rate of q of at least 1+κ. This is criterion (c) of [NM].
- *In words:* mass that stays on C reappears as extra outflow on the rays just inside, in an arbitrarily small neighborhood of the tip.
- *K = 1/3:* R = 0 for every smooth perturbation ([NM] 3.1, [GROWTH_A]).

---

## 3. The freedom to choose the perturbation

> **Proposition 1 [PROVED HERE; inputs [NM] Lemma A, Theorem 1].** *Let Z be one echoing orbit. (i) If no physical mode has rate > 1−κ, no smooth perturbation satisfies (MR). (ii) Let the leading multiplier of the growing physical modes be real and simple, with rate λ > 1−κ, and let its mass response have no zero. Then M_ψ or −M_ψ satisfies (MR) from some time on, for every smooth ψ outside the closed hyperplane β(ψ) = 0, β = the leading left vector.*
> *Proof.* (i) Then q = O(t^k e^{(1−κ)t}), so e^{−(1−s)t}q → 0 for s < κ. (ii) q_ψ = β(ψ)e^{λt}Q(t)+O(e^{(λ−ε)t}), |Q| ≥ c > 0. ∎

**So for one orbit the choice adds no strength.** It decides how the proof is done, when M becomes positive, and the constants. A theorem for an explicit perturbation contains the instability theorem.

**Which perturbations add mass?** If δθ = wθ with w ≥ 0, then δm ≥ 0 at every radius of the initial cone, since δm_r = −θ²δm/r+(1−μ)wθ² [PROVED HERE]. The amplitude is w = 1.

### 3.1 Test [NUMERICAL] (`explicit.py`, `explicit.log`)
Nine explicit perturbations, 24 start phases, four steps H (H = half period, or period for drift). Backgrounds: solutions 1, 2, 3, 4, (2,1), (4,1), (6,1), (3,2), and K = 1/3 (control, H = 3). One grid each.

| perturbation | M > 0 at all sampled times: echoing solutions | K = 1/3 |
|---|---|---|
| δθ = θ (amplitude) | all phases, all 8 solutions | yes |
| θ³; θκ²; xθ; θa(x); θ(1−e^{−(x/0.5)²}) | all phases, all 8 | yes |
| θe^{−(x/0.5)²} | all phases, all 8 | **no**, M < 0 from 0.54 on |
| θe^{−(x/2ρ_c)²} (core) | all, except 21 of 24 for solution 4 | yes (wide core) |
| θe^{−(x/0.1)²} (mass near the center) | 10, 16, 24, 22 of 24 for solutions 1 to 4; 8 to 12 of 24 for the four drift solutions | **no**, M < 0 from 0.03 on |

Mean loss of the amplitude perturbation in one window of length H, worst phase:

| | 1 | 2 | 3 | 4 | (2,1) | (4,1) | (6,1) | (3,2) | K = 1/3 |
|---|---|---|---|---|---|---|---|---|---|
| border 2κ | 0.77 | 1.32 | 1.54 | 1.65 | 1.10 | 1.51 | 1.69 | 1.46 | 0.667 |
| first window | −0.57 | −0.84 | −1.10 | −1.24 | −0.53 | −0.15 | −0.07 | −0.66 | **+0.82** |
| second window | −1.28 | −1.21 | −1.32 | −1.39 | −1.01 | −0.61 | −0.42 | −0.83 | 0.67 |

- For all nine perturbations each window is below the border, on all eight echoing solutions.
- On K = 1/3 two perturbations (θ³, θa) are below the border in the first window (0.58, 0.62) and then tend to it. **So a finite number of windows decides nothing**, as in [NM] Proposition 1.
- Mass added only near the center can send out more than itself. Then M changes sign. A broad perturbation is the better choice.

---

## 4. The exact scalar law of the added mass

Let t₀ < t₁ < …, S_n = linearized flow from t_n to t_{n+1}, h_n = h(t_n), q_n = mass response at t_n. Write
> ψ(t_n) = c_nh_n+ρ_n, q_n[ρ_n] = 0.

This is possible because q_n[h_n] > 0. Put Π_nψ = ψ−(q_n[ψ]/q_n[h_n])h_n, and
> (4.1) G_n = q_{n+1}[S_nh_n]/q_{n+1}[h_{n+1}], d_n = Π_{n+1}S_nh_n, K_{nm} = q_{n+1}[S_nΠ_nS_{n−1}⋯Π_{m+2}S_{m+1}d_m]/q_{n+1}[h_{n+1}].

> **Theorem 2 [PROVED HERE].** *Any background, no periodicity. Let ψ(t₀) = h(t₀).*
> *(i) Exactly* (4.2) c_{n+1} = G_nc_n+Σ_{m<n}K_{nm}c_m, c₀ = 1. *The sign of M at t_n is the sign of c_n.*
> *(ii) Let K⁻ = max(−K,0). If there are g_n > 0 with*
> (K) g_n ≤ G_n−Σ_{m<n}K⁻_{nm}/(g_m g_{m+1}⋯g_{n−1}) *for all n,*
> *then c_{n+1} ≥ g_nc_n > 0. So M > 0 at all t_n.*
> *(iii) Let G_n(τ), K_{nm}(τ) be the same numbers with t_{n+1} replaced by t_n+τ, 0 ≤ τ ≤ t_{n+1}−t_n. If also G_n(τ)−Σ_mK⁻_{nm}(τ)/(g_m⋯g_{n−1}) ≥ g₀ > 0 and h stays in a bounded set of cones on which q[h] ≥ δ₀ > 0, then M > 0 for all t ≥ t₀. If in addition*
> (4.3) Σ_{j<n}log g_j ≥ (1−s)(t_n−t₀)−C, *s < liminf γ(t)/t, with bounded steps, then liminf r^{−s}M > 0. This is the form that Theorem 1 of [WG] needs.*
> *Proof.* (i) S_nh_n = G_nh_{n+1}+d_n, and S_nρ_n = (q_{n+1}[S_nρ_n]/q_{n+1}[h_{n+1}])h_{n+1}+Π_{n+1}S_nρ_n. So ρ_{n+1} = Π_{n+1}S_nρ_n+c_nd_n, ρ₀ = 0. Insert the solution of this recursion. (ii) Induction: if c_{j+1} ≥ g_jc_j for j < n, then c_m ≤ c_n/(g_m⋯g_{n−1}). So Σ K_{nm}c_m ≥ −c_nΣK⁻_{nm}/(g_m⋯g_{n−1}), and c_{n+1} ≥ g_nc_n. (iii) The same step with τ gives c(t_n+τ) ≥ g₀c_n. Then q = c·q[h], M = ½r(1−μ)q, and 1−μ is bounded below, since a is bounded on C (NOLIMIT 3.1). ∎

> **Corollary (one orbit) [PROVED HERE, input [NM] Theorem 1 (b)].** *Let Z be echoing, any drift, t_{n+1}−t_n = H. Then G_n = G, K_{nm} = K_{n−m}. If G > 0, K_j ≥ 0 for all j ≥ 1, and the positive root z_J of z = G+Σ_{j≤J}K_jz^{−j} satisfies z_J > e^{(1−κ)H} for some J, then Z has a smooth growing physical mode with rate ≥ H^{−1}log z_J.* *Proof.* c_n ≥ const·z_J^n by induction. Use the cited theorem. ∎
> *If only |K_j| ≤ Aρ^j is known for j > J, condition (K) with constant g > ρ becomes a finite list plus the tail A(ρ/g)^{J+1}/(1−ρ/g).*

**What the theorem does.**
- It answers "first failing line: M must stay positive through the passage" ([WG] 7) by a condition on two named objects: the gain, and the memory of the part with zero mass response.
- It uses no cone, no spectrum, and no norm. Another axis e(t) with q[e] > 0 can replace h.
- *The field equation* enters through h_t = N(h): over a short step, d = Π(Lh−h_t) is the part of the convexity defect of the evolution that is not an amplitude change ([RM] 2.2).
- *It does not use "untrapped"* beyond μ < 1 up to C. K = 1/3 can satisfy (K); it must then fail (4.3).
- (K) is a statement on the flow over all later times. It is not a condition on one cone.

> **Proposition 2 [PROVED HERE].** *On the exact plateau a = 1, θ = 1, ζ = −1: K = 0 exactly, the gain rate is 4, and ℒ_h = −2 against the border 2.* *Proof.* The linear flow is δθ_t = δθ+3Jδθ, J = average over the ball ([OP] 7.3). δθ = θ = 1 is an eigenfunction with the value 4, so d = 0. Directly: g = x^{s²} gives q_h = 1, and ζ = −1/s gives δζ = 1. So 1+a−ℒ_h = 4. ∎ So all memory comes from the core and from the passage.

---

## 5. The gain on one cone

Let ∂_s be the amplitude derivative on one cone at s = 1, p(x) = −∂_slog B ≥ 0. From ζ = −∫₀¹Bθdx/x:
> (5.1) **ℒ_h = 2ζ∂_sζ/∂_slog(1+a), ∂_sζ = ζ+∫₀¹pBθdx/x.**

The gain rate at insertion is g_h = 1+a−ℒ_h−(log q_h)′.
> **Proposition 3 [PROVED HERE].** *For an echoing or self-similar background* (5.2) 2κ−⟨ℒ_h⟩ = ⟨g_h⟩−(1−κ). *The right side contains only one outgoing cone at a time.* *Proof.* ζ at C is a functional of the cone data h. So its response to ψ = h is the derivative ∂_sζ, and (1.1) gives q′ = (1+a−ℒ_h)q_h at insertion. Subtract the change of q_h along the background. The mean of (log q_h)′ is 0, and ⟨a⟩ = κ. ∎ *Check:* for K = 1/3 formula (5.1) gives −0.408, and the evolution over a time step of 0.025 gives −0.405.

**Values [NUMERICAL]** (`k13.log`, `gain.log`):

| background | 2κ−⟨ℒ_h⟩ | background | 2κ−⟨ℒ_h⟩ |
|---|---|---|---|
| **K = 1/3** | **−0.408** | 1; 2; 3; 4 | 2.00; 2.89; 3.30; 3.49 |
| K = 0.576 | +0.100 | (2,1); (3,1); (4,1) | 1.87; 1.95; 2.05 |
| K = 0.697 | +0.407 | (5,1); (6,1); (3,2) | 2.13; 2.22; 2.68 |

- **(B0) 2κ > ⟨ℒ_h⟩** is an explicit background condition. It holds on all tested unstable solutions and fails on K = 1/3, with a distance. On the self-similar interiors the sign changes between K = 0.45 and 0.576 (the interiors between the smooth ones are rough at C).
- *(B0) is not a property of untrapped solutions only.* K = 0.576, 0.697 and the drift solutions are trapped outside C. They are unstable, so this is consistent.
- *(B0) is not pointwise.* g_h is between −0.30 and +0.14 at its lowest phase. For θ = sx, s → 0, ℒ_h → 3 while 2a → 0 ([NM] 3.3).
- *(B0) does not imply (MR).* The true mean loss differs by ⟨2ζδζ[ρ]/q⟩, the memory term.

---

## 6. The variance law

> **Proposition 4 [PROVED HERE].** *On every cone, with Var_σ(K) the variance for the density e^{−σK}/∫e^{−σK} on (0,1),*
> (6.1) **q_h = 2log(1+a)−2∫₀¹σVar_σ(K)dσ ≤ 2log(1+a).**
> *So ℒ_h ≥ ζ∂_sζ/log(1+a) where ζ∂_sζ ≥ 0, and ℒ_h ≤ ζ∂_sζ/log(1+a) where ζ∂_sζ ≤ 0.*
> *Proof.* u(σ) = −log∫₀¹e^{−σK}dx has u(0) = 0 and u″ = −Var_σ(K). q_h = 2u′(1). Integrate: u(1)−u′(1) = −∫₀¹σu″dσ. ∎ *Check:* the largest q_h/(2log(1+a)) over the phases is 0.84 to 0.92 for the echoing solutions and 0.989 for K = 1/3 (`tail.log`).

- **Wrong direction.** The variance makes the response of the mass smaller. Where the amplitude increases the outflow, this raises the relative loss. An upper bound of ℒ needs a *lower* bound of q_h.
- *No information in the mean.* The law b(h,h_t) = (q_h)′−2(log(1+a))′ ([OP] 3.7) is the time derivative of (6.1), so its mean over a period is 0.
- *Scaling direction.* The first variation in the unit of length is known exactly. It is a combination of ∂_tZ and the shift. Its rate is at most 1−κ, so it is at or below the border by construction. It cannot supply the strict inequality.

**The negative part of f [REFUTED as a control of the margin].** Margin = 2κ−⟨ℒ⟩ = λ−(1−κ) for the leading mode:

| | K = 1/3 (shift) | K = 0.576 | (4,1) | (2,1) | 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|
| min f on C | 2.67 | 1.16 | **+0.01** | −0.26 | −0.66 | −0.78 | −0.78 |
| margin | 0 | **0.64** | **2.13** | 2.11 | 2.06 | 2.54 | 2.86 |

So a formula "margin = function of f⁻ that vanishes for f ≥ 0" is false. The one-sided statement "f < 0 somewhere implies a positive margin" is not touched; it is the open problem. f⁻ enters only by excluding the pure shift as a response of one sign.

---

## 7. (K) on the stored solutions [NUMERICAL]

`stepH.py` (step H, 24 phases), `tail.py` (one phase rule, 40 numbers K_j, second grids for 1, 2, 3 and the drift solutions), `kern.py` (shorter steps). z = leading multiplier. Table: phase 0.93 H after the minimum of ρ_c.

| background | G/z | K₁/z², K₂/z³, K₃/z⁴ | all K_j ≥ 0, j ≤ 40 | lower bound of the rate from J = 0; 1; 5 | needed 1−κ | true rate |
|---|---|---|---|---|---|---|
| 1 | 0.560 | 0.246, 0.109, 0.048 | yes | 2.34; 2.58; 2.67 | 0.61 | 2.674 |
| 2 | 0.447 | 0.244, 0.136, 0.076 | yes | 2.67; 2.81; 2.87 | 0.34 | 2.877 |
| 3 | 0.354 | 0.227, 0.147, 0.096 | yes | 2.91; 3.03; 3.09 | 0.23 | 3.092 |
| 4 | 0.330 | 0.221, 0.148, 0.099 | yes | 3.07; 3.16; 3.21 | 0.18 | 3.214 |
| 5 (held out) | 0.323 | 0.220, 0.149, 0.100 | yes | 3.17; 3.24; 3.29 | 0.14 | 3.289 |
| 6 (held out) | 0.352 | 0.231, 0.148, 0.096 | yes | 3.24; 3.30; 3.34 | 0.12 | 3.337 |
| (2,1) | 0.177 | 0.146, 0.120, 0.099 | yes | 2.13; 2.38; 2.53 | 0.45 | 2.564 |
| (3,1) | 0.121 | 0.106, 0.093, 0.082 | yes | 1.99; 2.25; 2.41 | 0.32 | 2.451 |
| (4,1) | 0.090 | 0.081, 0.074, 0.067 | yes | 1.91; 2.16; 2.33 | 0.24 | 2.372 |
| (5,1) | 0.085 | 0.076, 0.069, 0.064 | yes | 1.88; 2.11; 2.27 | 0.19 | 2.315 |
| (6,1) | 0.106 | 0.092, 0.083, 0.074 | yes | 1.91; 2.11; 2.24 | 0.16 | 2.274 |
| (3,2) | 0.179 | 0.147, 0.121, 0.099 | yes | 2.37; 2.48; 2.55 | 0.27 | 2.558 |
| **K = 1/3** (H = 3) | 0.640 | 0.224, 0.085, 0.032 | yes | **0.518; 0.628; 0.666** | **0.667** | 0.667 |

- **Choices after seeing data:** the step H, the axis h, and the phase 0.93. The phase was read from solutions 1 to 4 and six drift solutions. It was fixed before solutions 5 and 6 were run.
- Every bound from G alone is above 1−κ, above 1, and above 1+κ. So all three thresholds of Section 1 are met by the computed numbers of the echoing solutions.
- *The control is exact.* For K = 1/3, G+ΣK_jz^{−j} = z holds at z = e^{(1−κ)H}. The kernel is nonnegative, so each partial bound is strictly below the border.

**Limits, stated plainly.**
1. *The table contains little more than one number per row.* If one mode dominates, S ≈ zv⊗β. Then K_j = G(1−G/z)^jz^j, and "K_j ≥ 0" means 0 < G/z ≤ 1. The entries agree with this to a few percent. So the test says: the leading multiplier is dominant, and the overlap G/z = β(h)q(v)/(β(v)q(h)) lies in (0,1). It is the same type of overlap statement that the review of QUADRATIC_CONES found.
2. *K_j ≥ 0 holds only for a part of the phases* (12, 7, 5, 4, 4, 4 of 24 for solutions 1 to 6). At other phases G/z reaches 5.6 (solution 3) and K₁ is large and negative. Condition (K) holds at 17, 9, 6, 6, 5, 4 of 24 phases.
3. *With steps shorter than H, (K) was not verified for any echoing solution* (`kern.log`: solutions 1, 2, 3, steps H/120 to H/2; it fails in all of them). The positive and negative parts of the memory are both large, and the absolute values lose the cancellation. So the passage must be treated as one operator. Part (iii) of Theorem 2, the radii between the t_n, was tested only through Section 3.1 and not through the kernels.

---

## 8. The amplitude line and bounded variation of V

Theorem 1 of [WG] needs a curve of data, its tangent, and bounded variation of V. Take the curve s ↦ s·h₀, s ∈ J. Its tangent is h/s, the same formula at each datum.

**T1 [OPEN, [OPr] 1.1]:** K(y,v) = −log ∂_vr does not decrease in s at fixed labels. It holds in all runs of that report [file, NUMERICAL].
> **Lemma 1 [PROVED HERE].** *If T1 holds on the line, V(s) is nonincreasing on J. So V has bounded variation there.*
> *Proof.* On the ray V(s), K(y,V(s);s) = K(0,·)+∫a dt → ∞ toward the tip, since γ → ∞. Let s′ > s. If V(s′) > V(s), the solution s′ is regular at the center on the ray V(s), so K(y,V(s);s′) is bounded there. This contradicts K(s′) ≥ K(s). ∎

> **Theorem 3 [PROVED HERE, conditional; inputs [WG] Theorem 1 with [RW] Theorem 1′].** *Let 𝒪 be an open set of untrapped singular smooth data on which V is continuous. Assume T1 on one amplitude segment J in 𝒪. Then the hypotheses of Theorem 2 (iii) with (4.3) cannot hold at every s ∈ J. So T1, and "(K) with (4.3) at every untrapped singular datum", exclude such an 𝒪.*
> *Proof.* By Theorem 2, M ≥ 0 for small r and liminf r^{−s′}M > 0 at each datum, with M the response at the fixed ray and s′ < liminf γ/t. By Lemma 1, (b) holds. This contradicts Theorem 1′ of [RW]. ∎

- The sets on which V is not continuous are treated in ROUND_SMOOTH Theorem 5, and not here.
- The constants may depend on s ([RW] Section 2).
- T1 is used for more in [AMP]: its linearized form with a visible exterior gives N ≥ 1 for echoing solutions. So T1 is a strong assumption. Theorem 3 does not need echoing. It needs (K) in addition.
- *K = 1/3:* T1 is consistent, V(s) decreases, and (4.3) fails. So an interval of collapses is permitted there, as it must be.

> **Proposition 5 [PROVED HERE].** *Let g(c) be the value of ∂_xh at the center at the arrival of the ray c, for a smooth solution, and ġ its response at a fixed ray. If g(c₀) = 0, ∂_cg(c₀) ≠ 0, and ġ(c₀) ≠ 0, then M_c(r) < 0 for rays c on one side of c₀ and small r.*
> *Proof.* Near the center ζ is a multiple of g(c)r up to O(r²). So m_c(r) = Ag(c)²r³+O(r⁴), A > 0, and M_c = 2Agġr³+O(r⁴). gġ changes sign at c₀. ∎
- On a zero-drift echoing solution g changes sign in each half period. So such rays exist arbitrarily close to C, unless ġ vanishes at each zero. **The sufficient condition "M ≥ 0 on all rays c ≤ V at all radii" for bounded variation of V is then not available** ([WG] 3.1, [RW] 4.1).
- *Nonlinear data [NUMERICAL]* (`massorder.py`, exact first derivative in the amplitude, 401 and 801 rays): "the mass at fixed ray and radius increases with the amplitude" fails somewhere in 18 of 30 random data at 97 % of the largest regular amplitude, in 13 of 30 at 70 %, and in 1 of 30 at 20 %. The worst failures lie on spheres with 2m/r of 10^{−3} or less, in agreement with the proposition. For mass added near the center it fails in all 30 data at 20 % and 70 %.

---

## 9. Nonlinear closing

Let f be the collapse, g a solution with larger amplitude, D = m_g−m_f on a ray of g ([WG] Theorem 2).
1. *Exact statement.* While μ_g < 1, D(r)/E(r) = D(r₀)−Σ(r). The monotonicity of the Hawking mass is this equation. It gives no bound of Σ. If the ray of g reaches r = 0 untrapped, Σ(0) = D(r₀), however large the linear growth was.
2. *What the linear inequality gives.* The linear law holds down to a radius r_\* at which p·q is a small fixed number ε₀, if second-order terms stay controlled up to that size [OUTLINE]. If the rate is above 1+κ, then D(r_\*)/E(r_\*) > D(r₀): Σ is negative in the linear range. If the rate is between 1−κ and 1+κ, almost all excess mass has left at r_\*, although 2D(r_\*)/r_\* ~ ε₀.
3. *What is missing for "enclosed".* From r_\* on, Σ counted from r_\* must stay ≤ (1−η)D(r_\*) **at all further radii**, and no earlier ray may be singular. This is a statement on solutions at the distance ε₀ from the limit set. The monotonicity does not give it. On the other side (smaller amplitude) the same identity holds with D < 0, and nothing traps.
4. *What is missing for "leaves".* Nothing beyond Theorem 1 of [WG]: the contradiction on a line replaces the nonlinear step. The price is bounded variation of V, and the alternative that occurs is not known.

---

## 10. Status

| task | outcome |
|---|---|
| 1. free choice of the perturbation | amplitude h. The choice adds no strength for one orbit (Proposition 1). Exact law (4.2). The inequality ζδζ ≤ cM/r is not proved |
| 2. variance | wrong direction (Proposition 4). f⁻ refuted as a control. Explicit margin formula (5.2) |
| 3. explicit perturbations | M > 0 from the start and mean loss below the border in the first window, for six broad perturbations on eight solutions |
| 4. nonlinear closing | not given by the monotonicity of the mass |
| 5. theorem | conditional: T1, (K), (4.3). The background condition (B0) separates K = 1/3, but it does not replace (K) |

**The exact missing inequality.** For every untrapped collapse, some sequence of steps t_n, and the amplitude axis:
> **Σ_{m<n}K⁻_{nm}/(g_m⋯g_{n−1}) ≤ G_n−g_n, with mean of log g_n per unit of t above 1−s, s < liminf γ/t.**

In words: the perturbation with zero mass response that the amplitude change leaves behind must not take back, at a later step, more than the amplitude gain minus the border. Computed slack at the phase rule: K⁻ = 0, and G exceeds the border e^{(1−κ)H} by factors from 19 (solution 1) to above 10^{14} (solution 6). For K = 1/3 the factor is 0.64.

**First failing line of a proof.** No sign and no bound of q[S_nρ] is known for ρ with q[ρ] = 0 from the field equation. By [NM] Proposition 1 a bound over finitely many steps is not sufficient, so it must be a bound for all later times, for example a growth bound of the compressed map ΠS below G. At the phase rule the compressed map has one leading real eigenvalue, 0.44 to 0.92 of z, and the next is below 0.03 of z. So its sign, and not its size, closes the recursion there. At the phase near the minimum of ρ_c the size is small (K₁/z² = −0.06 for solution 2, −0.11 for solution 3) and a bound of the size is the natural aim.
**Where "untrapped" could enter.** Only through (4.3), since K = 1/3 satisfies all the rest. So one needs: *untrapped implies G above the border.* (B0) is the one-cone form of it. I have no proof and no counterexample for either.

## 11. Weak points

1. No second reader. Check first: Theorem 2 (iii), Lemma 1, and the use of Theorem 1′ of [RW] in Theorem 3.
2. Lemma 1 uses γ → ∞ at each smooth first singular point (GROWTH_A Theorem 2) and the label convention of ORDER_PROOF. T1 is assumed on the whole line, at labels inside the domain of both solutions.
3. Section 7 is mostly an overlap statement (limit 1 there). K_j is computed for j ≤ 40 only. For larger j the sign rests on the computed spectrum of the compressed map.
4. The backgrounds are the stored ones, in double precision. Sections 3.1 and 5 use one grid, except that solution 2 was repeated in Section 5 on a second grid with the same digits. Solutions 4, 5, 6 have one grid in Section 7.
5. The margin for K = 1/3 is −0.408 in `k13.log` (derivative at one instant) and −0.405 in `gain.log` (finite step 0.025).
6. In `massorder.py` the derivative of m along the ray is a second-order difference. The worst ratios M/m change with the grid, since m is nearly 0 there. Their sign and place agree on both grids in most data. For this reason the count (18 of 30) is approximate.
7. An error of mine, corrected: the first versions of `kern.py` and `explicit.py` did not change the sign of the carried part after a half period with h(t+H) = −h(t). It showed as a wrong rate (3.03 instead of 2.674). All logs are from the corrected version.
8. I did not test random axes or other functionals in place of q, so it is not shown that h is special.
9. Vacuum: nothing here transfers directly. (4.2) needs a scalar with a positive response to the amplitude, and a flux law that is linear in it.

**Files** (`outflow/`; run from `feedback/` with `.venv/bin/python`): `kern.py` (law (4.2), short steps, gain), `stepH.py`, `tail.py` (Section 7), `explicit.py` (3.1), `k13.py` (5), `massorder.py` (8); logs with the same names, and `gain.log`. They import read-only from `zero_number/`, `refcode/`, and the stored backgrounds. Largest memory 0.56 GB; longest run 41 seconds for one solution. No existing file was changed. No git command was run.
