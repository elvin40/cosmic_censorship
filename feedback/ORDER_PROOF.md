# Amplitude ordering of K: a stronger inequality, what is proved, and where the proof stops (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. One author, no second reader. Scripts and logs: `order_proof/`.
Labels: PROVED (all steps are here or in a cited section), FORMAL (a step is not justified), NUMERICAL (double precision, not certified), OPEN, REFUTED.

Notation. y = label of the outgoing cone, v = label of the ray (initial radius). λ = ∂_vr = e^{−K}, ν = −∂_yr, C(y) = e^{−K(y,y)}, h = ∂_r(rφ) on a cone, θ = h − φ, L = ∫θ²dr/r, g = e^L, ḡ = r^{−1}∫₀^rg, Ω² = 4gλC, ω = log Ω, κ = s∂_sK at fixed labels, W = 1 − λ. The amplitude is s and σ = s².
K₂(y,v;f) = ∫₀^y(v−t)^{−2}∫_t^vθ_t(f)²dw dt is the weak-field form, with θ_t(f)(w) = f(w) − mean of f on [t,w].

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **T1, T2, and T3 are not proved.** No counterexample to any of them was found. | OPEN |
| 1.2 | **Reformulation.** κ = 2𝓓_h(h). Here 𝓓_h(f) is the second-order response of K when a second, independent massless field with data f is added. So T1 follows from "an added independent field never decreases K" (Section 2). | PROVED |
| 1.3 | **New inequality (F): 𝓓_h(f) ≥ e^{K(y,v)}K₂(y,v;f)** at every label, for every f. It implies T1, strict monotonicity, and star-shapedness (Section 3). | implication PROVED; (F) NUMERICAL |
| 1.4 | (F) holds in 1716 runs. This includes interior labels, where convexity of K fails (ATOMS.md Section 3). A second code confirms the values of 𝓓_h. | NUMERICAL |
| 1.5 | (F) is proved on the first cone and for ingoing null dust of any strength (Section 4). | PROVED |
| 1.6 | Exact adjoint formula: −δr(Y,V) = ∫r*A − 2∬r r*χ_yχ_v. The function r* is a solution of the linearized Einstein–scalar equations with explicit final data (Section 5). | PROVED for data supported in [Y,V]; FORMAL across the center |
| 1.7 | The fourth-order part of (F), reduced to an explicit quartic form for each cone (Section 6). | PROVED, checked |
| 1.8 | **The one-cone version of (F) is false.** Slowly varying fields next to the last ray give a negative rate. (F) holds only after integration over the cones. | REFUTED (numerically, three resolutions) |
| 1.9 | Chain for T2: Taylor coefficients of W nonnegative ⇒ λ concave in s² ⇒ (E) ⇒ T1. Also: λ concave in s² ⇒ λ concave in s ⇒ T1. (E) and concavity in s do not imply each other (Section 7). | PROVED |
| 1.10 | All members of the chain that were tested hold at all labels on 143 lines, up to 0.999 of the threshold. | NUMERICAL |
| 1.11 | **Larger constant.** If V·sup abs(h′) ≤ 0.374, then K(V;sh) is strictly increasing for 0 ≤ s ≤ 1 (before: 0.2236) (Section 8). | PROVED |

1.12 **Plain meaning.** More amplitude is the same as adding a second field with the same profile. The tests say that any added field makes every ray more blueshifted, by at least the flat-space amount. This is simpler and stronger than the statement for the amplitude alone. The proof is still missing.

## 2. Amplitude as an added independent field

2.1 **Several fields.** Take N massless fields φ_i with data h_i. All equations of the geometry contain only θ² = Σθ_i². Each field solves the same linear equation (rφ_i)_yv = −𝒮rφ_i. The regularity and analyticity theorem (ANALYTIC.md Theorem 1) has the same proof for N fields. K(y,v;h₁,…,h_N) does not change under constant rotations of (h₁,…,h_N). So K depends only on the covariance Σh_i(w)h_i(w′).

2.2 **Definition.** 𝓓_h(f) = lim_{ε→0}ε^{−2}[K(h,εf) − K(h,0)] = ½D²K(h,0)[(0,f),(0,f)]. This is a quadratic form in f. 𝓓_h(f,f′) is its bilinear form. All forms are at a fixed label (y,v).

