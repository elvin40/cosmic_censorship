# Referee report on CONVEX_PROOF_2, ATOMS, RATIO, SHARP, and ANALYTIC (2026-12-30)

Scripts, tables, and logs: `review_four/`. All numerics are double precision and not certified. "Author" = the author of the document under review. Notation as there. ⟨a⟩ = mean of μ/(1−μ) on the past cone of the singular point.

## 1. Main results

1.1 **WRONG as stated: "convexity up to a ray forces the mass exponent γ ≤ 1/2" (CONVEX_PROOF_2 1.9, 7.3).** The theorem in 7.2 is correct, but its exponent is not γ. It is the exponent with which the first singular ray moves in the label v. That exponent is γ(1−⟨a⟩). I measured 0.22 to 0.25 on two lines; γ(1−⟨a⟩) = 0.230 and γ = 0.374. The correct conclusion is γ(1−⟨a⟩) ≤ 1/2. For the known solution it allows γ up to 0.81. The comparison with γ in higher dimensions has no basis (Section 4.5).

1.2 **CORRECT: the small-data theorem with constant 0.2236.** I recomputed every constant in Sections 4.2 to 4.7. All inequalities hold.

1.3 **CORRECT: the formulas D²K = ∫Q ds and κ = ∫R ds, the reduction to DK(h)[Z_h] ≥ 0, and the formula for e^K on the ingoing ray.**

1.4 **CORRECT: the counterexample to convexity of K and concavity of λ at interior labels.** A fourth-order code and an independent quadrature give the same numbers at three resolutions.

1.5 **No violation of convexity of √(v−y−r)** in a targeted search with a second discretization. The margin is proportional to S/(v−y), and the data suggest a sharper inequality with a constant near 1 (Section 5.4).

1.6 **SHARP Theorem 3 loses its assumption.** Concavity of λ in all directions is false. The conclusion "N^> has empty interior" survives with lines through 0 only. I give two repairs (Section 7.3).

1.7 **The two unresolved cases of RATIO 5.4 are resolved.** There is no violation of κ ≥ 2(e^K−1). All targeted searches agree.

1.8 **Plain meaning.** The exact formulas and the conditional theorems are mostly sound. Nothing here proves that dispersal is a convex or ordered set. Convexity of K at arrival, order in the amplitude, and convexity of √(v−y−r) are still numerical statements. The claimed test of convexity by the exponent 1/2 must be replaced.

## 2. Tools

2.1 `s4.py` [new]: labels (y,v), Runge–Kutta of order 4 over two cells, four-point quadrature on each cone, smooth grid map, exact Taylor series in one parameter. It shares no code with `dn.py` or `jet.py`. It uses the same unknowns (h,K). So it is a second discretization, not a second formulation.
- Threshold of one test pulse: 401 and 801 rays agree to 8e−9. K at 0.99 of threshold: successive differences 1.1e−6, 8.5e−8, 9.6e−9 at 201 to 1601 rays. `dn.py` at 3201 rays differs by 4e−5.
- Limit: on data with corners (C⁰) the order is lost.

2.2 `opt.py`: a CMA evolution strategy. In the main searches each new best value must also hold on a grid 1.5 or more times finer. The first runs without this rule found only grid errors. Their tables are kept as `*_unguarded.csv`, `*_unmasked.csv`, and `*_unresolved.csv`, and are not used.

## 3. Verdicts

| document | item | verdict |
|---|---|---|
| CONVEX_PROOF_2 | (a) formulas for D²K and κ | CORRECT |
| | (b) reduction to DK[Z] ≥ 0; other part ≥ 0 | CORRECT |
| | (c) small-data theorem, 0.2236 | CORRECT |
| | (d) e^K as a mean; convex in ray data; involution | CORRECT |
| | (e) mass exponent ≤ 1/2 | **WRONG**; CORRECT AFTER REPAIR with γ(1−⟨a⟩) |
| | (f) negative fourth-order kernels | CORRECT |
| ATOMS | (a) counterexample at interior labels | CORRECT |
| | (b) consequences of convexity of √S | CORRECT |
| | (c) first order in y, leading order in amplitude, null dust | CORRECT |
| | (d) √S convex in all tests | no violation; UNCHECKED as a theorem |
| | (e) rectangle criterion | CORRECT |
| | (f) common linear equation | CORRECT; the reason given is partly wrong (5.6) |
| | (g) massive control | CORRECT; code validated here for m > 0 |
| RATIO | largest ratio | CORRECT; the converged value is larger: 0.9997 |
| | inequality κ ≥ 2(e^K−1) | no violation; UNCHECKED as a theorem |
| | concavity of e^{−K} along lines | no violation, margin above 0.25 |
| SHARP | 3.6, convexity does not exclude an interval | CORRECT |
| | Theorem 1, Theorem 2 | CORRECT under their assumptions; one step repaired (7.2) |
| | Theorem 3 | assumption false; CORRECT AFTER REPAIR |
| | Theorems 4 and 5 | CORRECT under their assumptions |
| | Section 8.3, dust shell | CORRECT |
| | Section 9, plane waves | CORRECT |
| | Section 15, star-shapedness proofs | CORRECT |
| | Sections 5.2, 6, 10.1, 15.4.2, 15.5 | UNCHECKED |
| ANALYTIC | Theorem 1 | CORRECT |
| | Theorems 2, 3, 6, and Proposition 4 | CORRECT under their assumptions |
| | Proposition 5 | CORRECT (short check) |
| | two naked amplitudes on one line | CORRECT |
| | P(y) > 1 | CORRECT, reproduced with a direct measurement |
| | positivity of Taylor coefficients | no violation; the quoted minimum is not a bound |

