# Case 2 of the exit lemma: the mass ratio on the past cone tends to zero (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Check script: `exit_small/identities.py`.
Labels: PROVED (complete argument here, from the named inputs), PROOF OUTLINED, CONDITIONAL, FORMAL, OPEN. "PROVED" means "proved if the named inputs are correct". No input has an outside referee, except the published ones.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem 1. Case 2 is empty.** There is a universal ω₀ > 0. Every first singular central point O of C¹ data satisfies limsup 2m/r ≥ ω₀ along its past cone C. In particular 2m/r → 0 on C does not occur. | PROVED. Inputs in 2.4 |
| 1.2 | So alternative (II) of SYNTHESIS.md 5.7 does not occur. No bump and no perturbation is needed: the case is excluded for each datum, not only for typical data. | PROVED (Section 8) |
| 1.3 | Persistent cores and infinite cascades of transient cores are excluded by the **same** argument. The dichotomy of the task is not needed. | PROVED (Section 7) |
| 1.4 | **Theorem 2 (rigidity).** An eternal solution with a regular past, with 2m/r ≤ ε outside a core of fixed radius at all earlier times, and with no incoming radiation, has no mass. | PROVED (Sections 5, 6) |
| 1.5 | Theorem 1 holds also for data whose profile f = rφ_v is uniformly Hölder of order β on a left neighborhood of the foot (for example W^{1,q} data), with ω₀ = ω₀(β). | PROVED, same inputs and Theorem 23 (8.2) |
| 1.6 | **Proposition 3.** For smooth data, a concentration 2m/r ≥ ε at a late time t needs an earlier time in [t − L(1+D), t] at which 2m/r ≥ ω₁ on C. D is the lag function of DRIFT.md at the start of the quiet phase. | PROVED, with DRIFT.md Theorem 1 as extra input (8.3) |
| 1.7 | The slow-variation theorem (SYNTHESIS.md Theorem D) now has no exception for a_C → 0. | PROVED (9.1) |
| 1.8 | The exit lemma is reduced to case 1. Case 1 is not treated here. | Section 9 |

1.9 **Plain meaning.** Suppose that the light cone of a singular point carries less and less mass, compared with its radius. A singularity then needs small dense regions near the center. The matter for each dense region must come in from outside. Smooth data have no fine structure, and weak gravity between the cone and the dense region cannot make fine structure. So nothing fine comes in. A dense region without incoming matter has to radiate its mass away. We show that it cannot exist with an infinite past. So a smooth singularity always keeps a fixed fraction of mass on its light cone, again and again.

1.10 **What this does not do.** It does not close weak censorship. All naked singularities known in the project have a cone mass ratio of order one, and they are in case 1.

## 2. Setting and case 2 in one notation

2.1 **Notation.** C = {v = V} is the past cone of O. Outgoing cones are labeled by u. x(u) = r(u,V). Derivatives in x go to the past at fixed v. As in ROUND2_PAST.md (22.3):
- a = r_x, b = r_v, μ = 2m/r, F = 1−μ, p = rφ_x/a, Q = rφ_v/b, j = φ + Q, C_* = aμ/(rF).
- (2.1) (log b)_x = C_*, 2m_x = aFp², 2m_v = bFQ², j_x = −C_*Q, Q_x + C_*Q = −ap/r, (C_*)_v = ab(Q²−2μ)/(r²F).
- a = exp(−∫_r^x (μ/F)ds/s) ≤ 1 on each outgoing cone. m increases in v and in x.
- *Along a fixed ray* dr = a dx. So (2.2) dj/dr = −μQ/(rF), and b grows to the past by exp∫(μ/F)dr/r.

2.2 **Case 2.** μ(u,V) → 0 as u → V. By monotone mass μ(u,r) ≤ (x/r)μ(u,V). So for a fixed ε > 0 the radius
 (2.3) ρ(u) = sup{r ≤ x(u) : μ(u,r) ≥ ε} (ρ = 0 if the set is empty)
