# Convexity of the blueshift integral K in the data: what is proved (2026-12-29)

Model and notation as in PAIRING.md and REDSHIFT.md. One author, no second reader. Scripts and logs: `convex_proof/`.
Labels: PROVED (proof given here), FORMAL, NUMERICAL (double precision, not certified), OPEN.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Target A (K(V;·) convex on all regular data) is not proved.** No counterexample was found. | OPEN |
| 1.2 | **Null dust.** For ingoing null dust, the area radius r and ∂_v r on outgoing cones are concave functions of the wave amplitude. K is convex, and the set of untrapped data is convex. No smallness is assumed (Section 3). | PROVED |
| 1.3 | **Small slopes.** There is an absolute q₀ > 0: on the ball V·sup abs(h′) ≤ q₀, K(V;·) is convex, e^{−K} is concave, and D²K = (1+O(q²))D²K₂ (Section 5). | PROVED |
| 1.4 | **Last rays, any amplitude.** For each regular solution there is w₀ < V such that D²K(V) is positive on all perturbations supported in [w₀,V]. As w₀ → V, the ratio D²K/D²K₂ tends uniformly to e^{2K(V)} (Section 6). | PROVED |
| 1.5 | **Lower bound for any regular data:** D²K(V;h)[δ,δ] ≥ cN² − CD̂², N² = K₂(V;δ), D̂ a weaker norm; c > 0 and C depend on h (Section 6). | PROVED |
| 1.6 | A closed form of the equations without the central clock, and an exact formula D²K = Main + Square + Err, Main ≥ 0, Square ≥ 0 (Section 4). | PROVED |
| 1.7 | Along one outgoing cone in affine parameter, log r and its derivative are concave in ∂φ (3.6). | PROVED |
| 1.8 | At fixed labels (y,v): K convex, e^{−K}, r, and log r concave, in all directions that the grid carries (Section 2). | NUMERICAL |
| 1.9 | Err has no sign. The proof of 1.2 does not extend to the scalar field at one precise step (3.5). | failing steps, NUMERICAL |

1.10 **Plain meaning.** Convexity is now a theorem in three cases: pure infalling radiation of any strength, weak fields with a uniform bound, and changes of the last part of the data at any strength. The missing case is a strong change of the inner part of the data, when waves also travel outward.

## 2. Which quantity is the natural one [NUMERICAL]

2.1 *Full basis* (`fullhess.log`). Exact second derivatives of the discrete scheme, all 41 tent functions, 11 lines, s/s* = 0.5 to 0.999, five rays, 161 rays. The earlier tests used at most 25 smooth functions. Smallest eigenvalue of Hess K relative to Hess K₂: **1.0095** (at K = 0.0047). There are no negative values above rounding (−2.4e−11).
- The lowest direction is usually concentrated at the last ray. Its value is close to e^{2K}. This led to 1.4.
- By 1.4, a bound Hess K ≥ c·Hess K₂ needs c ≤ e^{2K(V)}. Smaller ratios, down to 0.70e^{2K}, occur at K > 1.6 on this coarse grid. They were not refined. So c = e^{2K} should not be conjectured.

2.2 *Fixed labels (y,v)* (`gauge.log`, `mech.log`). K is convex. λ = ∂_vr = e^{−K}, r, and log r are concave. No violation on five lines at s/s* = 0.3, 0.9, 0.99, and on nine lines of three profiles at distance 0, 3, and 30 pulse widths from the center. So the suggested clean statement is: **the area radius r(y,v), with v = initial radius and y = label of the ray at the center, is concave in the data.**

2.3 *Cones labeled by the radius of the ray V.* There K, λ, r, and the mass have Hessians of both signs, already at s/s* = 0.3. So the choice of labels is essential for sign statements at interior points. At the arrival of V both agree.

## 3. Ingoing null dust: the full statement

3.1 **Setting.** ds² = −(1−2m(v)/r)dv² + 2dvdr + r²dω², m(v) = ½∫_{v₀}^v abs(a)²dv′. a is the wave amplitude at past null infinity, with values in ℝⁿ. For a scalar field at past null infinity, a is the radiation field ∂_v(rφ) up to a constant factor. Outgoing cones satisfy
 (3.1) r_v = ½(1 − 2m(v)/r), r(v₀) = r₀ > 0 fixed.

3.2 **Theorem 1 [PROVED].** Let a₀, a₁ ∈ L²([v₀,V]) have solutions with r_v > 0 on [v₀,V]. Let a_t = (1−t)a₀ + ta₁. Then r_t exists on [v₀,V], and
 r_t ≥ (1−t)r₀ + tr₁, (r_t)_v ≥ (1−t)(r₀)_v + t(r₁)_v > 0
