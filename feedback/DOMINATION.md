# Domination and one increasing scalar for a limit set that is only known to be untrapped (2027-01-01)


> **Corrections (2027-01-01).** See `REVIEW_DOMINATION.md`, Section 10, for eight corrections; the conjecture of Section 6 is refuted as stated. The control in 2.4, row 4, depends on the label (rate 0.74 with the label fixed at C, 2.58 with the label fixed at the center); `CONE_FROM_EQUATION.md` replaces it by a new loop with largest rates 0.62 and 0.93 in the two labels.
**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. In the spherically symmetric Einstein-scalar model, a reviewed criterion (Theorem A) reduces it, for a given limit set, to two hypotheses. The harder one, (D1), is open even for one unknown periodic orbit. A proof of (D1) from "the tip is not enclosed" is the core of the stability statement in this model.

**Result.**
1. **(D1) is not derived from "untrapped".** The hypothesis that stays open is one strictly invariant cone field over the limit set S. It is a property of the flow of perturbations. No background inequality is known that implies it.
2. **The rest of (D1) and all of (F) are replaced by weaker statements (Theorem 1, PROVED HERE).** Let a strictly invariant cone field over S exist on which one length scale R of the cone data decreases. Let R(u), for each solution in S, increase at some arbitrarily late times. Then the perturbations in the cones grow faster than e^T, and the smooth data that approach S are meagre. *The growth above rate 1 is a conclusion, not a hypothesis. No oriented line, no continuous splitting, and no dilation-invariant scalar is needed.*
3. **One explicit R works on all eleven stored solutions [NUMERICAL]:** R = the radius at which the redshift factor to the center reaches a fixed value. The maximum of 2m/r failed on solutions 4, (5,1), (6,1).
4. **Where "untrapped" enters.** The self-similar solution K = 1/3 satisfies the cone hypothesis and the hypothesis on R. It violates only the third one: its R decreases at all times. For zero drift the third hypothesis is proved for small levels of R. For drift it is not known to follow from "untrapped".
5. **The key question** (which property must a proof use?): three controls each lack one of three properties. The proof must use all three together: the structure of the operator, the field equation of the *background* inside the cone, and a scale R that is not monotone in time.
6. The cone "N ≥ 0 modulo the shift" is never invariant for zero drift, and no cone with nonnegative mass response may contain perturbations concentrated near the past cone (Section 2).

**Implication:** for this model the stability statement at a given limit set now rests on one positivity statement (a cone field), and not on two statements plus a growth bound. That positivity statement does not mention trapped surfaces, and it also holds in the stable control. No case of either conjecture is proved.
**Verdict: good for the criterion, neutral for the conjectures; (D1) itself stays open.**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier given), **NUMERICAL** (double precision, no enclosure), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `domination/`.
[TT] TOPOLOGICAL_TOOLS, [RT] REVIEW_TOPOLOGICAL_TOOLS, [GB] GROWTH_B, [EE] EXIT_ECHO, [CT] CONE_THEOREM, [CC] CENTER_TOOLS, [CU] CONE_UNIFORM, [RRM] REVIEW_RETURN_MAP.

---

## 1. Setting

- *State frame* ([EE], [TT]): u = proper time at the center, T = −log(u_\*−u), x = r/(u_\*−u), state z = h(T,·), h = ∂_r(rφ). S_T is the linearized flow at fixed u_\*. E_tr = ∂_Tz+x∂_xz is the change of the singular time, and S_TE_tr(z) = e^TE_tr(Φ_Tz).
- *Label frame* ([CT]): t = −log r_C, y = r/r_C ∈ [0,1], fixed ray C. V = h_t+yh_y is the shift mode. E_tr is a positive multiple of V.
- θ = r∂_rφ, ζ, a = μ/(1−μ), f = θ²−ζ², B, m = δlog(1+a), N = ∂_y(ym), τ = δθ.
- *Redshift.* The metric is −g ḡ du²−2g du dr+r²dω², g(u,0) = 1. Put **A(r) = log ḡ(u,r) = ∫₀^r a dr′/r′**. It increases strictly in r. Ingoing rays satisfy dr/du = −½e^{A}.
- **Standing hypotheses on S** ([TT] 4.1 with the corrections of [RT]): S is compact in X^{k+1}, invariant, with full orbits, regular centers, no flat member, uniform gap c with (k−1)c > 1, and interior rays that come from C. Data space Y as in [RT] Section 3. Norms: ‖·‖_j = C^j([0,X]) modulo constants. The cones live in X⁰, with the norm ‖·‖₀. Section 3 holds without change if ‖·‖₀ is replaced by ‖·‖_j, 0 ≤ j ≤ k−2.

---

## 2. Step 1: one unknown periodic orbit

### 2.1 What "untrapped" gives

| background statement | status for an arbitrary echoing Z that is untrapped up to C |
|---|---|
| κ < 1; each interior ray reaches the center before O | PROVED ([CT] Proposition 1) |
| κ = ⟨a⟩ = ⟨ζ²⟩ on C, so sup\|ζ\| ≥ √κ and ⟨ζ²/a⟩ = 1 | PROVED (mean of the balance law) |
| f > 0 somewhere on C | PROVED ([RRM] Lemma 1′) |
| zero drift: f < 0 somewhere, and θ_C takes both signs | PROVED ([RRM] Lemma 1′; ⟨aθ⟩ = c₀/P = 0) |
| zero drift: ∂_rh(u,0) = 0 at some time of each period | PROVED HERE (3.6) |
| drift: f < 0 somewhere if the *exterior* is untrapped | OPEN (OPEN_PROBLEM 7.2) |
| a plateau; one zero of θ; a sign of θ in the core; (J1) to (J3), (K1′) to (K5) of [CT] | not consequences of "untrapped" by any known argument; numerical only |