## 4. CONVEX_PROOF_2

### 4.1 Item (a): exact formulas
- 4.1.1 *Autonomous form.* I rederived (2.1) and (2.2) from dr/du = −ḡ/2 and dh/du = (g−ḡ)θ/(2r). Correct.
- 4.1.2 *Theorems 1 and 2.* X is linear in (h_x,θ) at fixed B, so DX(h)[h] − X(h) = Z_h. Duhamel's formula gives both statements. One detail is missing: the exchange of the two integrals on 0 ≤ s < ∞ needs decay. It holds, because the last ray arrives regularly and X, D²X, Dk vanish on constants. So the sources decay like e^{−s}.
- 4.1.3 *Numerical check* (`a_flow.log`, `a_q.log`). DK[X]+k at 201, 401, 801 rays: 2.9e−8, 1.7e−9, 4.3e−11 (pulse, 0.5 of threshold).

| data | s/s* | ∫R ds (with tail) | κ | ∫Q ds (with tail) | D²K |
|---|---|---|---|---|---|
| pulse | 0.5 | 0.098083 | 0.098083 | 0.7597 | 0.7596 |
| pulse | 0.95; Q at 0.9 | 3.22748 | 3.22747 | 3.0330 | 3.0329 |
| pair | 0.95; Q at 0.9 | 3.78408 | 3.78410 | 7.343 | 7.343 |

- Q takes negative values (−0.39 for the pulse at 0.9), as the author says.

### 4.2 Item (b): the reduction
- 4.2.1 (3.4) and (3.5) are correct. So R = (term ≥ 0) + DK[Z], and (S) implies (M3). (S) is sufficient, not necessary.
- 4.2.2 Corollary 3.4 needs R ≥ 0 for the truncated data on every shorter interval also. This is contained in "every regular h".
- 4.2.3 *Search against (S)* (`a_attack.csv`, 36 resolved chains, 14 coefficients, 6 bases, 0.1 to 0.95 of threshold, two objectives; one further chain at 0.999). No negative value. Smallest refined DK[Z]/(2TK): **0.967**. Smallest refined (R/(2T) − 1)/K: **1.001**. So the tests support the sharper forms DK[Z] ≥ c·2TK with c near 0.97, and R ≥ 2T(1+K). Both are NUMERICAL and new here.
- 4.2.4 Not covered: data beyond 0.95 of threshold, except one chain at 0.999 (value 3.1). A second chain at 0.999 was not resolved. The author's tests reach 0.99.

### 4.3 Item (c): the small-data theorem
4.3.1 Recomputed values against the ones used:

| quantity | exact or recomputed | used |
|---|---|---|
| ∫ω; ∫log(1/x)ω; ∫ω/x; ∫x^{−2}∫₀^xω | 2; ≤ 2; π²/6+2ζ(3) = 4.0491; 2.0491 | 2; 2; 4.05; 2.05 |
| e^{1/8} | 1.1332 | 1.134 |
| B_x/(q²x); abs(B_xx)/q² | 0.0945; 0.2835 | 0.0945; 0.284 |
| slope equation | 0.189+0.0473+0.142 = 0.378 | 0.4 |
| factor in (4.2) | (1−0.02)^{−1/2} = 1.0102 | 1.02 |
| (4.3) | 2.268 + 0.189q² ≤ 2.278 | 2.3 |
| ∫ω abs(E)/(q²L) | 0.189+4.6+2.3 = 7.09 | 7.1 |
| decay rate | 1 − 7.2·0.05 = 0.64; 1/0.64 = 1.5625 | 0.64; 1.57 |
| (i) | 2.3·1.02·1.57 = 3.683 | 4 |
| İ for f = h | 1.0063·2.0125 = 2.025 | 2.04 |
| first part of R | 2e^{−1/160} = 1.9875 | 1.98 |
| second part of R | 4(2.04·2.05+1.02·4.05) = 33.26; times 0.05 = 1.663 | 33.4; 1.67 |

