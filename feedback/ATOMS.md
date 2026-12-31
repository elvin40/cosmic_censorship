# Search for variables in which convexity follows from composition rules (2026-12-30)

Notation as in CONVEX_PROOF.md: y = label of the outgoing cone, v = label of the ingoing ray, K, λ = ∂_vr = e^{−K}, h, φ, θ = h − φ, M = 2m, μ = M/r. Also: C(y) = e^{−K(y,y)}, L = log g = ∫_y^vθ²λ/r, c = Cg, ν = −∂_yr = c(1−μ), b = λ/(1−μ), Z = log(b(0,v)/b(y,v)) (the outgoing flux integral), q = −∂_y∂_vr = λcM/r². Subscript 0 = first cone y = 0.
Labels: PROVED (proof given here), NUMERICAL (double precision, not certified), REFUTED (numerically, or by proof where stated), OPEN. One author, no second reader. Scripts and logs: `atoms/`.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **No closed system was found.** Convexity of K, or concavity of r, is not proved here. | OPEN |
| 1.2 | **K(y,v) is not convex, and λ(y,v) is not concave, in h₀ at all fixed labels**, even for data with all rays arriving. Two explicit smooth data are a counterexample (Section 3). This corrects CONVEX_PROOF.md 1.8 and the λ part of assumption (C) in SHARP.md. | REFUTED (numerically; the first-cone part is one integral) |
| 1.3 | The counterexample has y > 0 very small and v large. K at arrival, K(V,V), and r at all labels pass there. | NUMERICAL |
| 1.4 | **The best quantity is S = v − y − r. The function √S is convex in all tests** (Section 4). This is stronger than concavity of r. | NUMERICAL |
| 1.5 | If √S is convex at all labels, then r is concave, and K(V,V), √K(V,V), and √(1−e^{−K(V,V)}) are convex. Concavity of r alone gives (C1) and (C2) at arrival. | PROVED (4.2) |
| 1.6 | √S is convex at first order in y for all C¹ data, at leading order in the amplitude at all labels, and for null dust at any strength (√(r̄−r), Theorem 2). | PROVED (4.3 to 4.5) |
| 1.7 | r and ψ = rφ solve the same linear equation: r_yv = −𝒮r, ψ_yv = −𝒮ψ, 𝒮 = λcM/r³. This is false with a mass term. | PROVED (5.1) |
| 1.8 | Nearly closed statement: interpolation linear in (rφ, r) on each cone is monotone in y for the target r(Y,V), except in 2 of 120 pairs. For λ(V,V) it fails in 3 of 120 pairs, by at most 3.8 % (5.3). | NUMERICAL |
| 1.9 | A mass term destroys all survivors (Section 6). | NUMERICAL; leading order PROVED |
| 1.10 | The multivariate form of the positivity conjecture (P) is false, already for two increasing profiles at fourth order (7.3). | REFUTED (numerically) |
| 1.11 | sup of μ over the past of (y,v) is quasi-convex in all tests, although it is not convex (7.2). | NUMERICAL |

1.12 **Plain meaning.** The area radius, not the blueshift integral, is the right variable inside the solution. The convexity of dispersal would follow from one statement about the radius. That statement survives all tests and is proved in three limits. The rules of convex composition alone do not prove it, because the pointwise source has the wrong sign in small regions.

## 2. Library and test

2.1 **Library** (`scan.py`): 2018 quantities at each label.
- Monomials r^pλ^a(1−μ)^kg^eM^m and the same with c in place of g; p from −2 to 2, a, k, e in {−1,0,1}, m in {0,½,1,2}; and logarithms.
- 108 flux integrals ∫W dL (ingoing flux on cones) and ∫W dZ (outgoing flux on rays), W = r^pλ^a(1−μ)^kc^e. Also their square roots and e^{−·}.
- Combinations M + t(M₀−M), b(M + t(M₀−M)), L + tZ, K + tL, K + tZ, K + t log(1−μ), K + tμ, r + tM. The value t = 2 of the first is the total energy if outgoing energy is counted as reflected through the center. That is the only test of the reflected picture. I did not evolve a doubled domain.
- |θ|, φ, h, K_y, central clock U, suprema over the past.

2.2 **Data** (`flds.py`): 360 pairs on [0,1], six families, amplitudes 0.15 to 0.999 of threshold; a third far apart, a third close together, a third on one line through 0. 820 labels, 321 and 641 rays, all pairs at both resolutions. **No midpoint collapsed.**

