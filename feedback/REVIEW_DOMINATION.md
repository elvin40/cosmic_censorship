# Referee report on DOMINATION.md, Theorem 1 (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. DOMINATION.md claims a criterion for a given limit set in the spherically symmetric Einstein-scalar model with weaker hypotheses than the reviewed Theorem A. This review decides whether later work may build on it.

**Overall result.** Proposition 2 and Theorem 1 hold, with small corrections that change no step. I found no counterexample and no circularity. Two other claims fail:
1. The conjecture of Section 6 ("each compact set S as in Section 1 satisfies (U1) and (U2)") is **refuted, numerically**. The closure of the orbit that leaves solution 1 along its leading direction and converges to K = 1/3 does not satisfy (U1). I computed this orbit. The proof that it excludes (U1) is short (Lemma 1 (iii) below).
2. Proposition 1 (iii) is false as stated, and the set in Lemma 4 is not convex. Both can be repaired. Theorem 1 uses neither.

(H1) is also stronger than the report says: it implies an oriented continuous leading line and an invariant complementary hyperplane (Lemma 1 (ii)). So (H1) is a form of (D1) with pointwise rates and not a hypothesis of another kind.

**Implication:** later work may use Theorem 1 for a given limit set. The conjecture must be restricted to sets whose members all have an untrapped exterior. So "untrapped" must enter the proof of the cone hypothesis itself, against the opinion in the table of Section 6. (H1) is not weaker than (D1) in any way that helps for one periodic orbit.
**Verdict: good for the theorem, bad for the conjecture of Section 6, neutral for WCC and SCC** (no case of either follows).

One referee (AI), the same kind of author as the writer. No human specialist has read this. Marks: [read] = checked line by line; [derived] = my own argument, no second reader; [num] = computed in double precision, no error bounds; [not checked].
[D] DOMINATION, [TT] TOPOLOGICAL_TOOLS, [RT] REVIEW_TOPOLOGICAL_TOOLS, [GB] GROWTH_B, [CC] CENTER_TOOLS, [EE] EXIT_ECHO. Scripts and logs: `review_domination/`.

---

## 1. Verdicts

| no. | item | verdict | section |
|---|---|---|---|
| 1 | Proposition 2, steps 1 to 3 | **hold** [read] | 2.1 |
| 2 | "a cone that does not contain E_tr must grow faster than rate 1" | **holds**, from (H1) alone if the cones are not the whole space; (H2) is used only to exclude −E_tr | 2.2 |
| 3 | Theorem 1, steps 1, 4, 6, 7 | **hold** [read] | 3 |
| 4 | Theorem 1, step 2 | **holds**; one line on the constants | 3 |
| 5 | Theorem 1, step 3 | **holds with correction**: the choice of finitely many D₀ needs an argument | 3 |
| 6 | Theorem 1, step 5 (monotone singular time) | **holds**, not circular | 3 |
| 7 | Corollary | **holds** | 3 |
| 8 | Theorem 2 | **holds** (R_q is C¹ in the required sense) | 3.2 |
| 9 | "No oriented line, no continuous splitting is needed" | **misleading**: (H1) implies them | 2.3 |
| 10 | Proposition 3 (i) to (iii) | **holds with correction**: (i) needs F of class C¹ | 4.1 |
| 11 | Lemma 4 | **holds with correction**: the set is not convex as written | 4.2 |
| 12 | Proposition 1 (i), (ii) | **hold** [read] | 4.3 |
| 13 | Proposition 1 (iii) and "{N ≥ 0 modulo the shift} is never invariant" | **fails as stated**; holds with a fixed bounded choice of the shift coefficient, or if N[V] changes sign on [y₀,1] | 4.3 |
| 14 | Proposition 4 (i) to (iii) | **holds** [read] | 4.4 |
| 15 | (4.1), frame change | **holds** [read, num] | 5 |
| 16 | Table of Section 4, q = 0.1 | **confirmed** for solutions 1 to 5 and (3,2) by another method [num] | 5 |
| 17 | K = 1/3 satisfies (H1), (H2), and fails (H3) | **confirmed**; the "next rate −4/3" is for smooth spaces, not for X⁰ | 4.5 |
| 18 | Conjecture (positivity), Section 6 | **refuted** for the class as stated [derived + num] | 6 |
| 19 | Solenoid sentence, marked OUTLINE | **proved** here in three lines | 7 |
| 20 | Two new controls (loops) | scripts correct; first one repeated with the same numbers | 8 |
| 21 | Comparison with cone-field theorems (3.4) | identifiers and hypotheses correct; **incomplete** | 9 |

