# Monotonicity of the positivity margins in the cone label (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, data s·h on the first cone, σ = s². Labels (y,v), x = v−y. λ = ∂_v r = e^{−K}, w = 1−λ = Σ c_n σⁿ, f = w/σ. A prime on c_n is ∂_y at fixed v. In Section 5, D is the spacetime dimension.
- R₃ = c₁c₃/c₂², R₄ = c₁²c₄/c₂³, Q = c₁c₃ − ½c₂², ξ = c₂/c₁.
- S₃ = c₃ − c₂²/(2c₁) = Q/c₁. With m_k = k!c_{k+1}, 2S₃ is the last pivot of the Hankel matrix (m_{i+j}) of size 2. 24·S₅ is the last pivot of size 3.
- (B): w/σ = ∫e^{σl}dμ(l), μ ≥ 0. (E): s∂_sK ≥ 2(e^K−1), the ordering.

Labels: PROVED, EXACT (rational arithmetic), NUMERICAL (double precision), REFUTED, FORMAL, OPEN. One author, no second reader. Files: `monotone/`.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | R₃ and R₄ increase in y at fixed v. | **REFUTED**, EXACT (2.1); also NUMERICAL on two grids for a pulse, a packet, two pulses, and slow data (2.3) |
| 1.2 | The weaker statement: S₃ (or Q) increases in y at fixed v. | **REFUTED**, EXACT (2.1) |
| 1.3 | The same for the size 3 pivot S₅, for c₂, c₃, c₂/c₁, c₂/c₁², and for the size 2 pivot of the shifted matrix (m_{i+j+1}). | REFUTED, EXACT (2.2) |
| 1.4 | The same at fixed x = v−y, and for the coefficients at fixed area radius. | REFUTED, EXACT (2.2). At fixed area radius even R₃ ≥ ½ is false |
| 1.5 | The failure is large. With a small core and an outer pulse, S₃ falls by a factor of **20** along one ray. c₂ falls by 2.9 and c₃ by 20. | NUMERICAL, three grids (2.4) |
| 1.6 | True: c₁′ = P(y,v)/(v−y)² ≥ 0. Also K_y ≥ 0. And S₃ increases for 0 < y < y₀(h,v). No other tested quantity is monotone. | PROVED (3.1, 3.4) |
| 1.7 | **Limit at the diagonal.** w_y/(v−y) → (σ/12)·e^{K}·(b + σB₁ + σ²B₂ + …)² for y → v. b = h₀′(y) is free, and B₁, B₂ depend on the earlier evolution. | PROVED, checked in exact arithmetic (4.1) |
| 1.8 | Consequence: no function Φ(c₁,c₂) with ∂Φ/∂c₂ ≠ 0 is monotone in y for all data. S₃ fails exactly under condition (4.3). | PROVED (4.3, 4.4) |
| 1.9 | The central lapse factor cancels out of the ratios. | REFUTED, algebra (3.3) |
| 1.10 | **Dimension control.** Q ≥ 0 itself is false in D = 7 and D = 8, although c₂ > 0 there. | **EXACT** (5.2) |
| 1.11 | **Smaller target.** Log-convexity of w/σ in σ at a label implies (E) there. All other Hankel conditions are unnecessary, because W₄ > 0 is known at all labels. | implication PROVED, given SQRTS.md Theorem 1 (6.1) |
| 1.12 | Positivity: Q ≥ 0, (B), and (E) for D = 4. | OPEN. No violation of R₃ ≥ ½ or R₄ ≥ 1/6 in new searches (2.5) |

**Plain meaning.** The observed monotonicity is an accident of five simple profiles. It is false, and natural repairs of it are false as well. While a small core falls in, it adds a large positive amount to the higher coefficients on distant rays. When the core is reflected at the center, most of this amount is taken back. The sign survives only for the total. So this route does not prove the ordering. The ordering itself is not refuted.

## 2. Tests

2.1 **Exact counterexamples** (`formulas.py`, `cex.py`; engine `posrep/exactser.py`).

*(a) One label where everything decreases.* h = −9v − 6v² + 26v³ + 8v⁴ − 18v⁵, ray v = 1:

| y | R₃ | R₄ | Q | S₃ | signs of ∂_y |
|---|---|---|---|---|---|
| 0.97 | 1.197576465 | 1.706755120 | 10.42770504 | 5.166981020 | +, +, +, + |
| 0.99 | 1.197665780 | 1.706783495 | 10.42897988 | 5.167590688 | −, −, −, − |
| 1 | 1.197655729 | 1.706706454 | 10.42893409 | 5.167563760 | |