2.3 **Theorem 1 [PROVED].** Let the solution with data h be regular up to the label (y,v). Then
 (2.1) DK(h)[δ] = 2𝓓_h(h,δ) for all C¹ functions δ. In particular **κ = 2𝓓_h(h)**.
- *Proof.* Rotation gives K(h cos α − εδ sin α, h sin α + εδ cos α) = K(h,εδ). Differentiate in α and in ε at α = ε = 0. The right side does not depend on α. The term from the first slot is −DK(h)[δ]. The term from the second slot is D²K[(0,h),(0,δ)] = 2𝓓_h(h,δ). ∎
- Check: 2𝓓_h(h) from `two.py` and κ from difference quotients of `dn.py` agree. Relative error 1e−10 at 0.5 of the threshold and 4e−5 at 0.999. This is the error of the difference quotient.

2.4 **What this changes.**
- T1 for all data follows from 𝓓_h(f) ≥ 0. Here f is independent of the background, and χ solves a **linear** equation on a fixed geometry.
- 𝓓_h is not the Hessian of K in h. The Hessian contains the change of the interaction h·δ as well. ATOMS.md Section 3 shows that the Hessian is indefinite at some interior labels. On the first cone 𝓓_h is positive for all data (4.1).

2.5 **Relation to route 2 of the task [PROVED].** By linearity in the added source, 𝓓_h(f) = ∬w(t,ρ)θ_χ(t,ρ)²dρdt. The weight w is the response of K(y,v) to a unit source in θ² at one point. It does not depend on f. For f = h, 2∫wθ_h²dρ is the integrand R of CONVEX_PROOF_2.md (3.3), up to the choice of the clock. So the missing term DK(h)[Z_h] is explicit: it is the part of w that comes from the later evolution.
- **Sign of w [NUMERICAL]** (`wt.py`, 81 rays). w ≥ 0 except at sources next to the center on early cones. The negative part is at most 5 % of the total. Example: h = v, 0.9 of the threshold, target K(3,3): lowest w = −0.020·max w at the source (0.04,0.07).
- So positivity of w is false. This is the exact reason why the term resists: a source next to the center first slows the central clock.

## 3. The inequality (F)

3.1 **(F)** 𝓓_h(f) ≥ e^{K}K₂(f) at each label. Equivalent form: −(derivative of λ when ff^T is added to the covariance) ≥ K₂(f). For h = 0 there is equality. So (F) says: the response of λ is smallest in flat space.

3.2 **Theorem 2 [PROVED].** Assume (F) at (y,v) on the solutions that occur below. Then
- (i) κ ≥ 2e^KK₂(y,v;h) ≥ 0. So T1 holds.
- (ii) e^{−K(s₁)} ≥ e^{−K(s₂)} + (s₂²−s₁²)K₂(h) for s₁ < s₂. So K is strictly increasing if K₂(y,v;h) > 0.
- (iii) W(h₁,h₂) ≥ W(h₁) + K₂(h₂) for two independent fields.
- (iv) With the extension theorem of arXiv:2610.20469: the dispersing set is star-shaped about 0, the first singular ray v_*(s) is strictly decreasing where it is finite, and s²K₂(v,v;h) ≥ 1 for one v excludes dispersal.
- *Proof.* (i) is (2.1) with (F). λκ ≥ 2K₂(sh) = 2s²K₂(h) gives ∂_sλ ≤ −2sK₂(h). Integrate: (ii). For (iii) use the path (h₁,√τh₂), 0 ≤ τ ≤ 1. If the solution stops to be regular at some τ < 1, the statement holds up to that τ. For (iv): star-shapedness is REDSHIFT.md 3.2. If v_*(s₁) ≤ v_*(s₂) < ∞, then for v < v_*(s₁), (ii) gives λ(v,v;s₁) ≥ (s₂²−s₁²)K₂(v,v;h). K₂(v,v;h) is continuous in v and positive at v_*(s₁), because h is not constant there. So K stays bounded near v_*(s₁). This contradicts the extension theorem. The last claim is (ii) with s₁ = 0 and λ > 0. ∎