---

## 2. Proposition 2 and the exact lemma

### 2.1 Line by line [read]
- *Step 1.* D = S_{τ₀}D̃ lies in 𝒞 with a ball of radius ε₁‖D‖₀. So −β₀D ≤ E ≤ β₀D. M_n and m_n exist, since the cones are closed and proper. S_{τ₀}F+S_{τ₀}G = (M_n−m_n)S_{(n+1)τ₀}D is correct, and one of the two has at least half of the norm. The margin gives S_{τ₀}F ≥ ½ε₁(M_n−m_n)S_{(n+1)τ₀}D. The other case raises m_n by the same amount. The factor 1−ε₁/2 is correct. **Holds.**
- *Step 2.* DlogR(E_tr) = d/dT log R_phys: E_tr = (u_\*−u)∂_u at fixed r, and R_phys does not depend on the unit of length. Correct. For β < 0 log R_phys increases at a rate ≥ c₂ min‖E_tr‖₀ > 0, against R_phys ≤ C(u_\*−u). **Holds.**
- *Step 3.* Both ω_nS_TD ± S_TE lie in 𝒞, so the estimate with g is correct. min_S‖E_tr‖₀ > 0 is needed and true ([RT] 2.1). **Holds.** One can take ν = −log(1−ε₁/2)/τ₀.
- *Use of (H2) and (H3) together.* (H2) is a derivative at fixed u in the direction of a perturbation. (H3) is the derivative along the solution. Both are values of the same functional DlogR, on 𝒞 and on E_tr. The proof uses exactly this: if E_tr ∈ 𝒞, (H2) gives d/dT log R_phys < 0 at all late times, which (H3) forbids. The signs agree. Degree 1 is used for this identity and for cℓ ≤ R ≤ Cℓ, ℓ = u_\*−u, and nowhere else. The scale R of a state must not change if the state is written with a slightly different unit ℓ; this is "homogeneous of degree 1", and it should be said that it is needed in steps 4 and 5.

### 2.2 The exact lemma
> **Lemma 1 [derived].** *Let (H1) hold, with 𝒞(z) ≠ X⁰ for all z.*
> *(i) If F, G ∈ S_τ𝒞(z), τ ∈ [τ₀,2τ₀], then ‖F‖₀+‖G‖₀ ≤ ‖F+G‖₀/ε₁. So the image cones are pointed and uniformly normal, without (H2).*
> *(ii) There are a continuous oriented line v(z) ∈ int 𝒞(z), |v| = 1, with S_Tv(z) a positive multiple of v(Φ_Tz), and bounded functionals β_z, uniformly bounded, β_z(v(z)) = 1, with invariant kernels, such that ‖S_TD−β_z(D)S_Tv(z)‖₀ ≤ Ce^{−νT}‖D‖₀‖S_Tv(z)‖₀ for all D ∈ X⁰.*
> *(iii) For D ∈ 𝒞(z): ‖S_TD‖₀ ≥ c e^T‖D‖₀. So 𝒞(z) and −𝒞(z) contain no nonzero perturbation whose evolution stays bounded, in particular not ∂_Tz ≠ 0.*
> *(iv) If E_tr(Φ_Tz) ∉ ±𝒞(Φ_Tz) at arbitrarily late T, then ‖S_TD‖₀ ≥ c e^{(1+ν)T}‖D‖₀.*
>
> *Proof.* (i) The balls of radius ε₁‖F‖₀ and ε₁‖G‖₀ around F and G lie in one cone 𝒞(z′). So the ball of radius ε₁(‖F‖₀+‖G‖₀) around F+G lies in it. If ‖F+G‖₀ is smaller than this radius, 0 is an interior point and 𝒞(z′) = X⁰. (ii) Step 1 of Proposition 2 works for every E ∈ X⁰, and (i) replaces (H2) in the bound of the error. β_z(E) is the common limit for a fixed D; it is linear and bounded by C/ε₁. Two elements of S_{nτ₀}𝒞(Φ_{−nτ₀}z) have directions that differ by at most C(1−ε₁/2)ⁿ. So the intersection of these cones is one ray, v(z). For z′ → z one fixed interior element D̃ of 𝒞 at the past point gives S_{nτ₀}(z′_{−n})D̃ → S_{nτ₀}(z_{−n})D̃ by strong continuity, and the error is uniform in z. So v is continuous. Normalize β_z(v) = 1. (iii) S_TE_tr(z) = e^TE_tr(Φ_Tz) has norm ≥ ce^T, and by (ii) it is at most C‖S_Tv‖₀. For D in an image cone, D−ε₁‖D‖₀v ∈ 𝒞 and β_z ≥ 0 on 𝒞, so β_z(D) ≥ ε₁‖D‖₀; one step of length τ₀ costs the factor c₁. (iv) If β_z(E_tr) ≠ 0, ±E_tr enters 𝒞 at late times by the margin. So β_z(E_tr) = 0, and (ii) gives ce^T ≤ Ce^{−νT}‖S_Tv‖₀. ∎