### 2.2 The cone {N ≥ 0 modulo the shift}
[CC] Proposition 3 excludes invariance over one half period with negative multiplier, and gives infinite projective diameter otherwise. The following version covers each time interval, each sign rule, and the weaker condition on the mass alone.

> **Proposition 1 [PROVED HERE].** *Let Z be any background and t₁ < t₂ with θ_C(t₁) > 0 > θ_C(t₂). Let ψ_w ≥ 0 be smooth with integral 1 and support in (1−2w,1−w). Let q = m(1) be the mass response at C, fixed label.*
> *(i) q[S(t₂,t₁)ψ_w] → 2θ_C(t₂)e^{t₂−t₁} < 0 and q[ψ_w] → 2θ_C(t₁) > 0 as w → 0.*
> *(ii) Let 𝒦₁, 𝒦₂ be closed convex cones, S(t₂,t₁)𝒦₁ ⊂ 𝒦₂, and q ≥ 0 on 𝒦₂. If ψ₁+Mψ_w ∈ 𝒦₁ for all small w, then M ≤ q[S(t₂,t₁)ψ₁]e^{−(t₂−t₁)}/(2|θ_C(t₂)|).*
> *(iii) The cones {eN[ψ−cV] ≥ 0 on [y₀,1] for some c}, e = ±1, y₀ < 1, are not mapped into each other from t₁ to t₂ if e is the same at both times and N[V] ≢ 0 near C at t₂. The factor e cannot change at a time inside an invariant family.*
> *Proof.* (i) A unit mass at y = 1 stays on C, since C is a ray. Its weight μ solves μ′ = (1−B_y+a)μ, and B_y = a at y = 1. So μ = e^{t−t₁}. All nonlocal terms act on y ≥ 1 only, and for ψ_w they are O(w). At the outer end of the support m = 2θμ/(yB)+O(w). *Check with the balance law:* q = 2θe^t, δζ = −e^t satisfy q′ = (1+a)q−2ζδζ, since θ′ = aθ+ζ. (ii) Apply q to the image and let w → 0. (iii) Take a peak of height M/w and width w on a ray next to C. The singular part of τ keeps its sign, and N = 2θτ−am. The peak of N changes sign with θ. The added multiple of V is bounded. If e changes at t\*, the image at t\* lies in {N = 0 modulo V}. That set is a proper closed subspace. A bounded map with dense range does not send an open set into a proper closed subspace. ∎

**Consequences.**
- For zero drift, θ_C changes sign. **So {N ≥ 0 modulo the shift} is not invariant for any zero-drift background, under any additional background inequality [REFUTED as a target].** A necessary condition for one-sided cones is that θ has no sign change along any ingoing ray that starts in the cone region. K = 1/3 satisfies it.
- By (ii) each invariant cone field with q ≥ 0 must bound the concentration near C. The bound N ≤ M·JN of [CU] and the two-sided bounds of [CT] and [CC] are therefore necessary in kind. They are not an artifact of the method.

### 2.3 The weakest known background conditions for a cone that works
These are the hypotheses of [CC] Theorem 1 (or [CT] Theorem 1). They consist of pointwise inequalities outside the core and of integral conditions on the linear flow in the core. **First failing line for an unknown orbit:** "(J3) holds with a width w_ρ that returns after one period". It needs a bound for the passage of the zero of θ from C to the center. Nothing in 2.1 bounds this passage. A second line fails too: (K1′) contains the total variation of the core kernels, and these have both signs because of the reflection at the center.

### 2.4 Key question: which property must the proof use?
Consider three properties.
- **(A) Structure of the operator:** transport along rays, regular center with reflection, finite propagation, the averages J, and the sign of the back-reaction.
- **(B) The field equation of the background inside C.** In the linearized flow it appears as: the time translation (or the shift V) is an exact solution, with rate 1 (or 1−κ).
- **(C) A sign change in time:** f, or the scale R of Section 3, is not monotone.

| control | (A) | (B) | (C) | rate above 1? |
|---|---|---|---|---|
| K = 1/3 | yes | yes | **no**: f = 8/3, R ∝ u_\*−u | none |
| 28 periodic systems of dimension 4 | **no** | yes (on C) | yes | none |
| exact operator 𝓛[h] on the loop h = ½·(solution 1) | yes | **no** | yes: θ_C ∈ [−0.23,0.08] | none; largest rate −0.62 |
| exact operator on a loop with both laws on C, a′ = (1+a)(a−ζ²), θ′ = aθ+ζ | yes | **only on C** | yes: f_C ∈ [−0.82,0.21] | none; largest rate 0.74 |