*(b) A drop far from the diagonal.* h = 512v − 3144v² + 8800v³ − 12288v⁴ + 8192v⁵ − 2048v⁶, ray v = 1:

| y | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 |
|---|---|---|---|---|---|---|
| S₃ | 3852.23 | **3916.63** | 3878.01 | **3856.11** | 3879.25 | 3960.14 |
| R₃ | 1.3912 | 1.5337 | 1.5829 | 1.5975 | 1.5904 | 1.5603 |

*(c) Core and ramp.* h = v + 10(1−v)¹², ray v = ½: ∂_yR₃ = −5.3·10⁻⁴ at y = 0.35 and −5.6·10⁻⁴ at y = 0.40.

2.2 **Random exact suite** (`suite.py`). 1130 polynomials of degree 2 to 6, ray v = 1 (no restriction, by dilation), 22 labels each. Number of data with a negative derivative at some label:

| quantity | fixed v | fixed x | fixed area radius |
|---|---|---|---|
| c₁ | **0** | 391 | **0** |
| c₂ | 86 | 315 | 229 |
| c₃ | 48 | 222 | 853 |
| c₂/c₁ | 1077 | 786 | 1042 |
| c₂/c₁² | 1130 | 1130 | 1130 |
| R₃ | 226 | 818 | 1028 |
| Q | 1 | 285 | 1042 |
| S₃ | 5 | 205 | 1055 |

- So S₃ and Q at fixed v were the best candidates. Random tests almost miss their failure.
- *Fixed area radius* means: w(y(r,σ),v;σ) is expanded in σ at fixed r, and the derivative is taken toward decreasing r. At first order this is the same as fixed v. There c₁c₃ takes both signs. So the coefficients have the positivity only at fixed Bondi label.
- For one amplitude, area radius on an ingoing ray is only another parameter for y, since r_y < 0. So 2.1 also refutes monotonicity along ingoing rays in that sense.
- *S₅* (`s5.py`, order 5): 4 of 179 random data. *Shifted matrix* (c₄ − 2c₃²/(3c₂), `ex.py`): h = 1−(1−v)⁶ at (0.281, 0.75). *c₄ − c₂³/(6c₁²)*: also decreasing for some data (`ex2.py`).

2.3 **Second code** (`reftest.py`, reference code, 401 and 801 rays, all rays). Smallest logarithmic derivative x∂_yq/q:

| data | q = R₃−½ | q = R₄−1/6 | q = S₃ |
|---|---|---|---|
| pulse | −0.0135, −0.0138 | −0.0243, −0.0248 | −0.0017, −0.0022 |
| packet | −0.0080, −0.0109 | −0.016, −0.021 | 0.000, −0.0007 |
| two opposite pulses | −0.0100, −0.0104 | −0.0202, −0.0208 | −0.0012, −0.0012 |
| step | none | none | none |
| slow core and pulse, 10⁻⁴ | −0.728, −0.732 | −1.20, −1.21 | −0.087, −0.089 |
| slow core and pulse, 10⁻⁶ | −1.16, −1.17 | −1.48, −1.51 | −0.448, −0.465 |

- The thin shell (width 0.02) is not resolved on these grids for R₃ and R₄. I do not use it.
- `quick_path2.py` missed the failure because it follows only the ray v = 2. For a pulse the failure is at (0.48, 0.55), a ray inside the pulse.

2.4 **Size of the failure** (`drop.py`, `look.py`). Three pulses at the radii 10⁻³, 0.003, and 0.99. Search for the smallest q(y₂,v)/q(y₁,v), y₁ < y₂.
- S₃: ratio 0.0493 on 401, 801, and 1601 rays, from y₁ = 0.0012 to y₂ = 0.073 on the ray v = 1. R₃−½: ratio 0.026.
- Values on that ray (1601 rays):

| y | c₁ | c₂ | c₃ | S₃ | R₃ |
|---|---|---|---|---|---|
| 0.0010 | 6.92e−6 | 1.137e−6 | 2.07e−7 | 1.13e−7 | 1.11 |
| 0.0040 | 2.74e−5 | 3.90e−7 | 4.43e−8 | 4.16e−8 | 7.98 |
| 0.030 | 2.11e−4 | 9.41e−7 | 1.02e−8 | 8.06e−9 | 2.42 |
| 0.070 | 5.01e−4 | 2.17e−6 | 1.12e−8 | 6.47e−9 | 1.19 |
| 0.95 | 7.88e−3 | 5.89e−5 | 5.09e−7 | 2.89e−7 | 1.16 |

