# Statement (S): search for a smooth homothetic axisymmetric vacuum vertex without a second Killing field (2026-12-31)

One author (AI), no second reader. Scripts, logs, and data: `axis_search/`.
Labels: **PROVED** (argument here, not refereed); **OUTLINE** (steps named, one input not refereed); **SYMBOLIC**; **NUMERICAL** (resolution and residual given); **FORMAL**; **CITED**; **OPEN**.
[H] = HIDDEN.md, [VS] = VERTEX_SEARCH.md, [Mod] = MODULI.md, [R1] = RATE_ONE.md, [Dir] = DIRECTION.md, [C] = CENTER.md, [Rep] = github.com/SRestia/strong-cosmic-censorship (read over the web, no interaction).
O vertex, P past of O, N past cone, L_Kg = 2g, K points away from O, Φ = ∂_φ axial field, X = ∂_z second Killing field, [K,X] = −cX.
> **(S)** *A homothetic axisymmetric vacuum metric, smooth on a neighborhood of P∪N with a regular center, is flat or has a second Killing field.*

## 0. Results

**(S) does not close.** No solution without a second Killing field was found. The search is stronger where the earlier ones were weak, and two statements restrict where a counterexample can be.

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem A: no bifurcation point exists on any known family.** For every ε and every j ≥ 2, each smooth axisymmetric homothetic zero mode, with any dependence on z, is ∂_ε or gauge | OUTLINE (one input, MODULI Theorem 2, not refereed); algebraic part PROVED |
| 0.2 | The same by direct computation, arbitrary dependence on z: on g_ε exactly two zero modes (∂_ε and K → K+α∂_φ) for nine values 0 ≤ ε ≤ 3. On g_j the count agrees for j = 2 to 5, but it decides alone only for j = 2 | NUMERICAL, 3 or more resolutions |
| 0.3 | So a solution without a second Killing field is not connected to a known one by an analytic curve of solutions. Isolated solutions are **not** excluded | consequence of 0.1 |
| 0.4 | **Theorem B: rigidity from the exterior.** If the exterior ends near O at a spacelike singularity with Kasner-like asymptotics that are regular at O, the metric is exactly Kasner. No axis is needed, and the echoing case is included | PROVED |
| 0.5 | Pole rates: smoothness of the *metric* permits every κ in (0,2). The discrete set 2/3, 4/5, 6/7, … concerns only smoothness of N as a surface | leading order PROVED, rest FORMAL |
| 0.6 | 1295 new seeds with prescribed pole rates. 692 of them have rates that no known solution has. **None converges to a smooth solution.** Controls: the solver finds flat space, Kasner, g_ε, and, for the first time from random seeds, g₃ | NUMERICAL (Section 4) |
| 0.7 | **KN/137, κ = (1.46, 1.82), is resolved:** singular on a ring at the equator of N. Inside the ring it approximates a vacuum metric without a second Killing field. It is not a smooth vertex. Similar solutions exist at other rates above 1 | NUMERICAL (Section 5) |
| 0.8 | RATE_ONE.md does not forbid κ > 1 at a pole: there its border number is 0 | PROVED (2.3) |

**Plain meaning.** We looked for a self-repeating collapse of pure gravity that has only the symmetry of rotation about an axis. We found none. We also showed that such a collapse cannot grow out of any collapse that we know: it would have to be a separate, isolated object. And if the collapse ends in the usual type of space-filling singularity, the extra symmetry is forced.

**Implication:** the axisymmetric self-similar case stays open at one point: an isolated solution far from all known ones, whose exterior does not end like the known ones. **Verdict: good (strong structured evidence and one mechanism), but no proof of (S).**


---

## 1. What earlier searches covered, and what was open

| source | covered | stated gap |
|---|---|---|
| [VS] | 1839 random seeds, 374 with prescribed pole rates, degree 6 to 14 | g₃ not representable; κ > 1 weak; run KN/137 unresolved |
| [Rep], R2 files 丑11, 丑12 | about 370 valid seeds, degree 5 to 8 | n ≤ 7, no g₃, κ₀ ≥ 1.3: 51 seeds, none converged |
| [Rep], 辰12, 辰13 | 939 nonflat seeds from axis data, continuation in κ | "κ₀ ≥ 1.2 is as good as not searched"; g₃ not visible |
| [Rep], 丑10, 丑11 | full kernel at Kasner, g_ε for ε ≤ 1, and g₂; statement for perturbations polynomial in z: proved for Kasner and g_j, numerical in ε for g_ε | full kernel for ε > 1 and for g_j, j ≥ 3; perturbations not polynomial in z on g_ε, g_j |