satisfies ρ(u) ≤ δ(u)x(u) with δ → 0. We call the ball r ≤ ρ(u) the *core* of the cone u, and ρ(u) its radius. Outside the core μ < ε. The core mass is ερ(u)/2.
- By Theorem 27 (or 23), ρ(u) > 0 at arbitrarily late u, if ε < 0.159. This is the recurrence.
- So small 2m/r on C coexists with large 2m/r at radii o(x). The extension theorems do not exclude this. arXiv:2612.33501 needs ∫(μ/F)dx/x < ∞ on C. Theorems 23 and 27 need small μ on whole cuts.

2.3 **A core as a scaled object.** Take a cone u* and the unit of length ρ* = ρ(u*). The core has mass ε/2 in this unit. The distance x* to the singular point is infinite in the limit. So O is not visible at this scale. The limit is an eternal solution, not a solution with a singular point.

2.4 **Inputs.**
- (A) F ≥ g_* > 0 for v ≤ V (NOLIMIT.md 3.1), and no trapped sphere for v < V (LIMITS.md 2.4).
- (B) Compactness and absence of null dust for sequences of regular triangles (NODUST.md Theorem 2, NOLIMIT.md 3.4). These use the 1991 trapping criterion. Convergence is locally uniform on r > 0 for φ, m, log λ, log ν, and strong in L²_loc for rφ_v and rφ_u.
- (C) Recurrence: Theorem 27 (ROUND3_RATE.md) for C¹ data. It uses the local theory of arXiv:2612.33501.
- Not used: the global extension theorem beyond (C), the variance estimate (Theorem 1 of LEMMA_1_STRIP.md), any bump, any genericity.

2.5 **Constants.** ε is a fixed small universal number, ε ≤ 1/100, reduced finitely many times. q = 1−2ε, p₀ = 1−3ε. C is universal. C_Λ may depend on Λ. c₀, C₀ depend on the data.

## 3. Step 1: choice of a core

3.1 **The difficulty.** (23.4) integrates along all rays of the cut, also through cores. A core costs a full multiple of the main term. The number of earlier cores is not bounded. The way out: choose the core such that all rays that matter for it avoid all earlier cores.

3.2 **Lemma 1 (selection) [PROVED].** Let δ = sup_{u ≥ u_i}ρ/x be small, and let ρ(u₀) > 0, u₀ > u_i, x₀ = x(u₀), x(u_i) ≥ 4x₀. There is u* ≤ u₀ with x₀ ≤ x* ≤ (1+2δ^{p₀})x₀, ρ* = ρ(u*) > 0, and
 (3.1) ρ(u)^{p₀} ≤ ρ*^{p₀} + x₀^{p₀−1}(x(u) − x*) for all u in [u_i,u*].
*Proof.* ρ is upper semicontinuous, because μ is continuous. So Φ = ρ^{p₀} − x₀^{p₀−1}x has a maximum on [u_i,u₀], at u*. This is (3.1). Compare with u₀: ρ*^{p₀} ≥ ρ(u₀)^{p₀} + x₀^{p₀−1}(x*−x₀) > 0. With s = x*/x₀ this gives s − 1 ≤ (δs)^{p₀}. For s > 2 this is false, since s−1 ≥ s/2 and δ is small. So s−1 ≤ 2δ^{p₀}. ∎
- The power p₀ < 1 is essential. The time x and the local time at the core can differ by a factor (x/ρ)^{2ε}, because of the redshift between the radii ρ and x. The gain ρ^{p₀−1} absorbs this factor.

3.3 **Lemma 2 (clean rays) [PROVED].** Let u_b ≤ u*, T_b = x(u_b) − x*, x₀^{p₀−1}T_b ≤ ρ*^{p₀}. Let v ≤ V satisfy r(u_b,v) = r_b ≥ 8ρ*. If δ ≤ δ₁ (universal), then ρ(u) ≤ r(u,v)/2 for all u in [u_i,u_b].
*Proof.* Go backward from u_b. As long as ρ(u) < r = r(u,v), all points outside v on the cone have μ ≤ ε, so a ≥ (r/x)^{2ε}, and
 (3.2) r^q − r_b^q ≥ x^q − x_b^q.