3.3 **Tests [NUMERICAL].** The quantity is the smallest eigenvalue of 𝓓_h relative to K₂, divided by e^K.
- `t1.py`: 10 data kinds, 0.5 to 0.999 of the threshold, 12 functions, 151 and 301 rays, sampled labels. 𝓓_h has no negative eigenvalue: the smallest is −3e−16 of the largest, which is rounding.
- `t3.py`: 143 lines of `ratio/data.py` (double thresholds, rough data, strong inner cores, second echoing solution, optimizer data), distance 0.3, 0.1, 0.01, 0.001 from the threshold, 12 random bumps (width 3 % to 40 % of the interval, some oscillating, some at the center).
 - 401 rays, 1144 runs: smallest value 1.0000000 (attained as K → 0).
 - 201 rays, 572 runs: 6 values below 1 (lowest 0.857), all on two data with a logarithmic profile near the last ray. For three cases of these data, 401, 801, and 1601 rays give at least 1.0000. So these are errors of the coarse grid.
- *Second code* (`code2.py`: central time, radii as unknowns, Runge–Kutta of order 4, other treatment of the center). e^{−K}𝓓_h(f)/K₂(f) for six pairs. At 1601 rays the codes agree to 1.2e−4 relative or better. Example: 6.22997 and 6.22940 (two opposite pulses, 0.99).
- *Limits:* 12 functions per run, labels sampled at 1/32 of the grid, directions with K₂ below 1e−6 of the largest are left out. The searches are not adversarial optimizations.

3.4 **Relation to (E).** If the segment from 0 to h is regular, then (E) on it implies (F) for f = h: W/σ is nondecreasing with limit K₂(h) at 0, so ½λκ ≥ W ≥ K₂(h) at s = 1. PROVED. For f ≠ h, (E) says nothing. So neither of (E) and (F) contains the other.

## 4. Cases in which (F) is proved

4.1 **First cone [PROVED].** For every h, f ∈ C¹ and every v: the y-derivatives at y = 0 satisfy ∂_y𝓓_h(f) ≥ ∂_yK₂(f) = v^{−2}∫₀^vθ_f².
- *Proof.* K_y(0,v) = (g−ḡ)/v = v^{−1}·mean over w ∈ [0,v] of (e^{L(v)} − e^{L(w)}). Adding εf changes L by ε²L̂, L̂ = ∫θ_f²dr/r. The derivative is v^{−1}·mean of (e^{L(v)}L̂(v) − e^{L(w)}L̂(w)). L and L̂ are nonnegative and nondecreasing. So (e^{L}−1)L̂ is nondecreasing, and the derivative is at least v^{−1}(L̂(v) − mean L̂) = v^{−2}∫₀^vθ_f². At y = 0, K = 0, so the factor e^K changes nothing at first order in y. ∎
- The same formula shows that all derivatives of K_y(0,v) with respect to added energies are ≥ 0. Convexity in h fails on the same cone (ATOMS.md 3.1). So 𝓓 is the better object.

4.2 **Ingoing null dust, any strength [PROVED].** r_v = ½(1−2m(v)/r), S = r̄ − r with r̄ the vacuum solution, S_v = m/(r̄−S), S = 0 at the start. Add dust with mass function m̂ ≥ 0. The variation satisfies Ŝ_v = m̂/r + mŜ/r² ≥ m̂/r ≥ m̂/r̄, and Ŝ ≥ 0. The value m̂/r̄ is the response in flat space. So −δ(r_v) ≥ its flat value: this is (F) for the dust. (E) for the dust is ANALYTIC.md 4.4. ∎

4.3 **(E) at first order in y [PROVED].** 4.1 with f = h gives s∂_sK_y ≥ 2v^{−2}∫θ₀². The derivatives of K_y(0,v) in σ of all orders are ≥ 0, so s∂_sK_y ≥ 2K_y at y = 0. This is (E) at first order in y.

4.4 **Near arrival.** RATIO.md 5.1 gives K_y = h_v(y,y)²(v−y)/12 + lower order. Its s-derivative has no sign. So (E) and (F) near arrival cannot be proved from the last cones alone. They depend on the value that K has already gained.

