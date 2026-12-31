# Analytic dependence on the amplitude and the sharp transition (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. Notation of REDSHIFT.md and PAIRING.md. The sets D, B, N, the assumptions (X), (E), (C), and F = ∂_v r = e^{−K} at fixed labels (y,V) are those of SHARP.md Section 2. σ = s², W = 1 − e^{−K}, s* = threshold. One author, no second reader. Scripts and logs: `analytic/`.
Labels: PROVED, PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL (double precision, not certified), OPEN.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | The solution is a real-analytic function of the data, in C^k with k ≥ 1, on every region before the first singular ray (Theorem 1). | PROVED |
| 1.2 | At the threshold, the radius of convergence in s of K(y,y;·) shrinks to 0 as y → V. It behaves as (V−y)^p times a periodic function of log(V−y). Fitted p: 4.33 to 4.69 on two lines. Expected: 4.355. | NUMERICAL (3.1) |
| 1.3 | The nearest complex singularity in s is on the **real axis, on the collapse side**. Off the ray σ ≥ σ*, no complex singularity was found near the disk abs(σ) ≤ σ*. | NUMERICAL (3.2, 3.4) |
| 1.4 | New statement: **all Taylor coefficients of W(v;σ) at σ = 0 are ≥ 0** (28 lines, order 40; search in 6 bases, no violation). | NUMERICAL (3.3) |
| 1.5 | 1.4 implies that K(v;·) is increasing and convex on the first interval of dispersal, and that (E) holds at arrival. The end of the interval is exactly the radius of convergence. Truncated sums give upper bounds for s*. | PROVED UNDER 1.4 and (X) (Theorem 2) |
| 1.6 | 1.4 is true for ingoing null dust. | PROVED (4.4) |
| 1.7 | **The route in its direct form gives nothing.** A function that is polynomial in s, with all the properties 1.1, 1.4, (X), (E), and (C), has an interval of naked data (5.1). | PROVED |
| 1.8 | If N is locally the zero set of an analytic function near each of its points, then N is discrete on every line with small amplitudes in D. Convexity is not needed. | PROVED (Theorem 3) |
| 1.9 | Hyperbolicity of the naked solution and analyticity of the flow do not give the hypothesis of 1.8. There is an analytic counterexample with N = countable set with a limit point (6.3). | PROVED |
| 1.10 | Quantities with log-periodic scaling at s* are not definable in any o-minimal structure. | PROVED (Prop. 4), given the scaling |
| 1.11 | **"N is one point on each line" is false** as a target: a line with two pulses has two such points. The correct target is "N is discrete". | NUMERICAL (7.1) |
| 1.12 | A criterion for trapping just above a naked datum: P(y) > 1 near V, P defined in 7.2. It needs no count of growing modes. | PROVED UNDER (X), (E), (C) |
| 1.13 | P > 1 on 31 of 32 cones on each of two grids (smallest value in a period: 1.6 to 2.6). The exception is at the resolution limit. | NUMERICAL (7.3) |

1.14 **Plain meaning.** The solution depends analytically on the amplitude, but only before the singular point. At the singular point this is lost in the strongest possible way. So the identity theorem cannot be applied directly. It helps only after one proves how each naked singularity attracts nearby data. The numerical work gave two useful by-products: a positivity property of the power series in the amplitude, and a finite test for "slightly more amplitude gives a black hole".

## 2. Analyticity on the regular region

2.1 **System.** On 0 ≤ y ≤ v ≤ V, with λ = e^{−K}, r = ∫_y^vλ, φ = r^{−1}∫_y^v hλ, θ = h − φ, log g = ∫_y^vθ²λ/r:
 (2.1) K_y = e^{−K(y,y)}r^{−2}∫_y^vθ²gλ dw, h_y = K_yθ, h(0,·) = h₀, K(0,·) = 0.
X_V = functions u on the triangle such that u and ∂_vu, …, ∂_v^k u are continuous, k ≥ 1.