So T = x − x_b ≤ 2x^{2ε}r^q.
- *If x ≤ 2x₀ and r ≤ σx₀:* (3.1) gives ρ^{p₀} ≤ 2ρ*^{p₀} + C(r/x₀)^εr^{p₀} ≤ (2·8^{−p₀} + Cσ^ε)r^{p₀} ≤ (r/2)^{p₀}, for a universal small σ. (Here x₀^{p₀−1+2ε}r^q = r^{p₀}(r/x₀)^ε.)
- *If x ≤ 2x₀ and r ≥ σx₀:* ρ ≤ 2δx₀ ≤ r/2.
- *If x ≥ 2x₀:* (3.2) gives r ≥ cx, and ρ ≤ δx ≤ r/2.

So ρ ≤ r/2 on the whole interval on which ρ < r, and also at its earlier end. By upper semicontinuity ρ < r continues to hold slightly before. So the interval reaches u_i. ∎

3.4 **Bounded cores in local time [PROVED].** Let v₈ be the ray with r(u*,v₈) = 8ρ*, and S(u) = r(u,v₈)/ρ*. On the cones with S(u) ≤ Λ, (3.2) gives x₀^{p₀−1}(x−x*) ≤ C(Λρ*/x₀)^ε(Λρ*)^{p₀}. If ρ*/x₀ → 0 along a sequence, then for each Λ
 (3.3) sup{ρ(u)/ρ* : u ≤ u*, S(u) ≤ Λ} → 1 or less, and Lemma 2 applies at every such u_b.

## 4. Step 2: nothing fine comes in

4.1 **Setting.** Fix Λ ≥ 8 and the cone u_b with S(u_b) = Λ. W = W_Λ = the rays with 8ρ* ≤ r(u_b,v) ≤ 2Λρ*. By Lemma 2 all these rays, and all points outside them, have μ ≤ ε from u_i to u_b. Let P be the probability measure on W proportional to b(u_b,v)dv. For u ≤ u_b write S = S(u), ℓ = 1 + log S. Δ = difference of values at two rays v₁, v₂ in W.

4.2 **Bounds [PROVED].**
- (4.1) r(u,v)/(Sρ*) is between 1/C_Λ and C_Λ. *Proof.* For two clean rays dr/dr̄ ≥ (r/r̄)^{2ε}, so r^q − r̄^q is monotone along the pair, as in (3.2).
- (4.2) 1 ≤ b(u,v)/b(u_b,v) ≤ C_ΛS^{2ε}. The ratio of two values of a in W is at most C_Λ.
- (4.3) ‖Q(u,·)‖_{L²(P)} ≤ C_Λ√ε ℓ. *Proof.* At u_b use ∫FQ²dr ≤ 2m ≤ 2εΛρ*. To the past use the damped equation for Q. On one doubling of r, ∫a·abs(p)/r dx ≤ (∫ap²)^{1/2}(∫a r^{−2})^{1/2} ≤ C√ε, because 2m ≤ εr.
- (4.4) osc_Wφ(u) ≤ C_ΛS^{−q}ℓ. (Integrate φ_v = bQ/r.)
- (4.5) osc_WC_*(u) ≤ C_Λa(u,v₈)ρ*^{−1}S^{−2+2ε}ℓ². (Integrate the last equation of (2.1).)

4.3 **Proposition 1 [PROVED].** For u_i ≤ u ≤ u_b,
 (4.6) ‖Δj(u)‖_{L²(P×P)} ≤ C_ΛS(u)^{−1/2} + C_Λ·C₀(data,u_i)·ρ*^{1−4ε}.
*Proof.* From (2.1),
 (4.7) (b(v₁)Δj)_x = b(v₁)[C_*(v₁)Δφ − ΔC_*·Q(v₂)].