## 5. The adjoint formula

5.1 **Setting.** Reduced Lagrangian (PAIRING.md 3.1): 𝓛 = r_yr_v + r(r_yω_v + r_vω_y) − r²φ_yφ_v − Ω²/4. An added field χ contributes −r²χ_yχ_v. Put A = r²χ_v², B = r²χ_y². The wave equation gives
 (5.1) A_y = −2rλχ_yχ_v, B_v = 2rνχ_yχ_v. PROVED.

5.2 **Theorem 3 [PROVED for supp f ⊂ (Y,V]].** Let Y < V and R = r(Y,V). On the rectangle y ≤ Y, Y ≤ v ≤ V let (r*,ω*,φ*) solve the linearized Einstein–scalar equations with
 (5.2) r* = 0, φ* = 0, ω* = −1/(2R) on the two edges y = Y and v = V.
Let δr be the first-order change of r at fixed labels when χ with data f is added (coefficient of ε²). Then
 (5.3) **−δr(Y,V) = ∫_{y=0}r*A dv − 2∬r r*χ_yχ_v dydv.**
- *Existence.* This is a linear problem with data on two characteristic lines, in a region with r > 0. So it has a unique solution. The data (5.2) satisfy the two linearized constraints, because r*, φ*, and the derivative of ω* along each edge vanish.
- *Proof.* f = 0 for v ≤ v₁, with v₁ > Y. Then χ = 0 and all variations vanish for v ≤ v₁, since the sources enter only at larger v and the clock K(y,y), y ≤ Y, does not change. Pair the variation δq with q*. The linearized equation for r has the source 2rχ_yχ_v. So −∬2r r*χ_yχ_v is the flux of J = q*·δp − δq·p* out of the rectangle (PAIRING.md 3.2).
 - On y = Y: p*^y = 0 by (5.2), and q*·δp^y = ω*δ(r r_v). The integral is ω*Rδr(Y,V). The edge v = V gives the same value. The sum is 2ω*Rδr(Y,V) = −δr(Y,V).
 - On y = 0: δr = δφ = 0 and 2δω_v = vχ_v² by the constraint, with r = v. The flux through y = 0 is ∫[r r*δω_v − δω(r r*)_v]dv = 2∫r r*δω_v dv = ∫r*A dv. It enters with the sign minus.
 - So −2∬r r*χ_yχ_v = −δr(Y,V) − ∫r*A. This is (5.3). ∎
- *Check* (`adj.py`). By (5.1), r*(0,v) is also the integral over y of the response weights. Backward solution of (5.2) against these weights, three data, two rays each: relative differences 5e−3 to 3e−4 at 41 rays and 4.5e−4 to 2e−5 at 161 rays, second order. r* > 0 inside the rectangle in all cases.

5.3 **Meaning.** r* is the derivative of a family of solutions: keep r and φ on the two final edges, and multiply Ω² there by a constant. So the sign question is a question on one linearized gravitational problem.
- In flat space r* = log[(v−y)(V−Y)/((v−Y)(V−y))]. PROVED (insert).
- If f is supported at v < Y, the region touches the center. Then (5.3) needs regularity of q* there. FORMAL.

5.4 **Sufficient condition [PROVED, in the setting of 5.2].** For C¹ functions α, β put D = r* − αλ − βν. Then, by (5.1),
 (5.4) −δr(Y,V) = ∫_{y=0}(r*−α)A + ∫_{y=Y}αA − ∫_{v=V}βB + ∬[−α_yA + β_vB − 2rDχ_yχ_v].
So −δr ≥ 0 for all f if α ≤ r* at y = 0, α ≥ 0 at y = Y, β ≤ 0 at v = V, −α_y ≥ 0, β_v ≥ 0, and D² ≤ r²(−α_y)β_v.
- With D = 0 the pair (α,β) is a vector field ξ with ξ(r) = r*. The condition says that the two light directions are deformed with one sign. So it compares the light cones of two metrics at equal r.
- The choice β = 0, D = 0 needs α = r*/λ nonincreasing in y. That is w ≥ 0, which is false near the center (2.5). I did not find a general choice of (α,β). **This is the open step of route 1.** No solver for the feasibility problem was available in the environment, so I did not test whether (α,β) exists near the threshold.