2.2 **Theorem 1 [PROVED].** Let h₀ ∈ C^k([0,V]) be real, k ≥ 1, with a regular solution (h,K) ∈ X_V². Then there is a neighborhood 𝒰 of h₀ in the complex space C^k([0,V];ℂ) such that (2.1) has a solution for each datum in 𝒰, unique near (h,K), and the map 𝒰 → X_V² is holomorphic. So for real data the solution map is real-analytic, and s ↦ K(y,v;s) is real-analytic for y ≤ v < v_*(s). The convergence is uniform on compact sets of labels.
- *Proof.* Fix y. Write (h,K) for functions in C^k([y,V];ℂ), which is a Banach algebra. Put (Mf)(v) = ∫₀¹f(y+t(v−y))dt. M is bounded on C^k. Then r = (v−y)ρ with ρ = M(λ), and φ = ρ^{−1}M(hλ). ρ is invertible near the real solution.
 - ϑ := θ/(v−y) = ρ^{−1}∫₀¹λ(w)(1−t)∫₀¹h′(w+τ(v−w))dτdt, w = y+t(v−y). So (h,K) ↦ ϑ is analytic into C^{k−1}.
 - Let (Tf)(v) = ∫₀¹t²f(y+t(v−y))dt. (v−y)Tf = (v−y)^{−2}∫_y^v(w−y)²f dw, and its derivative is f − 2Tf. So f ↦ (v−y)Tf is bounded from C^{k−1} to C^k.
 - log g = ∫_y^v(w−y)ϑ²λρ^{−1}dw is in C^k. K_y = e^{−K(y,y)}ρ^{−2}(v−y)T(ϑ²gλ) is in C^k. So is K_yθ.
 - These are compositions of bounded linear maps, products, exponentials, and inverses. So the right side of (2.1) is an analytic map 𝓕_y on an open subset of C^k([y,V])². On a small neighborhood of the compact orbit, 𝓕_y and its derivative are bounded uniformly in y.
 - Let Φ(h₀,u) = u − (h₀,0) − ∫₀^y𝓕_{y′}(u(y′,·))dy′ on X_V². Its derivative in u is I minus a Volterra operator with a bounded kernel, so it is invertible (Neumann series, terms at most (LV)^n/n!). The analytic implicit function theorem gives the claim. ∎
- This is the standard contraction argument. Christodoulou (1986) proves local existence in this gauge by contraction [memory]. I did not find his statement on analyticity.

2.3 **After a zero of ∂_v r [PROVED, standard].** For fixed y < v_*, away from the center, (r, φ, log Ω) in double null gauge solve a semilinear system that is analytic for r > 0. Picard iteration on rectangles gives real-analytic dependence on s, also through ∂_v r = 0, up to r = 0. So "a sphere with ∂_v r ≤ 0 at the labels (y,v)" is the condition that one analytic function of s is ≤ 0.

2.4 **Limits of the statement.**
- 2.4.1 Theorem 1 has no uniformity as y → v_*(s). If s₀ ∈ N, V = v_*(s₀), and s_y is the nearest s > s₀ with v_*(s_y) ≤ y, then under (X) the radius of convergence of the solution up to y is at most s_y − s₀. The solution is not regular up to y at s_y. PROVED UNDER (X). For a strictly decreasing v_* that is continuous at s₀ this tends to 0.
- 2.4.2 **Dilations lose analyticity.** The map ρ ↦ h(ρ·) is analytic only if h is analytic. Renormalization at a singular point uses a dilation and a shift that depend on s. So for data that are only C^∞, the coefficient of a growing mode at O(s) is expected to be only smooth in s, not analytic. PROVED for the dilation map; FORMAL for the consequence. The works in 6.4 use analytic functions for this reason.

## 3. Numerical evidence on complex singularities

3.1 **Radius of convergence at the threshold** (`near.py`). `ser.py` carries truncated power series in s through the scheme of review_scan/dn.py. It agrees with direct evaluation to 1e−14. Order 30, expansion at s = s*, grids of 300 and 500 rays clustered at V. R(y) = radius for K(y,y;·), in units of s*.

| line control, 500 rays: V−y | 0.473 | 0.219 | 0.150 | 0.0828 | 0.0571 | 0.0262 | 0.0182 |
|---|---|---|---|---|---|---|---|
| R(y) | 8.4e−4 | 9.6e−6 | 4.0e−6 | 1.1e−7 | 5.2e−8 | 8.7e−10 | 4.2e−10 |
| R(y)/(V−y)^{4.355} | 0.022 | 0.0072 | 0.016 | 0.0055 | 0.014 | 0.0068 | 0.016 |