- *Integrating factors do not help.* A bound x∂_yS₃ ≥ −aS₃ would still give S₃ ≥ 0. But values below −10⁵ occur, for a core of size 2·10⁻⁶ (`slowopt.py`, three grids: −1.02, −1.07, −1.09 times 10⁵). There y∂_yS₃/S₃ ≈ −1. So the scale that matters is y and not x. I found no universal weight.
- *Reason [consistent with POSREP.md 5.3, not proved].* The early cones carry the large exponent L of the core. The reflected wave removes this effect on distant rays. Only the effect of the mass remains, and it is smaller by the ratio of the scales.

2.5 **Attack on the inequalities themselves** (`attack.py`; three pulses, core scales down to 10⁻⁵, labels y ≥ 10 core scales; 3 searches each, values on 1921 rays). This is where 2.4 suggests a possible loss of sign. Smallest R₃: 0.5076 (needed 0.5). Smallest R₄: 0.1744 (needed 0.1667). Smallest c₃/c₁³: 0.32. No violation. The searches are short.

## 3. The y-equations, order by order

3.1 With J = ∫_y^vθ²gλdw: K_y = e^{−K(y,y)}r^{−2}J, h_y = K_yθ, w_y = e^{−K(y,v)}K_y. Let mean f = x^{−1}∫_y^v f dw, m₁ = mean c₁(y,·), d₁ = c₁(y,y), θ₀ = h₀ − mean h₀, G₁ = ∫_y θ₀²dw/(w−y), P = ∫_y^vθ₀²dw. Then

 (3.1) c₁′ = P/x² ≥ 0.
 (3.2) c₂′ = x^{−2}∫_y^v[2θ₀θ₁ + θ₀²(G₁−c₁)]dw + (2m₁ − d₁ − c₁)c₁′,
 h₁ = ∫₀^yc₁′(u,·)θ₀(u,·)du, θ₁ = h₁ − mean(h₁ − h₀c₁) − m₁·mean h₀.
 (3.3) c₃′ = coefficient of σ³ in exp(−K(y,y)−K(y,v))·r^{−2}·J, with r = x(1 − σm₁ − σ²mean c₂ − …).
 PROVED (direct expansion). (3.1) and (3.2) are checked as polynomial identities for three data (`formulas.py`).

3.2 **The inequalities.**
 (3.4) ∂_yR₃ ≥ 0 ⇔ c₁′c₂c₃ + c₁c₂c₃′ − 2c₁c₂′c₃ ≥ 0 (for c₂ > 0).
 (3.5) ∂_yS₃ = c₃′ − ξc₂′ + ½ξ²c₁′. If c_n′ = ∫l^{n−1}dν/(n−1)! for a signed measure ν, this is ½∫(l−ξ)²dν.
- So S₃ increases as soon as ν = ∂_yμ is positive. The same holds for each last pivot: its derivative is ∫p²dν, with p the monic orthogonal polynomial of μ. PROVED. This is why S₃ is a more natural candidate than R₃.
- R₃ is not natural. For a positive point mass ν at l, ∂_y log R₃ has the sign of 1/m₀ + l²/m₂ − 2l/m₁. This is negative at l = m₂/m₁ whenever m₀m₂ > m₁². So **even a growing positive measure can lower R₃ and R₄.** PROVED.
- The sufficient condition on each cone, 2c₁′c₃′ ≥ c₂′² with c₁′ > 0, is false: h = 1−(1−v)⁶ at (0.24, 0.4), EXACT (`ex2.py`). It is true at y = 0.

3.3 **The central lapse does not cancel.** The factor e^{−K(y,y)} = 1 − d₁σ + … is common to all of K_y, but it depends on σ. So it mixes the orders. Write the rates without it as (a₁,a₂,a₃), and e^{−K(y,y)} = 1 − d₁σ + e₂σ². Then c₁′ = a₁, c₂′ = a₂ − d₁a₁, c₃′ = a₃ − d₁a₂ + e₂a₁. The change of ∂_y log R₃ is 2d₁a₁/c₂ + (e₂a₁ − d₁a₂)/c₃, which is not zero in general. PROVED.
- What is true: a factor e^{−dσ} with a constant d translates ν and keeps the one-cone condition 2c₁′c₃′ ≥ c₂′². But S₃′ compares ν with ξ, the mean of the earlier measure. So a translation changes S₃′.

