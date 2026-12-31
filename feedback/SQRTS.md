# Convexity of √S, S = v − y − r (2026-12-30)

> **Correction note (2026-12-30, LOCALV.md, unrefereed).** The pointwise inequality w″ − ρw′ + ½ρ²w ≥ 0 proposed here is REFUTED for general lines in data space: interval-arithmetic violation on the first cone at ∫θ₀²dr/r = 30.5, and two smooth regular data sets (three grids, two codes). Items 1.5, 1.7 and the recommendation in Section 5 must use the weaker inequality wS″ + Sw″ − S′w′ ≥ 0 instead (it still implies convexity of √S; proved on the first cone at any strength). Section 4.3 "no violation" for large first-cone strength is false; Section 5.5 is wrong that the central lapse is the missing estimate. Convexity of √S itself is not refuted.

Notation as in ATOMS.md and W4_PROOF.md: y = label of the outgoing cone, v = label of the ingoing ray, λ = ∂_v r = e^{−K}, S(y,v) = v − y − r = ∫_y^v (1−λ) dw. A prime is the derivative along a line h + tδ in the data. W₄(y,v) is the coefficient of s⁴ in 1 − λ(y,v) for the data s·h, S₄ the same for S, Q the coefficient of s² in S.
Labels: PROVED, PROVED WITH EXACT COMPUTER VERIFICATION, NUMERICAL (double precision, not certified), REFUTED, OPEN. One author, no second reader. Files: `sqrts/`.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | Convexity of √S is **not refuted** in any report, at interior labels or at arrival. The refuted statements concern K, λ, √K, and √(1−λ) at interior labels (Section 2). | status check |
| 1.2 | Convexity of √S at all labels for all data. | **OPEN** |
| 1.3 | **Theorem 1.** For all h ∈ C¹ and all labels 0 < y < v: W₄(y,v) ≥ (1/(2v)) ∫₀^y P(u,v)²(v−u)^{−2} du, P(u,v) = ∫_u^v (h − mean of h on [u,v])². So W₄(y,v) > 0 and S₄(y,v) > 0 if h is not constant on [0,v]. | PROVED WITH EXACT COMPUTER VERIFICATION (one polynomial certificate) |
| 1.4 | **Corollary.** On every finite-dimensional space of C¹ data and at every label, √S is convex on a neighborhood of 0. The same holds for (V) below. | PROVED, given 1.3 |
| 1.5 | **New sufficient inequality (V):** with ρ = S′/S and w = 1−λ, w″ − ρw′ + ½ρ²w ≥ 0 at every label. It says that S″ − S′²/(2S) = 2√S(√S)″ is nondecreasing in v on each cone. **(V) implies that √S is convex.** | implication PROVED; (V) NUMERICAL |
| 1.6 | (V) holds for null dust at any strength. On the first cone (limit y → 0) it holds if ∫₀^vθ₀²dr/r ≤ 2.4. At fourth order in the amplitude it is Theorem 1. | PROVED |
| 1.7 | (V) holds in the class of data that refutes convexity of K and √(1−λ) at interior labels. | NUMERICAL |
| 1.8 | Sharper form of 1.2: 1 − S′²/(2SS″) ≥ S/(v−y). Smallest quotient of the two sides on resolved runs: 1.0004, approached at the threshold. | NUMERICAL |
| 1.9 | No violation of √S convex in the new search. Every negative value was on a coarse grid and vanished on a finer one. | NUMERICAL |

1.10 **Plain meaning.** The claim survives, and it is now proved to the next order for weak data at every point, not only at the last ray. The proof does not reach strong data. The useful new fact is (V): it replaces a statement about a double integral by a statement at each point of a cone, and it holds in every case that was tested, also where the earlier pointwise candidates fail.

## 2. Status of the claim

| statement | labels | status | reference |
|---|---|---|---|
| K convex, λ concave | interior, general lines | REFUTED | ATOMS 3; REVIEW_FOUR 1.4, 5.1; AUDIT_ASTRA 1.9 |
| √K, √(1−λ) convex | interior, general lines | REFUTED | ATOMS 4.1. Direct check here (`prop.log`): 1 − w′²/(2ww″) = −88 at y = 1e−7, v = V |
| positivity of the response to each point source | – | REFUTED | ORDER2 1.6. A different quantity: the change of K caused by an added field |
| √S convex | all labels, all lines | not refuted, OPEN | ATOMS 4; REVIEW_FOUR 5.4; here |
| √(1−λ(V,V)), √K(V,V) convex | arrival | not refuted, OPEN | consequence of √S convex (ATOMS 4.2) |