All found the same list: flat, Kasner, g_ε, g₂. I did not repeat the free random search. The work here is on the stated gaps.

---

## 2. Which pole rates are admissible?

∇_KK = κK on the pole generator of N. The affine parameter σ on this generator has weight κ. In flat space with a boost in K, κ_N+κ_S = 2.

### 2.1 The metric gives no discrete condition [PROVED for the scalar wave equation; FORMAL for the metric]
Near a pole use u (transversal, weight 2−κ), σ (weight κ), and X (distance from the axis, weight 1). A smooth invariant function is a series in y = uσ^{−(2−κ)/κ} and X²σ^{−2/κ}. In −4∂_u∂_σψ+Δ_Xψ = 0 the coefficient of y^aX^{2b+2} is (b+1)^{−2} times a known multiple of the coefficient of y^{a+1}X^{2b}. So the values on the axis are free, and every order has a solution, **for every κ in (0,2)**.
- So 4/5 and 6/7 are not special for smoothness of the *metric*.

### 2.2 The surface N gives a discrete condition for κ < 1 only
Generators of N near the pole are straight rays at leading order, with transverse momentum p of weight 1−κ and offset X₀ of weight 1. N is a Lagrangian surface X₀ = X₀(p), so by homogeneity

 (2.1) X₀ = B·sgn(p)|p|^{1/(1−κ)}.

| pole rate | motion of generators toward O | N smooth as a surface at the pole |
|---|---|---|
| 0 < κ < 1 | away from the pole | if and only if B = 0, or 1/(1−κ) ∈ {3, 5, 7, …} and the resonant logarithm is absent |
| 1 < κ < 2 | toward the pole | always: (2.1) is singular at p = 0, so B = 0 |

[PROVED at leading order in the curvature; the full statement needs the normal form of the ray map, FORMAL.]

**So the complete admissible set is: κ = 1−1/m, m = 3, 5, 7, … (2/3, 4/5, 6/7, …) if B ≠ 0; every κ in (0,2) if B = 0.** Kasner and g_ε have m = 3. For g₂, κ = 0.6202 gives the exponent 2.633, so B ≠ 0 and N has finite regularity, although the metric is analytic there.
**Consequence for [H] 2.4.** The rates 4/5, 6/7 are conditions on the *surface* N, in addition to the metric. They are two extra numbers, one for each pole. A solution of (S) with a smooth metric does not have to satisfy them. So these rates are not preferred targets for the search. They were still searched (Section 4).

### 2.3 Pole rates above 1 do not contradict RATE_ONE
The border number of [R1] is κ\* = A(1−m₁), and the rate relative to scale is A−1. At a pole A = κ. So the pole rates (1.46, 1.82) are A−1 = 0.46 and 0.82, both below 1. At a pole with κ > 1, 2.2 gives Jacobi fields J ~ σ, so m₁ = m₂ = 1 and **κ\* = 0**. The bound κ\* ≤ 1 holds with a margin. **RATE_ONE does not exclude κ > 1 at a pole.** It excludes only κ > 2.

---

## 3. Bifurcation analysis

### 3.1 Theorem
> **Theorem A [OUTLINE; its algebraic part PROVED].** *Let g₀ be g_ε (every real ε, with P∪N as in [H] (H1)) or g_j (every j ≥ 2). Let h be a smooth axisymmetric solution of the linearized vacuum equations on a neighborhood of P∪N, L_Kh = 2h, with arbitrary dependence on z. Then, up to L_Vg₀ with V smooth, h = const·∂_εg_ε if g₀ = g_ε, and h = 0 if g₀ = g_j.*
> *So the kernel dimension does not depend on the parameter, and there is no bifurcation point on any known family.*

[H] Theorem 3 is the case ε = 0. [Rep] 丑10 has the statement for h polynomial in z: proved for Kasner and g_j, with a numerical scan in ε for g_ε. New here: the proof for all ε, and no restriction on z for all members.