2.3 **Extra pairs** (`focus.py`): 120 pairs within 1e−2 to 1e−5 of threshold on a clustered grid, and 80 pairs that vary slowly in log r over many scales. 401 and 801 rays each. Labels with K > 10 are excluded, since the last ray is then singular on the grid.

2.4 **Measure.** D = Q(h₁) + Q(h₂) − 2Q(midpoint). "Violation" = max(−D)/max|D| over the labels of a pair, worst pair. "Local" = −D divided by |Q(h₁)−Q_mid| + |Q(h₂)−Q_mid|. In 2.2, square roots of very small numbers show rounding errors (local up to 0.2, share of the maximum below 5e−4). They vanish when 1−λ is computed without cancellation (`focus.py`).

## 3. K and λ at fixed interior labels: counterexample

3.1 **First cone [PROVED].** K_y(0,v) = (g₀(v) − ḡ₀(v))/v. For one inner impulse with L₀ = x² and a far weaker outer impulse with L₀ = z², at radii c₁ = εc₂, the value at c₂ is proportional to
 (3.1) f = e^{x²+z²} − ε − (1−ε)e^{x²}.
- For ε → 0: f = e^{x²}(e^{z²}−1), and for small z the Hessian determinant has the sign of 1 − 2x². So f is not convex if x² > ½.
- So for smooth data close to this limit, K(y,v) is not convex for small y. These narrow pulses may collapse later. Check: `spike.log`, two smooth pulses, μ = 0.54 on the first cone; eigenvalue ratio −0.033, equal at 421 and 846 rays.

3.2 **Data that disperse** (`logpair.py`) [NUMERICAL]. L₀ > ½ does not need strong fields. A field φ ~ x log r over many scales has small μ, and L₀ grows with the number of scales. Take h₀ = x(rφ₁)′ + z·exp(−((v−1)/0.05)²), φ₁ = ½log((r²+10^{−16})/(r²+2.5·10^{−5})), V = 1.3, with (x,z) = (0.3816, 0.56) and (0.3384, 0.84), and the midpoint (0.36, 0.70).
- All rays up to V arrive for all three data. sup μ = 0.127, 0.148, 0.115.

| y | (K₁+K₂−2K_m)/K_m at v = V | same for S = V−y−r | same for √S |
|---|---|---|---|
| 1e−8 | **−0.0136** | 0.054 | 0.0141 |
| 1e−7 | 0.0009 | 0.041 | 0.0105 |
| 1e−6 | 0.0185 | 0.030 | 0.0073 |
| 1e−3 | 0.079 | 0.016 | 0.0064 |
| arrival | 0.213 | – | – |

- 550, 1099, and 2198 rays agree. Direct integration of K_y(0,V), without evolution: −0.01812 at three step sizes.
- 1−λ has the same sign as K here, because K is about 1e−9. So λ is not concave.

3.3 **Consequences.**
- An induction in y cannot use "K(y,·) is convex" or "λ is concave". This excludes all closed systems that contain these quantities.
- (C) of SHARP.md asks that λ(y,V;·) is concave on the whole data space. This is refuted. Statements that use only lines through 0 are not affected by this example. K at arrival is not affected.
- The random tests did not find this example, including the 80 pairs of 2.3. **So "no violation in the tests" is weak evidence at interior labels.**

## 4. The quantity S = v − y − r

4.1 **Survivors.** Columns: 360 pairs (violation at 321 and 641 rays), hard pairs of 2.3 (worst local violation), counterexample class of 3.2.

| quantity | sign | 360 pairs | hard pairs | class of 3.2 | verdict |
|---|---|---|---|---|---|
| r, log r, 1/r, U, log((v−y)/r) | r, log r, U concave; the others convex | ≤ 5e−10 | 0 | r passes; others not tested separately | survives |
| **√(v−y−r)**, √(v−r) | convex | rounding only | 0 | √(v−y−r) passes | **survives, strongest** |
| K(V,V), √K(V,V), √(1−λ(V,V)), √(1−λ(V,V)^{3/2}) | convex | K, √K, √(1−λ): rounding only | 0 | K(V,V) passes | survives |
| √(1−λ(V,V)²) | convex | not tested | 0.087 (41 pairs) | – | refuted |
| log(r−M) | concave | 0 | 0 | not tested | survives |
| √(r²−M²) | concave | 0 | 0 | not tested | survives |
| √(r−2M) | concave | 0 | 1.0 (3 pairs) | – | refuted |
| K, −λ, √K, √(1−λ) at labels y < v | convex | ≤ 2e−11, or rounding | 0 | **fails** | refuted (Section 3) |
| K − log(1−μ) | convex | ≤ 3e−10 | 1.0 (2 near, 3 to 6 log pairs) | passes | refuted |
| K + ½L, K + L, K + log ḡ, L + Z, L + 2Z, L + 3Z | convex | 0 at 321 rays, 3e−3 to 2e−2 at 641 (one pair near threshold) | K + L: 1.0 | – | refuted |