The last two rows are new [NUMERICAL] (`loops.py`, `loops2.py`, `loops3.py`, `loops_lead.py`; grids 46×200 to 69×700).
- *Row 3.* 𝓛[h(t,·)] is the true linearized operator with a prescribed function h(t,y), h(t+H) = −h(t). The laws L1 and L2 hold for every such h, because their proofs use one cone only (BACKREACTION_SIGN (1.1)). The leading multiplier is real and simple with a gap (−0.62 against −0.87). Its mass response at C is positive at all phases (0.24 to 0.43 in units of sup|τ|). **So domination, a positive mass response, and the sign change of θ together do not give growth, if h does not solve the field equation.** For amplitude 0.56 the leading rate is 0.40, for 0.6 it is 1.09, for 1 it is 2.674.
- *Row 4.* The loop has κ = 0.4165 and ⟨ζ²⟩ = 0.4167 to 0.4169. The laws on C hold to 2·10⁻¹⁰ on the grid of the search and to 6·10⁻³ on finer grids (solution 1 itself: 8·10⁻⁴). The relative residual of the field equation inside is 0.9. The leading rates are 0.739 and 0.691 (a complex pair). Its mass response takes both signs.

**Answer.**
1. *Transport, the reflection at the center, finite propagation, and the sign of J do not suffice.* All are present in rows 1, 3, and 4.
2. *Laws on C do not suffice*, also together with the exact operator (row 4). The proof must use the equation of the background in the interior.
3. *The finite-dimensional systems lack (A).* The visible effect is that **no invariant cone exists whose mass response is nonnegative and does not decay**: [CU] Proposition 2 proves this for zero drift. I repeated the test: a correctly signed response over three half periods exists in none of the 28 systems (`controls_fd.log`).
4. In Section 3 each property has one place: (A) must give the cone field, (B) gives S_TE_tr = e^TE_tr, and (C) excludes E_tr from the cone. The growth follows from the three together.

Limit: this shows that no two of the three suffice. It does not show that the three suffice.

---

## 3. Step 2: cone fields over a general compact S

### 3.1 The criterion

**(H1) Strictly invariant cone field.** For z ∈ S there are closed convex cones 𝒞(z) ⊂ X⁰ with nonempty interior, and τ₀, ε₁, c₁ > 0, such that for D ∈ 𝒞(z), τ ∈ [τ₀,2τ₀]: ‖S_τD‖₀ ≥ c₁‖D‖₀, and S_τD+E ∈ 𝒞(z′) for all ‖E‖₀ ≤ ε₁‖S_τD‖₀ and all z′ ∈ S within ε₁ of Φ_τz.

**(H2) A decreasing scale.** There is a positive function R of the cone data on [0,X′], X′ < X, homogeneous of degree 1 in length, C¹ in the sense of 3.2, with
> −DlogR(z)[D] ≥ c₂‖D‖₀ for D ∈ 𝒞(z), z ∈ S.

**(H3) The scale is not monotone in time.** For each z ∈ S there are arbitrarily large T with d/dT log R_phys ≥ 0 at Φ_Tz. Here R_phys = (u_\*−u)·R(state) is the length along the solution.

(H3) can be replaced by: E_tr(Φ_Tz) ∉ 𝒞(Φ_Tz) for arbitrarily large T.

> **Proposition 2 (dichotomy) [PROVED HERE].** *Let (H1), (H2) hold, and let γ ⊂ S be an orbit. Either (a) E_tr ∈ 𝒞 at all late times of γ, and R_phys decreases strictly at all late times; or (b) for all D in S_{τ₀}𝒞 along γ: ‖S_TD‖₀ ≥ c e^{(1+ν)T}‖D‖₀, with c, ν > 0 that depend on S and the constants only. Under (H3), (b) holds on all of S.*
> *Proof.* Let E = E_tr(z). It does not vanish, since a stationary state with regular center is flat, and S is compact. Let D = S_{τ₀}D̃, D̃ ∈ 𝒞. Write a ≤ b for b−a ∈ 𝒞.
> 1. *Oscillation.* By the margin in (H1), −β₀D ≤ E ≤ β₀D with β₀ = ‖E‖₀/(ε₁‖D‖₀). Let m_n and M_n be the best constants with m_nS_{nτ₀}D ≤ S_{nτ₀}E ≤ M_nS_{nτ₀}D. Put F = M_nS_{nτ₀}D−S_{nτ₀}E and G = S_{nτ₀}E−m_nS_{nτ₀}D, both in 𝒞. Then S_{τ₀}F+S_{τ₀}G = (M_n−m_n)S_{(n+1)τ₀}D. So one of the two, say S_{τ₀}F, has norm at least ½(M_n−m_n)‖S_{(n+1)τ₀}D‖₀. By the margin S_{τ₀}F ≥ ½ε₁(M_n−m_n)S_{(n+1)τ₀}D. So M_{n+1} ≤ M_n−½ε₁(M_n−m_n), and M_n−m_n ≤ 2β₀(1−ε₁/2)ⁿ. Let β be the common limit.
> 2. *Case β ≠ 0.* S_TE/β differs from S_TD by at most C(1−ε₁/2)ⁿ‖S_TD‖₀/|β|. So S_TE/β ∈ 𝒞 for large T by the margin, and sign(β)E_tr(Φ_Tz) ∈ 𝒞. We have DlogR(E_tr) = d/dT log R_phys, since E_tr = (u_\*−u)∂_u at fixed r. If β < 0, then log R_phys increases at a rate bounded below for all late T. This contradicts R_phys ≤ C(u_\*−u). So β > 0, and this is (a).
> 3. *Case β = 0.* Then −ω_nS_TD ≤ S_TE ≤ ω_nS_TD, ω_n = 2β₀(1−ε₁/2)ⁿ. By (H2) with g = −DlogR, c₂‖ω_nS_TD+S_TE‖₀ ≤ g(ω_nS_TD+S_TE) ≤ 2ω_ng(S_TD). So e^T‖E_tr(Φ_Tz)‖₀ = ‖S_TE‖₀ ≤ Cω_n‖S_TD‖₀. This is (b), with ν = −log(1−ε₁/2)/(2τ₀) at least. ∎