**Answer to the question on the splitting.** Strict invariance with a *uniform relative margin* is sufficient, because it gives the splitting. No injectivity, invertibility, or norm continuity of S_T is used.
**The uniform margin cannot be dropped [derived].** Take S_n = diag(e^{τ₀}, e^{τ₀+δ_n}) in (e,d), δ_n > 0, Σδ_n < ∞, and the cones |e| ≤ M_nd, M_{n+1} = M_ne^{−δ_n/2}. Each cone is mapped into the interior of the next one, and E = (1,0) is an exact solution of rate 1 outside the cones. Elements of the cone grow only like a constant times e^{nτ₀}. The relative margin tends to 0.

**The directions of the quotient.** Constants are removed from X^j from the start. E_tr has rate exactly 1 at fixed u_\*. The shift V of the label frame is a positive function times E_tr, with mean rate 1−κ at fixed label. ∂_Tz is a third exact solution, bounded, rate 0. x∂_xz = E_tr−∂_Tz. (H1) forbids ±∂_Tz in the cones by Lemma 1 (iii). It does not forbid E_tr. The report distinguishes these correctly, but it does not use ∂_Tz, and this is where the conjecture fails (Section 6).

### 2.3 What (H1) and (H2) contain
- By Lemma 1 (ii), (H1) implies all of (D1) except two points: the rates can depend on the orbit (pointwise domination), and the projection need not be norm continuous. The converse holds too: an oriented continuous v with uniformly bounded β_z and this pointwise domination gives (H1) for the cones {‖D−β_z(D)v‖_\* ≤ ρβ_z(D)}, ρ small, ‖·‖_\* an equivalent norm on the kernel [derived].
- **(H2) is needed only along v(z).** The cones just described satisfy (H1) for each small ρ, and −DlogR·v > 0 on the compact set S gives (H2) on them. So a test along the leading mode is the correct test for each single orbit. The limitation "for v and not for a computed cone" in [D] 4 is not a gap.
- *(H2) against (F).* If the singular time is a C¹ function of the state near S, then (H2) and (F) are equivalent [derived]: put F = −log(R/ℓ); Dlogℓ(v(z)) = e^TDlogℓ(v(Φ_{−T}z))/|S_Tv(Φ_{−T}z)| → 0, since v grows faster than e^T. So the gain of (H2) over (F) is that no differentiability of the singular time is needed. In the finite-dimensional tests of Section 7 the two conditions coincide.

---

## 3. Theorem 1, step by step [read]