- Logarithms and products that contain a factor r^{−1} or r^{−2} also survive in the full lists (`survivors_321.txt`, `survivors_641.txt`). There the convexity of 1/r near the center hides the other factor. They give no new information.
- Quantities that fail clearly: M, √M, bM, √(bM), b, M₀−M and its root, μ, Z, K_y, ν, rν, r(1−λ) and its root, all 108 flux integrals and their roots, all combinations M + t(M₀−M). So **no version of the square root of the energy is convex**, with outgoing flux added, subtracted, or reflected.

4.2 **Proposition 1 [PROVED].** (i) If √S is convex in the data, then r is concave. (ii) If r(y,v) is concave for all y < v ≤ V, then λ(V,V) is concave, K(V,V) is convex, and U(V) is concave. (iii) If √S is convex for all y < v, then √(1−λ(V,V)) and √K(V,V) are convex.
- *Proof.* (i) The square of a nonnegative convex function is convex. (ii) r(y,V)/(V−y) → λ(V,V) as y → V, and limits of concave functions are concave. −log is convex and decreasing, and U = 2∫λ(v,v)dv. (iii) S(y,V)/(V−y) → 1−λ(V,V). For the last claim K = −log(1−n²), n = √(1−λ). The function (−log(1−n²))^{1/2} is increasing. It is convex because, with f = −log(1−u), u = n², the condition 2ff″ ≥ f′² is f ≥ u/(1+u), which holds. ∎

4.3 **First cone [PROVED].** S = y(ḡ₀(v)−1) + o(y). The function √(ḡ₀−1) is convex in h₀, for all C¹ data.
- *Proof.* n(w) = L₀(w)^{1/2} = (∫₀^wθ₀²dr/r)^{1/2} is a seminorm. (e^{n²}−1)^{1/2} is increasing, and convex: the condition is e^u(1+u) − 1 − 2u ≥ 0 with u = n², true since e^u ≥ 1+u. ḡ₀−1 is the mean of e^{L₀}−1 over [0,v], so its root is an L² norm of nonnegative convex functions. ∎
- This is a composition proof. K_y(0,v) has no such proof, by 3.1.

4.4 **Weak field [PROVED].** At second order in the amplitude, S = ∫_y^v∫₀^y(w−y′)^{−2}∫_{y′}^wθ_{y′}²dw′dy′dw, with θ_{y′} linear in h₀. This is a nonnegative quadratic form. So √S is a seminorm at leading order.

4.5 **Theorem 2, null dust [PROVED].** In the setting of CONVEX_PROOF.md 3.1 let r̄ = r₀ + (v−v₀)/2 be the vacuum solution. On the convex set of untrapped data, T = √(r̄−r) is convex in the wave amplitude a. This contains Theorem 1 there.
- *Proof.* Put α = (2m)^{1/2}, a norm. T² = r̄−r solves (T²)_v = α²/(2(r̄−T²)), T(v₀) = 0. Where T > 0, T_v = F(α,T) = α²/(4T(r̄−T²)). The denominator 4T(r̄−T²) is concave in T ≥ 0 and positive. So F is jointly convex, as quadratic over a positive concave function, and it increases in α.
 - Let w = (1−t)T₀ + tT₁. Then w_v ≥ F((1−t)α₀+tα₁, w) ≥ F(α_t,w). If one of the T_i is 0, then its α_i is 0, and the inequality holds as a limit. So (w²)_v ≥ α_t²/(2(r̄−w²)), w(v₀) = 0. This equation is regular in w². The comparison theorem gives w ≥ T_t. ∎