*Proof.*
1. *Finitely many X-derivatives.* As in [H] Theorem 3, step 1: h_n = L_X^nh is smooth and grows relative to g₀ toward O at rate nc. By [Mod] Theorem 2 only finitely many such rates can occur modulo gauge, if its hypothesis (T) holds: null geodesics that stay near P̄ lose frequency relative to the scale. **(T) holds on g_ε and g_j** (3.2). So there is a first n for which L_Xh_n is gauge, and h_n becomes an X-invariant solution of rate nc, up to gauge.
2. *Reduction.* The axis removes the twist constants of the orbits. So an X-invariant h is given by (δ𝓔,δW,δγ), 𝓔 = |X|²+iω. Use degree in (η,ρ) for g_ε, and in (p,q) = (u^j,v^j) for g_j. Rate nc is relative degree −m with
 (3.1) **m = 2n(1+|a|), |a| = √(2−1/j)**; m = 4n for g_ε.
 For δW: a homogeneous solution is v^{j(2−m)}−u^{j(2−m)}. Since m ≥ 4 it is singular at u = 0. So δW = 0. If δ𝓔 = 0 then δγ is a constant of nonzero degree, so 0.
3. *g_j.* δ𝓔 splits. With T = p+q, R = q−p:
 δlog λ = T^{−m}F(m/2,m/2;1;R²/T²), ω = T^{2a−m}F((m−2a)/2,(m+2a)/2;1;R²/T²).
 Both have the term p^{1−m} at p = 0, with coefficient Γ(m−1)/(Γ(α)Γ(β)). By (3.1) m > 2|a|, so α, β > 0 and the coefficient is not zero. So both are singular at u = 0 for each n ≥ 1.
4. *g_ε.* **𝓔(g_ε) = (1+ε²)/𝓔_flat**, where 𝓔_flat = η²+ε²ρ²+iε(η²−ρ²) belongs to flat space and the field X_ε = boost−ε·rotation [SYMBOLIC, `modes.py`; the inversion is in EXACT_CATALOGUE 2.2]. Inversion is an isometry of the target, W is unchanged, and 𝓔 ≠ 0. So δ𝓔 is smooth at u = 0 if and only if δ𝓔_flat is. A smooth δ𝓔_flat gives a smooth perturbation of the Gram matrix of (X_ε,Φ): dA = Wλ^{−2}\*dω has no singular factor at u = 0. The span of (X_ε,Φ) does not depend on ε. So the same perturbation, seen with X₀, is smooth and has the same degree. At ε = 0 the components separate. The regular solutions are T^{−m}F(m/2,m/2;1;·) and T^{2−m}F((m−2)/2,(m+2)/2;1;·). For Re m > 0 they are smooth at u = 0 only if a Γ-function in the coefficient has a pole: only m = 2, in the second one. This is the known growing mode of rate 2/3, for every ε. Bifurcation needs m = 4, 8, 12, …. So n = 0.
5. *n = 0.* h is X-invariant up to a change δc of c. δc ≠ 0 changes the exponent n² in [H] 3.3.1 at first order and gives a term log u, so δc = 0. At m = 0 the second solutions carry p log p with coefficient 1/(Γ(−a)Γ(a)). It vanishes only for integer a, that is a = −1: this is ∂_ε. For j ≥ 2 nothing remains. ∎

### 3.2 Hypothesis (T) [PROVED]
In conformal coordinates (η,ρ) = e^s(cosh y, sinh y), a null geodesic with momenta p_z = k, p_φ = l satisfies p_s²−p_y² = l²F(y)+kl e^{αs}F₁(y)+k²e^{βs}F₂(y), α, β > 0. Here
 g_ε: F = 1/sinh²y+ε²/cosh²y; g_j: F = const·r(1+r^j)^{4−2/j}/(1−r^{2j})², r = u/v = e^{−2y}.
Both F are strictly decreasing in y and tend to 0. (`trap.py`; the exponent of S in the conformal factor times g^{φφ} is 4−2/j.) Toward O, s → −∞, the terms with k vanish.
- If l ≠ 0, p_s tends to a nonzero constant and y is pushed outward, dy/|ds| → 1. So v tends to a positive constant, u decreases through 0, and the ray leaves P̄.
- If l = 0 and p_s has a nonzero limit, the ray is asymptotically a radial ray. It leaves in the same way, after at most one passage of the axis.
- If l = 0 and p_s → 0, the ray stays (generators of N at the equator and at the poles). Its normalized frequency is comparable with p_s, so it tends to 0. This is (T). ∎