3.4 **Near the first cone [PROVED].** c_n = yb_n + O(y²) with b_n = (v²n!)^{−1}∫₀^v(L(v)ⁿ−L(t)ⁿ)dt (POSREP.md 3.3). For h not constant on [0,v], S₃/y → b₃ − b₂²/(2b₁) > 0, since the measure of 3.3 there is not a point mass. S₃ is a C¹ function of y. So ∂_yS₃ > 0 for 0 < y < y₀(h,v). y₀ has no uniform lower bound (2.4).

## 4. Why no local monotonicity can hold

4.1 **Theorem 1 [PROVED].** For h₀ ∈ C¹ and 0 < y, as v ↓ y,
 (4.1) w_y(y,v)/(v−y) → (σ/12)e^{K(y,y)}β², β = b + σB₁ + σ²B₂ + …, b = h₀′(y),
 where h_v(y,y) = s·e^{K(y,y)}β and
 (4.2) sβ = s·b + ∫₀^ye^{−K(u,y)}(K_{uv}θ − K_uφ_v)(u,y)du.
- *Proof.* Near the center h = h(y,y) + rh_r + o(r). So θ = ½rh_r + o(r), ∫θ²dr/r = r²h_r²/8 + o(r²), and g − ḡ = r²h_r²/12 + o(r²). Also h_r = h_v/λ, λ → C := e^{−K(y,y)}, r = Cx + o(x). Then w_y = λC(g−ḡ)/r gives w_y/x → C·h_v²/12. Next, ∂_uh_v = K_{uv}θ + K_u(h_v−φ_v) at fixed v. This is linear in h_v, and it gives (4.2). ∎
- *Check* (`diagform.py`): the formula agrees exactly at orders 1 to 4 for 16 polynomial data.

4.2 **b is free.** Replace h₀ by h₀ + η, with η supported in [y−δ, y+δ], abs(η′) ≤ M, and η′(y) prescribed. Then abs(η) ≤ 2Mδ. K, K_v, θ, and φ_v at labels u < y−2δ on the ray y change by O(δ), and the labels between contribute O(δ) to (4.2). So for δ → 0 all B_k and c_n(y,y) converge to the old values, and b takes the prescribed value. PROVED (order by order in σ).

4.3 **Theorem 2 [PROVED].** Let k = c₁(y,y), ξ = c₂(y,y)/c₁(y,y). On the diagonal

 12·lim c₁′/x = b², 12·lim c₂′/x = 2bB₁ + kb²,
 12·lim S₃′/x = B₁² + 2b[B₂ + (k−ξ)B₁] + (k² + ½ξ²)b².

 Hence, for a suitable b, S₃ decreases in y at labels near (y,y) if
 (4.3) [B₂ + (k−ξ)B₁]² > (k² + ½ξ²)B₁².
 If (4.3) holds with "<", the limit is positive for every b.
- *Proof.* Expand (4.1) with K = kσ + (kξ+½k²)σ², since c₂ = kξ. The last form is quadratic in b, and for B₁ ≠ 0 (4.3) says that its discriminant is positive. A label (y,v) with v close to y inherits the sign. ∎
- The datum of 2.1(a) has (b, B₁/k, B₂/k²) = (−1, −1.706, 3.544) and ξ/k = 0.949 at y = 1. So the two sides of (4.3), divided by k²B₁², are 4.11 and 1.45. 

4.4 **Corollary [PROVED].** (i) Let Φ(c₁,c₂) be C¹ with ∂Φ/∂c₂ ≠ 0 at a value taken at a label (y,y) with B₁ ≠ 0. Then Φ is not nondecreasing in y for all data, and not nonincreasing. *Proof.* The derivative is proportional to 2bB₁∂₂Φ + O(b²). Choose the sign of a small b. ∎
- (ii) Let Φ(c₁,c₂,c₃) be C¹. If a label has B₁ = 0, B₂ ≠ 0, and ∂Φ/∂c₃ ≠ 0, the same conclusion holds, with leading term 2bB₂∂₃Φ. I did not exhibit a datum with exactly B₁ = 0. S₃ does not need it, by 2.1.
- *Limit of the corollary.* It covers functions of the coefficients at the label. It does not cover functionals that also use other labels, nor explicit weights in (y,v). For the weights x^{−a} see 2.4.

