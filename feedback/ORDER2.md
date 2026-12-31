# Amplitude ordering at finite amplitude: a reduced response system and a larger class of data (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. One author, no second reader. Scripts and logs: `order2/`.
Labels: PROVED (all steps are here or in a cited section), FORMAL (a step is not justified), NUMERICAL (double precision, not certified), OPEN, REFUTED.

Notation as in ORDER_PROOF.md and IDEAS_ASTRA.md. y = label of the outgoing cone, v = label of the ray, λ = ∂_v r = e^{−K}, ν = −∂_y r, C(y) = e^{−K(y,y)}, M = 2m, μ = M/r, N = 1 − μ, a = μ/N, φ = mean of h on the cone, θ = h − φ = rφ_v/λ, g = exp∫θ²dr/r, ḡ = mean of g. ν = CgN = Cḡ. κ = s∂_sK. 𝓓_h(f) = second-order response of K to an added independent field χ with data f. κ = 2𝓓_h(h) (ORDER_PROOF.md 2.3). θ_χ is formed from χ as θ from φ.
K₂(f) = the weak-field form. "Arrival" = the label (V,V).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **T1, T2, T3, and T4 for all data are not proved.** No counterexample was found. | OPEN |
| 1.2 | IDEAS_ASTRA.md 2.1 to 2.6: all identities are correct, except one sign in (2.10) (Section 2). | CORRECT AFTER REPAIR |
| 1.3 | **Reduced system.** The response is governed by two functions (I,b) only. The clock and the change of radius are eliminated exactly (Section 3). | PROVED, checked |
| 1.4 | **Theorem A.** If V·sup abs(h′) ≤ 0.85, then 𝓓_h(f) ≥ 0.1·∫∫θ_χ²/(V−y)² dv dy at arrival, for **every** added field f. So T1 holds, and K(V;sh) is strictly increasing for 0 ≤ s ≤ 1 (Section 5). Earlier constant: 0.374, for T1 only. | PROVED. The constants are upper sums, evaluated in double precision with a large margin |
| 1.5 | At second order in h, the response to a point source is an explicit quadratic form in h (Section 4). It is ≥ 0 for sources with ρ ≤ 0.85V, and has one negative direction for ρ ≥ 0.9V. | formula PROVED; signs NUMERICAL |
| 1.6 | **Positivity of the response to every point source is false at finite amplitude**, also after removal of the clock. The response is −235 times its flat value on one smooth datum at 0.999 of its threshold. On the same datum (F) holds with a factor above 11. So a proof for all data must use that θ_χ comes from a wave (6.1). | REFUTED numerically, three grids |
| 1.7 | **New sufficient inequality (G): κ ≥ D𝒢[ζ]ζ**, where e^{𝒢(ζ)} is the exponential mean on the ingoing ray. (G) implies κ ≥ 2K, and so T1 (Section 7). | implication PROVED; (G) NUMERICAL |
| 1.8 | The response is comparable with the solution of the positive gravitational system in which the scalar feedback is suppressed. Ratio between 0.81 and 3.2 in all tests (6.3). | NUMERICAL |
| 1.9 | For nondecreasing data that vanish on [0,V₁], and cones y ≤ V₁, the second-order response to every point source is at least its direct part (4.5). | PROVED |

1.10 **Plain meaning.** Theorem A says: for data with slope up to 0.85 on the unit interval, any added massless field makes the last ray more blueshifted. In energy this is about five times the earlier range. For h = qv the first singular case is q = 2.98. So the range is still far from the threshold. For strong data, the sign cannot be read from single points of the spacetime. It needs the wave equation of the added field.

## 2. Referee report on IDEAS_ASTRA.md 2.1 to 2.6

I rederived each line. All variations are taken at fixed labels (y,v). δ is the coefficient of ε².

| item | verdict | remark |
|---|---|---|
| Background equations in 2.1 | CORRECT | K_y = aν/r, M_y = −νNζ², a_y = (1+a)(ν/r)(a−ζ²), ζ = −rφ_y/ν |
| (2.1) I_y = ν/(Nr²)·(δM/N + ζ²S) | CORRECT | The terms aν S/r² cancel. The terms with a² cancel by μ/N² = a/N |
| (2.2) S = ν∫(λ/ν)I | CORRECT | From ν_v = λK_y = λνa/r |
| I = variation of K at fixed radius on the ray; I = H at arrival | CORRECT | 7.1. a = O(r²) and S = O(r) |
| (2.3) D and b_y | CORRECT | δφ = ⟨b⟩ + ⟨θS/r⟩, by one integration by parts |
| (2.4) δM/N | CORRECT | (δM)_v + (λθ²/r)δM = Nλ[θ_χ² + θ²I + 2θD]. The integrating factor is g |
| Table in 2.2 | CORRECT | |
| 2.2.1: the system without D has a nonnegative propagator | CORRECT | All coefficients are ≥ 0. Numerical use in 6.3 |
| 2.2.1: proposed bound on 𝒢ℬ𝒢 | not a theorem; supported | 6.3 |
| 2.3: (2.5) to (2.8) | CORRECT | proved independently in W4_PROOF.md |
| 2.4: (2.9) | not checked | superseded by Theorem C of W4_PROOF.md |
| 2.5: (2.10) | **CORRECT AFTER REPAIR** | r χ_y = **+**Z. Proof: (rχ_y)_v = rχ_yv + λχ_y = νχ_v = νw/r. Flat test: χ = (v+y)/2 gives rχ_y = r/2 = Z. The second part w_y = −λZ/r is correct |
| 2.5: (2.11) | CORRECT | It contains only products wZ from w_y, so the sign error does not enter |
| 2.5: storage function with kernel B | open proposal | ω_h ≥ 0 is far from true (6.1) |
| 2.6: current, flux, reversal | CORRECT | T_{S(h)}T_h = 1 needs radii as labels on both edges |
| 2.6: "the background displacement is a boundary term" | conjecture, not checked | |