### 3.3 Consequence, stated precisely
> **Corollary [same level].** *Let g(s) be a smooth curve of smooth axisymmetric homothetic vacuum metrics on a fixed neighborhood of P∪N, with g(0) = g_{ε₀} or g_j. Then to every order in s it is, up to diffeomorphisms, a curve ε(s) in the family (or constant for g_j). If g(s) is analytic in s, it stays in the family.*

*Proof.* Subtract the family member and a gauge transformation order by order. The first remaining term solves the linear equation of Theorem A. ∎
- **So a solution without a second Killing field is not connected to any known solution by an analytic curve of solutions.**
- This does **not** exclude isolated solutions, or other families. It also does not exclude a sequence of solutions that converges to a known one: this needs an estimate without loss of derivatives.
- (S) is thus a statement about *distance*, not about perturbations of known solutions.

### 3.4 Independent numerical checks
**(a) X-invariant modes on g_ε, without the inversion** (`modes.py`). Collocation of the linearized Ernst equation on [0,1.12] in (ρ/η)², two resolutions. The degree-0 and degree-2 modes appear at each ε. At m = 4, 8, 12, 16 the smallest singular value is far from zero:

| ε | degree N | m = 0 | m = 2 | m = 4 | m = 8 | m = 12 |
|---|---|---|---|---|---|---|
| 0 | 24, 32 | 0, 0 | 7e-14, 2e-13 | 9.6, 9.6 | 51, 51 | 120, 120 |
| 1 | 24, 32 | 3e-13, 5e-14 | 2e-11, 2e-11 | 11, 11 | 57, 57 | 140, 140 |
| 3 | 24, 32 | 5e-6, 1e-8 | 1e-4, 5e-7 | 14, 14 | 72, 72 | 160, 160 |
| 5 | 40, 56 | 1e-7, 1e-11 | 3e-6, 5e-10 | 14, 14 | 79, 79 | 180, 180 |
| 10 | 40, 56 | 3e-4, 7e-7 | 8e-3, 2e-5 | 12, 12 | 78, 78 | 200, 200 |

**(b) Full kernel, arbitrary dependence on z** (`kernfam.py`). Background: exact metric in coordinates adapted to N (slice η²+αρ² = 1, z = Z·H(ρ²), H chosen so that N is a sphere). The Ricci residual of its representation is below 2·10⁻⁸. h: polynomials of degree nz in Z and nw in ρ². q = |dRic h|/|h modulo gauge|. First three values (four for j ≥ 3):

| background | 6×8 (nz×nw) | 8×8 | 8×11 | 8×14 |
|---|---|---|---|---|
| g_ε, 0 | 5e-10, 5e-4, **5.7** | 3e-9, 4e-4, **5.5** | 6e-5, 2e-4, **3.8** | – |
| g_ε, 0.15 | 5e-6, 8e-5, **5.4** | 7e-6, 1e-4, **5.2** | 1e-4, 8e-4, **3.7** | – |
| g_ε, 0.3 | 2e-5, 1e-4, **4.6** | 2e-5, 2e-4, **4.4** | 1e-4, 5e-4, **3.1** | – |
| g_ε, 0.6 | 3e-5, 2e-4, **3.5** | 2e-5, 2e-4, **3.2** | 2e-4, 2e-4, **2.5** | – |
| g_ε, 1 | 3e-5, 2e-4, **3.7** | 3e-5, 2e-4, **3.6** | 1e-4, 1e-4, **2.7** | 2e-4, 2e-4, **2.8** |
| g_ε, 1.5 | 4e-5, 6e-5, **3.4** | 3e-5, 1e-4, **3.1** | 8e-5, 9e-5, **2.8** | – |
| g_ε, 2 | 4e-6, 2e-5, **1.5** | 6e-6, 2e-5, **1.4** | 2e-5, 5e-5, **1.2** | – |
| g_ε, 2.5 | 3e-5, 4e-5, **0.59** | 2e-5, 3e-5, **0.55** | 2e-5, 3e-5, **0.50** | – |
| g_ε, 3 | 3e-5, 1e-4, **0.29** | 2e-5, 9e-5, **0.27** | 1e-5, 2e-5, **0.25** | – |
| g₂ | 1e-7, **0.060**, 0.74 | 7e-8, **0.049**, 0.71 | 1e-4, **0.032**, 0.55 | 4e-5, **0.023**, 0.29; nw = 17: 1e-4, **0.020**, 0.30 |
| g₃ | 3e-6, 0.032, 0.039, **6.8** | 2e-6, 0.028, 0.036, **6.7** | 2e-5, 0.0038, 0.014, **6.4** | 6e-6, 0.0010, 0.013, **4.4**; nw = 17: 9e-6, 8e-4, 4e-3, **3.3** |
| g₄ | – | 3e-4, 2e-3, 0.10, 0.17 | 1e-5, 5e-4, 9e-3, **0.095** | 6e-5, 7e-5, 1.4e-3, **0.25** |
| g₅ | – | 3e-4, 3e-3, 0.041, 0.045 | 9e-5, 1e-3, 0.010, **0.039** | 2e-4, 4e-4, 2.3e-3, **0.045** |