(here r₀, r₁ are the two solutions). So r and r_v are concave in a, K = −log(2r_v) is convex, and the set of data without a trapped sphere on the cone up to V is convex.
- *Proof.* Put α = (2m)^{1/2} = ‖a‖_{L²[v₀,v]}. The norm is convex in a. Put F(α,r) = ½(1 − α²/r).
 - The function α²/r is jointly convex for r > 0 (quadratic over linear). So F is jointly concave. For α ≥ 0, F does not increase in α and does not decrease in r.
 - Let w = (1−t)r₀ + tr₁. Then w_v = (1−t)F(α₀,r₀) + tF(α₁,r₁) ≤ F((1−t)α₀+tα₁, w) ≤ F(α_t, w).
 - r_t solves r_v = F(α_t,r) with the same initial value. F is locally Lipschitz in r > 0. The scalar comparison theorem gives r_t ≥ w > 0. So r_t exists up to V.
 - (r_t)_v = F(α_t,r_t) ≥ F(α_t,w) ≥ (1−t)(r₀)_v + t(r₁)_v. ∎

3.3 **What carries the proof.** (i) The flux is quadratic in a, and the square root of the mass is a norm. (ii) −α²/r is jointly concave. In the variables (2m, r) the function 2m/r is not jointly convex, so the energy flux is the wrong variable. (iii) 1 − 2m/r increases with r, so concavity propagates.
- Check (`check.log`, part D): 327 pairs of random data, 500, 1000, and 2000 steps, 0 violations.

3.4 **Meaning for the scalar field [FORMAL].** Ingoing waves with wavelength much shorter than r behave as this dust until they reach the center or meet outgoing flux. The passage to the limit is not proved here. The dust model also has no regular bounce at the center, so it says nothing after the first arrival.

3.5 **Extension to the scalar field: conditional statement and failing step.** On an outgoing cone of any solution, with b = r_v/(1−μ) and M = 2m:
 (3.2) r_v = b − bM/r.
- **Proposition [PROVED].** If, for each v on a cone, b is concave and (bM)^{1/2} is convex in the data, and r is fixed at the start, then r and r_v are concave in the data. The proof is 3.2 with F = b − α²/r, α = (bM)^{1/2}.
- Outgoing flux only lowers b in u: ∂_ub = br φ_u²/r_u ≤ 0.
- **Failing step [NUMERICAL].** The hypotheses are false. Pulse sin²(πw)cos(7w), w = distance along the pulse, 30 pulse widths from the center. The Hessian of (bM)^{1/2} at (y,v) = (0.50,0.60) has a negative eigenvalue. Its size relative to the largest eigenvalue is 0.0508, 0.0521, 0.0525 at s/s* = 0.1, and 0.814, 0.820, 0.821 at s/s* = 0.5 (14, 28, 56 points per tent). The Hessian of b/b(0,v) has a positive eigenvalue at (0.20,1.00), relative size 0.0330, 0.0332, 0.0336 at s/s* = 0.5.
- r and r_v stay concave in these runs. So the two errors compensate, and a proof must treat b and M together. The cause is the flux that leaves through the outgoing cones: M then is a difference of two convex terms.

3.6 **One cone in affine parameter [PROVED].** Let σ be affine on a radial null ray and f = φ_σ. Then r_σσ = −rf². For P = (log r)_σ: P_σ = −P² − f². If P and r are fixed at the start, P and log r are concave in f as long as r > 0. Proof: −P² − f² is jointly concave, and the equation is scalar, so the comparison of 3.2 applies. ∎ The affine parameter and f depend nonlinearly on our data, so this does not give Target A.

## 4. Equations without the central clock, and the second variation