*Meaning.* E_tr is an exact solution with rate 1. If a stronger cone dominates and does not contain it, the cone must grow faster than rate 1. For K = 1/3 case (a) holds: E_tr spans the leading direction.

> **Theorem 1 [PROVED HERE; inputs [GB] Lemmas 4, 5 with the corrections of [RT], [EE] Lemma 6.1, continuous dependence on regular triangles].** *Let S satisfy the standing hypotheses, (H1), (H2), and (H3). Then the smooth data in Y whose rescaled orbit is precompact in X^{k+1} with limit set in S are meagre.*

### 3.2 Proof of Theorem 1
*Regularity of R.* "C¹" means: |log R(G+D)−log R(G)−DlogR(G)D| ≤ C‖D‖₀‖D‖₁ near S, and G ↦ DlogR(G) ∈ (X⁰)\* is continuous in X¹.

1. *Pieces.* As in [TT] 4.2 step 1. The set is covered by countably many relatively closed sets A_{q,j,ε}. Let h₀ be an interior point of one of them, for the ε fixed below.
2. *Cone for differences.* Let 𝒟_η(z) = {D ∈ 𝒞(z) : η‖D‖_{k−1} ≤ ‖D‖₀}. Two states G, G+D within ε of S, both scaled with the u_\* of the first, satisfy
 ‖D(τ)−S_τD(0)‖₀ ≤ C(τ)(ε+δ₀)‖D(0)‖_{k−1}, ‖D(τ)‖_{k−1} ≤ C₁e^{−ν′τ}‖D(0)‖_{k−1}+C(τ)‖D(0)‖₀.
 The second line is [GB] Lemma 4 (b) with interpolation between ‖·‖₀ and ‖·‖_{k−1}. Choose τ large, then η small, then ε+δ₀ small. By Proposition 2 (b) ‖S_τD(0)‖₀ ≥ c e^{(1+ν)τ}‖D(0)‖₀. So D(τ) ∈ 𝒟_η again, by the margin in (H1). For some λ ∈ (1,1+ν), c₃ > 0, and as long as ‖D‖_{k−1} ≤ δ₀:
 (3.1) ‖D(T)‖₀ ≥ c₃e^{λ(T−T′)}‖D(T′)‖₀, log R(G+D)−log R(G) ≤ −½c₂‖D‖₀.
3. *Line of data.* Choose z ∈ S near the state of h₀ at time q, and D₀ ∈ X^{k−1} in the interior of 𝒞(z). By compactness finitely many D₀ serve all z, so η can be chosen first. By [EE] Lemma 6.1 a smooth W exists whose linear evolution at time q is close to D₀ in X^{k−1}. Let h_p = h₀+pW, p ∈ J, all in A. u_\*(p) is continuous ([GB] Lemma 5). Write R(p,u) for R_phys of h_p on the cone u, and ℓ_p(u) = u_\*(p)−u. Then cℓ_p ≤ R(p,u) ≤ Cℓ_p.
4. *R decreases in p.* Let p < p′ and u < min_{[p,p′]}u_\*. Divide [p,p′] so finely that consecutive differences stay below δ₀ on [q,u]. Each consecutive difference is in 𝒟_η at time u, in the scale of its first state. So R(p′,u) < R(p,u).
5. **u_\* does not increase in p.** Suppose u_\*(p) < u_\*(p′) for some p < p′. Let u_m be the minimum of u_\* on [p,p′], attained at p̂. Then p̂ < p′. For u ↑ u_m step 4 gives R(p′,u) ≤ R(p̂,u) ≤ C(u_m−u) → 0. But R(p′,u) ≥ c(u_\*(p′)−u_m) > 0. Contradiction.
6. *A point of differentiability.* By Lebesgue's theorem the monotone function u_\* has a finite derivative at some interior point p₀. So |u_\*(p)−u_\*(p₀)| ≤ L|p−p₀| near p₀, L > 0.
7. *Contradiction.* For small ρ > 0 let u = u_\*(p₀)−2Lρ. For p ∈ [p₀,p₀+ρ]: Lρ ≤ ℓ_p(u) ≤ 2Lρ. So log R(p₀,u)−log R(p₀+ρ,u) ≤ log(2C/c). On the other side, by (3.1) and with differences at time q comparable to p_{i+1}−p_i,
 log R(p₀,u)−log R(p₀+ρ,u) ≥ ½c₂Σ_i‖D_i(u)‖₀ ≥ c₄(2Lρ)^{−λ}Σ_i(p_{i+1}−p_i) = c₅ρ^{1−λ} → ∞, since λ > 1. ∎