- Fit log R = p log(V−y) + periodic term, for V−y between 0.01 or 0.05 and 0.4: p = 4.33 to 4.53 (pair), 4.44 to 4.69 (control). The fitted angular frequency in log(V−y) is 6.03 to 6.60. Expected: p = λ/(1−⟨a⟩) = 2.674/0.614 = 4.355, and frequency 2π/((1−⟨a⟩)·1.7227) = 5.94. The fit moves toward these values when the range grows. The range has about three periods.
- On the line "inner" the critical region starts at V−y < 0.1, and the fit does not give the exponent (5.1 to 5.9).
- Meaning: if the data are close to one growing mode, K(y,y;s) is a function of (s−s*)·r_C^{−λ} and of the phase of log r_C. This function is analytic at 0 with a finite radius.

3.2 **Position.** All coefficients c₁ to c₃₀ are positive on all 200 expansions of 3.1. By the Vivanti–Pringsheim theorem, such a series has a singularity on the positive real axis at its radius. The poles of the Padé approximants of dK/ds are at 1.00 to 1.03 times the radius, within an angle of 0.03 of the real axis. The residue is near −0.4 where one pole is separated (the pole sums are not resolved better). A simple pole of dK/ds with residue −q is a logarithm in K.

3.3 **Expansion at zero amplitude** (`zero.py`, `adv.py`, `adv2.py`). K = ΣK_nσ^n, W = ΣW_nσ^n.
- 28 lines (11 of PAIRING.md, 12 random, steep front, oscillation, three pulse combinations), 151 and 301 rays, order 40, every ray: K_n ≥ 0 and W_n ≥ 0. The only negative values are at the few cells next to the center, with relative size below 1e−21. They move to higher n on the finer grid.
- Search for a negative value: 14 coefficients, 6 bases, n ≤ 10, 24 chains with 700 or 2500 evaluations. Smallest W_n/K₁^n: **0.371** (n = 3; 0.379, 0.374, 0.371 at 101, 201, 401 rays). Smallest K_n/K₁^n for 2 ≤ n ≤ 10: 0.93. For the 12 long chains, n up to 24 was also evaluated, and all values are positive.
- W₂ ≥ 0 is (E) at fourth order. W₁ = K₂ ≥ 0 is proved (PAIRING.md 6.1).
- **Conjecture (P): W_n(v) ≥ 0 for all n, all v, and all C¹ data.** OPEN for n ≥ 2.

3.4 **Complex amplitudes.**
- `plane.py`, five lines, 201 and 401 rays. On the ray arg σ = α, the complex solution first breaks down at abs(σ)/σ* of 2.0 to 11 (α = 0.02π, 201 rays) and 2.6 to 15 (401 rays); 4.1 to 26 for α = 0.1π; and 25 or more for α = π/2. For α = π (field with negative energy) there is no breakdown up to 60. The values at small α grow with resolution. The steps in abs(σ) were 6 %.
- `arc.py`, on circles s = s*(1+δe^{iβ}), δ = 0.1 to 1e−5, two lines: no breakdown for β above 0.04π to 0.07π at 300 rays and 0.02π to 0.05π at 600 rays. The limiting angle falls by about a factor 1.4 to 2.0 per refinement.
- This supports: on these lines, K(v;·) is analytic on a large neighborhood of the disk without the cut σ ≥ σ*. That the limiting angle is exactly 0 is not resolved.

3.5 **First singular point inside a black hole** (`cut.py`). Cut the data at R below the critical ray. Then the first singular ray at s_R is R itself. Four cases, 300 and 600 rays: K(y,y) = ½·log 1/(R−y) + O(1) (local slopes 0.52, 0.51, 0.50, 0.50), and the radius of convergence is proportional to R−y.
- This is the homogeneous solution k² = 1/3, with ⟨a⟩ = 1/3 and rate 1−⟨a⟩ = 2/3 (UNIFORM.md 1.13). Its conformal scale factor is (−η)^{1/2}, so ∂_v r ~ (R−y)^{1/2}. FORMAL identification, both exponents agree.

## 4. What positivity gives

4.1 **Theorem 2 [PROVED UNDER (P) on the line, and (X)].** Let (0,σ_R) be the first interval of dispersal of the domain [0,R] on the line, σ_R < ∞. Then for each v ≤ R and 0 ≤ σ < σ_R:
- (i) W(v;σ) = ΣW_n(v)σ^n, and the radius of convergence is at least σ_R. K and W are nondecreasing and convex in σ and in s, W/σ is nondecreasing, so (E) holds at arrival.
- (ii) If V = v_*(σ_R), then the radius of convergence of K(V;·) at 0 is exactly σ_R, and ΣW_n(V)σ_R^n = 1.
- (iii) If Σ_{n≤m}W_n(v)σ^n ≥ 1 for some v ≤ R and m, then σ ≥ σ_R.
- *Proof.* By Theorem 1, W(v;·) is real-analytic on [0,σ_R). A power series with coefficients ≥ 0 and radius ρ < ∞ is singular at ρ. If ρ < σ_R, W would be analytic at ρ. So ρ ≥ σ_R. The rest of (i) holds for each power σ^n, and K = ΣW^j/j. For (ii), K(V;σ) → ∞ as σ → σ_R (SHARP.md 3.1; monotonicity of K at fixed labels is not needed: K(V;σ) ≥ K(y,V;σ) → K(y,V;σ_R), and this is large by (X)). So W → 1, and the sum follows by monotone convergence. For (iii), σ < σ_R would give W(v;σ) ≥ 1 if m-sums are ≥ 1, but K is finite there. ∎