Integrate from u back to u_i, and divide by b(u,v₁). The factor is b(w,v₁)/b(u,v₁) ≤ C_Λ(S_w/S)^{2ε}. With C_*dx = (μ/F)dr/r and a dx = ρ*dS along v₈, the source costs at most
 C_Λ∫_S^∞(S′/S)^{2ε}[S′^{−1−q} + S′^{−2+2ε}]ℓ³dS′ ≤ C_ΛS^{−1/2}.
*The first term at u_i.* j(u_i,·) is Lipschitz near V, and b(u_i,·) is between c₀ and C₀, because the data are C¹ and u_i is a regular cut. By (4.2) with starting radius ρ*, b(u_b,v) ≥ c₀ρ*^{2ε}. So the label length satisfies abs(W) ≤ C_ΛC₀ρ*^{1−2ε}. So osc_Wj(u_i) ≤ C_ΛC₀ρ*^{1−2ε}. The factor b(u_i,v₁)/b(u,v₁) costs one more ρ*^{−2ε}. ∎
- **This is the only place where regularity of the data is used.** Hölder order β gives ρ*^{β(1−2ε)−2ε}, which tends to 0 if ε < β/8.
- No sum over cores occurs, because no ray of W meets a core. This replaces the failing step of SYNTHESIS.md 9.3.

## 5. Step 3: the limit, and decay of its mass ratio

5.1 **The sequence.** Suppose that Theorem 1 is false. Then there are C¹ data f_n with first singular points O_n and limsup μ_C = ω_n → 0. (One datum with μ_C → 0 is included.) Choose u_{i,n} with μ_C ≤ 2ω_n after it. So δ_n ≤ 2ω_n/ε → 0. By (C) there are arbitrarily late cones with ρ > 0. Take u₀ so late that x(u₀) is much smaller than x(u_i), and that the last term of (4.6) is at most 1/n for all Λ ≤ n. This is possible because ρ* ≤ δx*, and C₀ depends only on f_n and u_{i,n}. Lemma 1 gives u*_n and ρ*_n with ρ*_n/x*_n → 0.

5.2 **The limit 𝒮 [PROVED; inputs (A), (B)].** Scale by ρ*_n, and subtract constants from φ. Apply (B) to triangles whose first cone is S = Λ′ and whose outer radius is a large multiple of Λ′, and take a diagonal sequence. The limit 𝒮 lives on all cones u ≤ u*, 8 ≤ S < ∞, and all 0 < r < ∞. It has these properties:
- (L1) It is an exact solution on r > 0, 0 ≤ 2m ≤ (1−g_*)r.
- (L2) μ ≤ ε for r ≥ 1 on every cone (by (3.3)), and 2m = ε at (u*, r = 1).
- (L3) ‖Δj(u)‖_{L²(P_Λ²)} ≤ C_ΛS(u)^{−1/2} for every Λ. (By (4.6). Norms are at most their lower limits under weak convergence.)

 Each fixed ray that starts outside r = 8 lies in W_Λ for large Λ, because the difference of two radii grows at most like S^{2ε}.

5.3 **Proposition 2 [PROVED].** Let N(R) = sup{μ(u,r) : u ≤ u*, r ≥ R} in 𝒮. Then N(R) ≤ Cε(log R)²/R for R ≥ 16.
*Proof.* Let (u,v̄) have radius R ≥ 16. Let W be the rays with 8 ≤ r(u,v) ≤ R. They are clean to the past. With r̄ = r(·,v̄), let w₁ be the earlier cone with r̄ = 4R.
- *Identity.* ∂_r[r(φ−c)²] = (j−c)² − Q². So for each constant c
 (5.1) 2m(u,v̄) ≤ 8ε + ∫_W(j−c)²dr + 8(φ(u,8)−c)².