5.5 **A necessary condition [FORMAL].** For χ of short wavelength, (5.3) reduces to ∫r*A at y = 0. So r* ≥ 0 is necessary. This is the statement that a thin layer of null dust decreases r.

## 6. Induction in y and the quartic form

6.1 **Attempt.** Restart the solution at the cone y. Let E_y(f) be ½λ(Y,V)·D²K for an added field that acts as a source only from the cone y on. Let ℰ_y be the flat form K₂ in the current radii. Put Δ(y) = E_y(χ) − λ(y,V)ℰ_y(χ). (F) is Δ(0) ≥ 0, and Δ(Y) = 0. If Δ is nonincreasing in y for every f, then (F) follows. PROVED (trivial).
- `t5.py`, 8 data kinds, 4 amplitudes, 10 cosines, 9 steps: at 241 rays Δ is nonincreasing to rounding for all data except two. For "core" the worst step has −1.7e−4, and −1.1e−3 at 121 rays, so it decreases under refinement. **For "steps" at 0.99 the first step has −1.0e−3 at 241 rays and −1.1e−3 at 121 rays. This defect does not decrease.** So these smooth tests already contain a probable violation of the one-cone inequality. 6.4 confirms by a cleaner example that the inequality is false.

6.2 **Lowest order.** The first deviation of the rate −Δ′ from zero is quadratic in f and quadratic in h. For the target λ(b,b) with last radius b, m_t = mean of f on [t,b], P(t) = ∫_t^b(f−m_t)², k_h(r) = r^{−2}∫₀^rθ_h², and k̄ = mean of k on [t,b]:
 (6.1) R₄(f,h) = 𝒬(f;k_h) + 𝒬(h;k_f) + b^{−2}∫₀^b(L_hθ_f² + L_fθ_h²)dr,
 (6.2) 𝒬(f;k) = ∫₀^b(b−t)^{−2}{[2k̄ − k(t) − k(b)]P(t) + ∫_t^bk[θ_f² − (φ_f−m_t)²]dr}dt.
- *Derivation [PROVED].* The perturbed flow moves r by β = ∫k and changes f by kθ. Use δP = ∫_t^b2(f−m)kθ − ∫_t^bk(f−m)², the change of the weight (b−t)^{−2}dt, the factor λ(y,V), and 2(f−m)θ − (f−m)² = θ² − (φ−m)². The last term of (6.1) is the second-order part of K_y.
- R₄ is symmetric in f and h.

6.3 **Reduction to one variable [PROVED].** Put b = 1, x = r/(1−r), z = −(φ_f − φ_f(1)), a_f = x²z′², u = lim xz = f(1) − φ_f(1), Y(s) = ∫₀^sxz dx. Then R₄ = ∫a_h(τ)G_f(τ)dτ + ∫a_f(τ)G_h(τ)dτ + ∬a_f(x)a_h(τ)(3 + max(x,τ)), with
 G_f(τ) = u² + ∫[(1+x)²/max(x,τ) − x]a_f dx + ∫₀^τ(x − 3x²/τ − 2x/τ)z²dx − ∫_τ^∞xz²dx − 2∫_τ^∞s^{−2}z(s)Y(s)ds.
- *Proof.* θ_f = −x(1+x)z′, m_t = xz + φ_f(1) at t = x/(1+x), and P′ = −(f−m)². Integrate by parts: the term 2k̄P cancels. The rest is direct computation. ∎
- Check (`q4.py`): (6.1) and an intermediate form of the reduction agree to 5e−5 to 9e−5 relative at 1601 points, for three pairs. Example: 0.219050 and 0.219039.
- Check of the final form (`gform.py`): 0.21597, 0.21826, 0.21883 at 150, 300, 600 nodes, against 0.219050 from (6.1). The other two pairs also converge at second order.