> **Corollary [PROVED HERE].** *The data whose own limit set satisfies these hypotheses are meagre.* The tubes and Lindelöf's theorem are used as in [TT] 4.2 and [RT] Section 6.

*Differences from Theorem A.* There is no choice of shells. The bounded scalar is replaced by a scale. The dilation is controlled by the monotonicity of u_\*. This answers the open point in [TT] 4.3 ("one needs a bound for the change of u_\* along the line of data").

### 3.3 Relation to (D1) and (F)
> **Proposition 3 [PROVED HERE].** *(i) (F) implies a decreasing scale: if F has degree 0 and DF·v > 0 on S, then R = R₀e^{−KF} satisfies DlogR·v < 0 for each C¹ scale R₀ and large K. (ii) If (D1) holds and DlogR·v < 0 on S, then (H1) and (H2) hold, in the norm of (D1), for a narrow cone around v. (iii) Near one echoing orbit with (D1), (H2) holds for some R.*
> *Proof.* (i) DlogR·v = DlogR₀·v−K DF·v, and S is compact. (ii) Use an adapted norm: 𝒞 = {αv+w : |w|_\* ≤ ρα}, |w|_\* = sup_{T≥0}e^{−μ′T}‖S_Tw‖, μ < μ′ < λ, and an adapted norm on ℝv. For times ≥ τ₀ the margin is uniform, and ρ small gives (H2). (iii) [TT] Proposition 7 gives F; use (i). ∎

- So (H2) is implied by (F). The converse fails in general, because log R is not bounded along a curve that also changes scale.
- With (D1), the hypothesis "v is not parallel to E_tr" is implied by (H3) and DlogR·v < 0: if E_tr = cv, then DlogR(E_tr) has one sign, and this is case (a).
- *A cone modulo the shift, as in [CC], is also sufficient.*

> **Lemma 4 [PROVED HERE].** *Let cones 𝒞̂(z) in X⁰/ℝE_tr(z) satisfy (H1) in the quotient, with ‖S_TD̂‖ ≥ c e^{(1+ν)T}‖D̂‖. Then (H1) holds in X⁰ for 𝒞(z) = {D : D̂ ∈ 𝒞̂(z), |G_z(D)| ≤ M‖D̂‖}, G_z bounded, G_z(E_tr) = 1, continuous in z, M large, and E_tr ∉ ±𝒞(z).*
> *Proof.* G(S_TD) = e^TG(D)+O(C(T))‖D̂‖. Take T with c e^{νT} ≥ 4, then M with C(T) ≤ M c e^{(1+ν)T}/4. The new coefficient is at most ½M‖S_TD̂‖. ∎

Here growth above rate 1 is a hypothesis, because the quotient removes E_tr.

### 3.4 Comparison with the standard cone-field theorems

| source | statement used for comparison | difference |
|---|---|---|
| Bochi–Gourmelon, arXiv:0808.3811 [CITED, text opened, proof of Theorem B read] | a strictly invariant field of (multi)cones for a cocycle in GL(d,ℝ) over a compact base gives a dominated splitting | finite dimension, invertible, continuous cocycle |
| Newhouse, "Cone-fields, domination, and hyperbolicity" | cone-field criterion for diffeomorphisms | **not opened**; known through a search summary of arXiv:1402.1511 and 1505.07901 |
| Blumenthal–Morris, arXiv:1512.07602, Theorems 2 and 3 [CITED, statements read] | in a Banach space a gap of Gelfand numbers is equivalent to a continuous dominated splitting | requires **injective** operators and **norm continuity** in the base point. *Both fail here:* perturbations can vanish after a finite time (NO_MODE Proposition 1), and z ↦ S_T(z) is only strongly continuous, since rays depend on z ([RT] 2.3) |
| Birkhoff–Hopf theorem (Eveson–Nussbaum; Lemmens–Nussbaum, arXiv:1304.7921), as cited in [CC] | contraction of the oscillation | step 1 of Proposition 2 is an elementary version with a weaker constant |

**So no cited theorem gives (D1) from cones in this setting.** Theorem 1 avoids the splitting. For one periodic orbit, [CC] Theorem 2 gives from a cone in the quotient a real simple leading multiplier with a gap. Over the full period it is positive, so (D1) follows with an oriented line [PROVED HERE as an implication, from [CC] Theorem 2 and the equality of the physical rates in the two frames, [RRM] Lemma A].

### 3.5 Which background inequalities give (H1) uniformly over S?
**None are known.** What can be said:
- *Formally*, (H1) can be written on states. If S satisfies (D1), an adapted cone field is a function of z, and its infinitesimal invariance is an inequality at each z. But this function is defined by the whole past and future of z. This is not a usable hypothesis.
- *An explicit form* is (J0) to (J3) of [CT] on all of (0,X], at each z ∈ S, with widths that are functions of z in place of the closing conditions (K2), (K3). This would imply (H1). **It fails on the known solutions:** when the zero of θ enters the core, the pointwise majorant grows by factors above 10⁹ (FRONT_PASSAGE Section 5), while the exact flow contracts.
- *Reason.* In the core the exact flow has cancellations between both signs of the reflected wave. A pointwise majorant loses them. So at present one needs the solution operator over a time of order one, not a pointwise inequality. [CC] replaces it by kernels on the core, which are again a statement on the flow.
- *The loops of 2.4* show that an inequality for this purpose cannot be a consequence of the operator structure and the laws on C alone, if it is to give growth above rate 1.