4.2 **Values** (`crit.py`, 28 lines). Upper bound for s/s* from (iii):

| m | 1 | 2 | 3 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|---|
| median | 1.653 | 1.317 | 1.203 | 1.128 | 1.062 | 1.030 | 1.015 |
| largest | 2.069 | 1.507 | 1.324 | 1.181 | 1.083 | 1.042 | 1.021 |

m = 1 is the criterion of REDSHIFT.md 3.3.3.

4.3 **Limits.** Theorem 2 concerns only the first interval. (P) says nothing about naked data above σ_R (5.1). It does not give convexity in all directions of the data space.

4.4 **Null dust [PROVED].** For ingoing null dust with amplitude s·a, r_v = ½(1 − 2σA(v)/r), A ≥ 0. Put r = r̄ − S, with r̄ the solution for σ = 0. Then S_v = σA/(r̄−S), S = 0 at the start. The right side is a power series in (σ,S) with coefficients ≥ 0. So all Taylor coefficients of S in σ are ≥ 0, by recursion, and so are those of 1 − 2r_v = 2σA/(r̄−S). So (P) holds. ∎

## 5. Search for a function F

5.1 **Obstruction for all quantities at fixed labels [PROVED].** The example of SHARP.md 3.6,
 (5.1) F(y,V;s) = 1 − s²y³/V, v_*(s) = 1/s,
 is a **polynomial** in s for all labels, and 1 − F has Taylor coefficients ≥ 0. It satisfies (X), (E), and (C). Every s ≥ 1/R is naked. So joint analyticity in s at fixed labels, together with positivity, convexity, and the extension theorem, does not exclude an interval of naked data. An argument must use the field equations in the limit y → V.
- The reason is simple. B is a union over y of sets {v_* > y, min_v ∂_v r(y,v;s) < 0}. Each is described by analytic functions, but the union is infinite. Every open subset of a line is a countable union of intervals. So this description alone gives no information about N.

5.2 **Examples in exact solutions [PROVED].** For ds² = −(1−2μv/r)dv² + 2dvdr + r²dω² (self-similar null dust), the lines r = xv are null if 2x² − x + 2μ = 0. This has real solutions exactly for μ ≤ 1/16. So the metric is analytic in μ, the outcome is semialgebraic in μ, and the naked set is an interval. Analyticity and definability do not prevent an interval. This model has no regular center after the first arrival.

5.3 **Candidates.**

| candidate | behavior | verdict |
|---|---|---|
| (a) μ or ⟨a⟩ on the past cone of the first singular point | On B it is not a trapping signal: ⟨a⟩ = 1/3 for collapsing data (3.5). At the threshold ⟨a⟩ = 0.386, at the second echoing solution 0.661. On D there is no such point. | jumps; no analytic function |
| (b) coefficient c(s) of the growing mode at O(s) | Zero on the stable manifold, two signs on the two sides. Analytic if the renormalization map is analytic and hyperbolic at the limit solution. Defined only near one limit solution. | the only usable candidate; see Section 6 |
| (c) e^{−K} on the last regular ray | Positive and analytic for s < s_V, zero at s_V. Near s*: ε^{0.144}·periodic(log ε), ε = 1 − s/s*. | not analytic at s*; also zero for black hole data |
| (c′) F(y,R;s) at fixed y | Analytic. Its zeros are trapped data, not naked data. Under (E), F > 0 on N for y < v_*. | wrong zero set |
| (d) u_*(s) or v_*(s) | Exists only for s ≥ s*. By 3.1, V − v_*(s) behaves as ε^{0.230}·periodic(log ε). | no counterpart on the side D |