- The two zero modes on g_ε are K → K+α∂_φ and ∂_ε. The third value is separated by a factor above 10³ at each ε, and it does not tend to 0 on this range. Its decrease between ε = 2 and 3 is partly due to the domain, which must be closer to N there. Values of 10⁻⁴ for the zero modes are the floor of the rank decisions.
- *A false zero mode* appears if the gauge vector fields have too low degree (Kasner: third value 4·10⁻⁴ with 2 extra degrees, 5.7 with 5). All values above use 4 and 6 extra degrees.
- On g_j there is one zero mode, K → K+α∂_φ. The second and third value decrease algebraically with nw. Theorem A, step 5, predicts exactly two solutions of finite regularity, with a term u^j log u (δω and δc). This agrees with the count, and with the faster decrease for larger j. **For j ≥ 3 the second value becomes as small as the numerical floor. So these computations alone do not decide between a smooth mode and a mode with u^j log u. Theorem A decides.**
- ε = 4, 5: no domain with a spacelike boundary was found in this type of coordinates. Here only Theorem A and (a) apply.

---
## 4. Search with prescribed pole rates

### 4.1 Design
- *Idea.* Every known nonflat solution has κ_N = κ_S. Flat space has κ_N+κ_S = 2. **So the condition κ_N ≠ κ_S, κ_N+κ_S ≠ 2 excludes all known solutions.** The solver then cannot fall back to them, and each zero of the residual would be new. It covers only solutions that are not symmetric under reflection; batches E and G cover κ_N = κ_S.
- *Solver.* That of [VS] (all ten Ricci components, spacelike outer sphere outside N, degree 6, then 8, then 10 or 12). In this formulation smoothness is imposed at the type-change surface and at N by the basis, and no condition is prescribed there.
- *Domain decomposition* (`dd.py`): a disc around the center, and shell sectors next to N, with C¹ matching of all metric components. This is the correct interface condition for smooth solutions on both sides of the change of type. The outer boundary is spacelike, so it needs no condition. Check on exact metrics: residual 1.8·10⁻⁵ (g_0.3) and 5·10⁻⁵ (g₂), interface jumps below 10⁻⁵, axis curvature of g₂ 0.26205 (exact 0.2620). It was used for Section 5, where local refinement is necessary. For the seeds, one domain with a random non-ellipsoidal shape was sufficient, since it finds g₃.
- *Seeds* (`pinsearch.py`): curved slices, non-ellipsoidal shape, exponentials of random polynomials in (z,ρ²), with and without twist. Batches W and G have in addition a lower bound on the mean curvature, so that the minimum is not nearly flat.

### 4.2 Positive controls (batch C, 63 seeds at the rates of known solutions)

| rates | seeds | found | residual at degree 10 |
|---|---|---|---|
| flat + boost, (0.5, 1.5) and (1.3, 0.7) | 25 | 19 | 5·10⁻¹¹ to 2·10⁻⁵ |
| 2/3 (Kasner, g_ε) | 13 | 5 | 2·10⁻⁶ to 5·10⁻⁴; one of them is g_ε |
| 0.6077 (g₃) | 12 | 2 | 2·10⁻³, 3·10⁻³; at degree 12: 9·10⁻⁵, 4·10⁻⁴ |
| 0.6202 (g₂) | 13 | 0 | runs stop at 2·10⁻² or above |