- The counterexample data give a positive result for √S at every tested y, because S integrates 1−λ over the cone. The quantity 1 − S′²/(2SS″) is between 0.41 and 0.53 there.
- So no reduction of the claim is necessary.

## 3. Fourth order: proof of Theorem 1

3.1 **What the fourth-order condition is.**
- *Lines through 0.* S = Qs² + S₄s⁴ + O(s⁶), so √S = s√Q(1 + s²S₄/(2Q) + …). This is convex for small s > 0 if S₄ > 0, and it is not convex if S₄ < 0.
- *General lines.* 2SS″ − S′² = 4[Q(h)Q(δ) − Q(h,δ)²] + (sixth order). The bracket is ≥ 0, and it is zero only if δ is a multiple of h up to constants. So only the direction δ = h has a condition at the next order, and it is again S₄(h) ≥ 0. The precise statement is 3.7.
- S₄(y,v) = ∫_y^vW₄(y,w)dw. W4_PROOF.md proves W₄ ≥ 0 at arrival only. Its method does not apply without change, because the sources are cut at u = y and the ray continues. The sections below give the necessary change.

3.2 **Formula at an interior label.** Scale v = 1 and write Y for y, A = 1/(1−Y). Use x = 1/(1−v′), a = 1/(1−u), g, J, P, E, 𝒦 as in W4_PROOF.md 2.4 and 3.1, and D = A − a. The derivation of W4_PROOF.md 2.2 to 2.4 is repeated with sources u < Y. One new boundary term appears: P₀(Y)/R_Y² for each pair with w > Y. The result is

 (3.1) W₄(Y,1) = ∫₁^A da { ½aE² − ½a²∫₀^∞P²d^{−2}dd + ∫₀^D Pd^{−2}[S₀+2aS₁+a²P−2aJB/d−N+(a+d)²dβ²]dd
 + ∫_D^∞Pd^{−2}[S₀^D+2aS₁^D+a²(E−e_D)−a²DJ²/d²−2aJB_D/d−N_D+(a+d)²Dβ²+(a+D)²e_D]dd − E∫₀^De dd }.

- Here a letter with index D is the value at d = D, and S₀^D, S₁^D are S₀(D), S₁(D).
- *Check.* `cone.py`, `conv.py`, h = v²: at Y = 0.8 the formula gives 0.0049728, 0.0049769, 0.0049780 on three grids. The series code of the referee gives 0.0049782. At Y = 0.3: 0.0018349 and 0.0018350.

3.3 **Exchange with weight ½.** ∫₁^Ada∫₀^De(a,d)²dd = ∫₁^A(b−1)E(b)²db by Fubini. Only cones with b < A occur. So with weight ½

 (3.2) W₄(Y,1) = ½∫₁^AE²da + ∫₁^AΦ(a)da, Φ = {…} + ½∫₀^De²dd − ½aE².

- The weight 1 of W4_PROOF.md fails for D < a (NUMERICAL, `conemin.py`). The weight ½ is the only one that works for all D in the tests.

3.4 **Integration by parts.** Use β² = P′ in both ranges, and E − e = P + J²/d. All boundary terms at d = D cancel, and so do ½DE² and all terms with E inside [0,D]. The result is **Φ = F₀ + aF₁ + a²F₂**, where
- F₀ = ∫₀^D { P(S₀ + J²d − N)d^{−2} + J⁴d^{−2}/2 } dd + ∫_D^∞ Pd^{−2}(S₀^D + D²e_D − N_D) dd,
- F₁ = ∫₀^D 2P(S₁ − JB/d)d^{−2} dd + ∫_D^∞ Pd^{−2}(2S₁^D + 2De_D − 2JB_D/d + DP) dd,
- F₂ = ∫₀^D P²d^{−2} dd + ∫_D^∞ Pd^{−2}(E − P/2 − DJ²/d² + DP/d) dd.

The inner integrals contain only quantities of the interval [a, a+d]. Check: `split.py` (identity with (3.1) to 13 digits on random data) and `conv.log`.