5.4 **Interior information is not enough [NUMERICAL, 3.5].** The first singular point of the center in black hole collapse has K = ½log 1/(V−y) + O(1), and its perturbations grow as (V−y)^{−1}. So it satisfies both conditions that SHARP.md 3.4.4 derives for an interval of naked data. The only difference is the region v > V, where trapped spheres exist. So no function of the solution inside the past cone, of size or growth type, separates "interval of naked data" from "black holes". For this limit solution a proof must use the exterior.

5.5 **Two branches, one function? No [FORMAL, from the scaling law].** On each side the observables have the form ε^p·Q(log ε), Q periodic with frequency 2π/log(100.15) = 1.364 in log ε, that is, a sum of complex powers ε^{p+1.364ik}.
- If Q is not constant, there is no Puiseux expansion.
- Continuation from s < s* to s > s* through complex s multiplies the term k by e^{±1.364πk}, e^{4.28} = 72.6. So the two branches are not continuations of each other in a simple way. By 3.4 the complex solution on the edge of the cut is complex, and it is not the black hole solution.
- **The germ at s* is lost, but in a controlled way.** In the variable z = ε·r_C^{−λ} the solution is analytic near z = 0. The limit y → V sends z to ∞. This is the exact obstruction to the use of observables.

5.6 **Proposition 4 [PROVED].** Let f > 0 on (0,ε₀) satisfy f = ε^pQ(log ε)(1+o(1)), with Q > 0 continuous, periodic, and not constant. Then f is not definable in any o-minimal expansion of the real field.
- *Proof.* If f is definable, so is f(Λε)/f(ε) for each Λ > 0, and it has a limit as ε → 0 by the monotonicity theorem. So Q(x+ℓ)/Q(x) is constant for ℓ = log Λ. Q is bounded and periodic, so the constant is 1. So every ℓ is a period, and Q is constant. ∎
- So the map from s to the solution near the threshold cannot be definable, if the scaling law with a true oscillation holds. The outcome set itself can still be definable (a point is).

## 6. When the identity theorem works

6.1 **Theorem 3 [PROVED].** Let J be an open interval and N ⊂ J relatively closed. Assume: each s₀ ∈ N has a neighborhood I and a real-analytic map c from I to a Banach space with N ∩ I = {s ∈ I : c(s) = 0}. If N ≠ J, then N is discrete in J.
- *Proof.* Let N′ be the set of limit points of N in J. It is closed in J. If s₀ ∈ N′, then c has zeros accumulating at s₀, so c = 0 on I (after I is replaced by an interval), and I ⊂ N, so I ⊂ N′. So N′ is open. J is connected, so N′ = ∅ or N′ = J. The second case gives N = J. ∎
- On a line through 0, small amplitudes are in D. So N ≠ J.
- Different points may have different functions c. **A single F or a countable family is not needed.** If only N ∩ I ⊂ {c = 0} is known, one must also exclude c ≡ 0.
- This uses neither (E) nor convexity.

6.2 **Proposition 5 [PROVED].** Let N ⊂ X be closed.
- (i) Let h* = s₀h ∈ N. Suppose that near h* the set N **is** a C¹ submanifold of codimension ≥ 1, and that for some R′ ≤ R the dispersing set of the domain [0,R′] is convex, contains a ball at 0, has h* in its closure, and does not meet N near h*. Then s₀ is isolated in N ∩ {s·h}. Proof: if not, h is tangent to N at h*. SHARP.md Theorem 4 excludes this. At s_R one can take R′ = R. If N only lies **in** a submanifold, the proof fails, because the submanifold can continue into D. If the singular ray moves outward along N, no R′ may exist; SHARP.md 4.1 then uses the stable manifold with fixed singular ray.
- (ii) Without convexity: suppose that each point of N has a neighborhood in which N lies in a C¹ submanifold of finite codimension ≥ 1. Then for each f and for a residual set of h, N ∩ (h + ℝf) has empty interior. Proof: X is separable, so countably many such submanifolds S_j cover N. If one of them has codimension above 1, enlarge it locally to codimension 1. The projection S_j → X/ℝf is a Fredholm map of index 0. By the Sard–Smale theorem for C¹ maps, for a residual set of lines each S_j is transversal to the line, and S_j ∩ line consists of isolated points. A closed subset of a countable set has empty interior. ∎
- (ii) is a statement about generic parallel lines, not about every line through 0. The missing input is the same in both parts: the local submanifold.