**Numerical check** (`chk.py`). The system was integrated in the reduced form of Section 3, which uses (2.1) to (2.4). 2I at arrival is compared with the exact amplitude derivative of the reference code (`refcode/ref.py`, series arithmetic). Six data, 0.3, 0.8, and 0.95 of threshold, four rays. The relative differences fall by about 3 to 4 per refinement in nearly all cases. At 801 rays they are at most 1.4e−3. For f = cos 3v the values agree with `order_proof/two.py`.

## 3. The reduced system

3.1 **Definitions.** Ẑ(y,w) = rφ_y = ∫_y^wνφ_v dx (by 2., with φ in place of χ), so ζ = −Ẑ/ν and φ_y = Ẑ/r. Put b = δh − Hθ, H = δK, S = −δr, I = H − aS/r, and ⟨F⟩ = r^{−1}∫_y^wFλ. The last ray of an integral is denoted by v, and Ẑ_v = Ẑ(y,v).

3.2 **Theorem 1 [PROVED].** For a regular background and every added field,

 (3.1) I_y(y,v) = (1/(Nr²)){ ∫_y^vνλθ_χ²dw + ∫_y^vλI[νθ² + Ẑ(2Ẑ_v−Ẑ)/ν]dw + 2∫_y^vλb[νθ + Ẑ − Ẑ_v]dw },
 (3.2) b_y = Iφ_y + K_y(b − ⟨b⟩) + (K_y/r)∫_y^wλI(Ẑ/ν)dx,

with I = b = 0 at y = 0. At arrival I = H. So 𝓓_h(f) = I(V,V). The functions S, H, and D do not occur.

*Proof.*
- Put σ = S/ν. By (2.2) of the source document, σ_w = λI/ν and σ = 0 at the center.
- *The b equation.* b_y = K_yD + Hφ_y with D = b − ⟨b⟩ − Q/r, Q = ∫φ_wS dx = ∫Ẑ_xσ dx. Also H = I + aS/r, and (aS/r)φ_y = (K_y/ν)Sφ_y = (K_y/r)σẐ. So the terms with σ are (K_y/r)[Ẑσ − ∫Ẑ_xσ] = (K_y/r)∫Ẑσ_x. This is (3.2).
- *The I equation.* By (2.1) and (2.4), Nr²I_y = ∫νλ[θ_χ² + θ²I + 2θD] + νζ²S. The last factor is Ẑ_v²σ(v).
- *Terms with σ.* νλθ/r = Ẑ_x. So −2∫νλθQ/r = −2∫Ẑ_xQ. Here Q = Ẑσ − ∫_y^xẐσ′, and ∫Ẑ_xẐσ = ½Ẑ_v²σ(v) − ½∫Ẑ²σ′. Hence −2∫Ẑ_xQ + Ẑ_v²σ(v) = ∫Ẑ²σ′ + 2∫Ẑ_x∫_y^xẐσ′ = ∫σ′[Ẑ² + 2Ẑ(Ẑ_v−Ẑ)] = ∫(λI/ν)Ẑ(2Ẑ_v−Ẑ).
- *Terms with b.* 2∫νλθ(b−⟨b⟩) = 2∫νλθb − 2∫Ẑ_x(∫_y^xλb) = 2∫νλθb − 2∫λb(Ẑ_v−Ẑ). ∎

3.3 **Meaning.** The clock cancellation of IDEAS_ASTRA.md is complete only here: S is of size 1/(distance) for a source near the center, and it cancels in both equations. The remaining unknown I is the variation of K at fixed radius on the ray. b is the scalar feedback.

3.4 **Perfect square [PROVED, algebra].** Put c = IẐ/ν − b. Then the last two terms of (3.1) are
 (3.3) ∫λ(I/ν)(νθ+Ẑ)² + 2∫λc(Ẑ_v − Ẑ − νθ).
- c satisfies c_y = I_yẐ/ν − Iω + K_y(c − ⟨c⟩), ω = φ_y + K_yẐ/ν − (Ẑ/ν)_y. The terms with ⟨I⟩ cancel.
- With β = Ẑ/ν: ω_v = −(λa/r)ω + (λν/r²)(θ+β)[(1+a)β(θ−β) + a]. Checked with `algebra.py`.
- So on a cone with θ ≥ 0, Ẑ ≥ 0, and I ≥ 0, the condition **0 ≤ b ≤ IẐ/ν** gives I_y ≥ 0. (Use (3.3) where Ẑ_v−Ẑ−νθ ≥ 0, and (3.1) elsewhere.) PROVED.
- *First failing step.* This condition is not preserved: c_y contains −Iω − K_y⟨c⟩, and ω changes sign already for a step in h.