- 4.3.2 The final constant is 1.98 − 1.67 = 0.31 ≥ 0.3. **CORRECT.**
- 4.3.3 Steps checked in detail: no boundary value enters at x = 1; (B−x)ω → 0 there; B − x ≥ 0; the terms with B_xω cancel; q(s) ≤ q, so 7.2q(s)² ≤ 0.36.
- 4.3.4 The passage to C¹ data for K₁ ≠ K₂ uses strict positivity on a finite s-interval. Correct.
- 4.3.5 Scale of the result: h = qv first fails to disperse at q = 2.98 (`a_misc.log`). The theorem stops at 0.224, a factor 13 lower.

### 4.4 Item (d): the ingoing ray
- 4.4.1 On the ray 2m_r = (1−μ)(rφ_r)², with the same sign as on an outgoing cone. So (rNG)_r = G and e^K = ∫₀¹G dr. CORRECT. More is true: e^K itself is convex in H, not only K.
- 4.4.2 Involution and ∫rΘ = −∫rθ: CORRECT, by the exchange u ↔ v and the closed form r²(φ_vdv − φ_udu).
- 4.4.3 (6.2) is correct. For h = v at 0.9 of threshold I get 0.238 by hand (author: 0.236).
- 4.4.4 "K is convex in ray data" refers to H as a function of r, with r = 1 at the first cone. It gives nothing in h₀. The author says this.

### 4.5 Item (e): the exponent
- 4.5.1 *Theorem 4 of the document.* The proof is correct for D = {p<0} ∪ {p ≥ 0, x > c(p)p^β}. The conclusion is β ≤ 1/2.
- 4.5.2 **The error.** x = v* − V is a difference of labels, that is, of initial radii. The document sets β = γ, "the trapped region starts at a distance of order p^γ". But p^γ is the size measured by the radius r at late time. Labels scale differently: v* − v ~ r^{1−⟨a⟩}, because ∂_vr = e^{−K} ~ r^{⟨a⟩}. So β = γ(1−⟨a⟩). ANALYTIC.md 5.3 (d) has the same exponent 0.230.
- 4.5.3 *Measurement* (`a_vstar.log`). v_*(s) = first singular ray, ε = s/s*−1 from 1e−2 to 1e−9, with a periodic term in the fit:

| line | ε in 1e−9..1e−2 | 1e−8..1e−3 | 1e−9..1e−4 | γ(1−⟨a⟩) | γ |
|---|---|---|---|---|---|
| one pulse | 0.221 | 0.223 | 0.237 | 0.230 | 0.374 |
| pair | 0.227 | 0.229 | 0.248 | 0.230 | 0.374 |

- 4.5.4 *Correct statement.* Convexity up to a ray, with the standard threshold structure, implies γ(1−⟨a⟩) ≤ 1/2. Known solution: 0.230. Second echoing solution, largest mode: 0.339/2.877 = 0.118.
- 4.5.5 The remark on higher dimensions (7.3) must be removed. A value γ > 1/2 would not contradict convexity.
- 4.5.6 7.4 compares two modes and not a mode with a label. It is not affected, and stays FORMAL.

### 4.6 Item (f): kernels
- Coefficient of a³b in K(aH₂+bH₇): −1.1033e−3, −1.1010e−3, −1.1004e−3, −1.1003e−3 at 161 to 1281 rays (`s4.py`). For 1−e^{−K}: −1.4730e−3, −1.4716e−3, −1.4713e−3. CORRECT. The value is far above the error.
- The example of ATOMS 7.3 is also reproduced: −1.994e−4, −1.993e−4, −1.993e−4 (author: −2.01e−4 at 401 rays).

## 5. ATOMS

### 5.1 Item (a): the counterexample
- 5.1.1 *First cone.* (3.1) is correct, and the Hessian determinant for small z is 4z²e^{2x²}(1−2x²).
- 5.1.2 *Data of 3.2* (`b_counter.log`). Integration of K_y(0,V) as an ODE in log r, relative tolerance 1e−10: (sum − 2·mid)/mid = **−0.01812**. Evolution with `s4.py`:

| y | K, 601 rays | 1201 | 2401 | S, 2401 | √S, 2401 |
|---|---|---|---|---|---|
| 1e−8 | −0.01362 | −0.01364 | **−0.01365** | 0.0540 | 0.0142 |
| 1e−7 | 0.00091 | 0.00088 | 0.00088 | 0.0413 | 0.0105 |
| 1e−6 | 0.01844 | 0.01844 | 0.01843 | 0.0301 | 0.0073 |
| 1e−3 | 0.0792 | 0.0792 | 0.0792 | 0.0161 | 0.0064 |
| arrival | 0.2132 | 0.2132 | 0.2132 | – | – |

- All rays arrive for all three data (largest K: 0.107, 0.307, 0.184). CORRECT.

5.1.3 **What it invalidates.**

| statement | status |
|---|---|
| CONVEX_PROOF.md 1.8 and 2.2: K convex and λ concave at fixed labels in all directions | FALSE |
| CONVEX_PROOF.md 1.8 and 2.2: r and log r concave at fixed labels | not affected, open |
| SHARP.md 2.3 (C), second part: F(y,V;·) concave on the data space | FALSE |
| SHARP.md 2.3 (C), first part: {v_* > y} convex | not affected, open |
| SHARP.md 2.3 (C), first part: {F(y,V;·) > 0} convex | not affected, open. It had support from the concavity of F; that support is gone |
| SHARP.md Theorem 3 (1.3) | not proved in the given form; repairs in 7.3 |
| SHARP.md 3.1, 4.3 | survive: only arrival and lines through 0 are used |
| PAIRING.md (C1), (C2), (C3), 7.2, 7.3 | survive: only arrival is used |
| PAIRING.md 1.9 and 8.2 (convexity in σ at fixed labels) | survive: lines through 0 |
| ANALYTIC.md Theorem 6 | survives: concavity in s on a line through 0 |

- PAIRING.md contains no statement that the example refutes.

### 5.2 Items (b), (e)
- Proposition 1 is correct. The condition for K = −log(1−n²) is −log(1−u) ≥ u/(1+u), which holds. The statements need a segment on which the solutions are regular. D⁰ gives this only after the argument of PAIRING.md 7.2.
- 5.2: S_yv = −r_yv = q and S = 0 on y = 0 and on y = v. So D²r(y,v) = −∬D²q over the rectangle [0,y]×[y,v]. CORRECT. "Rectangle" means this family with one corner on the diagonal. It is not every rectangle.

### 5.3 Item (c)
- *First cone.* The condition e^u(1+u) − 1 − 2u ≥ 0 follows from e^u ≥ 1+u, since (1+u)² − 1 − 2u = u². The L² norm of nonnegative convex functions is convex. CORRECT. It is a statement on the limit of √(S/y) for y → 0. It does not give convexity at any fixed y > 0.
- *Weak field.* CORRECT.
- *Null dust.* T_v = α²/(4T(r̄−T²)) is jointly convex, because T(r̄−T²) is concave and positive. The comparison in w² is regular. CORRECT, also where T = 0 for a part of the interval.

### 5.4 Item (d): attack on convexity of √S
5.4.1 Let S₀, S₁, S₂ be the Taylor coefficients of S along h+tδ. √S is convex if and only if S₂ ≥ 0 and G := 1 − S₁²/(4S₀S₂) ≥ 0. I minimized G over h, δ, and all labels, with `s4.py`. The searches differ in the weight that divides G. L₀ = flux on the first cone. H = largest K(v′,v′) in the causal past plus S/(v−y).

| search | data | smallest refined value (all positive) |
|---|---|---|
| `b_attack.csv`, G/L₀, 0.3 to 0.9999 of threshold, 22 chains | cosines, log scales, four free pulses, the class of 3.2, last ray, second echoing solution | 3.4e−4 |
| `b_far.csv`, G/H, 24 chains | strong small inner region and outer pulses | 0.064 |
| `b_far2.csv`, G/H, 10 chains | data on up to ten decades in r | 5.1e−5 (241, 481, and 961 rays agree to 0.1 %) |
| `b_inter.log`, 1 − gᵀ(Hess S)⁻¹g/(2S), 7 directions | inner radius 0.1 and 0.03, outer pulse of both signs, 0.03 to 0.8 of its threshold | 0.02 |
| `b_norm.csv`, **G/(S/(v−y))**, 9 chains | five of these families, 0.3 and 0.9 of threshold | **1.14** (241, 481, and 961 rays agree to 0.1 %) |
| `b_attack.csv`, S₂ over its weak-field form, 0.8 to 0.9999, 18 chains | same bases | 1.000 |