6.3 **Hyperbolicity is not sufficient [PROVED by example].** Take the analytic flow x′ = λx, τ′ = 1 on ℝ × (ℝ/ℤ), λ > 0. The set x = 0 is a periodic orbit with one growing direction. Orbits leave at abs(x) = 1 with a phase τ. Declare the outcome "naked" if x = 0 forever or if the exit phase is 0. The line (s, τ₀) then has
 N = {0} ∪ {±e^{−λ(n−τ₀)} : n large}.
 This set is closed and countable, not discrete. No analytic (and no definable) function has this zero set near 0.
- Meaning for gravity: an echoing limit solution is a periodic orbit. If the circle of exits meets the set of data that lead to *another* naked solution, naked amplitudes accumulate at s₀ in a geometric sequence. For the second echoing solution (three growing modes) this must be excluded by a calculation.
- Convexity excludes alternation between D and B on one side, since each line has one end point of D. It does not exclude B, N, B, N, ….
- In this case N is still closed and countable. So it is nowhere dense and of measure zero.

6.4 **What a proof needs for one limit solution [PROVED UNDER (H1) to (H3)].**
- (H1) The renormalized evolution P is an analytic map near the limit solution p on a Banach space Y, and the data h₀ give an analytic curve in Y after finitely many steps.
- (H2) dP(p) is hyperbolic, apart from the symmetries, with m ≥ 1 growing modes. Then the analytic stable manifold theorem gives an analytic map c into ℝ^m with zero set the local stable manifold.
- (H3) All data near p that leave a neighborhood of p arrive in D ∪ B.
- Then N is locally the zero set of c, and Theorem 3 applies near this point. *Proof.* Data in the local stable manifold are naked. All others near p leave the neighborhood and are in D ∪ B by (H3). ∎
- *Status.* (H1) and (H2) with m = 1 for the first echoing solution are claimed by Hernanz (analytic hypersurface) and Matuzas, and with C^k data by Kuang (papers/ZENODO_THRESHOLD.md Section 4) [CITED, not audited]. (H3) is a compact calculation on two circles of exits.
- For all of N one also needs: **every** naked datum is asymptotic to a limit solution of this type. OPEN. Nothing is known in this direction for smooth data.

6.5 **Weaker classes.**

| substitute | result |
|---|---|
| Quasi-analytic classes | The identity theorem holds, but only smoothness C^k of c is expected for smooth data (2.4.2). No gain. |
| o-minimality | Fails for observables near the threshold (5.6). It would also permit intervals (5.2). |
| Subanalytic sets | Valid for y ≤ v_* − ε. The union as ε → 0 is infinite (5.1). |
| Structures that permit logarithmic spirals (d-minimal; Miller and Speissegger) | Compatible with 6.3. They would give "N has interior or is a finite union of discrete sets". Definability is again unproved, and an interval is not excluded. |
| Sard–Smale | See 6.2. It needs the submanifolds. |

## 7. Combination with convexity: the minimal input

7.1 **N = {s_R} is false in general [NUMERICAL]** (`two.py`). Inner pulse at 1, shell at 5, shell amplitude ratio q above its own threshold ratio. Domain [0,6.5]. Amplitudes in units of the inner threshold.

| q | end of dispersal s_R | inner threshold b | first singular ray at b | max μ on rays v > 2.9 before that ray arrives | cone of the first trapped sphere just below b |
|---|---|---|---|---|---|
| 1.03 | 0.9458 | 1.0000 | 2.12 | 0.148 | 5.03 |
| 1.08 | 0.9058 | 1.0000 | 2.12 | 0.148 | 4.90 |
| 1.20 | 0.8202 | 1.0000 | 2.12 | 0.167 | 4.69 |

- 1200 and 2400 rays agree. For s between s_R and b the shell collapses, outside a dispersing core. At s = b the core is critical, and its singular point comes long before the shell is trapped. So both s_R and b are in N by the definition of SHARP.md 2.2.
- So the set B is not an up-set on a line, and (E) does not contradict this: v_* jumps from above 2.12 to 2.12 at b.
- An end point artifact: if v_*(s) = R exactly, then s is in N also for ordinary collapse, because the exterior is cut off (3.5). One should use only v_* < R.

7.2 **Theorem 6 [PROVED UNDER (X), (E), and concavity of F in s at fixed labels where F > 0].** Let s₀ ∈ N, V = v_*(s₀) < R, κ = s∂_sK, s_y = inf{s > s₀ : v_*(s) ≤ y}, and
 (7.1) P(y) = sup_{V′ in [y,R]} κ(y,V′;s₀)·(s_y − s₀)/s₀.
 If liminf_{y→V}P(y) > 1, there is ε > 0 such that (s₀,s₀+ε) ⊂ B.