3.5 **Lower bound of the outer integrals.** Scale D = 1. Let U = J(1), and let b, p, m, s₀, s₁ be B, P, N, S₀, S₁ at d = 1, G = p + U², e = e_D. For d ≥ 1: P is nondecreasing, and J = U + j with j² ≤ (d−1)e.
- *F₂:* E ≥ P + J²/d ≥ P + J²/d². So the integral is ≥ ∫P d^{−2}(P/2 + P/d) ≥ p².
- *F₁:* abs(2jb/d) ≤ 2e + b²/8. So the bracket is ≥ X + P with X = 2s₁ − b²/8 − 2Ub/d. Also P² + PX ≥ p² + pX + (2p+X)(P−p). The first part integrates to L₁ = p(p + 2s₁ − b²/8 − Ub). The second part is ≥ 0. If Ub ≤ 0, use 2p + 2s₁ − b²/8 ≥ 0. If Ub > 0, both factors increase in d, and Chebyshev's integral inequality reduces the claim to 2p + 2s₁ − b²/8 − Ub ≥ 0. Both forms are positive definite in γ: with u = ∫γ, c = ∫tγ, b = u − c, the minimum of ∫(1+t)γ² for given (u,c) has a matrix with entries in log 2, and the resulting 2×2 determinants are 9.7 and 29 (`lemma.log`: smallest eigenvalues 0.24 and 0.71).
- *F₀:* put δ₀ = m − s₀. If δ₀ ≤ 0, the integral is ≥ −δ₀p. If δ₀ > 0, it is ≥ −δ₀(p + ¾U²). Proof: for e ≥ δ₀ it is ≥ 0. For e < δ₀, compare γ with the constant U/d on [0,d]:
 P(d) ≤ p + U²(1−1/d)² + (5/3)e + (5/2)(d−1)U²/d², so ∫₁^∞Pd^{−2} ≤ p + ¾U² + (5/3)e.
 Then (δ₀−e)(p+¾U²+(5/3)e) ≤ δ₀(p+¾U²) holds if (5/3)δ₀ ≤ p + ¾U². With γ = U + η and k = ∫₀^tη: δ₀ = 6U∫tk + ∫k² − ∫t²η² ≤ (2/√5)abs(U)√p + p/π². The discriminant condition is (5/3)²·(4/5) = 2.222 < 4·(3/4)·(1 − 5/(3π²)) = 2.493. ∎

3.6 **Certificate for the inner integrals.** Scaled variables at distance d as in W4_PROOF.md 4.3, r = a/d. The search was a semidefinite program for polynomials v₀, v₁, v₂ of degree 4 in (U,b,p,m,s₀,s₁), with v₁ and v₂ multiples of p. Put 𝒱(d) = d³v₀ + ad²v₁ + a²dv₂, and let I_i be the scaled inner integrands of F_i. The file `cert_cut.json` contains rational coefficients with these three properties:
- (i) Σr^i[I_i + (3−i)v_i + d∂_dv_i] is a sum of terms z·⟨q, T q⟩ with positive definite Gram matrices. T is the moment matrix of (tγ, γ, J, 1) on [0,1]. The factors z are 1, p, m, s₀, s₁, (γ−U)², rp, and r(γ−U)², all ≥ 0.
- (ii) Σr^i(L_i − v_i) has such a form with the extra factor s₀−m, when L₀ = p(s₀−m) and s₀ ≥ m.
- (iii) The same with the factor m−s₀, when L₀ = (s₀−m)(p+¾U²) and s₀ < m. In (ii) and (iii) L₁ is as in 3.5 and L₂ = p².

`verify_cut.py` checks everything in exact rational arithmetic with sympy: the moment matrix and the derivatives of the states on a general cubic γ, the three identities, and the sign of every pivot. Result: exact, smallest pivot 0.0083 (`verify_cut.log`). It uses no code of the search.
- *Conclusion.* 𝒱(0+) = 0 for bounded γ, because the scaled states are bounded. (i) gives ∫₀^D(inner) ≥ −𝒱(D). (ii), (iii), and 3.5 give (outer) ≥ 𝒱(D). So Φ(a) ≥ 0. With (3.2), W₄(Y,1) ≥ ½∫₁^AE²da. Scaling back gives Theorem 1. ∎
- At Y → 1 this is a second proof of W₄ > 0 at arrival, with a simpler reduced form but a longer certificate.