- 5.4.2 **No violation.** Negative values appeared only on coarse grids. Each became positive under refinement. A few runs at 0.9999 did not resolve the threshold on one of the grids ("collapsed" in the tables).
- 5.4.3 *Small values of G.* They occur where S/(v−y) is small, that is, where the waves on the rectangle are weak. A strong inner region of small radius does not change this, because it adds little to S far outside. The value 5.1e−5 is of this kind: S/(v−y) = 8.7e−6 and G = 1.1e−4 (`b_push_look.log`). So this is not an approach to a violation.
- 5.4.4 **Sharper form suggested by the data:** G ≥ c·S/(v−y) with c near 1. NUMERICAL, new, few chains. For small amplitude and δ = h, G/(S/(v−y)) = 3(v−y)F₄/Q², with S = Qs²+F₄s⁴+…. The search in `b_attack.csv` (rows F) gives (v−y)F₄/Q² ≥ 0.42, so c ≤ 1.27. With c = 1 the statement at arrival reads K′² ≤ (2/3)·K″ or better. The largest known value of K′²/K″ is 0.627 (REVIEW_PAIRING.md), so this is consistent.
- 5.4.5 *A structural reason* [FORMAL]. Outside a small inner region, S contains a product of the outer amplitude z and the time integral of the emitted wave. So √S = abs(z′) ± (that term) + smaller terms. Both signs of z occur. So convexity needs the term to be affine in the inner data. It is: the conserved current of φ → φ+c expresses the time integral of the wave by ∫r²φ₀′dr, which is linear in the data. A proof must use this exact law or an equivalent one.
- 5.4.6 In the same limit the claim contains a simpler one: **the square root of ∫M du (time integral of the mass outside the inner region) is a convex function of the inner data** [FORMAL]. This is a smaller target for a proof or a counterexample.
- 5.4.7 Limits: local searches, up to 24 free coefficients, one formulation (labels and (h,K)). Data without dispersal (ATOMS 4.7) were not tested here.

### 5.5 Item (g): the massive control
- 5.5.1 I rederived the equations: (rḡ)_r = g(1−m²r²φ²), K_y = Cḡ_r, h_y = K_yθ − Cm²grφ. Correct.
- 5.5.2 *Known solution* (`b_mass.log`). φ = A·sin(kr)/(kr)·cos(ωt), ω² = k²+m², A = 1e−4, k = 5. Largest error of h/A at 101, 201, 401 rays: m = 2: 3.7e−4, 9.3e−5, 2.3e−5. m = 10: 1.5e−2, 3.8e−3, 9.5e−4. m = 20: 0.185, 0.045, 0.011. Order 2.
- 5.5.3 *Strong field, to sup μ = 0.9.* The mass law dM/dr = r²[(1−μ)φ_r²+m²φ²] on the ingoing ray holds with relative error 4.4e−4 to 6.9e−6 (m = 2) and 6.1e−2 to 5.2e−4 (m = 10) at 101 to 801 rays. Order 2.
- 5.5.4 So the code is valid for m > 0. At m = 20 the runs of the table (201 rays) have errors of a few percent. The violation counts are large, so the conclusion stays.

### 5.6 Item (f): r and rφ
- r_yv = −𝒮r, ψ_yv = −𝒮ψ: CORRECT. The first equation only defines 𝒮. The second is the massless wave equation. T_uv = 0 enters only through 𝒮 = λcM/r³ ≥ 0.
- So CONVEX_PROOF_2 8.4 ("this uses T_uv = 0 and zero mass") is imprecise. A massless field next to a massive one also satisfies the common equation.

## 6. RATIO

### 6.1 The largest ratio
`c_ratio.log`, the author's line, `s4.py`:

| ε | author, 1601 rays | 801 | 1601 | 3201 |
|---|---|---|---|---|
| 1e−2 | 0.4200 | 0.41984 | 0.41987 | 0.41988 |
| 1e−4 | 0.9219 | 0.92193 | 0.92193 | 0.92193 |
| 1e−6 | 0.9921 | 0.99228 | 0.99228 | 0.99228 |
| 1e−8 | 0.9988 | 0.99906 | 0.99915 | 0.99915 |
| 1e−9 | 0.9995 | 0.99406 | 0.99969 | **0.99971** |

CORRECT. The author's last two values are not converged and are too small. The conclusion (no bound with a constant below 1) is stronger. Decreases are taken between stored cones (every second label).