| step | check | verdict |
|---|---|---|
| 1 | countable cover by relatively closed sets, as in [TT]; interior point h₀ for the final ε | holds |
| 2 | ‖D(τ)−S_τD(0)‖₀ ≤ C(τ)(ε+δ₀)η^{−1}‖D(0)‖₀ in 𝒟_η. Interpolation ‖·‖_{k−2} ≤ s‖·‖_{k−1}+C_s‖·‖₀ with s = e^{−ν′τ}/C(τ) gives the second line. Order: τ, η, ε+δ₀. The base point z′ can be chosen again after each step, by the margin in (H1) | holds. The growth in Proposition 2 is for S_{τ₀}𝒞; for D ∈ 𝒞 the constant c changes by c₁. log R needs ‖D‖₁ small, so k ≥ 2; (k−1)c > 1 with c < 1 gives k ≥ 3 |
| 3 | smooth W by [EE] Lemma 6.1 | **needs one line.** The cones are not assumed continuous in z, so "by compactness finitely many D₀" is not immediate. *Repair:* take D̃ ∈ X^{k−1} in int 𝒞(z̃) (dense). D₀ = S_{τ₀}D̃ is interior to 𝒞(z′) for all z′ within ε₁ of Φ_{τ₀}z̃, and Φ_{τ₀} maps S onto S |
| 4 | consecutive differences, each in the scale of its first state; R is a function of the cone data, so the terms telescope | holds, for u later than q by the time τ of step 2 |
| 5 | see 3.1 | holds |
| 6 | Lebesgue's theorem for a monotone function on the interval J | holds; only one interior point of differentiability is needed |
| 7 | Lρ ≤ ℓ_p(u) ≤ 2Lρ for all p ∈ [p₀,p₀+ρ]; the lower bound c₅ρ^{1−λ} | holds. The constants do not depend on the subdivision, and λ > 1 is used only here |

### 3.1 Step 5: monotonicity and circularity
- *Parameter and line.* u_\* is a function of p ∈ J, on the segment h₀+pW, W a smooth function whose linear evolution at time q lies in the cone. J is an interval, so Lebesgue's theorem applies.
- *Proof of monotonicity.* If u_\*(p) < u_\*(p′) with p < p′, the minimum over [p,p′] is attained at some p̂ < p′. For u below this minimum step 4 gives R(p′,u) ≤ R(p̂,u) → 0, but R(p′,u) ≥ c(u_\*(p′)−u_m) > 0. **Correct.** It uses continuity of u_\* ([GB] Lemma 5), and the two-sided bound of R by ℓ for each h_p up to its own singular time.
- *Is it circular?* No. The segment must stay in the set A of data that remain near S. This is available because the argument is by contradiction: h₀ is assumed to be an interior point of A. The conclusion is that A has no interior point. The proof says nothing on lines that leave A, and it does not claim measure zero on lines. If A is a Cantor set on the line, step 4 cannot be used, since the subdivision needs all p.

### 3.2 Regularity of R_q [read]
δA is bounded on X⁰, since θ = O(x). The second-order term contains ∫τ²dx/x, which needs ‖D‖₁; this is the reason for the product ‖D‖₀‖D‖₁ in the definition. a(r_q) > 0, because the integrand g is nondecreasing and A(r_q) = q > 0. **Holds.**

---

## 4. The other statements

**4.1 Proposition 3.** (i) holds if F is C¹ in the sense of 3.2 of [D]; the inequality (F) of [TT] is for finite differences and does not include this. A C¹ scale R₀ exists: R_q for small q. (ii) holds; the adapted norm is only strongly continuous in z, and for times ≥ τ₀ equivalence of norms is sufficient. (iii) holds, from [TT] Proposition 7.

**4.2 Lemma 4.** {|G(D)| ≤ M‖D̂‖} is **not convex**, because the norm is on the right side. *Repair [derived]:* replace ‖D̂‖ by f_z(D̂), f_z a functional of norm 1 that is ≥ 0 on 𝒞̂(z). The margin gives f_z(D̂) ≥ ε₁‖D̂‖ for D̂ in the images. The rest of the proof is unchanged. *Second remark:* this cone gives (H1) and in general not (H2), since DlogR(E_tr) has both signs and M is large. One must then pass to the narrow cones of 2.3.

**4.3 Proposition 1.** (i) agrees with q′ = (1+a)q−2ζδζ. (ii) holds. **(iii) fails as stated.** The cone is defined by "for *some* c". If N[V] has one strict sign on [y₀,1] at t₂, then for each smooth ψ a large |c| gives eN[ψ−cV] ≥ 0. The cone is the whole space, and it is invariant trivially. The sentence "the added multiple of V is bounded" is not justified, since c can be of the size of the peak. The last sentence fails for the same reason: two different values of c are possible. *How frequent is this?* For solution 1 at 69 of 70 phases with θ_C < 0 (step H/40) N[V] has one sign on [0.9,1]; for solutions 2 to 5 at 217 of 227, 26 of 32, 176 of 183, 398 of 408 phases [num].
*Corrected statement:* it holds if N[V] takes both signs on [y₀,1] at t₂, or if c is a fixed bounded functional of ψ, as in [CC]. In the remaining case the cone is not proper and useless. So the practical conclusion (this target gives nothing for zero drift) stays; "REFUTED under any background inequality" must be reworded.