3.7 **Corollary 1.4, proof.** Let X be a finite-dimensional space of C¹ data modulo constants. Fix 0 < y < v and data that are not constant on [0,v]; other data have S = 0. Q is then a positive definite form on X. S is analytic near 0 (ANALYTIC.md Theorem 1) and even. Let abs(h)² = Q(h), write δ = αh/abs(h) + η with Q(h,η) = 0. Then
 2SS″ − S′² = 4abs(h)²abs(η)² + 12α²Q(h)S₄(h)/abs(h)² + O(abs(h)⁴(abs(α)abs(η) + abs(η)²)) + O(abs(h)⁶α²).
By compactness S₄(h) ≥ c·abs(h)⁴ with c > 0. The mixed term is at most abs(h)²abs(η)² + C·abs(h)⁶α². This has one more factor abs(h)² than the second term, which is ≥ 12c·abs(h)⁴α². So the sum is ≥ 0 for small abs(h). ∎
- For (V) the same argument applies. The second-order part is 2q(δ − ½ρh), q = second-order form of 1−λ. It is zero only if δ is a multiple of h. In the direction h the first remaining term is 6W₄(y,v) (times s⁴).
- The size of the neighborhood depends on X and on the label. **A uniform statement for all C¹ data with small slope is OPEN.**

3.8 **What the fourth order cannot decide.** Theorem 1 gives the same local statement for √(1−λ(y,v)) at interior labels. That function is not convex at finite amplitude (Section 2). So positivity at fourth order does not separate the true candidate from a refuted one. A finite-amplitude proof must use the integral over the cone, or an inequality such as (V).

## 4. The inequality (V)

4.1 **(V) implies convexity of √S [PROVED].** Let H = S″ − S′²/(2S). Then S_v = w gives H_v = w″ − ρw′ + ½ρ²w. For v → y, S = (v−y)w(y,y) + …, so H → 0. So (V) gives H ≥ 0 and (√S)″ = H/(2√S) ≥ 0. ∎
- At arrival (V) is the convexity of √(1−λ(V,V)). At interior labels it is weaker than convexity of √(1−λ): it asks for the sign at the single value ρ = S′/S and not for all ρ.
- Equivalent form: λ(K″ − K′² − ρK′ − ½ρ²) + ½ρ² ≥ 0.

4.2 **Null dust [PROVED].** S_v = w = α²/(2D), D = r = r̄ − S, α = (2m)^{1/2} a norm of the data (ATOMS.md 4.5). With p = α′/α, q = S′/D = ρS/D:
 (4.1) (w″ − ρw′ + ½ρ²w)/w = 2(p + q − ρ/2)² + 2α″/α + (3/2)ρ²S/D + H/D.
Since α″ ≥ 0, H_v ≥ (w/D)H. So H ≥ 0 from zero initial values, and then (V) holds. ∎ This is a second proof of Theorem 2 of ATOMS.md. **In dust the inequality propagates itself.**

4.3 **First cone [PROVED for L₀(v) ≤ 2.4].** For y → 0: S/y → X = mean over t ∈ [0,v] of Y_t = e^{L₀(t)} − 1, and w/y → (Y_v − X)/v.
- *Lemma.* Put f_t(ρ) = Y_t″ − ρY_t′ + ½ρ²Y_t and ρ_v = Y_v′/Y_v. If L₀(v) ≤ 2.4, then f_t(ρ_v) ≤ f_v(ρ_v) for t ≤ v.
- *Lemma ⇒ (V).* Averaging gives mean f_t(ρ_v) = H_X + ½X(ρ_v−ρ)², H_X = X″ − X′²/(2X). Also f_v(ρ) = f_v(ρ_v) + ½Y_v(ρ−ρ_v)². So f_v(ρ) − H_X ≥ ½(Y_v+X)(ρ−ρ_v)² ≥ 0, and this is v·(V)/y.
- *Proof of the lemma.* Let (α,β,γ) and (a,b,c₂) be (L, L′, L″) at t and v, δ = a − α. Increments of L are squares, so (b−β)² ≤ 2δ(c₂−γ) and β² ≤ 2αγ. For ρ_v = 0 the claim follows from e^δ/(2δ) ≥ e/2 > 1. Otherwise scale ρ_v = 1, so b = 1 − e^{−a}. Put s = b − β, c = 2b − 1, η = e^δ − 1. After elimination of c₂ and γ, e^{−α}(f_v−f_t) is at least
 s²(e^δ/(2δ) − 1) + sc + η(1+c²)/4.
 This is ≥ 0 if ℓ(δ) := (e^{2δ}−e^δ)/(2δ) − e^δ + 1 ≥ c²/(1+c²). The series ℓ = ½ − δ/4 + δ²/12 + 7δ³/48 + … has positive coefficients from δ² on. So ℓ ≥ ½ − δ/4, and ℓ ≥ 0.41.
 - c ≥ 0: 0.41 is enough for c ≤ 0.833, that is a ≤ 2.48.
 - c < 0: then δ < a < log 2, and ½ − c²/(1+c²) ≥ (1−c²)/4 = e^{−a}(1−e^{−a}) ≥ a/4 ≥ δ/4. ∎