4.1 **Closed system [PROVED, checked].** V = 1 from here on. Label cones by τ = 1 − r(ray V). Rays keep the label w = initial radius. c(τ) = label of the ray at the center. M = 2m, μ = M/r, λ = e^{−K}, p = −∂_τr. Then
- (4.1) r(τ,v) = 1 − τ − ∫_v^1λdw, θ = h − φ, rφ = ∫_c^vhλdw, M = ∫_c^vθ²(1−μ)λdw,
- (4.2) A = M/(r(r−M)), p(v) = exp(−∫_v^1Aλdw), K_τ = pA, h_τ = pAθ, **K(1) = ∫₀¹A(τ,1)dτ.**
- Proof. K_y = (−r_y)μ/((1−μ)r) by g/ḡ = 1/(1−μ). Divide by −r_y(y,V). From (4.1), p = 1 − ∫_v^1K_τλ, so p_v = pAλ. ∎
- K at the center does not appear. This removes the term −κ_cK_y of REDSHIFT.md 4.3.1.
- Also M(v) = ∫_c^vθ²λe^{−Λ(w,v)}dw, Λ(w,v) = ∫_w^vθ²λ/r. c′ = p(c)/λ(c).
- Check (`gauge.log`): errors for K, p, and M fall by 4 per refinement, down to 4e−7 to 2e−6 at 801 rays.

4.2 **Variations.** h^t = h + tδ on the first cone. Dots are ∂_t at fixed (τ,w). α = ḣ, β = ḧ, κ = K̇, χ = K̈, η = θ̇ = α − φ̇, ζ = θ̈ = β − φ̈. Let r_c, h_c denote values at w = c. At v = 1, ṙ = r̈ = 0 for all τ. For all v:
- (4.3) ṙ = ∫_v^1κλ, r̈ = ∫_v^1(χ−κ²)λ, rφ̇ = ∫_c^v(α − κ(h−φ(v)))λ + ṙ_c(h_c−φ(v)).
- (4.4) α_τ = κ_τθ + K_τη, β_τ = χ_τθ + 2κ_τη + K_τζ, κ_τ = ṗA + pȦ, χ_τ = p̈A + 2ṗȦ + pÄ.
- (4.5) rφ̈ = ∫_c^v[β − 2κ(α−α_c) − (h−h_c)(χ−κ²)]λ + 2ṙ(v)(α_c−φ̇(v)) − ṙ_c²h_w(c)/λ_c + (h_c−φ(v))r̈(v).
- Proof of (4.5). Differentiate rφ = ∫_c^vhλ twice, with r(τ,c_t) = 0, so ċλ_c = −ṙ_c and λ_cc̈ = −r̈_c + 2κ_cλ_cċ + λ_cK_wċ². The terms with κ_cṙ_c and with K_w cancel. Use r̈_c = ∫_c^1(χ−κ²)λ. ∎ PROVED. Check (`check.log`, part B): both sides agree to 1e−5 at 801 rays.

4.3 **Formula for D²K [PROVED].**
 (4.6) D²K(1)[δ,δ] = 𝓜 + 𝓢 + Err,
- 𝓜 = 2∫₀¹(r−M)^{−2}∫_c^1η²(1−μ)λe^{−Λ(w,1)}dwdτ ≥ 0, 𝓢 = 2∫₀¹(r−M)^{−3}Ṁ²dτ ≥ 0, with r and M at v = 1.
- Err = ∫₀¹(r−M)^{−2}∫_c^1{[2θζ − 4θηκ + θ²(κ²−χ)] − 2(2θη−κθ²)Λ̇ + θ²(Λ̇² − Λ̈°)}λe^{−Λ}dwdτ. Λ̈° is Λ̈ without its term 2∫η²λ/r.
- Proof. At v = 1, ṙ = r̈ = 0, so Ä = M̈/(r−M)² + 2Ṁ²/(r−M)³. The moving lower limit c gives no term in M̈, since θ² vanishes to second order there and θη vanishes. The term −θ²·2∫_w^1η²λ/r is integrated in the other order. It equals −2∫η²μλe^{−Λ}, by the formula for M. ∎

4.4 **Err has no sign [NUMERICAL]** (`errsign.log`, 13 tents, extrapolated in the grid). Smallest eigenvalue of Err relative to Hess K₂ at two grid pairs: control 0.9: −13.30, −13.38; pair 0.9: −9.95, −10.11; rand1 at 0.99: −1593, −1577. The Hessian of K is positive in all these cases (1.18 to 7.0). So Target A is the statement that Err is dominated by 𝓜 + 𝓢. The first term without a sign is 2θζ.

## 5. Remainder estimate and the theorem for small slopes

5.1 **Norms.** N² = K₂(1;δ) = ¼∬J(δ−δ′)² = ∫₀¹(1−y)^{−2}P(y)dy, P(y) = ∫_y^1(δ−m_y)²dw, m_y = mean on [y,1] (PAIRING.md 6.1). D̂² = min over constants k of ∫₀¹w(δ−k)²dw.
- (5.1) **N² ≥ D̂²/8.** Proof: for w′ in I = [½,¾], J ≥ 2w (if min(w,w′) = w then J = (1−w)^{−2} − 1 ≥ 2w; else J ≥ 3 ≥ 2w). So N² ≥ ½∫w∫_I(δ−δ′)²dw′dw ≥ ⅛∫w(δ−m_I)²dw. ∎
- Constants added to h change nothing in θ, r, K. So take k = 0 below.