**4.4 Proposition 4.** (i) a = h_y²y²/12+…, so A = h_y²y²/24: correct. R_q increases between t₁ and t₀: correct. (ii) θ′ = aθ+ζ and ζ = −φ_C′ give the formula; the compactness argument is correct. (iii) clear. It means more than the report says: **(H3) fails for every S that contains one self-similar solution**, for every R. For such S the form "E_tr ∉ 𝒞" must be used.

**4.5 K = 1/3.** E_tr has rate 1. In smooth spaces the next rate is −4/3. In X⁰ modulo constants the essential rate is κ = 1/3 (ledger, L^p formula for p = ∞), still below 1. So a narrow cone around E_tr satisfies (H1). −DlogR(E_tr) = 1 exactly, so (H2) holds, and (H3) fails. The hypotheses are satisfiable: a single echoing orbit such as solution 1 satisfies all three [num]; there the conclusion was already known ([EE] Theorem 5).

---

## 5. Independent numerical check (`scale.py`, `frame.py`) [num]
*Method.* I evolve the perturbation directly at fixed central time and fixed radius. Finite differences on a graded grid, 160 to 420 points; the stored backgrounds are the only common input. The formula (4.1) of [D] is not used. The leading rates are 2.670, 2.878, 3.093, 3.213, 3.290 for solutions 1 to 5 and 2.558 for (3,2). E_tr is reproduced as a solution of rate 1 over a half period with relative error 1.5·10⁻³, 1.3·10⁻⁴, 2.7·10⁻³ for solutions 1 to 3; for solutions 4, 5 and (3,2) this test is not informative, because the leading mode amplifies its error by more than 10⁶.
*Check of (4.1) of [D]:* its mode ψ+βV agrees with my mode to 2.5·10⁻³ in the sup norm at all compared phases of solutions 2 to 5 and (3,2) (median below 6·10⁻⁴), and to 3·10⁻² for solution 1, where its script has only 64 time steps. **(4.1) is confirmed.**

Norm: sup|v−v(0)| = 1 in the state frame. It differs from the norm of [D], so the numbers differ by a factor up to 2.6.

| solution | half period H | q = 0.1: min −DlogR(v); max dlogR_phys/dt | q = 0.9·min A(C) (value of q): the same two numbers |
|---|---|---|---|
| 1 | 1.72 | 0.154; 2.5 | (0.66) 0.42; 0.99 |
| 2 | 3.85 | 0.034; 2.0 | (0.99) 0.25; 0.33 |
| 3 | 5.66 | 0.010; 1.9 | (1.41) 0.24; 0.53 |
| 4 | 7.51 | 0.0037; 1.8 | (1.84) 0.23; 0.54 |
| 5 | 9.34 | 0.0016; 1.7 | (2.26) 0.19; 0.60 |
| (3,2) | 9.23 (full) | 0.012; 1.9 | (0.64) 0.082; **−0.16, (H3) fails** |

**(H2) and (H3) are confirmed at q = 0.1 on all six solutions.**

**Trend.** At q = 0.1 the margin falls by factors 4.5, 3.4, 2.8, 2.3 and is consistent with a limit 0. *Meaning:*
1. This is an effect of the fixed level. R_{0.1} lies in the core, which shrinks, and v has its supremum outside. With a level near the largest possible one the margin is 0.42 to 0.19 and falls slowly. So "a uniform constant is not supported" ([D] Section 4) is true for q = 0.1 only. At middle levels (H3) fails for solutions 2 to 5 (tested failures: q = 0.3 to 0.7, 0.2 to 0.7, 0.3 to 1.0, 0.3 to 1.4).
2. For Theorem 1 only a positive number for each S is needed. A family with core radius tending to 0 is not compact in X^{k+1}, so it is never inside one S. The trend matters only for a statement uniform over all periods.

**(H2) on a cone.** I use the cone {v+w : sup|τ_w| ≤ ρ sup|τ_v|}, the form of K_ϖ in [CC] Section 6, centered at the mode. The worst case over the whole cone is a dual norm, so no sampling is needed. Table: the largest ρ for which (H2) with R_{0.1} holds at 12 phases, for elements tested a time s after they start in the cone.