- For large L₀ the lemma is false: for a = 20, 30, and 40 the lower bound before the last simplification, which is attained, is negative for some δ (`lemma.log`). (V) on the first cone still had no violation, with L₀ up to 700 (`vfirst.py`, `vfirst2.py`; smallest ratio (sum)/(sum of absolute values) 0.002, for a very weak field outside a strong one). NUMERICAL.

4.4 **Tests of (V) [NUMERICAL].** Measure: (V) divided by (sum of the absolute values of its terms)·(1−λ). In the weak limit with δ = h it equals ¾W₄/(coefficient of s² in 1−λ)².
- Random lines at all labels, 0.5 and 0.95 of threshold (`prop.log`): (V) ≥ 0 at every label.
- Class of ATOMS 3.2: (V) holds from y = 1e−9 to 1e−2, also at the labels where w″ < 0.
- Lines near threshold, 1−s/s* = 0.1 to 1e−6 (`vdir.log`): smallest value 0.28 to 0.31 at 301 and 601 rays. Two negative values at 301 rays, 1−s/s* = 1e−6, are absent at 601 rays.
- Search: Section 6.

## 5. Attempts at a full proof, and the first step that fails

| attempt | first failing step | label |
|---|---|---|
| 5.1 S = ∬q over the rectangle, √S as L² norm of √q | √q is not convex: D²q < 0 at some points | REFUTED (ATOMS 5.2) |
| 5.2 S = ∫w dv, √S as L² norm of √w | √(1−λ) is not convex at interior labels | REFUTED (Section 2) |
| 5.3 Comparison argument of null dust: S_v = F(α,S) with α convex | for the field α² is the local mass, and √M is not convex in the data once waves leave through the cones | REFUTED (ATOMS 4.1) |
| 5.4 Differential inequality in y: S_y = x = ν(y,v) − 1, need x″S − x′S′ + xS′²/(2S) ≥ 0 when (√S)″ = 0 | false at 22 to 67 % of the labels, with relative size up to −0.98. S decreases in y after the wave has passed | REFUTED (`prop.log`, 201 and 401 rays) |
| 5.5 Differential inequality in v, that is (V) | not refuted. To prove (V) at finite amplitude one must control K″ from below. K_y contains the central lapse e^{−K(y,y)}, and its second derivative brings −K″(y,y) times a positive factor. No bound of this term by the others was found. | OPEN |
| 5.6 Fourth-order method at all orders | the certificate is specific to degree 4, and by 3.8 it cannot separate √S from √(1−λ) | – |

- **5.5 is the recommended route.** In dust the term that corresponds to H on the right of (4.1) has a good sign, and the inequality closes. For the field, the missing part is one estimate for the lapse.

## 6. Adversarial search [NUMERICAL]

Data and direction are free. G = 1 − S′²/(2SS″), σ = S/(v−y). √S is convex if and only if S″ ≥ 0 and G ≥ 0. All derivatives along the line are exact for the discrete scheme.