- *Proof.* Choose Θ < 1 and y₀ with 1/P(y) ≤ Θ for y₀ ≤ y < V. If s_{y₀} = ∞, the argument below holds with any large finite value. At fixed (y,V′), F lies below its tangent, so F(y,V′;s) = 0 for s in [s₁(y),s_y), s₁(y) = s₀ + Θ(s_y − s₀), by (E) for the persistence of F = 0. Let s₀ < s < s_{y₀} with v_*(s) = y₁. v_* is strictly decreasing (SHARP.md Lemma 1). It is right continuous, so y₁ > y₀ and y₁ < V if s is close to s₀. For y ↑ y₁, s_y decreases to a limit L ≥ s. If L > s, then v_* = y₁ on (s,L), which contradicts strict decrease. So s₁(y) → s₀ + Θ(s−s₀) < s, and s < s_y. So for y close to y₁, F(y,V′;s) = 0 with y < v_*(s). This is a trapped sphere, so s ∈ B. ∎
- **Corollary.** If P has this property at every point of N on a line, then every point of N is isolated from the right. So N ∩ line is closed and countable. It has measure zero and empty interior. PROVED UNDER THE SAME ASSUMPTIONS.
- It improves SHARP.md Theorem 2 in the conclusion (all s just above s₀, not almost all) and needs constants, not only rates.
- With (E) alone in place of concavity, s₁ = s₀(1−F)^{−1/2}. In the runs this is larger than s_y by factors 10² to 10⁸. So concavity is necessary for this method.

7.3 **Test** (`race.py`; 300 and 600 rays; s_y − s₀ replaced by the radius of convergence, which is a lower bound for it, so P is underestimated).

| V−y | 0.40 | 0.25 | 0.16 | 0.10 | 0.062 | 0.031 | 0.020 | 0.0124 |
|---|---|---|---|---|---|---|---|---|
| P, control, 600 | 8.5 | 2.6 | 8.4 | 2.7 | 7.3 | 2.5 | 8.3 | 3.3 |
| P, control, 300 | 8.1 | 2.6 | 7.8 | 2.7 | 6.9 | 2.3 | 8.0 | 3.8 |

- P repeats with the period of the solution, between about 2.3 and 8.5. On the line pair the minima are 2.2, 2.0, and 1.6 at 300 rays, 2.4, 2.2, and 1.8 at 600 rays. There the last cone (V−y = 0.013) gives 0.94 and 0.97. At that cone s_y − s₀ is about 2e−12, and the fit in 3.1 also ends. So I attribute it to the resolution of the threshold, but this is not proved.
- For data near one growing mode, κ is proportional to C·r_C^{−λ} and s_y − s₀ to C^{−1}r_C^{λ}. So P is a universal periodic function, independent of the line [FORMAL]. Then the hypothesis is one inequality on one period of the known solution. It could be certified.
- Concavity directly at the trapped sphere is not decided numerically (SHARP.md 3.7). Theorem 6 uses it.

7.4 **A statement with (X) and (E) only [PROVED UNDER THESE].** For almost every s₀ on a line, v_* has a finite derivative at s₀ or is infinite there. So the data at which limsup (V − v_*(s))/(s − s₀) = ∞ as s ↓ s₀ have measure zero. *Proof.* v_* is monotone (Lemma 1), and a monotone function is differentiable almost everywhere. ∎
- By 3.1, V − v_*(s) ~ (s−s*)^{0.23} at the known threshold. So singular points of this kind are exceptional without concavity. The hypothesis concerns the motion of the singular ray and does not require K above log 1/(V−y).

7.5 **Minimal inputs, in order of strength** (D ∩ line = (0,s_R), B open).

| input | conclusion |
|---|---|
| Each point of N is isolated from the right | N closed and countable: nowhere dense, measure zero |
| N is locally a C¹ submanifold of codimension ≥ 1, and convexity as in 6.2 (i) | N discrete |
| N is locally an analytic zero set | N discrete, no convexity |
| liminf P > 1 at the points of N, and (X), (E), concavity | first row |

 For the point s_R alone, the first row at s_R is exactly "a trapped sphere forms just above threshold". N = {s_R} needs in addition that no inner region becomes critical at a larger amplitude, and this is false on some lines.

## 8. Decision