- *From u to w₁.* This is (23.4). At a cut between u and w₁, let s ≥ 8 be the radius of the innermost ray of W. Let U² = N(R). There 2m ≤ 4RU² on W, so μ ≤ min(ε, 4RU²/r). So ‖dj/dr̄‖² in L²(b(u,v)dv) is at most C∫_s(μ/r)²dm ≤ C min(ε³/s, (RU²)³/s⁴). Change the variable from r̄ to s, with ds/dr̄ ≥ c·min(1,(s/ρ̂)^{2ε}), ρ̂ = 4RU²/ε. The integral of the square root is at most Cε√R·U. **The innermost ray stays outside r = 8, so no core enters.**
- *Before w₁.* All rays of W have radius between r̄/2 and r̄ there. Repeat 4.2 and 4.3 with base cone w₁ and with N(R) in place of ε in the mass bounds. All constants are universal now. The boundary term at S → ∞ is at most C(S/R)^{2ε}‖Δj‖ → 0 by (L3). So ‖Δj(w₁)‖ ≤ CU³, and the cost in L²(b(u,v)dv) is at most C√R·U³ ≤ C√R·εU.
- Take c = mean of j(w₁,·). Then ∫_W(j−c)²dr ≤ Cε²R·N(R).
- *The constant.* On each doubling of r, φ changes by at most C√ε on the cone. On [R/2,R] the mean of abs(φ−c) is at most the mean of abs(j−c)+abs(Q) ≤ C√ε. So (φ(u,8)−c)² ≤ Cε(log R)².

 Together μ(u,v̄) ≤ Cε(log R)²/R + Cε²N(R). The right side decreases in R. Take the supremum over all points with radius at least R, and absorb. ∎

5.4 **No incoming radiation [PROVED].** After subtraction of one constant from φ, on all cones u ≤ u* and for r ≥ 16:
 (5.2) abs(φ) ≤ C/r, abs(j) ≤ C/r², abs(Q) ≤ C/r, 2m ≤ C.
*Proof.*
- By 5.3 the change of φ on a doubling of r, along a cone or along a ray, is at most CN^{1/2}. This is summable. So φ(u,r) → φ_∞(u) on each cone, and φ has a limit along each ray to the past. The latter does not depend on the ray, by (4.4). φ_∞ does not depend on u: for a bounded range of cones, ∫a·abs(p)/r dx ≤ (Cm)^{1/2}(∫a r^{−2})^{1/2} → 0 as v → ∞. The convergence on cones is uniform in u, so the two limits agree. Subtract this constant. Then abs(φ) ≤ C log r/√r.
- By (2.2), abs(dj/dr) ≤ C(log r)²r^{−2}(abs(j)+abs(φ)) along almost every ray. So j has a limit j_− on almost every ray. By (L3) j_− is a constant k. Also abs(j−k) ≤ Cr^{−1.4}. Since (rφ)_r = j and φ → 0 at infinity, k = 0.
- rφ(u,r) = 16φ(u,16) + ∫_{16}^rj is bounded. So abs(φ) ≤ C/r, abs(Q) ≤ C/r, 2m ≤ C + ∫Q² ≤ C. Insert μ ≤ C/r in (2.2) once more: abs(j) ≤ C/r². ∎

## 6. Step 4: rigidity

6.1 **Mass at infinity.** Let M(u) = lim_{r→∞}m(u,r). By (5.2) M is finite and m(u,r) = M(u) + O(1/r) uniformly. M does not increase in u. Along the ray through (u*, r=1), m does not increase to the future. So M(u) ≥ m(u*,1) = ε/2. Let M_− = lim_{u→−∞}M(u). Then ε/2 ≤ M_− < ∞.

6.2 **Second limit.** Take cones u_k → −∞ in 𝒮, and take a limit 𝒮′ of the solutions seen from u_k. (B) applies again, because 𝒮 is a limit of regular triangles. Let s be the time with ν = 1 at r = ∞. It is well defined, since ∫μ dr/r converges at infinity. The time from u_k to u* tends to infinity, because the ray v₈ moves with ν ≤ 1 from radius S(u_k) to 8. So 𝒮′ exists for all s in ℝ and all r > 0. It satisfies (L1), μ ≤ ε for r ≥ 1, (5.2) for r ≥ 16, and
 (6.1) lim_{r→∞}m(s,r) = M_− for **every** s.