## 5. Dimension control

5.1 **Engine** (`dimser.py`): exact c₁ to c₃ for every rational D, polynomial φ_v. Checks: equal to `exactser.py` as polynomials at D = 4; W₄/W₂² = −0.76305 (D = 20) and −1.35294 (D = 18, label (0.7,1)), as in DEVICES.md 6.4. The ingoing constraint is not used by the algorithm. It holds as a polynomial identity at orders 1, 2, 3 for D = 7/2, 4, 7, 8, 20 (`dverify.py`).

5.2 **The first positivity condition fails already in D = 7 [EXACT].** φ_v = 1716 − 5548v + 6265v² − 2412v³, label (1/20, 1). Values of 2c₁c₃/c₂² (needed ≥ 1):

| D | 4 | 5 | 6 | 7 | 15/2 | 8 | 9 | 10 | 12 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| y = 1/20 | 1.321 | 1.246 | 1.113 | **0.928** | 0.831 | 0.743 | 0.622 | 0.575 | 0.595 | 0.619 |
| y = 1/10 | 1.576 | 1.602 | 1.504 | 1.116 | 0.792 | 0.433 | **−0.116** | −0.247 | 0.004 | −0.418 |

- c₂ > 0 at all these labels. So (B) and log-convexity of w/σ are false for D ≥ 7 in this table, long before W₄ < 0 appears (D = 18).
- *Continuation of the minimizer in D* (`dcont.py`; local search, exact values). φ_v of degree 4 at y = 1/20: 0.694, 0.898, 1.113, 1.119, 1.131, 1.154 at D = 7, 6.5, 5.5, 5, 4.5, 4. Degree 5: 0.531, 0.829, 1.027 at D = 7, 6.5, 6, and 1.112, 1.117, 1.127, 1.149 at D = 5.5, 5, 4.5, 4 (a different local minimum). The minimum at D = 6 still falls with the degree. So the critical dimension is at most 7, and it is probably near 6. It is above 4 in all tests. NUMERICAL.
- **This control is stricter than D = 20 with W₄ < 0.** An argument for Q ≥ 0 that also works in D = 7 is wrong.

5.3 **At D = 20, W₄ < 0.** For the data of DEVICES.md 6.4, c₁c₃ > ½c₂² holds, because c₂ is small. So Q and W₄ detect different failures. In particular S₃ and R₃ do not detect W₄ < 0.

5.4 **Monotonicity as a function of D** (`dfrac.py`, 60 random data, 19 labels, number of data with a violation):

| D | 4 | 6 | 8 | 12 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|
| R₃ decreasing | 1 | 20 | 23 | 19 | 18 | 18 | 18 |
| S₃ decreasing | 0 | 0 | 0 | 5 | 6 | 7 | 7 |
| c₂ decreasing | 4 | 2 | 5 | 6 | 6 | 6 | 8 |

- So the monotonicity fails at D = 20, as required. It has no onset between 16 and 18: it already fails at D = 4, and it becomes more frequent with D.
- *What changes with D.* The rate c₁′ ≥ 0 has a sign in every D tested. The terms with the change of the field have the coefficient (D−2)/2 of the scattering. I did not separate their contributions.

## 6. What remains useful for the ordering

6.1 **Proposition [PROVED, given SQRTS.md Theorem 1].** Fix a label with h not constant on [0,v], and let f = w/σ. If log f is convex in σ on [0,σ₁], then (L) and (E) hold there for 0 < σ ≤ σ₁.
- *Proof.* f(0) = c₁ > 0, and f′(0) = c₂ = W₄(y,v) > 0. Convexity gives (log f)′ ≥ c₂/c₁ > 0. So s∂_s log w = 2 + 2σ(log f)′ ≥ 2, which is (E). Also (σd/dσ)²log w = σ(log f)′ + σ²(log f)″ > 0, which is (L). ∎
- So the full representation (B) is not needed. One inequality, ff″ ≥ f′², together with the known W₄ > 0, is enough. At σ = 0 it is Q ≥ 0.

6.2 **Which monotonicity would imply what [PROVED implications].**