6.4 **R₄ is not positive [REFUTED, NUMERICAL].** For large x (variation only next to the last ray) there is a scale-invariant limit. Alternating minimization (`q4lim.py`) gives a negative minimum at f = h, with f slowly varying in log(b−r).
- Evaluation of this profile from the definition (6.1), scale 100: R₄ = −9.475e−3, −9.489e−3, −9.494e−3 at 1000, 2000, 4000 points. The comparison size ∬a_fa_h max is 1.686.
- Full equations (`slow.py`, same profile, 201, 401, 801 rays). s/s* = 0.5: (change of E)/(change of λℰ) − 1 = −0.0775K, −0.0798K, −0.0803K over one step. So the one-cone inequality fails also for finite amplitude.
- **For the same data (F) and (E) hold**: ratios 1.163 and 1.081 at s/s* = 0.5, equal at the three resolutions. So the sign appears only after integration over the cones.

6.5 **Integrated quartic form [NUMERICAL]** (`e1.py`). E₁(f,h) = fourth-order part of W for two independent fields. Minimum over both fields of E₁/(K₂(f)K₂(h)) by alternation, 12 functions, target v = 1:

| functions | y = 0.1 | y = 0.5 | y = 1 (arrival) |
|---|---|---|---|
| cosines, 151 and 301 rays | 9.60, 9.57 | 1.252, 1.243 | 0.952, 0.952 |
| logarithmic scale at the last ray | 8.34, 8.95 | 0.985, 0.985 | 0.646, 0.649 |
| logarithmic scale at the center | 9.74, 9.87 | 1.418, 1.417 | 1.094, 1.080 |

- So (F) holds at fourth order with a margin. E₁ ≥ 0 for f = h is (E) at fourth order. **A proof of E₁ ≥ 0 is the smallest open target.** E₁ is the integral of R₄ over the flat cones, so it is explicit.

6.6 **Second failing step, for the full problem.** Even with a better comparison form, the one-cone rate contains the derivative of the later evolution in the direction βh_r + β_rθ_h. By (2.1) this is 2𝓓_h(h, βh_r + β_rθ_h), a mixed term. A lower bound for the quadratic form 𝓓_h does not control it. So an induction hypothesis must contain more than (F).

## 7. Target T2: the chain of implications

7.1 **Algebra [PROVED].** s∂_sW = λκ. Assume that the segment from 0 is regular.
- (E) κ ≥ 2(e^K−1) ⇔ s∂_sW ≥ 2W ⇔ **W/s² = (1−e^{−K})/s² is nondecreasing**.
- With u = e^K − 1: s∂_su = (1+u)κ. So (E) ⇔ s∂_su ≥ 2u(1+u). The form in the task is correct.
- "(e^K−1)/s² nondecreasing" ⇔ κ ≥ 2(1−e^{−K}). This is weaker than (E), not equivalent.
- All Taylor coefficients of W in σ nonnegative, with W equal to its series ⇒ W convex in σ ⇔ λ concave in s² (call this (C2)).
- (C2) ⇒ (E), because W(0) = 0. (C2) ⇒ λ concave in s (T3), because W_ss = 2W_σ + 4σW_σσ and W_σ ≥ 0.
- T3 ⇒ κ ≥ e^K − 1 ⇒ T1, because W is convex in s with W(0) = 0. So T3 gives half of the constant of (E).

7.2 **No other implications from calculus alone [PROVED by examples].**
- T3 does not imply (E): W = σ − σ²/12 on [0,1] has W_ss = 2 − s² > 0, and W/σ decreases.
- (E) does not imply T3: W = ½σ(1 + 0.1·tanh(20(σ−½))) on [0,1]. W/σ increases, and W_ss < 0 near σ = 0.53.
- (E) does not imply (C2), by the second example and (C2) ⇒ T3.

7.3 **Tests at all labels (y,v) with K > 1e−5 [NUMERICAL]** (`chain.py`, 143 lines, 1−s/s* = 0.7, 0.3, 0.1, 0.01, 0.001, 201 and 401 rays, 1430 runs; exact first derivative, central difference for the second).

| statement | quantity, bound | smallest at 401 rays, 1−s/s* ≥ 0.01 |
|---|---|---|
| (E) | κ/(2(e^K−1)) ≥ 1 | 1.000004 |
| T3 | sW_ss/W_s ≥ 0 | 1.00001 |
| (C2) | σW_σσ/W_σ ≥ 0 | 7.4e−6 |
| (F) for f = h | λκ/(2K₂) ≥ 1 | 1.000007 |