6.3 **No outgoing radiation.** Let A(s) = lim_{r→∞}rφ. It exists by (5.2). Along a ray ∂_s(rφ) = −ν(φ+p). Over a bounded time at radius about R, the mass loss is ½∫Fp²ν ds ≤ C/R by (6.1). So rφ changes by at most C/R + CR^{−1/2}. So A does not depend on s.

6.4 **Lemma 3: 𝒮′ is static for r ≥ R₁ [PROVED].** On r ≥ R₁,
 (6.2) φ = A/r − (1/r)∫_r^∞j, Q = j−φ, 2m_r = FQ² with m(∞) = M_−, j(s,r) = ∫_r^∞(μQ/(r′F))dr′ along the ray through (s,r).
In the last formula the integral uses values at points of the ray, but only the radius appears explicitly. So functions φ_s(r), m_s(r), j_s(r) of r alone that solve (6.2) are a solution for every ray. Such functions exist by contraction, and they are the static solution with parameters (A, M_−). Let abs(j−j_s) ≤ Dr^{−2} with the best D < ∞. Then abs(δQ) ≤ 2D/r², abs(δm) ≤ CD/r², abs(δ(μQ/(rF))) ≤ CDr^{−4}. So D ≤ (C/R₁)D, and D = 0 for large R₁. ∎

6.5 **Lemma 4: 𝒮′ is static for all r > 0 [PROVED].** Let 𝒮′ be equal to static functions for r ≥ R′, for all s. Take a point with r slightly below R′. Its ingoing ray, followed to the past, and its outgoing cone, followed outward, both meet r = R′. They bound a characteristic rectangle. Its two other edges lie in r ≥ R′. On them the solution is static and smooth. F ≥ g_*, so the static solution continues to slightly smaller r. The characteristic problem from these two edges has a unique solution. (On the rectangle rφ_u and rφ_v are bounded by 6.5.1. The first-order system is then Lipschitz.) The size of the step depends only on R′ and g_*, not on s. So the static region is open and closed in r > 0. ∎
- 6.5.1 Integrate (rφ_u)_v = −r_uφ_v and (rφ_v)_u = −r_vφ_u from the static edges. The right sides are in L² first, so the left quantities are bounded, and then the right sides are bounded.
- This step uses no smallness. It passes through the core at any strength.

6.6 **Contradiction [PROVED].** In a static solution (2.2) and φ_r = Q/r give
 (6.3) Q_r = −Q/(rF).
So (log abs(Q))_r ≤ −1/r where Q ≠ 0. If Q ≠ 0 at some r₁, then abs(Q) ≥ c/r for r < r₁, and 2m(r₁) ≥ g_*∫_r^{r₁}Q² ≥ c²g_*(1/r − 1/r₁) → ∞. This is impossible. So Q = 0, and m is constant. But 2m ≤ r → 0. So M_− = 0, against M_− ≥ ε/2. **This proves Theorem 1**, and Sections 5 and 6 prove Theorem 2. ∎

6.7 **Theorem 2, precise form.** Let a limit as in (B) on all cones u ≤ u* and 0 < r < ∞ satisfy (L1), μ ≤ ε for r ≥ 1, and (L3) (or: osc of j over each bounded set of rays outside r = 8 tends to 0 in L² to the past, faster than S^{−2ε−c}). Then m = 0.

## 7. The dichotomy of the task

| case | result |
|---|---|
| (a) one core persists, with radius o(x) | Excluded. The zoom limit at the core scale is **not** a case-1 object: O is at infinite distance at this scale (2.3). It is an eternal solution without incoming radiation. By Theorem 2 it does not exist |
| (b) infinitely many transient cores | Excluded by the same argument, applied to one selected core. The number of cores per scale and the energy budget are not used |