5.2 **Proposition [PROVED].** Let h ∈ C¹([0,1]) and δ ∈ C¹.
- (i) If all rays up to 1 arrive regularly, then abs(Err) ≤ C(h)D̂². C(h) depends only on bounds for abs(h_w), 1/λ, 1/p, 1/(1−μ) on the closed triangle.
- (ii) If q = sup abs(h′) ≤ q₀ (absolute), the solution exists, and abs(Err) ≤ Cq²D̂², C absolute.

The proof is 5.3 to 5.7. In case (i) read q as a constant. C changes from line to line.

5.3 *Background.* abs(h_w) ≤ Cq, abs(θ) ≤ Cqr, M ≤ Cq²r³, A ≤ Cq²r, and λ, p, 1−μ lie between positive constants. In (ii) this follows by continuation: A_w, p_w, K_w = O(q²) and h_{wτ} = (pA)_wθ + pAθ_w give abs(h_w) ≤ qe^{Cq²}. So c(τ) and 1−c(τ) are comparable to τ and ρ := 1−τ. For w ≥ c(τ′), r(τ′,w) is comparable to w − c(τ′). For the derivatives of A: A_M = (r−M)^{−2}, A_r = O(q²), A_MM, A_Mr = O(r^{−3}), A_rr = O(q²/r).

5.4 *First variation.* Let k = sup abs(κ), a(τ) = ‖α(τ)‖_{L²(c,1)}. Claims:
 (5.2) k ≤ CqD̂, abs(α−δ) ≤ Cq²(abs(δ(w)) + D̂), a ≤ CD̂τ^{−1/2}, abs(κ_τ) ≤ CqD̂(τr)^{−1/2}, abs(κ(τ,w)) ≤ CqD̂((τ/w)^{1/2} + τ^{1/2}).
- (4.3) gives abs(η) ≤ abs(α) + C⟨abs(α)⟩ + Cqk, where ⟨f⟩ = r^{−1}∫_c^vfλ. Then abs(Ṁ) ≤ Cqr∫_c^vabs(η) + Cq²r³k. Hardy's inequality gives abs(Ȧ) ≤ Cqr^{−1/2}a + Cq²k, and abs(ṗ) ≤ C∫_v^1(abs(Ȧ) + q²rk). So abs(κ_τ) ≤ Cqr^{−1/2}a + Cq²k.
- abs(α_τ) ≤ C(qr abs(κ_τ) + q²r abs(η)). For w ≥ c(τ), r(τ′,w) ≥ C^{−1}(τ−τ′). At τ = 0, ‖δ‖_{L²(c,1)} ≤ CD̂c^{−1/2}. So a and k satisfy a linear Volterra inequality with kernel (τ−τ′)^{−1/2} and source D̂τ^{−1/2}. The singular Gronwall lemma gives the bounds. The last bound uses ∫₀^τ(τ′r)^{−1/2}dτ′ ≤ C(τ/w)^{1/2} if c(τ) ≤ w/2, and ≤ C otherwise.
- With 𝓔(τ,v) = ∫_c^vδ²dw + rD̂²: ∫_c^vη² ≤ C𝓔(τ,v). Also, for τ ≤ ½, ∫_c^1abs(η)dw ≤ CD̂(1+abs(log τ))^{3/2}, by Cauchy–Schwarz with weight w.

5.5 *Second variation, unknowns.* X = abs(χ_τ), B = abs(β), F = abs(φ̈). x = (1−w)/ρ. Define
 ‖X‖ = ∬X(r²/ρ)x^{−1/4}, [χ] = ∬abs(χ)(r/ρ)x^{−1/4}, [β] = ∬Bρ^{−1}x^{−1/4}, [φ] = ∬rFρ^{−2}x^{−1/4}, over τ in (0,1), w in (c,1). They are finite for δ in C¹.
- *Time integrals.* For a ray w and τ′ before its arrival, with values r′, ρ′, x′ at τ′:
 (5.3) ∫_{τ′}(r/ρ)x^{−1/4}dτ ≤ C(r′²/ρ′)x′^{−1/4}, ∫_{τ′}ρ^{−1}x^{−1/4}dτ ≤ C(r′/ρ′)x′^{−1/4}.
 First: each factor is at most its value at τ′ and the length is at most Cr′. Second: if r′ < ρ′/2, ρ is comparable to ρ′; otherwise ∫ρ^{−3/4}dτ·(1−w)^{−1/4} ≤ Cx′^{−1/4}.