3.5 **Where T_uv = 0 and zero mass are used.** K_y = aν/r (T_uv = 0) gives (2.1), ν = CgN, and σ_w = λI/ν. The massless wave equation gives Ẑ_x = νφ_x. With mass m, K_y = C(g−ḡ)/r − Cg m²rφ² (REVIEW_FOUR.md 5.5.1). The added field then contributes −Cg m²rχ² to the source of K_y. So the source in (3.1) is no longer nonnegative. **This is the exact place where Theorem A fails with mass**, already at zero background. Section 7 uses the same two facts.

## 4. Second order in the background

4.1 **Point source.** Let e be a unit source of θ_χ² at (t,ρ). The solution of (3.1), (3.2) with this source has the direct part J(v) = 1_{v>ρ}·νλ(t,ρ)/(N r²)(t,v) for y > t. The response to a general f is the superposition with weight θ_χ²(t,ρ). (The coefficients of (3.1) and (3.2) are bounded on a regular triangle, since the brackets are O(r²) for I and O(r) for b. So the solution is unique, and I_y is bounded after the jump.)

4.2 **Event form.** Write I(y,w) = ∫dI(t,w) as an integral over t of its increments. The jump J and the later rate are both increments. At lowest order in h, ν = 1, φ_y dy integrates to φ(y,w) − φ(t,w), and the b equation is b_y = Iφ_y. So each increment dI(t,w) contributes to (3.1) on the later cone y the factor

 (4.1) 𝒬 = θ² + z(2z_v−z) + 2(φ_w−m)(θ+z−z_v), z = φ_w − h(y), z_v = φ_v − h(y),

where φ_w = φ(y,w), φ_v = φ(y,v), m = φ(t,w) = mean of h on [t,w].

4.3 **Identity [PROVED, algebra; `algebra.py`].**

 (4.2) **𝒬 = (h(w)−m)² + (h(y)−φ_v)² − (m−φ_v)² = (h(w)−h(y))² + 2(h(y)−m)(h(w)−φ_v).**

4.4 **Theorem 2 [PROVED].** For a source at (0,ρ) and target V = 1, I(1,1)/J(1) = 1 + Q_ρ(h) + O(h⁴), with

 (4.3) Q_ρ(h) = ∫₀¹(1−y)^{−2}∫_{max(y,ρ)}^1w^{−2}𝒬 dw dy (t = 0).

- *Proof.* Insert dI = J δ(t) in (3.1). J(w)/J(1) = 1/w² at lowest order. ∎
- Check (`qchk.py`): amplitude 0.02, nine cases, agreement to all five digits printed for h = v and v − v³, and to 0.2 % for sin 7v. Example: ρ = 0.5, h = v: 0.16180 and 0.16180.
- *Sign of Q_ρ* (`qform.py`, `q95.py`) [NUMERICAL]. The smallest eigenvalue is ≥ 0 for ρ ≤ 0.85 and tends to 0 under refinement (rapid oscillation). For ρ ≥ 0.9 there is one negative eigenvalue: −0.065 at ρ = 0.95 and −0.160 at ρ = 0.98, relative to ∫x(1−x)h′².

4.5 **Theorem 3 [PROVED].** Let h be nondecreasing with h = 0 on [0,V₁]. For all cones y ≤ V₁, 𝒬 ≥ 0 for every t ≤ y < w ≤ v.
- *Proof.* h(y) = 0. Also 0 ≤ m ≤ φ_v, since m and φ_v are means of a nondecreasing function on [t,w] and [y,v], with t ≤ y and w ≤ v. So 𝒬 = (h(w)−m)² + m(2φ_v−m) ≥ 0. ∎
- This is a second-order statement. At finite amplitude I tested it (`annul.py`, three V₁, ramps and smooth steps, up to the last amplitude before a singular cone): I ≥ J at all labels y ≤ V₁. NUMERICAL. For pulses that decrease again it is false near the first trapped sphere (I/J = −158 at K = 23, V₁ = 0.8, one grid only).

## 5. Theorem A

5.1 **Statement [PROVED; the numbers D₀ to 𝒯 below are upper sums evaluated by computer].** Let h ∈ C¹([0,V]) and q = V·sup abs(h′) ≤ 0.85. Then the solution is regular up to the arrival of the ray V. For every added massless field with data f ∈ C¹,

 (5.1) 𝓓_h(f) ≥ 0.1·∫₀^V∫_y^V θ_χ(y,v)²(V−y)^{−2}dv dy.

Hence κ(V) ≥ 0.2∫∫θ²(V−y)^{−2}, and K(V;sh) is strictly increasing on 0 ≤ s ≤ 1 if h is not constant. For q ≤ 0.8 the constants 0.1 and 0.2 can be replaced by 0.29 and 0.58.

**Corollary [PROVED].** Let q = V·sup(abs(h′)²+abs(f′)²)^{1/2} ≤ 0.85. Then K(V;h,f) ≥ K(V;h) for the two independent fields. *Proof.* K depends only on the covariance. So d/dτ K(h,√τf) is the response to a third independent field with data f, on the background (h,√τf). All steps below hold for vector-valued h with inner products and the Euclidean norm. For 5.2 see the last line there. ∎