7.1 *So the proposed reduction "case 2 to case 1 at the core scale" is not correct as a reduction, but it is not needed.*
7.2 **Why the energy budget alone does not decide.** The mass on C is only o(x). A core needs mass ερ/2, and ρ/x can be arbitrarily small. So the budget permits infinitely many cores. The formula of REFLECT.md gives a condition on the mean of θ² − 2μ, not a bound for the number of cores.
7.3 **What breaks for a smooth cascade [PROVED, by the contradiction argument].** Take data of any AC regularity with μ_C → 0. If cores recur, then for each fixed large Λ the first term at u_i in the proof of 4.3 cannot tend to 0 along the selected cores. So, along a subsequence, j(u_i,·) oscillates by at least cρ*^{2ε}, c > 0, on label sets near V of length at most Cρ*^{1−2ε}. This contradicts every Hölder bound of order β > 8ε.
- The pulses of ROUND2_SPARSE.md have such oscillation: its last section shows that they violate each Hölder bound. There the pulses are weak and no core forms. A rough cascade with cores is not excluded. FORMAL: put pulses of amplitude of order e^{−γ} and width ρ_i near V. I did not construct it.
7.4 **Bump method.** Not needed. It would not help for smooth data: here b(t) = t − γ(t) has slope tending to 1, and smooth exterior changes have no effect near C (SYNTHESIS.md 3.3).

## 8. End of the proof of 1.2, 1.5, 1.6

8.1 **Data in P_R.** Theorem 27 uses only that the last cone ends at a singular center (SYNTHESIS.md 5.7). So Theorem 1 holds for each C¹ datum in P. It also holds for first singular points of ordinary collapse, since only v ≤ V is used. So (II) is empty. Case (I) of 5.7 holds for every datum of Theorem C there, with a threshold for a_C that depends only on ω₀ and c.

8.2 **Hölder data.** Take ε < β/8, and use Theorem 23 for recurrence. If μ_C ≤ 2ω late, then K(x) ≥ cx^{3ω}. So (x/K)^β/K ≤ Cx^{β−3ω(1+β)} → 0 for small ω. This contradicts (23.2), so cuts with sup μ > ε_*² recur without exceptions. The rest is unchanged. ω₀(β) must tend to 0 with β: the k-family has a_C = K and Hölder order K/(1−K). The examples of ROUND2_SPARSE.md and ROUND2_LOG.md are outside every Hölder class at the foot. **So Theorem 1 agrees with all these examples.** It also agrees with the known threshold solution: a_C ≥ 0.185 there (SYNTHESIS.md 10.1).

8.3 **Proposition 3 [PROVED; extra input DRIFT.md Theorem 1].** There are universal ω₁, L > 0 with this property. Let O be a first singular point of smooth data. Let t₁ be late (t₁ ≥ T(data)), D = D_{1/2}(t₁), and μ_C ≤ ω₁ on [t₁,t₂]. Then no cone with time in [t₁ + L(1+D), t₂] has sup μ ≥ ε.
*Proof.* If not, take counterexamples with ω_n → 0 and lag at least n(1+D_n). Use u_i = the cone t₁. Selection and clean rays need only the window. By (3.2) the rays of W satisfy abs(σ) ≤ Ce^{−q·lag} at t₁. So they are in the collar of DRIFT.md Theorem 1, of width d·e^{−D}. There abs(∂_σj) ≤ Ce^{2D}, with universal C. So the last term of (4.6) is at most C_Λe^{2D}(ρ*/x(t₁))^{1−4ε} ≤ C_Λe^{2D−(1−4ε)·lag} → 0. Sections 5 and 6 give a contradiction. ∎
- *Meaning.* Each concentration near the center comes from a recent phase of order-one mass ratio on the cone.
- *Not proved:* a bound for the length of a phase with μ_C ≤ ω₁. First failing line: after the last core, the derivative ∂_rj near the center has no universal bound, so Theorem 27 gives decay but no universal time.

## 9. What remains of smooth spherical weak censorship