- Check: 199 random pairs, smallest (average − midpoint) = −3e−26 (`share.log`).
- **Answer to question (b):** in the dust limit r̄ − r is the integral of α²/(2r). For the field the corresponding quantity is S, the integral of 1−λ. √S is the quantity with the right limit that stays convex with outgoing flux in all tests.

4.6 **Local search for a violation of 1.4** (`attack.py`): 12 chains, 350 steps, data and direction free in 12 functions (cosines or logarithmic scales), 0.4 to 0.97 of threshold. The quantity (S·S″/S′² − ½)/max S must be ≥ 0. Smallest values: 7e−5 to 2e−3 for cosines, 0.034 to 0.10 for logarithmic scales, all positive, confirmed at 241 and 481 rays. The infimum 0 is expected for weak local fields, since √S is then linear along h. No violation.

4.7 **Answer to question (a).** r is concave in all tests, at all labels, also on the cones after the pulse has passed the center. Also without dispersal: 60 pairs each at distance 0, 3, and 30 pulse widths, amplitudes up to 2.5 thresholds, only μ < 0.9 up to (y,v) required. Five suspicious pairs were refined up to 800 cells and show no violation (`beyond.py`, `beyond2.py`). The first output of beyond.py includes under-resolved trapped regions and must not be used alone.

## 5. Closure

5.1 **The linear equation [PROVED]** (`sym.py`; from r r_yv + r_yr_v = −λc and the wave equation). For u = (r, ψ), ψ = rφ:
 (5.1) u_yv = −𝒮u, 𝒮 = λcM/r³ ≥ 0.
- With a mass, r_yv = −𝒮r + m²λc φ²r and ψ_yv = −𝒮ψ + m²λc(φ²−1)ψ. So the common linear equation is lost.
- u = 0 at the center. On the first cone r_v = 1, and ψ_v = h₀ is linear in the data. In null dust the amplitude is ψ_v. This singles out (ψ_v, r_v) = (hλ, λ) as linear coordinates on each cone.

5.2 **Exact form of the remaining inequality [PROVED].** r is fixed at y = 0, so S = ∫∫q over the rectangle [0,y]×[y,v]. So r is concave if and only if
 (5.2) ∫₀^y∫_y^v D²q dv′dy′ ≥ 0 for all y < v, q = λcM/r².
- The integrand has both signs. Its negative part is at most 1.2 % of its positive part, and zero in the median (90 pairs, 321 and 641 rays). The pointwise minimum is −0.05 of the maximum (`share.log`).
- **So q is the single offending term, with small negative parts.** All other steps are positive integration.
- Relative error of the identity on the grid: median 8e−6, largest 2e−3, at 641 rays.

5.3 **Nearly closed system** (`interp2.py`, `interp3.py`). Let s₁(y), s₂(y) be the states of two solutions on cone y. Take the midpoint state in the coordinates (ψ_v, r_v), and evolve it from cone y. Let E(y) = −r(Y,V) of the result. Then E(0) belongs to the midpoint datum, and E(Y) is the mean of −r. So **if E is nondecreasing in y, then r(Y,V) is concave [PROVED, trivial].** This is an induction in y with one-step inequality "evolve then average ≥ average then evolve", tested only through r.

| h averaged with weight λ^a (a = 1: linear in (ψ_v, r_v)) | r(Y,V), 10 targets, 120 pairs: worst decrease/total | λ(V,V): worst | pairs below −1e−3, λ(V,V) |
|---|---|---|---|
| a = 1 | −0.0075 (pair 0), −0.0003 (pair 84), then 0 | −0.037; −0.038 at 401 rays | 3 |
| a = 0.7 | −0.0020 (pair 0) | −0.019 | 2 |
| a = 0.6 | −0.0005 | −0.0115 | at least 4 |

- Averages of λ^p with p ≠ 1 fail much more often for r (p ≤ ½: 54 of 60 pairs; `interp.log`).
- The failures do not decrease with resolution. The worst pair has both data within 1 % of threshold and far apart. So the statement is false as it stands, with a small defect.
- For arbitrary pairs of cone states, not produced by evolution from r_v = 1, r(Y,V) is not jointly concave in (ψ_v, r_v): 21 to 35 violations in 240 pairs. So an induction hypothesis must also contain a relation between the two states.