- *Leading source.* ‖r^{−2}𝓔‖ ≤ CD̂². For the part δ²(w′), use c as time variable: ∫₀^{w′}dy∫_{w′}^1ρ^{−1}x^{−1/4}dw ≤ Cw′. **This is the reason for the gauge of Section 4: with cones labeled by y the corresponding integral is w′log(1/w′).**
- *Inequalities.* From (4.3) to (4.5) and the definition of M:
 - (a) B ≤ ∫₀^τ[CqrX + 2abs(κ_τη) + Cq²r(B+F)]dτ′;
 - (b) rF ≤ C∫_c^wB + Cq∫_c^wr abs(χ) + Cqr∫_w^1abs(χ) + e₁;
 - (c) X ≤ C{r^{−2}𝓔 + e₂ + qr^{−2}∫_c^vr(B+F) + q²r^{−2}∫_c^vr²abs(χ) + q²∫_v^1abs(χ) + q²r∫_v^1X}.
 - The term 2∫_w^vη²λ/r in Λ̈ is bounded by the leading source, because ∫_c^{w′}θ² ≤ Cq²r³. The other terms of Λ̈ are of the listed types with extra factors qr.
- *Operator bounds.* Insert (a), (b), (c) in the functionals and exchange the order of integration. With ∫_{w″}^1x^{−1/4}dw ≤ Cρx″^{3/4} and (5.3):
 (5.4) ‖X‖ ≤ C(S + q[β] + q[φ] + q²[χ] + q²‖X‖), [χ] ≤ C‖X‖, [β] ≤ C(q‖X‖ + q²[β] + q²[φ] + s_β), [φ] ≤ C([β] + q[χ] + s_φ).

5.6 *Sources.* S ≤ CD̂², s_β ≤ CqD̂², s_φ ≤ CqD̂².
- S: Ṁ², Ȧ², ṗ², and products are at most C(r^{−2}𝓔 + ∫_v^1r^{−1}𝓔dw + q²r^{−1}ṙ² + q²k²), by abs(Ṁ) ≤ Cqr^{3/2}𝓔^{1/2} + Cq²r³k. All have norm ≤ CD̂².
- s_β = ∬abs(κ_τη)(r/ρ)x^{−1/4}. The main part of κ_τ is qr^{−1/2}𝓔^{1/2}. For τ ≥ ½ use Cauchy–Schwarz in w. For τ < ½ use 2r^{1/2}𝓔^{1/2}x^{−1/4}abs(η) ≤ gη² + r𝓔x^{−1/2}/g with g = (w/τ)^{1/2}. Then ∫₀^{w′}g dτ ≤ Cw′, and ∫₀^{w′}τ^{1/2}dτ∫w^{1/2}x^{−1/2}dw ≤ Cw′. The averages in η are covered by Hardy's inequality with weight w^{1/2}.
- s_φ: e₁ contains ∫κ abs(α), abs(α_c)∫_c^wκ, abs(ṙ)(abs(α_c)+abs(φ̇)), ṙ_c²abs(h_w), and terms with κ². The critical one is at most CqD̂∫τ^{1/2}abs(δ(c(τ)))dτ ≤ CqD̂², by the last bound of (5.2). The others use ∫_c^1abs(η) from 5.4.

5.7 *Closing.* Case (ii): for q ≤ q₀, (5.4) gives ‖X‖ + [χ] ≤ CD̂² and [β] + [φ] ≤ CqD̂². Every term of Err is then at most Cq²D̂², because ρ^{−2}rB ≤ ρ^{−1}B, ρ^{−2}q²r²abs(χ) ≤ q²(r/ρ)abs(χ), and ρ^{−2}q²(∫_c^1abs(η))² has integral ≤ Cq²D̂².
- Case (i): the constants are not small. Each return to X contains an extra factor r″ρ or better (compare the weights in (c)). So for ρ ≤ ρ₁ small, the loops close. For ρ ≥ ρ₁ divide τ into intervals of length ℓ. Split X into the parts r < ℓ^{1/2} and r ≥ ℓ^{1/2}. The far part feeds χ and β within one interval with a factor Cℓ^{1/2}. The new near part has a factor Cℓ^{1/2}, by ∫_{r<ℓ^{1/2}}dv ≤ Cℓ^{1/2}. (The term q²r∫_v^1X is avoided by using Ä in place of χ_τ.) So the loop closes on each interval after two steps. Earlier intervals enter as sources. There are finitely many intervals. ∎