9.1 **Theorem F of SYNTHESIS.md, new form [PROVED from its inputs and Theorem 1].** Each smooth datum outside a meager set satisfies one of these:
- (1) null infinity is complete; or
- (2) it has an open C^k neighborhood of untrapped singular data with first singular label at most R. Every smooth datum in it has property (I): a_C ≥ ε₂ at arbitrarily late times with D_{c/2} = 0, with a nonflat, dust-free limit that is smooth near its past cone. ε₂ > 0 depends only on k. Every such datum has cone data that do not vary slowly, **without** the exception a_C → 0.
- The row "a_C → 0" is removed from NOLIMIT.md 6.1, and the gap NOLIMIT.md 5.6 is closed: μ → 0 on the past cone implies that the center point is regular. The part "a_C stays small" of DRIFT.md 6.1.3 is empty for limsup below ω₀.

9.2 **If case 1 is closed.** Suppose that the other work proves: each smooth f in P_R that satisfies (I) is a C^∞ limit of data outside P_R. Then the exit lemma holds. By Theorem A, P is meager, and smooth spherical weak censorship holds for a residual set of data. The remaining conditions are then only the correctness of the inputs.
- It is sufficient to treat f in the interior of P_R. For these, Theorem C and 9.1 hold.
- If case 1 is closed only for echoing limits, the remaining class is: limits that are neither self-similar nor echoing.
- A shy (measure-type) statement in C^∞ stays open. The residual statement does not give an open set.

9.3 **First failing line for the rest.** For case 1: a lower bound for the growth of one interior perturbation (SYNTHESIS.md 9.2). Theorem 1 gives no information on it. The method here uses δ → 0 in an essential way: at fixed δ the core sees the cone C at a bounded distance, and the limit has incoming radiation.

## 10. The two questions for the main steps

| step | what must be true for it | what it implies |
|---|---|---|
| Lemma 1, 2 | ρ/x small; redshift between ρ and x at most a small power | rays that feed a selected core avoid all earlier cores |
| (4.6) | a Hölder bound for the data at the foot, of order above 8ε | no incoming radiation at the core scale |
| 5.3 | clean rays in the limit, for all earlier times | finite mass of the limit |
| 6.4, 6.5 | constant mass at infinity in the second limit | the limit is static, also in the core |
| 6.6 | m ≥ 0 and F ≥ g_* down to r = 0 | the limit is trivial |

## 11. Probabilities (my judgment)

| statement | probability |
|---|---|
| Sections 3 and 4 correct | 88 % |
| Section 5 correct, given (B) | 85 % |
| Section 6 correct, given (B) | 90 % |
| Theorem 1 correct, given all inputs (small repairs permitted) | 78 % |
| Theorem 1 true | 92 % |
| Theorem 1 with all inputs verified by a referee | 65 % |
| Proposition 3 correct, given its inputs | 72 % |
| Theorem 1 is already known to experts | 25 % |
| Exit lemma proved in two years (it needs case 1) | 3 % |

## 12. What to check first

- 12.1 Lemma 2: the use of (3.1) with the time x, and the backward continuity argument.
- 12.2 5.3: the step from u to w₁, and the claim that all constants are universal before w₁.
- 12.3 (B) for triangles whose outer radius tends to infinity in units of ρ*, and the equation (2.2) on almost every ray of the limit.
- 12.4 6.2: the limit of a limit, and time s in ℝ.
- 12.5 *Not checked by me:* the 1991 criterion, arXiv:2612.33501, and Theorem 27 line by line. I read Theorem 27 and NODUST.md, and I found no failing line.
- 12.6 *Prior work.* I made no literature search in this session. NODUST.md 2 describes a related rigidity step in arXiv:2612.33501, Section 4 (windows with small incoming data and small flux). I claim no novelty.
- 12.7 No numerical run was made. No step needs one. `exit_small/identities.py` checks (4.7), (5.1), and (6.3) by algebra, and that (6.3) solves the static wave equation. All pass. Run it with `../.venv/bin/python`.