- **g₃ from random seeds:** seed 34, axis curvature 0.2726, 0.2730, 0.2731 at degree 8, 10, 12. The exact value is ½(1−κ)(2−κ) = 0.2731. No earlier search found it.
- *Limit:* g₂ was missed here, although the free search of [VS] finds it. So one seed in about 13 is the scale at which known curved solutions are found, and a solution can be missed.

### 4.3 Results

| batch | rates | seeds | reached degree 8 | smallest residual | outcome |
|---|---|---|---|---|---|
| U | κ_N ≠ κ_S, sum ≠ 2, in [0.35, 1.9] | 382 | 134 | 1.2·10⁻² | nearly flat metrics with spikes; no convergence |
| W | the same, curvature bounded below | 310 | 19 | 2.7·10⁻³ (degree 12: 1.5·10⁻³) | singular ring, see 5.2; otherwise ≥ 10⁻² |
| E | κ_N = κ_S: 4/5, 6/7, 8/9, 0.4, 0.5, or in [1.05, 1.9] | 287 | 120 | 6·10⁻⁴ | not smooth at N, see below |
| G | the same, curvature bounded below | 253 | 28 | 8·10⁻⁴ | the same |

By region, batches U and W together (smallest residual; at the known rates it is 10⁻¹¹ to 10⁻³):

| region | seeds | smallest residual | comment |
|---|---|---|---|
| both rates < 1 | 127 | 1.8·10⁻² | |
| one < 1 < other | 314 | 1.2·10⁻² | nearly flat, does not decrease at degree 12 |
| both > 1 | 251 | 2.7·10⁻³ | ring at the equator |

- **κ = 4/5, 6/7, 8/9:** the best runs have residual 4·10⁻⁴, 2·10⁻⁴, 3·10⁻⁴ at degree 12, which decreases slowly. Their axis curvatures 0.1200, 0.0816, 0.0617 equal ½(1−κ)(2−κ) = 0.1200, 0.0816, 0.0617. So they are members of the known untwisted family with ∂_z, which is not smooth at the equator of N for these κ. The largest curvature at the equator grows with the degree (4.7, 7.3, 9.9 for κ = 4/5). **The formal targets of [H] give no solution.**
- The best runs of U, continued to degree 12, stay above 9·10⁻³ or get worse. One decreased slowly (seed 216: 2.0, 1.7, 0.9·10⁻²) with axis curvature falling to 0.002: a nearly flat metric that approximates the prescribed rates by a local structure at the pole.
- **No candidate remained.** So the release of the rates, the balance law, and the exterior computation of the task were not needed.

---

## 5. The run at κ = (1.46, 1.82)

### 5.1 KN/137
Its solution was projected to decomposed domains and iterated with fixed rates (`cand137dd.py`). Largest values in the ring |y| > 0.96, |cos θ| < 0.4 against the interior |y| < 0.5:

| representation | unknowns | curvature in the ring | \|Ric\| in the ring | curvature inside | \|Ric\| inside |
|---|---|---|---|---|---|
| one domain, degree 8, 10, 12 [VS], ring |y| > 0.85 | – | 28, 38, 54 | 107 to 127 | 0.31, 0.34, 0.40 | ≤ 0.012 |
| 11 elements, degree 5, disc 10 | 3914 | 205 (rates fixed), 415 (free) | 12, 83 | 0.34 | 0.02 |

- **The curvature in the ring grows with resolution. Elsewhere it converges.** The null surfaces from the two poles run into this ring ([VS] 7.6). At poles with κ > 1 the generators run toward the poles in the direction of O, so toward the past they leave the poles and meet at the equator.
- So the solution is singular at the equatorial generators of N, or N has a crease there. In both cases (S) does not apply. The representation with 3 elements across the ring was stopped at a memory limit, so the type of the singularity is not determined.
- *A second Killing field?* Scan over all weights [K,V] = −c_wV in [−1, 2.6], using only |y| < 0.6: the smallest defect is 0.068 and 0.075 at degree 10 and 12, near c_w = 0.4. It does not decrease. So inside the ring there is no second Killing field.
- **Meaning.** Homothety, axis, and regular center alone do not force a second Killing field. This is expected, since the center has free constants ([C] 2.3). *The smoothness of N is the condition that must do it.*

### 5.2 The same structure at other rates above 1