5.8 **Theorem 2 [PROVED].** There are absolute q₀, C such that for h, h+δ-directions as above with q = V sup abs(h′) ≤ q₀:
 abs(D²K(V;h)[δ,δ] − D²K₂(V)[δ,δ]) ≤ Cq²D²K₂(V)[δ,δ].
 So on the convex set {V sup abs(h′) ≤ q₀}, after reduction of q₀: K(v;·) is convex for every v ≤ V, e^{−K(v;·)} is concave, the arrival time U(V) = 2∫₀^Ve^{−K}dv is concave, and K(v;sh) is nondecreasing in s ≥ 0.
- *Proof.* By scaling V = 1. D²K₂[δ,δ] = 2N². By 5.2 and (5.1), Err = O(q²N²). 𝓢 ≤ Cq²D̂²: ρ^{−3}Ṁ² ≤ Cq²ρ^{−1}(∫_c^1abs(η))² + Cq⁴ρ³k².
- It remains to show 𝓜 = 2(1+O(q²))N². The coefficients are 1 + O(q²), also after the change of variable y = c(τ). So it is enough that ∫ρ^{−2}∫_c^1e²dwdτ ≤ Cq⁴N², where η = (δ − mean of δ on [y,w]) + e.
 - The change of the averaging weight gives e ≤ Cq²⟨abs(δ−m_y)⟩. Hardy's inequality gives the bound Cq⁴∫ρ^{−2}P = Cq⁴N².
 - The terms with κ(h−φ) and ṙ_c in φ̇ are at most Cq²D̂ρ. 
 - The rest is α₁ − ⟨α₁⟩, α₁ = α − δ. It does not change if a constant is subtracted from α₁ on each cone. For τ ≤ ½, α₁ = ∫(κ_τθ + K_τη) = O(q²D̂) + Kδ up to terms bounded in the same way. For τ ≥ ½, write Kδ = K(δ−m_y) + m_yK. The first part is O(q²)abs(δ−m_y). The oscillation of K on the cone is O(q²ρ), and abs(m_y) ≤ Cρ^{−1/2}D̂. For the other terms, abs(∂_w(κ_τθ)) + abs(∂_w(K_τφ̇)) ≤ Cq²(abs(η) + ⟨abs(η)⟩ + D̂), so their oscillation on the cone is at most Cq²ρ^{1/2}D̂. The integral of ρ^{−2}·ρ·ρ over τ is finite.
- Concavity of e^{−K} needs D²K ≥ (DK)². By (5.2), (DK)² ≤ k² ≤ Cq²N². ∎
- q₀ is not computed. It is new against Theorem C of REDSHIFT.md, where s₀ depended on the data.
- **Limit.** All data in this ball disperse. So Theorem 2 does not reach the threshold.

5.9 **Check [NUMERICAL]** (`check.log`, part C). h = q sin(3v)/3, four directions, extrapolated from 301 and 601 rays. For q = 0.5, 1, 2: Err/(q²D̂²) = 0.04 to 0.17 (the scripts use the constant m_I). It does not grow as q → 0. 𝓜/(2N²) − 1 = 0.0123, 0.050, 0.229 for cos(5v), so it scales as q². At q = 0.25 the discretization offset dominates one entry (−0.065).

## 6. Any amplitude: the last rays

6.1 **Theorem 3 [PROVED].** Let h ∈ C¹, all rays up to V regular. Then
 (6.1) c(h)N² − C(h)D̂² ≤ D²K(V;h)[δ,δ] ≤ C(h)N², c(h) > 0.
- *Proof.* 5.2(i) bounds Err. For τ ≥ ½ let η = e^{K(τ,1)}(δ − ⟨δ⟩) + e. The argument in 5.8 with q = O(1) gives ∫ρ^{−2}∫e² ≤ CD̂². The parts of N² and 𝓜 from τ ≤ ½ are at most CD̂², apart from 𝓜 ≥ 0. The weight λ(w)/λ(1) = 1 + O(ρ) changes the average by O(ρ)⟨abs(δ−m_y)⟩, which costs C∫P ≤ CD̂². 𝓢 is between 0 and CD̂². ∎