The plan: bound the background (5.2, 5.3). Treat one point source. Bound the variation of I in y by a Volterra inequality (5.4 to 5.7). Then the negative part of the response is smaller than the direct part.

5.2 **Slope.** Scale V = 1. Let p = ∂_rh on a cone, P(y) = max abs(p), r₁(y) = r(y,1).
- h_y = K_yθ, λ_y = −λK_y, θ_r = p − θ/r, and K_y = Cr^{−2}∫₀^rgθ²dr give
 (5.2) p_y = 2K_yp − 3K_yθ/r + Cgθ³/r².
- θ = r^{−1}∫₀^rρp dρ, so abs(θ) ≤ Pr/2. Also ∫₀^rθ² ≤ P²r³/12, so K_y ≤ CgP²r/12.
- Consider a point with p = P (the case p = −P is the same with h → −h). Put θ = ηPr/2, abs(η) ≤ 1.
 - If η ≥ 0: the right side is K_yP(2 − 3η/2) + CgP³rη³/8 ≤ CgP³r[1/6 − η/8 + η³/8] ≤ CgP³r/6.
 - If η = −z < 0: it is K_yP(2 + 3z/2) − CgP³rz³/8 ≤ CgP³r[1/6 + z/8 − z³/8] ≤ σCgP³r, σ = 1/6 + 1/(12√3) = 0.21478 (maximum at z = 1/√3).
- So the upper derivative of P is at most σCgP³r₁. Since dr₁/dy = −Cḡ ≤ −C, use r₁ = ρ as time. X = P²ρ² satisfies dX/d(−ρ) ≤ (2X/ρ)(σe^{X/8}X − 1), because g ≤ e^{P²ρ²/8}. For X ≤ q² ≤ 0.7225 the bracket is negative. So **P²r₁² ≤ q²** on all cones, and g ≤ ĝ := e^{q²/8}. Then (1/P²)′ ≥ −2σĝρ gives
 (5.3) P(y)² ≤ 𝒫(r₁(y)), 𝒫(ρ) = 1/(A + Bρ²), B = σĝ, A = q^{−2} − σĝ > B.
- 𝒫 decreases in ρ, and ρ²𝒫(ρ) and ρ𝒫(ρ) increase on [0,1]. P̂² := 𝒫(0).
- *Existence.* The slope stays bounded and λ ≥ e^{−k₀} by 5.3. So the local theorem (ANALYTIC.md Theorem 1) continues the solution to arrival.
- *Vector case.* Let e be the unit vector of p at the maximum, and θ·e = ηPr/2. The last term is Cg abs(θ)²(θ·e)/r². For η ≥ 0 it is at most CgP³rη/8, and 1/6 − η/8 + η/8 = 1/6. For η = −z, abs(θ) ≥ zPr/2 gives the same bound as before.

5.3 **Geometry.** All r are ≤ 1.
- μ = r^{−1}∫₀^r(1−g(ρ)/g(r))dρ ≤ r^{−1}∫₀^r(log g(r) − log g(ρ))dρ = r^{−1}∫₀^rθ² ≤ P²r²/12. So N ≥ 1 − P²r²/12 ≥ N̲ := 1 − q²/12, and a ≤ P²r²/(12N̲).
- K(y,w) = ∫a dr/r along the ray w, from r(y,w) to w. By (5.3) and monotonicity a/r ≤ r𝒫(r)/(12N̲). So K ≤ k₀ := (12N̲)^{−1}∫₀¹r𝒫dr. Hence r(y,w) ≥ e^{−k₀}(w−y).
- More precisely K(y,w) ≤ k(y) := (12N̲)^{−1}∫_{e^{−k₀}(1−y)}^1r𝒫dr. *Proof.* r𝒫(r) increases. So the integral over [r(y,w),w] is at most the one over [r(y,w)+1−w,1], and r(y,w)+1−w ≥ e^{−k₀}(1−y). k is nondecreasing.
- Differences of radii on cone y satisfy e^{−k(y)}(w′−w) ≤ r(y,w′) − r(y,w) ≤ w′−w. At y = 0 radii are labels.
- ν = Cn with n = ḡ, 1 ≤ n ≤ 1+ε, and n is nondecreasing in w. ε = E·P²r²/24 with E = (e^{q²/8}−1)/(q²/8), because e^x − 1 ≤ Ex for 0 ≤ x ≤ q²/8. ε₀ := E q²/24.
- K_y ≤ c_KP²r, c_K = ĝ/12. On a cone abs(dφ) ≤ (P/2)dr. So abs(Ẑ)/ν ≤ Pr/2 and abs(φ_y) = abs(Ẑ)/r ≤ Pν/2.

5.4 **One source.** By 4.1 it is enough to bound the response W to a unit source at (t₀,ρ) from below by a multiple of its direct part.
- *Reduction to t₀ = 0 and target 1.* Restart the solution at the cone t₀, with the radius on this cone as the new label. The new data have slope P(t₀) and interval length r₁(t₀), and P(t₀)r₁(t₀) ≤ q. I does not change, since I is a variation at fixed radius on a fixed ray, and the source does not change the restarted cone. A smaller target ray v is the same problem with q replaced by a smaller number. All constants below increase with q. So let t₀ = 0, and scale the target ray to 1.
- Then J(w)/J(1) ≤ 1/(N₀(w)w²) with N₀(w) = 1 − q²w²/12, for w > ρ, and J = 0 for w < ρ.
- Write I = J + R. For x ∈ [0,1] let T(x) be the supremum over all rays v ∈ (ρ,1] of (total variation of R(·,v) on [0,xv])/J(v). T is finite, because R_y is bounded (4.1).
- Then abs(I(y,w)) ≤ G·J(w), G = 1 + T(1).