**Therefore the hypotheses cannot at present be freed from the perturbation flow.** This is a statement on known methods, and I did not prove that it is impossible.

### 3.6 (H3): what is a background fact
(H3) concerns the background only.

> **Proposition 4 [PROVED HERE].** *(i) Let Z be echoing with zero drift. For all small levels q the scale R_q, defined by A(R_q) = q, increases at some time of each period. (ii) Let γ be an orbit in a compact S. If f ≥ 0 on C at all late times, then θ_C has one sign at late times, and |φ_C(t)| ≥ c t−C with c > 0. So if φ_C does not drift linearly, E_tr has a negative mass response at C at arbitrarily late times. (iii) For K = 1/3, R/(u_\*−u) is constant for each scale R. So (H3) fails for all of them.*
> *Proof.* (i) At y = 0 the field equation is h_t = B(t,0)h_y. For zero drift the central value h(t,0) is periodic, and it is not constant. So h_y(t₀,0) = 0 for some t₀. Near the center A = h_y(t,0)²y²/24+O(y³). At a time t₁ ∈ (t₀−P,t₀) with h_y ≠ 0, y_q ≤ C q^{1/2}. At t₀ y_q ≥ c q^{1/3}. r_C changes by a factor at most e^P between them. So R_q(t₀) > R_q(t₁) for small q. (ii) |ζ| ≤ |θ| gives |θ′| ≤ (1+a)|θ|. A zero of θ gives θ ≡ ζ ≡ 0, which is flat. So θ has one sign, say θ > 0. From θ′ = aθ+ζ and ζ = −φ_C′: φ_C(t)−φ_C(s) = ∫_s^t aθ−[θ]_s^t. If ∫aθ over windows of fixed length were not bounded below, a limit in S would have aθ = 0 at some time, so it would be flat. The response of E_tr at C is a positive multiple of f. (iii) The solution is self-similar. ∎

- In (i) "not constant": a constant h(t,0) implies h_y(t,0) ≡ 0; then Z is flat near the center and h has no source there. This is the fact used in R1 3.4.
- (i) uses the regular center. (ii) extends [RRM] Lemma 1′ from periodic orbits to compact sets. To use (ii) in (H3), the cones must lie in {response at C > 0}, in the state frame.
- **OPEN:** does an untrapped exterior imply (H3) for solutions with drift? This is a form of question 7.2 in OPEN_PROBLEM.

---

## 4. Step 3: the scalar

**Does "N ≥ 0 along v" settle (F)? No.** Three reasons:
1. The cone gives m[v−cV] ≥ 0 for some c, and not m[v] ≥ 0. The sign of c is not given by the cone, and m[V] ∝ f has both signs.
2. 2m/r at y = 1 is bounded and unchanged by dilations. But the past cone depends on the later solution, so this is not a function of the cone data. (F) requires that. The same holds for an integral over (0,1) and for a fixed fraction of the cone.
3. An integral ∫wδa with a fixed cutoff in r is not dilation invariant. With a cutoff chosen by the state, the variation of the cutoff enters without sign.

(H2) removes reasons 2 and 3. With R_q the condition is one sign at one radius:
> −DlogR_q[D] = δA(r_q)/a(r_q), δA(r) = ∫₀^r(1+a)m dr′/r′, at fixed (u,r).

*In words:* along the growing direction, the light rays that fall to the center move faster at the radius r_q. There is no maximum over r, so the correction "all maximum points" of [RT] 4.2 does not arise. R_q is C¹ in the required sense, because a(r_q) > 0.

**Frame.** The response must be taken at fixed central time u. For a mode ψ of the label frame with rate above 1:
> (4.1) ψ^u = ψ+βV, β(t) = ∫_{−∞}^t(u_s/u_t)∫₀¹(1+a)m dy/y ds, u_t = 2e^{−t}/ḡ_C.

*Proof.* At fixed ray C, du/dt = 2e^{−t}/ḡ_C. The perturbation of ḡ_C changes u(t), and ∂_uh|_r = V/u_t. The convergent choice of the integral removes the E_tr component. ∎ *Check:* the residual of the linearized equation at fixed (u,r) is 10⁻⁴ to 10⁻³ relative (8·10⁻³ for solution 1, 64 time steps), and falls by a factor 3 to 4 when the time stride is halved.

**Result [NUMERICAL]** (`common.py`, `order.py`; leading mode v, sup norm 1 in the label frame). Each cell: minimum over all phases of −DlogR_q(v), needed > 0; then maximum over the period of d log R_q/dt, needed ≥ 0 for (H3).