6.2 **Theorem 4 [PROVED].** Let h be as in 6.1. For δ ∈ C¹ supported in [V−ε,V], δ ≠ 0:
 (6.2) sup over such δ of abs(D²K(V;h)[δ,δ]/D²K₂(V)[δ,δ] − e^{2K(V;h)}) → 0 as ε → 0.
 So there is w₀ < V such that D²K(V;h) is positive definite on perturbations supported in [w₀,V].
- *Proof.* V = 1. D̂² ≤ ‖δ‖², ‖·‖ in L². For y ≤ 1−2ε and w = 1−ε+s, the mean of δ on [y,w] is at most s^{1/2}(s+ε)^{−1}‖δ‖. Since ∫₀^εs(s+ε)^{−2}ds = log 2 − ½ < 0.194, P(y) ≥ 0.31‖δ‖². So N² ≥ 0.31‖δ‖²(1/(2ε) − 1), and
 (6.3) D̂² ≤ CεN².
- By 5.2(i), Err and 𝓢 are O(εN²). The error e of 6.1 also costs O(εN²). For fixed ℓ, the part y < 1−ℓ of N² and 𝓜 is at most Cℓ^{−2}‖δ‖² = O(ℓ^{−2}ε)N².
- For y > 1−ℓ, up to factors 1+O(ℓ): λ = e^{−K(V)}, μ = Λ = 0, p = 1, r = ρ = e^{−K(V)}(1−y), dτ = e^{−K(V)}dy, η = e^{K(V)}(δ − mean). So 𝓜 = 2e^{2K(V)}N²(1+O(ℓ)). Let ε → 0, then ℓ → 0. ∎

6.3 **Corollary [PROVED].** w₀ depends only on the bounds in 5.2(i). These are stable under small C¹ changes. So for each regular h there are w₀ < V and ε₀ > 0 such that K(V;·) is convex on {h + δ : supp δ ⊂ [w₀,V], ‖δ‖_{C¹} ≤ ε₀}. If convexity fails at h in direction δ, then N² ≤ C(h)D̂²: the direction must reach into [0,w₀] with a fixed share of its norm.

6.4 **Check [NUMERICAL]** (`check.log`, part A). Ratio for three shapes of δ, 2401 rays:

| line, target e^{2K} | ε = 0.2 | 0.05 | 0.0125 | 0.003 |
|---|---|---|---|---|
| control 0.9, 2.7073 | 2.84 to 3.90 | 2.734 to 2.926 | 2.713 to 2.752 | 2.7087 to 2.7175 |
| rand3 0.99, 1.5587 | 1.582 to 1.708 | 1.564 to 1.587 | 1.560 to 1.565 | 1.5590 to 1.5603 |

 The approach is from above. 1201 rays give the same values to 0.001.

## 7. Routes and their first failing step

7.1 **Route 1 (propagation along cones).** The gauge of Section 4 removes the clock term. The pointwise statement is false in this gauge (2.3), and true but unproved at fixed labels. The step that fails is the sign of 2θζ in Err (4.4). No invariant cone of Hessians was found.

7.2 **Route 2 (variational form).** It works for null dust: α²/r = sup over ξ of (2ξα − ξ²r), so r is the value of a problem with affine pieces. It fails for the field at the convexity of (bM)^{1/2} (3.5).

7.3 **Route 3 (variables).** The amplitude, not the flux, is the correct variable (3.3). For null dust with labels v = initial radius, s = v − r satisfies s_v = a₀s/(v−s), a₀ = μ/(1−μ) on the first cone. So all Taylor kernels of s in a₀ are nonnegative, and log s is convex in log a₀ (log of the right side over s is convex in (log a₀, log s) and increasing in s) [PROVED]. Check of the log-log convexity: 198 random pairs, 0 violations. This does not give convexity in the amplitude.

7.4 **Route 4 (fourth order).** K₄ = t₁+t₂+t₃+t₄, with t₁ = −∫ρ^{−2}K₂(y,y)P and t₄ the term with 2θ₀θ₁ (REDSHIFT.md (5.2)). Smallest eigenvalue of the Hessian relative to K₂(h)·Hess K₂, ten cosines, 161 points (81 points agree to 2 %) [NUMERICAL]:

| h | t₁ | t₂ | t₃ | t₄ | K₄ |
|---|---|---|---|---|---|
| sin(3v) | −6.97 | 0.67 | −0.39 | 0.74 | **2.31** |
| tanh(12(v−½)) | −16.8 | 1.63 | −0.74 | −4.20 | **2.44** |
| e^{6(v−1)} | −6.24 | 0.45 | −0.47 | 0.46 | **2.09** |
| e^{−(v/0.15)²} | −10.0 | 2.79 | −0.54 | −34.1 | **2.37** |