### 6.2 Inequality κ ≥ 2(e^K − 1) at all labels
- 6.2.1 *Two unresolved cases.* Lines `ref_log1_M_0.3_0` and `ref_log1_M_1.5_0`, ε = 1e−6. With a grid of core size 1e−8 at the last ray (1601 rays), K on the last ray is 6.59 and 6.65. The ratio κ/(2(e^K−1)) there is 373 and 339. The minimum over all labels is 1.0009 and 1.0049. So the violations were grid errors (`c_log.log`). This rests on one grid size at core 1e−8; the values at ε = 1e−4 agree on four grids.
- 6.2.2 *Targeted search* (`c_E.csv`): two-scale data, data near the second and the third echoing solutions, and general data, at 0.9 and 0.999 of threshold. Smallest refined ratio on labels with K ≥ 0.02: **1.0054**. With K ≥ 0.3: **1.087**. All are above 1 at 201, 401, and 801 rays, and they agree to about 2 % or better.
- 6.2.3 The value 1.0054 is below the value 1.0081 in REVIEW_SCAN.md 1.4 (for arrival). So neither is a bound.
- 6.2.4 *Along the echoing solutions* (`c_conc.csv`, 0.5 to 1e−8 from threshold): minimum over all labels 1.05 (second) and 1.06 (third) on the runs that resolved the threshold.
- 6.2.5 One apparent value 0.9998 is for a tent function (only C⁰). My code loses its order there. It is not evidence.

### 6.3 Concavity of e^{−K} along lines, and the barrier ratio
- 6.3.1 `quick_barrier.py` and `quick_barrier2.py` use finite differences in s. On outer rays K_ss is up to 1e−19 of its largest value, so their third differences there are not reliable. Exact third-order series replace them (`c_conc.py`, 14 lines, ε = 0.5 to 1e−8, 401 and 801 rays).
- 6.3.2 *Concavity.* 1 − K_s²/K_ss must be ≥ 0. Smallest value at arrival: 0.42. At all labels: **0.256** (near the second echoing solution). It holds on the weak outer rays also. Two runs near the third solution at ε = 1e−8 did not resolve the threshold and are excluded.
- 6.3.3 *Barrier ratio* abs(K_sss)/K_ss^{3/2} on the ray with the largest K(v,v):

| 1−s/s* | 0.5 | 0.1 | 1e−2 | 1e−3 | 1e−6 | 1e−8 |
|---|---|---|---|---|---|---|
| range over smooth lines | 2.4 to 4.2 | 2.7 to 4.1 | 2.7 to 3.1 | 2.67 to 2.90 | 2.70 to 2.94 | 2.73 to 2.75 |

- 6.3.4 On outer rays the ratio is not bounded: up to 204 at ε = 1e−3 with exact derivatives. So K is not a self-concordant barrier uniformly over the rays. On the critical ray the values are compatible with a constant near 2.75.
- 6.3.5 Script error: the first line of `quick_barrier.py` uses R = 3. Its critical ray is at v = 3.070. So the domain ends before the critical ray, and the last ray becomes the first singular one (the case of ANALYTIC.md 3.5). Use R ≥ 4.

## 7. SHARP

7.1 **3.6 [CORRECT].** F = 1 − s²y³/V satisfies (X), (E), and concavity, no sphere is trapped, and every s ≥ 1/R is naked. The example is stronger than stated:
- It extends to a whole data space: replace s by any continuous seminorm of h. Then all convexity assumptions hold in all directions.
- S = v−y−r = s²y³log(V/y), so √S is linear in s. So the new target of ATOMS.md also cannot exclude an interval.
- Scope: it is an abstract function and not a solution. It shows only that this list of properties is not sufficient.

7.2 **Which theorems use the refuted assumption.**

| theorem | uses λ concave in all directions? | version on lines through 0 |
|---|---|---|
| Lemma 1 | no | see below |
| 1 (3.3) | no, only (X) and (E) | is one |
| 2 (3.4) | no, concavity in s | is one |
| 3 (3.5) | **yes** | 7.3 |
| 4 (4.1) | no, only convexity of D⁰ | – |
| 5 (4.2) | no, only convexity of D | – |

- *Repair of Lemma 1.* (E) holds "while y < v_*". The proof compares s₁ and s₂ directly, but v_* could be ≤ y between them. Repair: v_* is lower semicontinuous, so it has a minimum on [s₁,s₂], with value m at s_m. If m < V, compare s_m with s₂ on cones y < m; if m = V, compare s₁ with s₂. In both cases y < v_* on the whole interval, and K(y,m;s_m) stays bounded, against (X). ∎
- Theorem 1: density argument, tangent step, and constants are correct.