| solution | s = 0 | 0.1 H | 0.25 H | 0.5 H | H |
|---|---|---|---|---|---|
| 1 | 0.051 | 0.11 | 0.23 | 0.32 | 0.38 |
| 2 | 0.012 | 0.040 | 0.13 | 0.27 | 0.29 |
| 3 | 0.0037 | 0.020 | 0.096 | 0.14 | 0.14 |
| 4 | 0.0017 | 0.015 | 0.067 | 0.079 | 0.079 |
| 5 | 0.0008 | 0.011 | 0.041 | 0.042 | 0.042 |
| (3,2), full period | 0.0067 | 0.046 | 0.15 | 0.17 | 0.17 |

- **With the widths of [CC] (ϖ = 0.05 to 0.1) (H2) fails on the cone itself** at some phase (solution 1 with ϖ = 0.05 is at the limit).
- For ϖ = 0.05 it holds on the image after a quarter half period for solutions 1 to 4 and (3,2). For solution 5 the limit is 0.042.
- By 2.3 this is no obstacle for the theorem: replace the cone by its image, or by a narrow cone. An enclosure must do this explicitly.
- The cones K_q and K̂ of [CC] live in the quotient by the shift. There (H2) is not defined, because DlogR(E_tr) ≠ 0. I did not test them.

---

## 6. The conjecture of Section 6 is false in the stated class
> **Lemma 2 [derived].** *Let S satisfy (H1). Then S contains no orbit z(T) that converges for T → −∞ to an echoing or self-similar member γ of S such that ∂_Tz(T), normalized, approaches the leading direction ±v of γ.*
> *Proof.* ∂_Tz(T) lies in ±𝒞(z(T)) for T near −∞, since v ∈ int 𝒞 with a uniform margin. By Lemma 1 (iii) it grows at least like e^T. But it is bounded on the compact set S. ∎

**Such an orbit exists numerically** (`connect.py`). I started from solution 1 minus 0.03 times its leading mode, and found the past cone of the first singular point by bisection. The state on the cone converges to K = 1/3:

| t | 0 | 4 | 6 | 8 | 10 | 11 | K = 1/3 |
|---|---|---|---|---|---|---|---|
| a_C | 1.081 | 0.630 | 0.370 | 0.337 | 0.3338 | 0.3336 | 0.3333 |
| \|θ_C\| | 0.829 | 1.617 | 1.728 | 1.731 | 1.7314 | 1.7314 | 1.7321 |
| \|ζ\| | 0.984 | 0.817 | 0.633 | 0.583 | 0.5779 | 0.5776 | 0.5774 |

Later the error of the bisection grows at the rate 2/3 of the shift, as expected. With the opposite sign the cone reaches a regular center (no singular point). LYAPUNOV 5.3 records the same connection.
- Solution 1 has one physical growing mode. So the solutions that leave it, normalized to their own singular time, leave along v. S = (solution 1) ∪ (this orbit) ∪ (K = 1/3) is compact, invariant, smooth, with regular centers and no flat member. It is in the class of [D] Section 1. (U1) fails for it.
- *No conflict with Theorem 1:* S attracts an open set, because K = 1/3 does.
- *Limits:* existence of solution 1 and of the orbit is numerical. The three boundary values were compared, not the full profile.

**Consequences.**
1. The conjecture must say "all members of S have an untrapped exterior". Then this example is excluded. For this class I have no counterexample.
2. The remark that "untrapped" is not expected to be the source of (U1) is correct for single orbits and wrong for sets with connections.
3. [D] 7.3 item 3 (a chain of two solutions) is answered in one case: if the chain leaves along the leading direction, (U1) fails. A chain can satisfy (U1) only if it leaves along a slower direction. This needs N ≥ 2 physical growing modes at the start.

**Are (H1) to (H3) equivalent to the open statement (R1)?**
- For "each attractor 𝒜 of (R1)": yes, as for Theorem A. Theorem 1 says that no such 𝒜 satisfies them, so "each 𝒜 satisfies (H1) to (H3)" holds if and only if there is no 𝒜. This use is a restatement.
- More is true: an 𝒜 that contains an echoing orbit with exactly one growing mode violates **(H1) alone**. By R1 Theorem 4 [not checked] it contains a branch of the unstable set of this orbit, and Lemma 2 applies.
- For the conjecture restricted to untrapped exteriors: no. The class is defined without an attracted open set, and the statement can be tested. This is the useful form. It needs (U3) as well, which is open for drift.