| solution | q = 0.05 | **q = 0.1** | q = 0.15 | q = 0.3 | q = 0.45 |
|---|---|---|---|---|---|
| 1 | 0.049; 4.9 | **0.060; 2.4** | 0.070; 1.2 | 0.106; 0.21 | 0.153; 0.30 |
| 2 | 0.016; 4.7 | **0.020; 2.0** | 0.026; 0.76 | 0.052; −0.13 | 0.077; −0.17 |
| 3 | 0.006; 4.6 | **0.009; 1.9** | 0.011; 0.60 | 0.021; −0.09 | 0.034; −0.13 |
| 4 | 0.003; 4.5 | **0.004; 1.7** | 0.005; 0.50 | 0.009; −0.09 | 0.015; −0.12 |
| 5 (s5B) | 0.001; 4.4 | **0.002; 1.6** | 0.002; 0.42 | 0.004; −0.10 | 0.007; −0.13 |
| (2,1) | 0.037; 6.0 | **0.046; 3.2** | 0.055; 2.0 | 0.095; 0.95 | 0.147; 0.98 |
| (3,1) | 0.030; 6.3 | **0.037; 3.4** | 0.046; 2.3 | 0.089; 1.2 | 0.125; 1.2 |
| (4,1) | 0.025; 6.5 | **0.031; 3.5** | 0.039; 2.4 | 0.077; 1.3 | 0.116; 1.3 |
| (3,2) | 0.012; 4.8 | **0.015; 1.9** | 0.019; 0.69 | 0.036; −0.09 | 0.059; −0.13 |
| (5,1) | 0.022; 6.6 | **0.027; 3.6** | 0.034; 2.4 | 0.067; 1.4 | 0.112; 1.3 |
| (6,1) | 0.019; 6.6 | **0.024; 3.8** | 0.030; 2.5 | 0.058; 1.4 | 0.106; 1.4 |
| K = 1/3 (closed form) | v = E_tr, −DlogR = 1; −1 | the same | the same | the same | the same |

- **With q = 0.1 both conditions hold on all eleven solutions.** The same holds for all tested levels from 0.05 to 0.15. K = 1/3 fails the second condition for each q.
- δA[v] > 0 at all phases and at all radii above a small core value (y > 0.061 for solution 1, y > 0.0003 for solution 5). At fixed label no level works on any solution. So the frame is essential.
- *Decreasing margin.* The first number falls with the period (0.060 to 0.002). At q = 0.1 the radius lies in the core, and v has its supremum elsewhere. For (H2) only the sign at each state matters. A uniform constant for infinitely many periods is not supported.
- (4,1) has f_C > 0 at all times, so the test at C fails there. R_{0.1} increases at some times. So (H3) is weaker than "f_C < 0 somewhere".
- *Mass response at C in the state frame:* one sign for nine solutions, but −0.014 to 0.053 for solution 1 and −0.041 to 0.52 for (3,2). So it is not a substitute for R_q.
- *Second grids* (A states, solutions 1, 2, 3 and all drift solutions): all levels from 0.03 on pass again, best values equal to 1 % (`order_A.log`). At levels near 0.01 the B states of (5,1) and (6,1) fail. This is expected: at a zero of h_y(t,0) the response at the center has no fixed sign.

**All explicit tests are for v and not for a computed cone.** By Proposition 3 (ii) a narrow cone around v then satisfies (H1) and (H2), for each solution separately.

---

## 5. Controls

| control | (H1) | (H2) | (H3) | conclusion of Theorem 1 | correct? |
|---|---|---|---|---|---|
| **K = 1/3** (open basin) | holds: E_tr has rate 1, the next rates are −4/3 | holds, −DlogR(E_tr) = 1 | **fails** | none; Proposition 2 (a) | yes |
| **28 systems of dimension 4** | **fails together with (H2)** in the analog (invariant cone with positive mass response): [CU] Proposition 2, and none of 28 over three half periods | – | holds (f has both signs) | none | yes |
| solutions 1 to 5, drift solutions | hold near v (num) | R_{0.1} (num) | R_{0.1} (num) | data with this limit are meagre | agrees with [EE] Theorem 5 |
| attracting heteroclinic cycle | **fails**: on the connection no invariant cone exists ([RT] 5.2) | – | – | none | yes |
| solenoid, cat map (open basins) | holds | **fails** [OUTLINE]: along the leaves the mean of DlogR(v) is 0 | – | none | yes |
| self-similar K = 0.576 (trapped, rate 1.064) | – | – | (H3) fails, but E_tr ∉ 𝒞 for a cone around v; the alternative form of (H3) applies | meagre | yes |
| loop with amplitude ½ | holds | holds at C | not defined: E_tr is not a solution | none | yes: the background equation is a hypothesis |

*On the solenoid.* If a scale R decreased along every unstable leaf of an attractor, step 5 would make u_\* strictly decreasing on each leaf, and step 7 would give an infinite derivative at each point. A monotone function cannot have this. So Theorem 1 forbids (H2) there, consistent with the open basin. The sentence on means needs a closed or uniformly distributed leaf; I did not write the general proof.

---

## 6. Strongest statement, and the status of each hypothesis

> **Theorem 2 [PROVED HERE; Theorem 1 with the choice R = R_q].** *Let S be a compact set of smooth eternal solutions as in Section 1. Assume*
> *(U1) a strictly invariant cone field over S as in (H1);*
> *(U2) for one level q with A(X′) > q on S, δA(r_q) ≥ c‖D‖₀ at fixed (u,r) for all D in the cones;*
> *(U3) for each solution in S the radius r_q(u) does not decrease at some arbitrarily late times.*
> *Then smooth data whose rescaled orbit is smoothly precompact with limit set in S are meagre, and the cones grow faster than e^T.*