6.1 **Lines near the threshold** (`near.py`, `near.jsonl`): six profiles, three directions each, 35 amplitudes per line from 1−s/s* = 0.3 to 1e−9, grids of 301 and 601 rays with points concentrated at the first singular ray. ATOMS.md 4.6 stopped at 0.97 of threshold, REVIEW_FOUR.md 5.4 at 0.9999.
- Resolved range (1−s/s* ≥ 1e−6, 405 and 414 runs): no violation. Smallest G/σ = 1.0014 and 1.0012. Smallest S″ divided by its weak-field form = 1.0000003.
- At 1e−6 to 1e−7 one line at 1201 rays gives G/σ = 1.0009 and 1.0004, with σ = 0.9983 and 0.9991. So the quotient tends to 1 only because G and σ both tend to 1.
- Below about 1e−7 negative values occur next to the critical ray, where K is largest. Four of the six profiles show them. For profiles 0, 2, and 4 they are present at 301 rays and absent at 601 rays. For profile 3 they are present at 601 rays from 6e−8 and absent at 1201 rays down to 1e−8. At 1201 rays G/σ falls below 1 or G is negative at 1e−8 or 1e−9 (`near3.py`; no log was kept). These runs are not resolved and are no evidence for or against the claim.
- *Why this range matters.* Near the threshold S contains a term (1−s/s*)^{2γ} times a log-periodic function (heuristic: S has the dimension of a length, and the time integral of the mass that of its square). Its second derivative dominates, and it could change sign for a strong oscillation. The runs cover more than one such period (about two decades). No sign change was found.

6.2 **Search with an evolution strategy** (`adv.py`, `adv.csv`): 35 chains, 11 to 32 free coefficients, 0.5, 0.9, and 0.999 of threshold, two final grids per chain. Smallest value per basis on the finer grid:

| basis | G/σ (√S) | (V), measure of 4.4 |
|---|---|---|
| cosines | 1.092 | 0.264 |
| steps on a logarithmic scale | 1.023 | 0.522 |
| six free pulses | 1.018 | 0.136 (0.190 at 1441 rays) |
| six free steps | 1.105 | 0.159 (0.201 at 1441 rays) |
| slow logarithmic profile and two pulses | 1.235 | 0.127 (0.169 at 1441 rays) |
| known echoing solution and cosines | 1.016 | 0.388 |

- All final values are positive. For weak fields (V) cannot fall below ¾·inf W₄/q², which is about 0.14 by the values of `b_attack.csv` (rows W). The small values in the last column are of this kind, up to grid error.
- *Limit of the search.* For the three bases with narrow structures the optimizer followed errors of the coarse grid (large negative values, all of which vanish on finer grids). So for these bases the search is weak. The first version, with coarser guards, is in `first_guard/` and is not used; its worst case (G/σ = −1.5 at 481 rays) is 1.71 at 961 and 1441 rays (`fine.py`).

6.3 **Smallest margins.** √S convex: G/σ = 1.0004 at 1e−7 from threshold, G = 0.9995 there. G itself is small only where σ is small (weak fields), as in REVIEW_FOUR.md 5.4.3. (V): 0.127 in the measure of 4.4.


## 7. Not checked

- 7.1 No second reader. Read first: (3.1), the cancellation in 3.4, 3.5, and 4.3. The certificate itself is checked by machine.
- 7.2 The derivation of (3.1) uses W4_PROOF.md Sections 2 and 3. It was checked numerically, not symbolically.
- 7.3 All evolution runs use one code (`review_four/s4.py`, order 4, exact derivatives along the line). It is not the code of ATOMS.md, but it has the same unknowns (h,K).
- 7.4 1.8 has no proof in any limit here. It would say that arcsin√σ + √(σ(1−σ)), σ = S/(v−y), is convex.
- 7.5 No literature search was made. No novelty is claimed.
- 7.6 The searches are local and short. Below 1−s/s* = 1e−7 the runs are not resolved.

## 8. Files (`sqrts/`)

`cone.py`, `conv.py`, `conemin.py`, `split.py`, `disc.py`, `disc2.py`, `inner*.py` (reduced fourth-order form and its minima); `sdp2.py`, `sdp4.py`, `null.py`, `exact.py` (search and rounding of the certificate; `sdpcut.py`, `sdp3.py`, `diag*.py`, `f1scan.py` are earlier versions); `cert_cut.json`, `verify_cut.py`, `verify_cut.log` (certificate and exact check); `prop.py`, `vdir.py`, `vfirst*.py`, `kfirst.py`, `lemma.py` (Section 4, 5.4); `near.py`, `near3.py`, `adv.py`, `fine.py`, `near.jsonl`, `adv.csv`, `best/`, `first_guard/` (Section 6). The virtual environment was deleted. To restore it: `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`.