- At 1−s/s* = 0.001, eight data violate a bound on a nearly singular ray (K from 6 to infinity). On clustered grids seven of them satisfy all bounds at 401, 801, and 1201 rays. The eighth (`ref_rough_E_0.02_0`) has two nearly singular rays, at 1.6 and 2.0. It satisfies all bounds at 1601 rays, where its largest K is 3.9, and not on coarser grids. So this case has one resolved run only.
- sW_ss/W_s was never below 1. This is the same fact as (C2).
- Taylor coefficients: tested in ANALYTIC.md 3.3 at arrival. Not repeated here.

## 8. A larger explicit constant

8.1 **Theorem 4 [PROVED].** Let h be smooth on [0,1] and q = max abs(h′) with q² ≤ 0.14, that is, q ≤ 0.374. Then the solution is regular up to the last ray, R(h) ≥ 0.09∫₀¹θ²dx, and K(1;sh) is strictly increasing on [0,1] for nonconstant h. By approximation the last statement holds for h ∈ C¹ (as in CONVEX_PROOF_2.md 4.8). For a ray V the condition is V·sup abs(h′) ≤ 0.374.

8.2 *Proof.* The structure and the notation are those of CONVEX_PROOF_2.md Section 4 (h(x), B, Z_h, λ(x) = 1 − log x, ω(x) = ∫₀^xλ/(1−t), F(x) = ∫₀^xabs(f), L = ∫₀¹λabs(f), 𝓛 = ∫ωabs(f), T = ∫θ², E₂(x) = ∫₀^xθ²). In this proof λ and L have these meanings. The gain comes from (c) and from the exact value in (d).
- (a) *Background.* abs(θ) ≤ qx/2, A ≤ q²x²/8, g ≤ e^{0.0175} ≤ 1.0177. So 0 ≤ B_x ≤ 0.0849q²x, 0 ≤ 1−B ≤ 0.0849q²(1−x), abs(B_xx) ≤ 0.2545q² (difference of two nonnegative terms).
- (b) *Slope.* q′ ≤ −(1 − 0.34q²)q, since 2·0.0849 + 0.0849/2 + 0.2545/2 ≤ 0.34. So q(s)²/(1−0.34q(s)²) decreases at least like e^{−2s}, and q(s) ≤ 1.025q e^{−s}.
- (c) *Geometry.* abs(Ȧ) ≤ qL. The first part of İ = ∫g(2θθ_f + θ²Ȧ) is at most 1.0177q∫₀^x(t abs(f) + F)dt = 1.0177q xF(x), **because ∫₀^x(t abs(f) + F)dt = xF(x) exactly**. The earlier proof used 2xF. The second part is at most 0.0119q xL. The normalization ḡ(1) adds at most 0.0119q L/x to Ḃ_x. So abs(Ḃ_x) ≤ 1.042qL/x, abs(Ḃ) ≤ 1.042qL log(1/x), abs(Dk[f]) ≤ 1.042qL.
- (d) *Weighted estimate.* ∫ω = 2, and ∫₀¹log(1/x)ω dx = ∫₀¹λ(t)(1−t+t log t)/(1−t)dt = 5 − π²/6 − 2ζ(3) < 0.951. So ∫ωabs(E) ≤ (2·0.0849 + 1.042·0.951 + 1.042)q²L ≤ 2.203q²L. With (B−x)ω_x ≥ (1−0.0849q²)λ:
 (e^{−s}𝓛)′ ≤ −(1 − 2.288q²)e^{−s}L ≤ −0.679e^{−s}L.
 So abs(DK(h)[f]) ≤ 1.042·1.025q·𝓛/0.679 ≤ 1.58q𝓛.
- (e) *The term Z_h.* For f = h, 0 ≤ Ȧ = 2A ≤ 0.035, so abs(Ḃ_x) ≤ 1.0177·2.035E₂/x² ≤ 2.072E₂/x². With E₂ ≤ T, ∫₀¹x^{−2}∫₀^xω < 2.0491, and ∫ω/x < 4.0491:
 ∫ωabs(Z_h) ≤ qT[2.072·2.0491 + 1.036·4.0491] ≤ 8.45qT, and abs(DK[Z_h]) ≤ 13.4q²T ≤ 1.88T.