7.3 **Repairs of Theorem 3.**
- 7.3.1 *With (X) and (E) only [PROVED here].* N^> is null on every line through 0 (Theorem 1). So N^> has empty interior: an open subset would contain an interval of a line through 0. For Gaussian measures: by Fubini's theorem, for almost every s > 0 the set N^> is null for the image of the measure under h → sh. The statement "null for every Gaussian measure" does not follow in this way.
- 7.3.2 *With r in place of λ [PROVED under (X), convexity of {v_* > y} and of the set untrapped up to (y,V), and concavity of r(y,V;·) on it].* Replace N^> by the naked data with liminf_{y→V} r(y,V)/(V−y)² = 0.
 - On a line from h_b in D, r(y,V;h_b) ≥ b(V−y). Concavity gives r(y,V;h_t) ≤ r₀ − (t−1)(b(V−y) − r₀), r₀ = r(y,V;h₀). So r reaches 0 at t − 1 of order r₀/(V−y), unless ray y becomes singular first. r > 0 on an untrapped cone, so a sphere with ∂_vr ≤ 0 forms before.
 - v_* is strictly decreasing: r concave gives λ(w,w) concave at arrival, so K(w,w;h_t) is bounded for w < V if v_* = V also at a larger t. Then K(y,V) ≤ sup K(w,w) is bounded, against (X).
 - The density argument then applies as before. In self-similar and echoing cases r₀ ~ (V−y)^{1/(1−⟨a⟩)}, so the condition is again ⟨a⟩ > 1/2. ∎

7.4 **Dust shell (8.3).** I rederived (8.1) in the form 1 − Δlog R < M/(2R), the bound (8.2), and the step n ≥ 7 (ratio 1.0496 at n = 7; at n = 6 it is below 1). CORRECT. Exact thresholds of A²/(2bn²) from my own solver: 1.3675, 1.4430, 1.4692, 1.4897, 1.4980 at n = 2, 4, 7, 20, 100. The author has 1.367 and 1.469. All are above 1, so the counterexample holds already for two hemispheres.

7.5 **Plane waves (9.2).** ψ(1) = 0 for the full data, 0.6701 for half, and 2ψ² − 1 = −0.102. CORRECT.

7.6 **Section 15.**
- Star-shapedness: shells (P(R) < M/2 is monotone in M), first cone (comparison), and plane waves (Sturm comparison) are CORRECT. In all three the effective energy only increases with s.
- (15.1) and 15.3.3 are CORRECT. In 15.3.2 I reproduced only the end point values A_c(0) for n = 2, 4, 7, 20, 100. The curvature of the curves is UNCHECKED.
- 15.4.3 is CORRECT (ψ(1) = 0.393).

7.7 *Overclaim.* 1.7 "no interval was found" is stated correctly. But a naked interval with weak blueshift would need tuned data, and the lines were not selected for this. So it is weak evidence.

## 8. ANALYTIC

- 8.1 **Theorem 1.** The maps M, T, and ϑ are bounded as stated, (v−y)T gains one derivative, and the linearization is Volterra in y. CORRECT.
- 8.2 **Two naked amplitudes** (`d_race.log`, q = 1.08, 1201 and 2401 rays). End of dispersal 0.90583. Inner threshold b = 1.00000. At b(1−1e−8) the first failing cone is y = 4.91. At b(1+1e−8) it is y = 2.07 to 2.09, and K ≤ 0.21 on the outer rays there. CORRECT. The outer part is not trapped when the inner region becomes singular.
- 8.3 **P(y) > 1.** The derivation is correct. I measured s_y directly, as the threshold of the domain [0,y], and not through a radius of convergence. Two lines, V−y from 0.5 to 0.032, 801 and 1601 rays: smallest P per period **2.7 to 2.9**, largest 9.4 to 11.9. All 52 values are above 2.6. So 31 of 32 is confirmed, and the exception 0.94 to 0.97 is a resolution effect: the direct method has no small value where it is resolved.
- 8.4 The maximum in P is at rays with (V′−y)/(V−y) between 0.4 and 1.2. At V′ = y concavity gives at most 1. So the criterion uses concavity up to the first trapped sphere on a different ray. SHARP.md 3.7 did not decide concavity exactly there. This is the open point of Theorem 6.
- 8.5 For the abstract example (5.1), P(y) → 1. So the criterion is sharp for that list of properties.
- 8.6 **Positivity of the coefficients W_n** (`d_series.log`, `d_neg.log`, `d_adv.csv`).
 - Six lines, order 24, at arrival: all W_n > 0 at 361 rays. Negative values at 121 and 241 rays vanish.
 - *New:* the statement also holds at all interior labels (y,v), as far as resolved (four lines, order 12). At 481 rays the only negative values are at n = 8 and 12 for the narrow pulse (−9e−6 and −4e−4 of the arrival value), and they fall quickly with the grid.
 - Search, n ≤ 8, eight chains at arrival: no violation. Smallest W_n/K₁^n: **0.351** (n = 3; 0.3510 and 0.3513). The author has 0.371, so 0.371 is not the infimum.
 - Seven of the eight interior searches still had negative values at 401 rays (−4.1 to −0.004), all at n = 8, and smaller than at 201 rays by factors of 57 to 8500. They are not resolved and not evidence.