---

## 7. Attempts to refute Theorem 1 with test flows (`flows.py`)
Structure: base flow z′ = f(z), a scale L with (log L)′ = −c(z), central time du = L ds, singular time u_\* = u+∫L ds. At fixed u, E = (f,−c)/L is an exact solution, of rate 1 per unit T. R = L e^{−G(z)}. "LP" is the largest possible min over S of −DlogR(v), G in a trial space with coefficients at most 1.

| S | (H1) | (H2) | (H3) or E ∉ 𝒞 | approaching set | consistent? |
|---|---|---|---|---|---|
| fixed point, rate 2 | yes | yes | (H3) fails for each R, E ∉ 𝒞 holds | meagre | yes |
| fixed point, rate ½ | yes, E leads | yes | both fail, case (a) | meagre, theorem silent | yes |
| periodic orbit | yes | yes | (H3) holds literally | meagre | yes |
| horseshoe, rate 2.2 | yes | LP 1.02 | E ∉ 𝒞 | meagre, fraction (2/3)ⁿ | yes |
| solenoid, rate 1.39 | yes | **LP 0.000** | E ∉ 𝒞 | open | yes: (H2) excludes it |
| solenoid with c(z) not constant | yes | **LP < 0** | E ∉ 𝒞 | open | yes |
| solenoid, rate log 2 < 1 | yes, E leads | yes, R = L | both fail | open | yes: (H3) cannot be dropped |
| attracting May–Leonard cycle, growth 2 | **fails**: ∂_Tz on the connection grows at rate 2 and then decays | – | – | open | yes, Lemma 2 |
| the same cycle, growth 0.4 | not decided; E is the only candidate for the leading direction | – | (H3) fails for R = L | open | yes |
| neutral direction, x′ = x², y′ = 2y | yes | yes | E ∉ 𝒞 | {y = 0, x ≤ 0} | yes |

**No counterexample.**
- *Solenoid, proof [derived].* Take the smooth closed curve of data over the core circle. Its image at a later common time is a closed curve near S with tangent in the cone. log R is one function of the cone data, so its total change along the closed curve is 0. Under (H2) it would decrease strictly. So (H2) is impossible for every R. This replaces the OUTLINE in [D] Section 5.

---

## 8. The two loop controls [scripts read; `loops.py 1` run again]
- *Amplitude ½:* the rates −0.616, −0.867 are reproduced on two grids (`loops1_rerun.log`). The operator is the full Jacobian with a prescribed h(t,y). Correct.
- *Loop with laws on C:* `loops2.py` and `loops3.py` do what the report says. From the logs: rates 0.739 and 0.691, laws on C to 6·10⁻³ on the finest grid. I did not run them again.
- *What they show.* They show that the operator structure with the laws on C does not force growth above 1. They do not show that the interior equation is *necessary* for growth: the same script gives 1.09, 3.32, and 3.51 at the amplitudes 0.6, 0.8, and 0.9, where h is not a solution. For the loops rate 1 has no meaning of its own, since E_tr is not a solution there. The sentence "the proof must use the equation of the background" is supported as "structure and laws on C are not sufficient", and not more.

## 9. Prior work
*Channels:* arXiv interface (it works now: 11 queries), web search (7 queries), OpenAlex (4), INSPIRE (3), GitHub (1). Zenodo: one query with 0 results, two invalid replies.

**On the singular time.** I found no text that proves instability of naked singularities, or of blowup in other equations, from monotonicity or differentiability of the singular time or of the mass in a parameter. Nearest: Lipschitz dependence of the blowup time (arXiv:2406.11358, search summary); the change of blowup time treated as a direction that is not a true instability (the same source; Bizoń and others, math-ph/9912009, search summary).

**On cones in Banach spaces.**