- (f) Dk[h] ≥ 2e^{−q²/8}T ≥ 1.965T. So R ≥ 0.08T.
 The unrounded constants give 0.111 (`const.py`), so 0.09 in 8.1 is correct. Theorem 2 of CONVEX_PROOF_2.md gives κ = ∫R ds > 0. The class is preserved by the flow and by s ≤ 1. ∎

8.3 The estimate of the gradient is still far from sharp (CONVEX_PROOF_2.md 4.9). So 0.374 is not a natural limit. The method cannot reach the threshold, because it estimates DK[Z_h] by its absolute value.

## 9. The four routes and their first failing step

| route | result | first failing step |
|---|---|---|
| 1. Comparison along cones | Exact linear problem for an added field (Sections 2 and 5). Condition (5.4). | w ≥ 0 is false near the center. No general pair (α,β) is known. The one-cone form of (F) is false (6.4). |
| 2. Scaling identity | The label scaling is DK[X(h)] = −k (CONVEX_PROOF_2.md 2.3). The missing term is explicit: 2∫wθ_h² (2.5). | w changes sign. The scaling identity contains the direction βh_r + β_rθ with β = ḡ, and the needed term has another β. |
| 3. Ray data | An added field adds a nonnegative term to the covariance on the ray, and e^K increases in that covariance. | The added field also changes φ as a function of r on the ray. This term has no sign (CONVEX_PROOF_2.md 6.5). No new estimate. |
| 4. Concavity in s | Chain of Section 7. λ is concave even in s² at all tested labels. | A Riccati inequality in s needs the second variation of θ. No closed inequality was found. Not investigated further. |

- In route 1, neither r ≤ its flat value nor an ordering of h was used. The sign of δr at all labels is equivalent to 𝓓 ≥ 0 at arrival only in one direction: δr ≤ 0 for all y < v implies 𝓓 ≥ 0 at arrival, because r(y,V)/(V−y) → λ(V,V). PROVED.
- Mass term: the identity (5.1) and the rotation argument for a massive second field do not have the same form. ATOMS.md Section 6 shows that the signs fail there. I did not test (F) with mass.

## 10. Next steps

- 10.1 Prove E₁ ≥ 0 (6.5). It is one explicit quartic form with margin 0.6. This would prove (F) at fourth order and (E) at fourth order.
- 10.2 Attack (F) by optimization over h, f, and the label, in the way of the referee (REVIEW_PAIRING.md).
- 10.3 Solve the feasibility problem (5.4) on a grid near the threshold. If it has no solution, all proofs with local multipliers are excluded.
- 10.4 Test the general positivity statement: all derivatives of W in the directions f_if_i^T of the covariance are ≥ 0. It contains (F), (C2), and the conjecture (P) of ANALYTIC.md. Tested here at orders 1 and 2 only.

## 11. Not checked

- 11.1 No second reader. Read first: 2.3, 5.2, and 8.2 (c), (d).
- 11.2 The extension theorem is used as stated.
- 11.3 (F) was tested with one scheme for eigenvalues. The second code checked values at six pairs, at arrival only.
- 11.4 6.4 has one scheme for the full equations, and a separate quadrature for the quartic form.
- 11.5 No literature search was made. No novelty is claimed.

## 12. Files (`order_proof/`, about 3 MB; run inside after `. ./env.sh` with `$PY`)

two.py (𝓓_h, exact derivative of the scheme of dn.py), t1.py, t2.py, t3.py, t3s.py, t4.py (3.3), wt.py (2.5), code2.py (second code), adj.py (5.2), t5.py (6.1), q4.py, q4min.py, q4lim.py, q4chk.py, gform.py (6.2 to 6.4), slow.py (6.4), e1.py (6.5), chain.py, chain2.py (7.3), const.py (8.2). Logs: `logs/`, t3_*.jsonl, chain.jsonl. dn.py is a copy.