- 8.7 Section 3.5: local slope of K(y,y) at a cut domain: 0.5005 to 0.501 (`d_cut.log`). CORRECT.
- 8.8 Proposition 4, Theorem 2, Theorem 3, and the recursion for null dust: CORRECT.

## 9. Overclaims

- 9.1 CONVEX_PROOF_2 1.9 and 7.3: see 4.5. The label "PROVED UNDER ASSUMPTIONS" is attached to a false identification.
- 9.2 CONVEX_PROOF_2 1.12: "each outgoing cone seems to contribute with the correct sign". This holds for κ (R), not for D²K (Q).
- 9.3 CONVEX_PROOF_2 8.4 and ATOMS 1.7: see 5.6.
- 9.4 ATOMS 1.4 "the best quantity": it is the strongest survivor of one library. The data suggest a stronger inequality (5.4.4). The margins 0.034 to 0.10 in ATOMS 4.6 depend on the weight and are not bounds.
- 9.5 ATOMS 1.6 "√S is convex at first order in y": only the limit y → 0 is meant.
- 9.6 RATIO 1.2: 0.9995 is not converged.
- 9.7 RATIO 5.4 "smallest ratio 1.0000" is the weak limit. No lower bound away from it follows from the tests.
- 9.8 ANALYTIC 3.3: the minimum 0.371 is not a bound.
- 9.9 SHARP 1.3 must carry the label "assumption refuted".

## 10. Weakest point of the chain, and what is safe

10.1 **Weakest point.** No order or convexity statement is proved beyond small slopes. The chain to a theorem needs one of: DK[Z] ≥ 0 (gives star-shapedness only), concavity of r at all labels, or κ ≥ 2(e^K−1). All three are numerical. Second: even with full convexity, naked data with ⟨a⟩ ≤ 1/2 remain. This includes the known threshold solution. For them Theorem 6 needs concavity directly at the first trapped sphere, which is undecided. Third: (X) is a preprint result that nobody here has checked.

10.2 **Safe to build on.**
- The formulas for D²K and κ, and the reduction to DK[Z] ≥ 0.
- The small-data theorem with 0.2236.
- e^K = ∫₀¹exp(∫Θ²dt/t)dr and the involution.
- The interior-label counterexample.
- √(r̄−r) convex for null dust; √(ḡ₀−1) convex on the first cone; the rectangle criterion.
- SHARP 3.6, Theorems 1, 2, 4 (conditional), 7, 8, and star-shapedness in the three models.
- ANALYTIC Theorems 1 and 3, and Theorem 6 (conditional).

10.3 **Do not use.** γ ≤ 1/2 in any form; λ concave or K convex at interior labels in general directions; SHARP Theorem 3 without the repair; self-concordance of K uniformly over rays.

## 11. Not reached

- 11.1 SHARP Sections 5.2, 6, 10.1, 15.4.2, and 15.5, and all cited literature.
- 11.2 ATOMS Sections 2, 4.7, 5.3 to 5.5, and 7.2. In 7.1 I checked only the weak-field proof for θ₀² (correct).
- 11.3 RATIO Sections 4, 5.2, 6, and 7. 5.1 is correct (rederived).
- 11.4 CONVEX_PROOF_2 5.2, 6.5, and Section 9 numerics; ANALYTIC 3.1, 3.2, and 3.4.
- 11.5 All my evolution runs use one formulation. A code in central time was not used.
- 11.6 Several searches were stopped before all planned chains finished. The csv files show what is complete.

## 12. Files (`review_four/`, run after `. ./env.sh` with `$PY`)

s4.py (code and self-check), opt.py (optimizer), a_flow.py, a_q.py, a_misc.py, a_kern.py, a_vstar.py, a_attack.py (Section 4), b_counter.py, b_mass.py, b_attack.py, b_deep.py, b_far.py, b_far2.py, b_norm.py, b_push.py, b_inter.py, b_look.py, b_look2.py (Section 5), c_ratio.py, c_E.py, c_log.py, c_conc.py, echo3.py (Section 6), d_shell.py (7.4), d_race.py, d_series.py, d_neg.py, d_cut.py (Section 8). In `a_misc.log` the part A5 uses a domain that is too short; `a_vstar.log` replaces it. `b_inter_alllabels.log` covers all labels; the entries at 161 rays are not resolved.