5.5 **Splitting of b.** b = b₀ + b₁, b₀(y,w) = ∫dI(t,w)[φ(y,w) − φ(t,w)] over the increments t ≤ y. It satisfies ∂_yb₀ = Iφ_y, b₀ = 0 at the start. By (3.2)
 (5.4) ∂_yb₁ = K_y(b−⟨b⟩) + (K_y/r)∫λI(Ẑ/ν).
- abs(φ(y,w)−φ(t,w)) ≤ (P/2)∫_t^yν ≤ (P/2)(1+ε₀)y. So, in units of J(1), abs(b₀) ≤ (G/N̲)(P/2)(1+ε₀)y/w².
- The terms of (5.4) without b₁, with u = y/w and r ≤ w−y:
 K_yabs(b₀) ≤ c_KP²(G/N̲)(P/2)(1+ε₀)(1−u)u,
 (K_y/r)∫λabs(b₀) ≤ c_KP²(G/N̲)(P/2)(1+ε₀)(1−u), because ∫_y^wdx/x² = 1/y − 1/w,
 (K_y/r)∫λabs(I)abs(Ẑ)/ν ≤ c_KP²(G/N̲)(P/2)(log(1/u) − 1 + u), because ∫_y^w(x−y)dx/x² = log(w/y) − 1 + y/w.
- Let β₁ = sup abs(b₁)/w. The terms with b₁ are at most c_KP²β₁[(w−y)w + (w²−y²)/2], and the integral over 0 < y < w is (5/6)c_KP̂²β₁w³ ≤ c_KP̂²β₁w.
- Integrate with dy = w du. With Φ(u) = (1+ε₀)(u−u³/3) − u log u + u²/2 and c_b = c_KP̂³/(2N̲): β₁ ≤ c_bGΦ(1) + c_KP̂²β₁, and then
 (5.5) abs(b₁(y,w)) ≤ c_bG w[Φ(y/w) + c_KP̂²Φ(1)/(1−c_KP̂²)].

5.6 **The factor of one increment.** By (3.1) and 5.5, for y > 0

 (5.6) R_y(y,1) = (1/(Nr²)){ C∫λdw∫dI(t,w)𝒬_ex + 2∫λb₁[νθ + Ẑ − Ẑ_v]dw },

with C𝒬_ex = νθ² + Ẑ(2Ẑ_v−Ẑ)/ν + 2[φ(y,w)−φ(t,w)][νθ+Ẑ−Ẑ_v]. For n ≡ 1, 𝒬_ex equals (4.2) with h(w) → h(y,w), h(y) → h(y,y), m → φ(t,w), φ_v → φ(y,1). This identity is pure algebra on one cone.
- *Deviation.* Let ρ_w = r(y,w), r = r(y,1).
 - (n−1)θ² ≤ εP²ρ_w²/4.
 - The products in Ẑ(2Ẑ_v−Ẑ)/(Cν) have weights n_xn_{x′}/n_w with x ≤ w. These lie in [1/(1+ε),1+ε]. Since 2Ẑ_v−Ẑ = Ẑ + 2(Ẑ_v−Ẑ), the change is at most ε(P²/4)ρ_w(2r−ρ_w).
 - The third term changes by at most 2·(P/2)(1+ε₀)y·ε(P/2)r.
 - The sum is at most ε(P²/2)r[ρ_w + (1+ε₀)y] ≤ dev := (1+ε₀)ε(P²/2)(1−y)w.
- *The three differences.* Let d = w−y.
 - abs(h(y,w)−h(y,y)) ≤ Pd.
 - abs(h(y,w)−φ(y,1)) ≤ P[ρ_w²+(r−ρ_w)²]/(2r) ≤ Pe^{k(y)}β, β = [d²+(1−w)²]/(2(1−y)). (For a function with slope at most P, the distance from its value at ρ_w to its mean on [0,r] is at most P times the mean distance.)
 - h(y,y) − φ(t,w) = [h(t,y) − φ(t,w)] + ∫_t^yK_yθ along the ray y. The integral is at most e₁ := ∫₀^y(P²r²/(12N̲))(Pr/2)dr/r = P³y³/(72N̲). The bracket is at most P(t) times the mean distance on the cone t.
 - For t = 0 this gives x₀ := qα + e₁, α = [y²+d²]/(2w).
 - For 0 ≤ t ≤ y it is at most P(y)e^{k(y)}[(y−t)²+d²]/(2(w−t)). This is convex in t. So it is at most the larger of the values at t = 0 and t = y: x₁ := P e^{k(y)}max(α,d/2) + e₁.