- So K₄ is convex in these tests, but t₁ is not. Suggested sharp form: Hess K₄ ≥ 2K₂·Hess K₂. The constant 2 cannot be larger, by the fourth-order form of 6.2 [FORMAL]. OPEN. Theorem 2 does not imply convexity of K₄.

7.5 **Route 5 (null dust).** Done for ingoing dust (Theorem 1). With outgoing dust, b decreases and M loses flux, and the step in 3.5 fails.

## 8. What Target A would give, and what it would not give

8.1 **With the extension theorem** (An–Chen–He, arXiv:2610.20469, Theorem B; statement as read in REVIEW_SCAN.md 1.2, proof not checked; the page opened now shows the title and abstract only). Target A would give:
- the component D⁰ of regular dispersing data that contains 0 is an open convex set, symmetric under h → −h (PAIRING.md 7.2);
- each line through 0 leaves D⁰ at most once, and K increases with the amplitude inside D⁰;
- a supporting hyperplane at each boundary point.

8.2 **It would not give weak cosmic censorship.** Convexity is a statement inside D⁰. These points stay open:
- data just outside D⁰ must form a trapped surface;
- naked data must lie only on the boundary of D⁰, or be exceptional in another sense. An open interval of naked data on a line above its end point is compatible with Target A;
- other components of the dispersing set, unless convexity holds in the extended sense with value +∞.

8.3 **The theorems proved here do not give 8.1.** Theorem 2 is far from the boundary of D⁰. Theorem 4 holds near the boundary, but C(h) is not uniform as K → ∞.

8.4 **Test of PROPERTIES.md 7.2 (would the proof also work for a fluid?).** Theorem 1 uses T_uv = 0 and quadratic flux. Section 4 uses T_uv = 0 in K_y and transport of h along light rays. So the arguments do not pass unchanged to p = kρ.

## 9. Next steps

- 9.1 Prove Hess K₄ ≥ 0. This is one quartic form. t₁ must be combined with t₂ and t₄ before any estimate.
- 9.2 Find a joint statement for (b, M) on a cone that is weaker than the hypotheses of 3.5 and still gives r concave.
- 9.3 Compute q₀ in Theorem 2.

## 10. Literature (three searches, two abstract pages opened)

- 10.1 Comparison for scalar and quasimonotone equations is classical (Kamke 1932, Müller 1927, cited in Uhl, Proc. AMS 126 (1998) [abstract]). Convex dependence of solutions of ordinary differential equations on data: Keller-Ressel, Mayerhofer, and Smirnov, [arXiv:0910.2195](https://arxiv.org/abs/0910.2195) [abstract]. The method of 3.2 is therefore standard. The scalar case is proved in full above.
- 10.2 One search found no source for Theorem 1. The sources on trapped surfaces in Vaidya spacetimes, for example [arXiv:gr-qc/0611057](https://arxiv.org/abs/gr-qc/0611057), were seen as search summaries only. No novelty is claimed.
- 10.3 Null dust as a high-frequency limit of vacuum solutions: [arXiv:2402.17530](https://arxiv.org/pdf/2402.17530) and [arXiv:2009.08968](https://arxiv.org/pdf/2009.08968) [search summaries]. I found no version for the spherical scalar field.
- 10.4 Hardy's inequality and the singular Gronwall lemma are used from memory in standard form.

## 11. Not checked

- 11.1 No second reader. Read first: 5.5 to 5.7 (the long estimate, written in condensed form), then (4.5), then 5.7 case (i). Theorem 1 is short and independent of them. Theorems 2, 3, and 4 all depend on 5.2.
- 11.2 The existence of two t-derivatives for C¹ data at the moving center is argued in 4.2 and 4.3, not worked out in every detail.
- 11.3 2.1 uses one grid. 2.2 uses 14 or fewer basis functions and sampled points.
- 11.4 The numerical checks in 5.9 use first-order extrapolation, since the scripts omit seven cones near the ends.

## 12. Files (`convex_proof/`, run inside the folder after `. ./env.sh` with `$PY`)

fullhess.py (2.1), gauge.py (2.2, 2.3, 4.1), mech.py and mech_ref.py (2.2, 3.5), check.py (parts A to D: 6.4, 4.2, 5.9, 3.3), errsign.py (4.4), quartic.py (7.4), with logs. They import `../pairing/` and `../review_scan/` and do not change them.