| hypothesis | conclusion | status of the hypothesis |
|---|---|---|
| ∂_yS₃ ≥ 0 at all labels | R₃ ≥ ½ (S₃ → 0 as y → 0) | REFUTED |
| ∂_y(f″ − f′²/f) ≥ 0 at all labels and all σ | log f convex, so (E) by 6.1 | REFUTED at σ = 0 (2S₃ = f″ − f′²/f there), so also for small σ > 0 |
| ∂_y of the last pivots of (m_{i+j}) and (m_{i+j+1}) ≥ 0, all sizes | all Hankel minors ≥ 0, so (B) | REFUTED at sizes 2 and 3 of the first matrix and at size 2 of the second |
| ∂_yμ ≥ 0 as a measure, or after a translation in l | all of the above (untranslated case) | REFUTED: the one-cone condition 2c₁′c₃′ ≥ c₂′² fails (3.2), and it is invariant under translation |
| μ increases in the increasing convex order | c₂, c₃ nondecreasing | REFUTED: c₂ and c₃ decrease |
| normalized μ/c₁ increases in the convex order | c₂/c₁ constant, c₃/c₁ nondecreasing | REFUTED: c₂/c₁ is not constant |

- "R₃ increasing" would also give R₃ ≥ ½, since R₃ ≥ ½ at y → 0. REFUTED.
- **So no part of the ordering is closed by this route.** The status of (E), (L), (B), and Q ≥ 0 in D = 4 is unchanged.

6.3 **What a valid induction in y must contain.** By 2.4 the state at the label y must know the later reflection of the energy that has not arrived yet. S₃ at one label does not contain this. The proof of W₄ ≥ 0 has the same feature: the term ∬E(b)² is moved from the cone a to the cone b (W4_PROOF.md 3.4). So the next candidate should be S₃ plus a nonnegative functional of the cone y that vanishes at y = 0 and is not larger than S₃ at the final label. No such functional was found.

## 7. First failing lines

| attempt | first failing line | label |
|---|---|---|
| R₃, R₄ monotone | (3.4) at the label (0.99, 1) for 2.1(a), and at (0.35, 0.5) for 2.1(c) | REFUTED, EXACT |
| S₃ monotone, from a positive rate | 2c₁′c₃′ ≥ c₂′² on each cone | REFUTED, EXACT |
| S₃ monotone, from the integrated form (3.5) | (3.5) at the diagonal, condition (4.3); in the interior 2.1(b) | REFUTED, EXACT |
| Cancellation of the central lapse in ratios | 3.3: the factor depends on σ | REFUTED |
| Integrating factor x^{−a} | x∂_yS₃/S₃ has no visible lower bound | NUMERICAL |
| W4_PROOF.md method for ∂_yS₃ ≥ 0 | not started: the statement is false | – |
| W4_PROOF.md method for Q ≥ 0 | POSREP.md 13.5, unchanged; the new control is D = 7 | OPEN |

## 8. Next steps

- 8.1 Test each proposed certificate for (13.4) of POSREP.md in D = 7 with the datum of 5.2. That inequality is for arrival, while the violation is at y = 1/20. So first look for a violation at arrival for D > 7. The searches here found none (minimum 2.76 at D = 8, degree 3).
- 8.2 Find the critical dimension of Q ≥ 0 with data on many scales. If it is close to 4, the margin at interior labels is accidental.
- 8.3 Search for a violation of ff″ ≥ f′² at finite σ in the class of 2.4.

## 9. Not checked

- 9.1 No second reader. Read first: 4.1, 4.2, 6.1.
- 9.2 6.1 uses SQRTS.md Theorem 1, which depends on a computer certificate.
- 9.3 All searches are local and short. The minima in 2.5 and 5.2 are not lower bounds.
- 9.4 The mechanism in 2.4 is an interpretation of the numbers.
- 9.5 No literature search. No novelty is claimed.

## 10. Files (`monotone/`, about 0.2 MB)

Exact scripts run with `zsh cexrun.sh script.py`: ex.py, ex2.py (tests), cex.py, **formulas.py** (2.1, 3.1), suite.py (2.2), s5.py, diag.py, **diagform.py** (4.1), **dimser.py, dverify.py**, dctl.py, dfrac.py, dcont.py, qmin.py, qdim.py (5), barrier.py. Double precision, `. ../refcode/env.sh` and `$PY`: reftest.py (2.3), slowopt.py, drop.py, look.py (2.4), attack.py (2.5). Logs have the names of the scripts.