| source | hypotheses | comparison with [D] |
|---|---|---|
| Blumenthal–Morris, arXiv:1512.07602, "Characterization of dominated splittings for operator cocycles acting on Banach spaces" [opened, Theorems 2, 3 read] | **identifier correct.** Compact base, injective operators; Theorem 3 asks norm continuity in x for each fixed t. Gap of Gelfand numbers ⇔ continuous dominated splitting. The word "cone" does not occur | cited correctly |
| **Lian–Wang, arXiv:1507.00427** [first part read through a page extraction] | separable Banach space, random base, "contracting" cone families of rank k. A measurably contracting cone family gives a measurably dominated splitting; for rank 1 the two are equivalent. **Operators assumed injective almost everywhere** | **not cited, and the closest text to Lemma 1 (ii)** |
| **Feng, arXiv:2606.15546** [page extraction] | Banach space, compact base, one fixed family of cones, compact operators, norm continuous; injectivity not stated | not cited. Compactness and norm continuity fail here |
| Skew-product semiflows with nested cones, arXiv:2210.08156 (uses Tereščák) [page extraction] | a constant k-cone, compact operators, no injectivity stated; gives a continuous separation | not cited. Compactness fails here |
| Smania, arXiv:1508.07388, "Shy shadows …" [opened, Section 2 read] | **identifier correct.** Strongly compact C² map, continuous splitting assumed, derivative with dense image, transversal empty interior assumed. Cones are used in the proof | as compared in [RT] Section 8. [D] lists it only by name |

- *Conclusion.* "No cited theorem gives (D1) from cones in this setting" is true for the texts found. But the implication is elementary (Lemma 1), and the technique is standard (Birkhoff, Krein–Rutman, exponential separation). [D] should cite Lian–Wang and the exponential separation literature. **No novelty is supported** for the cone part. For the step with the singular time I found no earlier text; this is a limited search and not a claim.
- *Not opened:* Newhouse; Tereščák; Poláčik–Tereščák; Birkhoff; the two Keller–Segel papers; Christodoulou 1991 to 1994. No copy of a paper is stored.

---

## 10. Decision
**May later work build on Theorem 1? Yes**, under these corrections:
1. State in (H1) that 𝒞(z) is not the whole space. State that R does not depend on the choice of the unit ℓ near 1.
2. Step 3: use D₀ = S_{τ₀}D̃ (Section 3).
3. Say that (H1) implies a continuous oriented leading line and an invariant hyperplane (Lemma 1), so the difference from (D1) is pointwise instead of absolute rates. Remove "no oriented line, no continuous splitting".
4. State that (H3) fails for each S that contains a self-similar solution, and give the alternative E_tr ∉ 𝒞 in the theorem itself.
5. Correct Proposition 1 (iii) and Lemma 4. Say "F of class C¹" in Proposition 3 (i).
6. Withdraw the conjecture of Section 6 in the stated form. Restrict it to sets with untrapped exteriors.
7. Restrict the remark on the decreasing margin to q = 0.1.
8. Add the citations of Section 9.

**What it gives beyond Theorem A, in plain words.** Theorem A needs one number, unchanged by scaling, that the fastest disturbance always pushes up, and it needs to know that this disturbance is faster than a mere change of the collapse time. Theorem 1 needs only a length, visible at a given moment, that the fastest disturbance always makes shorter. If this length sometimes grows by itself during the collapse, the disturbance must be faster than a change of the collapse time. The rates may vary from place to place. Because the length is measured without knowledge of the collapse time, the condition can be tested on a solution directly, and one explicit length passes on each known solution.

**What it does not give.**
- It does not show that a dominating disturbance exists. This is (H1), and it stays the hard part. For one periodic orbit (H1) and (D1) in the norm X⁰ are equivalent up to "v not parallel to E_tr".
- It does not say what happens to nearby data: they leave this family and can enter another one.
- It covers no set with a connection that leaves along the fastest direction, and no leading complex pair.
- It proves no case of weak or strong censorship, and it says nothing on vacuum.

**Checked by reading:** all proofs of [D]; [GB] 3.1 to 3.4; [TT] Section 4; [EE] Lemma 6.1; the scripts of `domination/`. **By computation:** Sections 5 to 8. **Not checked:** the drift solutions except (3,2); the 28 finite-dimensional systems (log read only); [RRM] Lemma A; R1 Theorem 4; the claim that solution 1 has exactly one physical growing mode (cited); whether several orbits in one S admit one common R.

**Files** (`review_domination/`, run inside with `../.venv/bin/python`): `scale.py name M eps Nt` (logs `s1.log` to `s5.log`, `d32.log`, `s1_fine.log`), `frame.py`, `flows.py`, `connect.py e`, and logs of the same names; `loops1_rerun.log`.