- So for the jump J (t = 0): −𝒬_ex ≤ 2x₀Pe^kβ + dev, and abs(𝒬_ex) ≤ 2x₀Pe^kβ + P²d² + dev. For the increments of R: abs(𝒬_ex) ≤ 2x₁Pe^kβ + P²d² + dev.
- *Last term of (5.6).* abs(νθ+Ẑ−Ẑ_v) ≤ C(1+ε)(P/2)r, since abs(θ) ≤ Pρ_w/2 and abs(Ẑ_v−Ẑ) ≤ C(1+ε)(P/2)(r−ρ_w).
- *Prefactor.* C ≤ 1, λ ≤ 1, 1/(Nr²) ≤ e^{2k(y)}/[(1−P²r²/12)(1−y)²].

5.7 **The Volterra inequality.** Let π(y) = e^{2k}/[(1−P²r²/12)(1−y)²] and j(w) = 1/(N₀(w)w²). All integrands are ≥ 0, so ρ → 0 is the worst case. Put
 A₀(x) = ∫₀^xπ∫_y^1j(2x₀Pe^kβ + P²d² + dev), 𝒦₁(y,w) = πj(2x₁Pe^kβ + P²d² + dev),
 𝓑(x) = ∫₀^xπ∫_y^1c_bw[Φ(y/w)+…]P(1+ε)(1−y), D₀ = ∫₀¹π∫_y^1j(2x₀Pe^kβ + dev).
The total variation of R(·,w) on [0,y] is at most J(w)T(y/w), by the definition of T. So
 (5.7) T(x) ≤ A₀(x) + (1+T(1))𝓑(x) + ∫₀^x∫_y^1𝒦₁(y,w)T(y/w)dw dy,
 (5.8) I(1,1)/J(1) ≥ 1 − D₀ − (1+T(1))𝓑(1) − ∫₀¹∫_y^1𝒦₁T(y/w)dw dy.
- *Comparison.* Let 𝒯 be bounded, nondecreasing, and 𝒯 ≥ δ₀ + A₀ + (1+𝒯(1))𝓑 + ∫∫𝒦₁𝒯 with δ₀ > 0. Then T ≤ 𝒯. Proof: let ϑ = sup T/𝒯 < ∞ and suppose ϑ > 1. The right side of (5.7) is at most A₀ + 𝓑 + ϑ[𝒯(1)𝓑 + ∫∫𝒦₁𝒯] ≤ A₀ + 𝓑 + ϑ[𝒯 − δ₀ − A₀ − 𝓑] ≤ ϑ𝒯 − ϑδ₀. So T/𝒯 ≤ ϑ(1 − δ₀/sup𝒯), a contradiction. ∎

5.8 **Numbers** (`cert.py`). With w = y + (1−y)s all factors (1−y)^{−1} cancel. The integrands are products of functions that are monotone or convex on each cell. The program takes the largest value of each factor on each cell. The integrable singularity 1/w at the corner is integrated exactly. 𝒯 is a step function, and the program verifies the inequality of 5.7 for it (δ₀ = 0.001). The sums use double precision, not interval arithmetic. The rounding error is many orders of magnitude below the margins.

| q | cells | k₀ | D₀ | 𝓑(1) | 𝒯(1) | lower bound in (5.8) |
|---|---|---|---|---|---|---|
| 0.5 | 1500² | 0.0109 | 0.108 | 0.0024 | 0.216 | 0.861 |
| 0.8 | 1500² | 0.0305 | 0.311 | 0.0229 | 0.882 | **0.337** |
| 0.85 | 1500² | 0.0351 | 0.361 | 0.0320 | 1.143 | **0.111** |
| 0.85 | 4000² | 0.0351 | 0.360 | 0.0320 | 1.134 | 0.119 |

5.9 **Conclusion.** The response to a unit source at (y,v) is at least 0.119·J, and J = νλ(y,v)/(Nr²)(y,V) ≥ e^{−2k₀}(V−y)^{−2}. Here ν ≥ C ≥ e^{−k₀}, λ ≥ e^{−k₀}, and r ≤ V−y. With e^{−2k₀} ≥ 0.932 the constant is 0.110 ≥ 0.1. For q ≤ 0.8: 0.337·0.940 = 0.317 ≥ 0.29. Superposition gives (5.1). For f = h, κ = 2𝓓_h(h). The hypothesis holds for sh with s ≤ 1. θ is not zero near y = 0 if h is not constant on [0,V]. ∎

5.10 **Checks [NUMERICAL].**
- `slope.py`: 40 random data with q = 0.85. Largest value of P²/𝒫 is 0.9997. Largest K is 0.032, bound 0.0351.
- `point.py`: six profiles, slopes 0.4 to 2.6, 121 rays. The smallest response divided by 1/(V−t)² is 0.995. (At 61 rays, sources one cell from the center give 0.833. This is a grid error, since at 121 rays, two cells, the same sources give 1.000.) So for these data the true loss is much smaller than the bound.

5.11 **What limits the constant.** The estimate takes the worst slope independently for each pair of labels. By 4.4 (numerically) the true second-order loss is zero for ρ ≤ 0.85. A proof of Q_ρ ≥ 0 there would remove most of D₀. The iteration terms would then still stop the method near q ≈ 1.

## 6. Strong data: what fails and what holds

6.1 **Positivity for all point sources is false [REFUTED numerically]** (`adv.py`). Background = the minimizer of Q_ρ for ρ = 0.95 or 0.98, scaled. Source at (0,ρ), target V = 1, response divided by the flat response:

| ρ | s/s* | K(1,1) | 101 rays | 201 | 401 |
|---|---|---|---|---|---|
| 0.95 | 0.6 | 0.17 | 1.221 | 1.221 | 1.221 |
| 0.95 | 0.9 | 0.69 | 0.493 | 0.491 | 0.490 |
| 0.95 | 0.99 | 1.83 | −21.1 | −20.9 | −20.9 |
| 0.95 | 0.999 | 3.08 | −249 | −238 | −235 |
| 0.98 | 0.9 | 0.78 | −0.042 | −0.117 | −0.097 |

- ORDER_PROOF.md 2.5 found −0.02 at sources next to the center, on 81 rays. Here the sources are next to the last rays, and the effect is not small.
- *Consequence.* No proof for all data can write 𝓓_h(f) as ∬wθ_χ² and use w ≥ 0. The identity (2.11) can still exchange weights between w² and Z² = (rχ_y)². So 6.1 does not exclude a diagonal storage function (condition (5.4) of ORDER_PROOF.md) or one with a kernel B. Both are OPEN.
- *(F) on the same data* (`advF.py`): smallest eigenvalue of 𝓓_h relative to e^KK₂ on eight hat functions clustered at the last ray: 1.18, 1.86, 4.45, 11.8 at 0.6, 0.9, 0.99, 0.999 (ρ = 0.95; 401 rays). So the wave equation of χ restores the sign with a large margin.

6.2 **Parts of the response** (`parts.py`, eight data, 0.5 to 0.999 of threshold, f = h and random f, all rays).
- Response divided by its source part: ≥ 1.000 in all cases. Source plus I-term: ≥ 1.000. The b-term is the only part that is negative: at least −0.063 of the source part.
- So b is the only offending term at arrival in these tests, and it is small when it is negative. It is large and positive on the critical ray.

6.3 **Comparison with the gravitational system** (`ray.py`). Let I_G solve the system with D = 0. I_G ≥ 0 is PROVED (all coefficients ≥ 0). Ratio I/I_G at arrival, eight data, 0.3 to 0.999, 19 rays: f = h between 0.88 and 3.13; random f between 0.81 and 2.29. NUMERICAL.
- So **I ≥ cI_G with a fixed c > 0** is a possible form of a theorem for all data. I have no proof. An absolute estimate of the b-term cannot give it: 5.8 already needs q < 0.9.
- For point sources it is false by 6.1.

6.4 **The energy route.** At arrival 7.1 gives 𝓓_h(f) as a positive weight applied to the outgoing flux of χ on the last ray, plus a cross term. The flux of χ through each cone is nonnegative. The cross term is the change of the profile φ(r) on the ray. It is linear in I and b on the whole triangle, so it is not a perfect derivative. **This is the first failing step**: conservation of the flux of χ gives no information on the cross term.

## 7. The exponential mean on the ray

7.1 **Theorem 4 [PROVED].** Fix the ray V. Let δ_r be the variation at fixed radius on this ray, and 𝒢(r) = exp∫₀^rζ²dr′/r′. Then for y ≤ V, with r_e = r(y,V),

 (7.1) δK(y,V) = aS/r_e + I(y,V), I(y,V) = ∫_{r_e}^V(δ_rM)/(N²r²)dr,
 (7.2) (𝒢δ_rM)_r = 𝒢N δ_r(ζ²), δ_r(ζ²) = ζ_χ² + 2ζδ_rζ.

- *Proof.* K(y,V) = ∫_{r_e}^Va dr/r on the ray. The end point moves by −S. This gives aS/r_e. At fixed r, δ_ra = δ_rM/(rN²). The equation M_r = Nζ² gives (δ_rM)_r = −(ζ²/r)δ_rM + Nδ_r(ζ²). ∎
- *This answers AUDIT_ASTRA.md 5.2.* Differentiation of L = e^K at fixed labels gives sL_s = 2L(aS/r_e + I) with f = h. The end point motion is exactly the term that I removes. It is not a source of the negative contributions.
- *Signs.* Integrate (7.2) from the initial cone: 𝒢δ_rM = [𝒢δ_rM](V) − ∫_r^V𝒢Nδ_r(ζ²). The initial value is ≥ 0, and the outgoing flux ζ_χ² enters with a **negative** sign. At arrival integrate from the center, where δ_rM = 0:
 (7.3) **𝓓_h(f) = ∫₀^V(N²r²𝒢)^{−1}∫₀^r𝒢N[ζ_χ² + 2ζδ_rζ]dr′dr.**
 Now ζ_χ² enters with a positive sign. Only the cross term has no sign.

7.2 **The inequality (G).** Let 𝒢(ζ) also denote the functional log(V^{−1}∫₀^Ve^{A}dr), A = ∫₀^rζ²dr′/r′. So K(V) = 𝒢(ζ) (CONVEX_PROOF_2.md 6.1). For f = h, ζ_χ = ζ, and (7.3) says
 κ = D𝒢(ζ)[ζ] + 2X, X = the cross term.
 **(G): X ≥ 0, that is κ ≥ D𝒢(ζ)[ζ].** Meaning: when the amplitude grows, the ray data move outward at least as fast as by scaling, measured by the derivative of 𝒢.