| run | rates | residual, degree 8, 10, 12 | largest curvature, at the equator | axis curvature; formula with ∂_z | Killing defect inside |
|---|---|---|---|---|---|
| W/299 | 1.679, 1.507 | 7.3, 3.0, 1.5·10⁻³ | 16, 21, 29 | 0.1405; – | 0.09 |
| W/116 | 1.162, 1.432 | 11, 9.9, 6.5·10⁻³ | 78, 92, 102 | 0.1058; – | 0.07 |
| E/188 | 1.526, 1.526 | 11, 3.8, 1.5·10⁻³ | 21, 25, 29 | 0.1360; 0.1247 | 0.03 |
| E/97 | 1.415, 1.415 | 7.1, 2.4, 1.1·10⁻³ | 39, 48, 60 | 0.1256; 0.1214 | 0.003 to 0.008 |
| E/57 | 1.146, 1.146 | 12, 2.3, 1.2·10⁻³ | not converged | 0.0624; 0.0625 | 2·10⁻⁴ |

- E/57 agrees with the known family with ∂_z (exponent a in (0,1)). The others show that ring-singular solutions exist without ∂_z, at unequal rates too.
- The residual on a finer grid stays of order 0.1 to 3 for all of them. It is concentrated at the equator. None is smooth at N.
- The region κ > 1, which was "as good as not searched", now has 251 seeds with unequal rates and a clear type of minimum. **In every run with small residual and both rates above 1, the solution is singular at the equator of N.** I have no proof that this must be so.


---

## 6. Mechanism

### 6.1 A rigidity theorem from the exterior
In Kasner, O lies on a spacelike singular hypersurface. The homothety contracts this hypersurface to O. Then scale invariance and regularity of the asymptotic data at O leave no freedom. This is a nonlinear argument. It needs neither the axis nor closeness to a known solution.

> **Theorem B [PROVED].** *Let g be vacuum on (0,t₀)×B, B a ball around x = 0 in ℝ³, with*
>  (6.1) g = −dt²+Σ_{i,j} t^{p_i(x)+p_j(x)}(δ_ij+e_ij(t,x))ω^i⊗ω^j,
> *ω^i a C² coframe on B, p_i continuous with Σp_i = Σp_i² = 1 and p_i < 1, and e_ij → 0 as t → 0, uniformly in x near 0. Let K = t∂_t+ξ^a(x)∂_a, L_Kg = 2g, and let the flow φ_s of ξ contract B to 0 as s → −∞. Then e = 0, the p_i are constant, and g is exactly a Kasner metric.*
> *The same holds for one discrete map Φ = (μt, φ(x)), Φ\*g = μ²g, 0 < μ < 1, φ a contraction of B to 0 (echoing case).*

*Proof.*
1. *Exponents.* The leading order of L_Kg = 2g at t → 0 gives p_i∘φ_s = p_i. Since φ_s(x) → 0 and p_i is continuous, p_i = p_i(0).
2. *Coframe.* It also gives L_ξω^i = (1−p_i)ω^i if the p_i are distinct. If p₂ = p₃ = p, it gives L_ξh = 2(1−p)h for h = ω²⊗ω²+ω³⊗ω³. So t^{p_i}ω^i has weight 1.
3. *No correction.* So the e_ij (in the case of equal exponents: the norm of e) are K-invariant functions: |e|(t,x) = |e|(e^st,φ_s(x)). The right side tends to 0 as s → −∞. **So e = 0 exactly.**
4. *Structure functions.* Let dω^i = ½ΣC^i_{jk}ω^j∧ω^k. C^i_{ik} has weight −(1−p_k) < 0. A continuous function of negative weight is unbounded near x = 0 unless it is zero. So C^i_{ik} = 0. For {i,j,k} = {1,2,3}, Σp = 1 gives C^i_{jk} the weight −2p_i. Exactly one exponent is negative, p₁. So only C = C¹₂₃ can remain, with weight 2|p₁|, and ω², ω³ are closed.
5. *Vacuum.* Now R₁₁ in the unit frame is exactly ½C²t^{2p₁−2p₂−2p₃} (`thmB.py`; ω¹ = dx₁+α, dα = Cω²∧ω³, so no derivative of C enters). So C = 0.
6. All ω^i are closed: ω^i = dx_i. The only case of equal exponents is p₂ = p₃ = 2/3. There, in steps 4 and 5, the derivative of h along the vector dual to ω¹ has weight −(1−p₁) < 0, so it is 0. The Gauss curvature of h has weight −2(1−p) < 0, so it is 0, and h = dx₂²+dx₃². ∎