| hypothesis | on the background only? | follows from "untrapped"? | status on known solutions |
|---|---|---|---|
| compactness, gap, regular centers | yes | no; for the attractor of (R1) by its construction | – |
| κ < 1, rays reach the center | yes | yes, PROVED (one periodic orbit) | – |
| **(U1)** | **no** | not known. It holds for the *trapped* K = 1/3 too, so "untrapped" is not expected to be its source | num: spectral gap for all eleven; explicit cones in [CC] for 3 to 5 and most drift solutions |
| **(U2)** | **no** (needs the cone) | not known; also holds for K = 1/3 | num, q = 0.1, along v, eleven solutions |
| **(U3)**, zero drift, small q | yes | not needed: PROVED from zero drift and the regular center | num, q = 0.1 |
| **(U3)**, drift | yes | **OPEN** | num, q = 0.1 |
| growth above rate 1 | – | now a conclusion | – |
| orientation and continuity of a splitting | – | not needed | – |

**The requested form "hypotheses on the background states only" is not reached.** (U1) and (U2) concern the flow of perturbations. The exact failing line: *no inequality on (a,θ,ζ,B) at the states of S is known that gives a strictly invariant cone during the time in which a zero of θ passes from C to the center.*

> **Conjecture (positivity) [OPEN].** *Each compact set S as in Section 1 satisfies (U1) and (U2) for some q.*

- It does not contain the words "untrapped" or "growth". With (U3) it would give the stability statement for limit sets.
- It can be tested on K = 1/3 and on trapped solutions too. A solution whose leading multiplier is a complex pair would refute it. In solutions 1 to 5 and the drift solutions the leading multiplier is real [NUMERICAL].
- I have no argument for it beyond these examples.

---

## 7. Weak points, and search record

### 7.1 Check first
1. *Theorem 1, step 5.* It uses R(p,u) for data whose u_\* is far above u. Step 4 is valid for all u < min u_\*, and each pair is scaled by its own u_\*.
2. *Theorem 1, step 2.* The estimates in ‖·‖₀ and ‖·‖_{k−1} come from [GB] Lemma 4 by interpolation. The linear flow must be bounded on X⁰. The terms θτ/x are bounded since θ = O(x).
3. *Proposition 2.* The constant ν depends on ε₁ only. The bound ‖S_τD‖₀ ≥ c₁‖D‖₀ is part of (H1).
4. *(H1) for periodic orbits.* The explicit cones of [CC] use the norm sup|τ| on [0,1] in the label frame, and mine use X⁰ on [0,X] in the state frame. I pass between them through the spectrum and not directly. For a set S that is not one orbit this passage is not written.
5. *Proposition 1 (iii), last sentence,* is short: the image of an open set would lie in a proper closed subspace modulo V.
6. *Section 4.* One leading mode per solution, by power iteration (last change below 10⁻⁹). One functional is tested on each orbit separately. A set S with several orbits and connections was not tested.
7. *Loops.* Double precision. The laws on C hold to 6·10⁻³ and not exactly. There are growing multipliers with rates up to 0.74, so the claim is only "no rate above 1". For amplitude ½ there is none at all.
8. The levels q were chosen after the table was computed.
9. The logs of `order.py` print a "period defect"; it is zero by construction and is not a check. The check is the frame residual in `common.log`.

### 7.2 Prior work
- *arXiv interface, four queries* (cone field with dominated splitting and semiflow; strong unstable with stable set and meager; dominated splitting in gr-qc; scalar field, naked singularity, and genericity in gr-qc): no entries were returned. I did not verify that the interface was working, so this is no evidence.
- *Web, three queries:* cone-field criteria; singular time as a monotone function of the data; instability of smooth naked data with cones or monotone singular time. Nothing on a singular time that is monotone along an unstable direction. Results on Lipschitz dependence of blowup times exist (search summaries of arXiv:2406.11358, 2609.06479; not opened).
- *Closest texts:* [TT] and the texts compared there (Smania, arXiv:1508.07388; Niu–Wang, arXiv:2405.11434), and the texts of 3.4. Theorem 1 uses "a dominated direction and an exact solution of known rate" and Lebesgue's theorem for monotone functions. Both ingredients are elementary. **No claim of novelty.**
- *Not opened:* Newhouse; the two Keller–Segel papers; Christodoulou 1991 to 1994. Zenodo, INSPIRE, and GitHub were not queried in this run.
- No copy of a paper is stored in the repository.

### 7.3 Next steps
1. A referee for Proposition 2 and Theorem 1.
2. (U2) on the computed cones of [CC] in the state frame, and not only along v.
3. (U1) for a chain of two different solutions with a connecting orbit. The heteroclinic control shows that this is where domination can fail.
4. (U3) for drift: does "R_q decreases at all times for all q" imply a trapped exterior?

### 7.4 Files (`domination/`; run with `../.venv/bin/python`)
`lead.py` (leading mode, checkpoints), `order.py`, `common.py` (Section 4), `loops.py`, `loops2.py`, `loops3.py`, `loops_lead.py` (Section 2.4), `controls_fd.py` (copy from `cone_uniform/`), `state.py`, `modes.py` (copies from `topological_tools/`). `logs/`: same names; `loops_polish.log` belongs to `loops3.py`. `data/`: cache of modes and the stored loops `loop.npz`, `loop2.npz`, `loop3.npz`.