7.3 **Theorem 5 [PROVED].** (G) on a segment implies κ ≥ 2K there. So K(V;sh)/s² is nondecreasing, and T1 holds.
- *Proof.* D𝒢(ζ)[ζ] = 2∫Ae^A/∫e^A. The function ℓ(t) = log(V^{−1}∫e^{tA}) is convex with ℓ(0) = 0. So ℓ′(1) ≥ ℓ(1), which is ∫Ae^A/∫e^A ≥ K. ∎

7.4 **Tests of (G) [NUMERICAL].**
- `ray.py`: eight data, 0.3 to 0.999, 19 rays, 801 rays grid: κ/D𝒢[ζ] ≥ 1.000. Largest value 146.
- `ray2.py` (reference code, 801 and 1601 rays, all rays with K > 1e−4): 21 lines (pulses, shells, second and third echoing solutions, stored minimizers of (E)), four amplitudes 0.3 to 0.999, 84 runs at both grids. No value below 1. Smallest value 1.00008, at K = 1e−4. At the minimizing rays (ratio − 1)/K ≥ 0.77. The identity K = 𝒢(ζ) holds on these grids with an error of at most 0.015.
- *Fourth order* (`a4.py`). κ − D𝒢[ζ] = 2s⁴⟨A₄⟩ + O(s⁶), with ⟨A₄⟩ of AUDIT_ASTRA.md 5.1. Minimization over 10 coefficients, four bases, three starts, evaluated at 1600 points: ⟨A₄⟩/K₂² ≥ 0.979, 1.035, 1.008, 0.964. The second value was −1.2 on 200 points. So coarse grids must not be used here. The margin is larger than the one of W₄ (0.399 in W4_PROOF.md 6.1).
- **⟨A₄⟩ ≥ 0 is not proved.** W4_PROOF.md controls ⟨A₄⟩ + ½Var(A₂) − ½K₂², not ⟨A₄⟩ alone.

7.5 **The curve in the ray data** (step 4 of the plan). s∂_sH = H + 2s³H₃ + O(s⁵) in the notation of AUDIT_ASTRA.md 5.1. The second term is not annihilated by D𝒢. Its contribution is 2s⁴⟨A₄⟩, which is positive in all tests. So the picture "positive multiple plus annihilated term" is wrong, and "positive multiple plus term of positive sign" is supported.

7.6 (G) and (E) do not contain each other by this argument. κ ≥ 2K is weaker than (E). It gives finite thresholds only together with a lower bound that forces K to become infinite. So (G) gives T1 but not the rate of AUDIT_ASTRA.md 2.4.

## 8. Routes and first failing step

| route | result | first failing step for all data |
|---|---|---|
| Clock-free system | exact (I,b) system | the b-term has no sign |
| Pointwise comparison along cones | Theorem A | false near the threshold (6.1) |
| Invariant 0 ≤ b ≤ IẐ/ν | gives I_y ≥ 0 | not preserved; −Iω − K_y⟨c⟩ (3.4) |
| Energy weights for χ | exact identity (2.11) | the pointwise weight is strongly negative (6.1); no storage function is known |
| Exponential mean | (7.3), (G) ⇒ T1 | cross term 2ζδ_rζ |
| Ray data | fourth-order term positive in tests | ⟨A₄⟩ ≥ 0 is not proved |

## 9. Next steps

- 9.1 Prove ⟨A₄⟩ ≥ cK₂² with the method of W4_PROOF.md (storage function and one exchange of cones). The numerical margin is 0.96.
- 9.2 Attack (G) near the threshold with an optimizer. The tests here are not adversarial.
- 9.3 Search for the kernel B of IDEAS_ASTRA.md 2.5 for the system (3.1), (3.2) on a grid. A semidefinite program at 0.9 of threshold would decide whether a storage function exists.
- 9.4 Prove Q_ρ ≥ 0 for ρ ≤ 0.85. This raises the constant of Theorem A.

## 10. Not checked

- 10.1 No second reader. Read first: 3.2, then 5.4 to 5.7. Theorem A depends on `cert.py` (30 lines).
- 10.2 `cert.py` uses double precision. An interval arithmetic version was not made.
- 10.3 ANALYTIC.md Theorem 1 is used as stated (local existence and smooth dependence).
- 10.4 Data of small total variation instead of small slope: by (4.2) the kernels appear to be bounded in that norm also. FORMAL. No theorem.
- 10.5 A condition on sup 2m/r alone, instead of the slope, was not reached: K is then not bounded, and the integral in (5.7) diverges at y → 1.
- 10.6 (F) with the full constant e^KK₂ is not proved in the class of Theorem A. (5.1) has the smaller constant and the curved θ_χ.
- 10.7 The case I/J = −158 in 4.5 has one grid only.
- 10.8 No literature search was made. No novelty is claimed.

## 11. Files (`order2/`, run inside after `. ./env.sh` with `$PY`)

red.py (reduced system), chk.py (Section 2), algebra.py (3.4, 4.3; needs sympy), qform.py, q95.py, qchk.py (4.4), annul.py (4.5), **cert.py** (5.8), slope.py, point.py (5.10), adv.py, advF.py (6.1), parts.py (6.2), ray.py (6.3, 7.4), ray2.py, a4.py (7.4). Logs have the names of the scripts.