- **Corollary.** *A smooth homothetic or echoing vacuum vertex whose exterior ends near O at a spacelike singularity with Kasner-like asymptotics (6.1) is a Kasner vertex. So it has a second Killing field, and it is hidden* ([VV] Proposition 3 in VACUUM_VERTEX.md).
- The theorem uses only the region near t = 0. The solution on P∪N is then determined where the metric is analytic, or by the domain of dependence.
- *Scope.* Regular data at O are essential. A nonsymmetric solution must have asymptotic data that are discontinuous at O, or a different exterior end. For g_ε with ε ≠ 0 and for g_j the end is different: a singular line or a horizon, with C¹₂₃ ≠ 0 of weight 2/3. This is the term S = ε(x²+y²) of EXACT_CATALOGUE 2.2, and it agrees with step 4.
- [Rep] 丑10 uses the linear form of this argument for perturbations of Kasner. The nonlinear statement was not seen there.

### 6.2 First failing line of (S)
> **[OPEN]** *The exterior of a smooth nonflat homothetic axisymmetric vertex ends near O in one of these ways: (6.1); or the ends of g_ε, g_j.*

- With such a list, Theorem B and its analog at a singular line or at a horizon would prove (S).
- The list is not available. In particular, a visible vertex has a regular future cone instead of such an end. So (S) contains the visible case, and Theorem B gives nothing there.
- The bifurcation result removes all solutions near the known families on analytic curves. No global identity that I know connects a distant solution to them. The identities of [C], EXTERIOR.md, and BOTH_CONES.md give one number for each solution, while a solution depends on two functions on the axis. Index 0 ([VS] Section 2) gives isolated solutions, not absence.
- A continuation argument needs (i) a parameter and (ii) compactness of the set of smooth solutions. The vacuum equations have no parameter, and (ii) is lemma L2/L3 of TOP_DOWN.md.

### 6.3 An exact relation on the axis
On the axis put ψ = f+iΩ, where f is the boost part and Ω the rotation part of ½dK♭. Then dψ is the Weyl component Ψ₂ contracted with K, and κ_N = 1+f_N, κ_S = 1−f_S (with the orientation for which Kasner has f_N = −1/3, f_S = 1/3). On g_ε [SYMBOLIC, `axisrot.py`]
 (6.2) ψ = −(4/3)(1+iε)z/η⁴, so ψ = ∓(1+iε)/3 at the two poles.
- **Correction to [Rep] 丑9 Proposition 2.** It states that the rotation rate of K is constant along the axis, so that it has equal values at the two poles. By (6.2) the values on g_ε are opposite, −ε/3 and +ε/3, with the rate defined by ½dK♭. The change of Ω along the axis is the magnetic part of Ψ₂, which is not zero on g_ε. I did not use that proposition as a check.

## 7. Prior work
Read: [Rep] R2 files 丑9 to 丑12, 辰12, 辰13 (full text, 31 December 2026), and the files of this project named in the text. No new general literature search was made. **No claim of novelty.** Theorem A extends statements of [H] and [Rep]. Theorem B is short and uses only scaling; related statements for Kasner-like (velocity-dominated) singularities can exist.

## 8. Points for a second reader
1. Theorem A, step 1: the bounded evolution operator modulo gauge is [Mod] Theorem 2, not refereed. The closure of the gauge solutions is not discussed here either.
2. Theorem A, step 4: regularity on the axis of the transformed perturbation.
3. Theorem B: the hypothesis that K has the form t∂_t+ξ(x)∂_x. It holds if t is the proper time to the singular set and the lines x = const are its unique maximal geodesics.
4. Section 2.2: the normal form at the pole beyond leading order.
5. Section 5: the interpretation of the ring.
6. The numerical search is not a proof of absence. Not covered: solutions that need a degree above 8 for a first approximation, small basins of attraction, κ_N = κ_S below 1 at rates other than the listed ones (the free search of [VS] covers part of this), and rates κ_N+κ_S = 2 with curvature.
7. 5.1: the type of the ring singularity.

## 9. Final statement
**(S) does not close.** A counterexample must be a solution that no analytic curve of solutions connects to g_ε or g_j (Theorem A), or to flat space with K without a boost ([C] 2.4; for K with a boost I did not check this), and whose exterior does not end in a regular Kasner-like singularity. The four new batches and the two earlier searches found no such solution.