8.1 **The direct route fails.** Exact obstruction: analyticity in s holds at fixed labels only. The radius of convergence tends to zero at the singular ray. In the limit, the solution depends on log(s−s*) periodically (for echoing limits), and the analytic data at fixed labels are compatible with an interval (5.1).
8.2 **The indirect route** (analytic coefficient of the growing mode) gives "N is discrete" for each class of naked data for which (H1) to (H3) hold. It then needs a classification of all smooth naked singularities, or at least their asymptotic hyperbolicity. That is route 1 and not a new route.
8.3 **What analyticity adds to convexity.** If (H1) to (H3) hold, it removes the need for convexity. It adds nothing else.

8.4 **Probabilities (my judgment).**
- The analytic route alone proves that N has no interior on every line of smooth data: 2 %.
- The analytic route proves discreteness near the known threshold solution, for analytic data, if the cited claims are correct: 75 %.
- Theorem 6 becomes an unconditional theorem near the known threshold solution: 15 %. It needs concavity at fixed labels.
- (P) is true for all C¹ data: 75 %. A proof is found by present methods: 10 %.

8.5 **Recommendation.** Stop the search for F. Continue two items: (i) a proof of (P), starting with W₂ ≥ 0, where the null dust recursion (4.4) is the model; (ii) computation of the function P for one period of the known solution, and of concavity on the cones that enter.

## 9. Literature (short check; seven web searches, one PDF opened but not readable)

- 9.1 Analytic stable manifolds for maps in Banach spaces: Cabré, Fontich, and de la Llave, parameterization method I to III, https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=04-279 [search summary; statement of analytic dependence for analytic maps from the summary of paper II]. The analytic implicit function theorem is standard [memory].
- 9.2 Sard–Smale: Smale, Amer. J. Math. 87 (1965), https://people.math.harvard.edu/~dafr/M392C-2018-MorseTheory/Readings/Smale.pdf [search summary]. A C^q Fredholm map with q > max(0, index) has a residual set of regular values.
- 9.3 Logarithmic spirals and o-minimality: Miller, https://people.math.osu.edu/miller.1987/trichot.pdf [search summary]: no expansion by such a spiral is o-minimal. Miller and Speissegger (through https://arxiv.org/pdf/2011.14833 or a related preprint [summary only]): the expansion is d-minimal. Prop. 4 is proved here and does not depend on these.
- 9.4 Self-similar Vaidya and the value 1/16: https://arxiv.org/pdf/2205.11639 and others [search summaries]. The value is derived in 5.2.
- 9.5 Threshold and scaling: Gundlach, Hilditch, and Martín-García, https://arxiv.org/pdf/2507.07636 [search summary]. The threshold is described there as the zero set of a smooth function. I found no source for analytic dependence of the threshold outside the works in 6.4.
- 9.6 One search for complex singularities in the amplitude, or for positivity of the amplitude series, found nothing for this model. This is not a complete search. No novelty is claimed.
- 9.7 Vivanti–Pringsheim theorem, monotonicity theorem for o-minimal structures, differentiation of monotone functions: standard [memory].

## 10. Not checked

- 10.1 No second reader. Read first: 7.2, 2.2, 6.2.
- 10.2 The step "enlarge to codimension 1" and the bound for a continuous right side in y in 2.2 are written briefly.
- 10.3 The radii in 3.1 come from coefficients 15 to 30, one scheme only. The scheme with finitely many rays is itself analytic for s beyond s*, so the coefficients describe the continuum only at orders that the grid resolves. The two grids agree to 5 to 20 %, mainly because their cones differ.
- 10.4 (P) was tested at zero amplitude only at arrival of the rays, not at all labels (y,v). The searches are local.
- 10.5 `arc.py` also contains a second part (function `coll`) that was wrong: it cut the domain at a trapped cone and not at the first singular ray. Its output in `arc.log` must not be used. `cut.py` replaces it.
- 10.6 For the lines rand1 and rand2 of PAIRING.md the first singular ray at s_R is the end ray R = 4. They are not threshold solutions of the echoing type on this domain. Threshold tests on these lines in other files measure the behavior of 3.5.

## 11. Files (`analytic/`, run inside the folder after `. ./env.sh` with `$PY`)

ser.py (power series through the scheme, with check), near.py, nearfit.py (3.1, 3.2), zero.py, adv.py, adv2.py (3.3), plane.py, arc.py (3.4), cut.py (3.5), crit.py (4.2), two.py (7.1), race.py (7.3), vfind.py (position of the singular ray), logs, and out/ (coefficients). About 5 MB. No downloads are kept.