5.4 **Search for a compensating function** (`lp.py`, `lp2.py`). Want G(local variables) with ν + G_y convex at each label, −G convex, G(y=0) convex.
- The first run found the trivial solution G = r. Do not use `lp.log`.
- Nontrivial version: D²(ν+G_y) ≥ −κD²r with κ > 0. 46 functions of (r,λ,μ,L,Z,K,C,M), 360 pairs. The largest κ falls with the number of training pairs: 0.017, 0.010, 0.0038, 0.0023 for 20, 60, 120, 240 pairs. Each solution has violations on new pairs (worst 0.044 at 240). So **no such G was found in this span**, and the trend suggests κ = 0.

5.5 **Derivatives of the library** (`deriv.py`, 150 pairs). For which Q is ∂_yQ or ∂_vQ of one curvature sign at all labels? Apart from factors r^{−2} near the center, only U (in y), and r (in v, the statement on λ, false by Section 3). So no quantity of the library has a one-step closed equation in y.

5.6 **What theorem would follow.** If (5.2) holds for all data in D⁰, then K(V,V) is convex and e^{−K(V,V)} is concave by Proposition 1. With the extension theorem of arXiv:2610.20469, D⁰ is then convex (PAIRING.md 7.2). **The single remaining inequality is (5.2)**, or its stronger form: √S convex.
- Consequence for a proof: positive integration must be used over the whole rectangle, not on one cone or one ray. The negative parts of D²q come after larger positive parts.

## 6. Negative control: massive field (`mass.py`) [NUMERICAL]

6.1 Field equation □φ = m²φ, Ric = 2dφdφ + m²φ²g. The code with m = 0 agrees with the massless code (difference 2e−3 at 161 rays). It has no independent check for m > 0. About 60 pairs, 201 rays, length of the data 1. Number of pairs with violation above 1e−3:

| quantity | m = 0 | m = 2 | m = 5 | m = 10 | m = 20 |
|---|---|---|---|---|---|
| r concave | 0 | 27 | 51 | 57 | 58 |
| √(v−y−r) convex | 0 | 37 | 45 | 41 | 20 |
| K(V,V) convex | 0 | 26 | 43 | 53 | 58 |
| √(1−λ(V,V)) convex | 0 | 34 | 41 | 40 | 21 |
| K − log(1−μ) convex | 0 | 24 | 41 | 53 | 50 |
| log(r−M) concave | 0 | 24 | 41 | 51 | 50 |
| interpolation (5.3), r | 0 | 15 | 29 | 42 | 52 |
| interpolation (5.3), λ(V,V) | 2 | 24 | 42 | 47 | 55 |

- Square roots are not defined where 1−λ < 0. Those labels are left out, which explains the lower counts at m = 20.
- No survivor passes the control. So a proof of 1.4 must use masslessness, for example through (5.1).

6.2 **Reason at leading order [PROVED].** ḡ₀ = 1 + (1/v)∫₀^v(L₀ − m²r²φ₀²)dr at second order. This form is indefinite (constant φ₀ gives a negative value). r = v − yḡ₀ + o(y) is concave at leading order only if the form is nonnegative. So concavity of r fails for every m > 0 and arbitrarily small data.

## 7. Other questions

7.1 **Other data variables (question c)** (`vars.py`, K(V,V), 160 pairs, 321 and 641 rays).

| data variable | result |
|---|---|
| h′² with h′ ≥ 0 | REFUTED: 62 negative of 137, and 23 midpoints collapse. PROVED at leading order: (6.1) of PAIRING.md contains (∫√f)², which is concave in f = h′² |
| θ₀² with θ₀ ≥ 0 | convex in all 160 pairs (NUMERICAL) |
| log h′ with h′ > 0 | K is convex, and log K is convex, in all 160 pairs (NUMERICAL). At leading order PROVED: K₂ is a sum of log-convex functions |
| comparison with ∫abs(h′) | K(∫abs h′) ≥ K(h) fails in 9 of 160 pairs, by at most 0.9 % |
| increasing or decreasing rearrangement of h | no order (both signs) |

- **Weak-field theorem for θ₀² [PROVED].** For θ₀ ≥ 0, K₂ is a convex function of θ₀².
 - *Proof.* θ_y(w) = θ₀(w) − (y/(w−y))∫_y^wθ₀ds/s (checked to 2e−7). In ∫_y^Vθ_y²dw the coefficient of θ₀(s)θ₀(w), s < w, is −2y/(s(w−y)) + (2y²/(sw))(1/(w−y) − 1/(V−y)). It is ≤ 0 because y ≤ w. The diagonal part is linear in θ₀². The function −√(FF′) is jointly convex. Integrate with weight (V−y)^{−2}. ∎
- So the flux on the first cone is a possible variable if the sign of θ₀ is fixed. CONVEX_PROOF.md 3.3 (ii) concerns the variables (2m, r), not this.

7.2 **Quasi-convexity (question d).** Q = sup of μ over the past {y′ ≤ y, v′ ≤ v}. {Q < 1} is the set without trapped sphere up to (y,v).
- Q(midpoint) ≤ max(Q₁,Q₂) with excess at most 2e−16 to 4e−15, on all pairs of Section 2. Q is not convex: violation 0.085 on the first cone (pair 23), equal at both resolutions.
- For data that are only regular, it is false for the levels Q ≤ m with m > 1−e^{−1/2} = 0.393 on the first cone [PROVED in the limit of two impulses]. With the notation of 3.1 the set is x² ≤ ℓ, z² ≤ ℓ + log(1−ε(1−e^{−x²})), ℓ = −log(1−m). The boundary z(x) is strictly convex for x² > ½ and small ε, so the set is not convex.
- For dispersing data near the class of 3.2, no example was found: the four cases in `supmu.log` do not disperse and show no violation on the first cone.
- K(V,V) stays the better quantity for dispersal: it is convex in all tests.

7.3 **Mixed derivatives at zero amplitude** (`multi.py`, `multi2.py`). W = 1−e^{−K}, h₀ = Σa_if_i.
- *General profiles:* a mixed coefficient is negative at second order for 39 of 40 pairs. This is trivial, since f and −f are allowed.
- *Increasing profiles, second order:* all coefficients ≥ 0 [PROVED, by (6.1) of PAIRING.md].
- *Increasing profiles, fourth order:* **false.** f₁, f₂ = ½tanh((v−v_i)/0.03), v_i = 0.0809, 0.2800, at arrival of v = 0.29:
 W₂ = 0.00464a⁴ − 0.000201a³b + 0.00307a²b² + 0.00085ab³ + 0.00354b⁴ (401 rays; the a³b coefficient is −0.000223, −0.000206, −0.000201 at 101, 201, 401).
- With six steps, all six random sets have a negative coefficient of degree 4 (relative size −0.0026 to −0.048). For two random increasing profiles, 1 of 40 pairs.
- So 1−λ is not absolutely monotone on the cone of increasing data. The one-variable conjecture (P) is not affected.

## 8. Recommendation

- 8.1 Replace the target "K convex at fixed labels" by "r concave" or "√(v−y−r) convex". Replace the second part of (C) in SHARP.md, and check which proofs there use directions other than lines through 0.
- 8.2 Use (5.1): D²r solves (D²r)_yv + 𝒮D²r = −(r D²𝒮 + 2D𝒮Dr). The same operator acts on D²ψ. A proof needs a comparison principle for this operator with zero values at the center, and a bound of the negative parts of D²q by the positive parts in the rectangle.
- 8.3 First test case: the fourth-order term of S in the amplitude at fixed labels. By 4.6 the margin there tends to 0 only with the amplitude.

## 9. Not checked

- 9.1 No second reader. Read first: 4.2, 4.3, 4.5, and 7.1.
- 9.2 The random families missed the counterexample of Section 3. Other special families can exist that refute 1.4 or 1.8.
- 9.3 All tests of 1.4 use one scheme (that of `review_scan/dn.py`). An independent code was not used.
- 9.4 5.3 uses 21 cones and 10 targets. Pair numbers refer to the seeds.
- 9.5 The reflected picture was tested only through 2.1. Free sums of many library terms were tested only in 5.4.
- 9.6 No literature search was made.

## 10. Files (`atoms/`, about 30 MB; run inside the folder after `. ./env.sh` with `$PY`)

flds.py (fields, data), scan.py and summ.py (2, 4.1; per-pair files in res/), deriv.py and sumd.py (5.5; resd/), focus.py (2.3), zoom.py (rounding), logdata.py, logpair.py, and spike.py (3), beyond.py and beyond2.py (4.7), attack.py (4.6), sym.py (5.1), share.py (5.2, 4.5), interp.py, interp2.py, and interp3.py (5.3), lp.py and lp2.py (5.4), mass.py (6), vars.py (7.1), supmu.py (7.2), multi.py, multi2.py, and ser.py (7.3), with logs. dn.py and ser.py are copies.
