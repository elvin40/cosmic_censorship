# Referee report on CONE_SEARCH.md

Date: 2026-12-28. One referee. My hand arguments have no second reader. Labels: [P] hand proof here, [N] floating point, [Q] read in the source or its abstract.
Scripts and logs: `review_cone/`. I did not modify any existing file. H = 1.7227 is the half period. All norms are L²(dx) on [0,1], x = r/r_C, unless the text says otherwise.

## 1. Verdicts

| claim | verdict |
|---|---|
| 1. The quadratic cone is mapped into itself; multiplier ≥ 43 (≥ 54 at T = 4.86) | CORRECT AFTER REPAIR, numerically. It is not an artifact of truncation. The limits for infinite degree are: margin +0.26 (not 0.33), multiplier ≥ 42.7 and ≥ 52.8. x₀ is not the axis of the cone (3.2) |
| 2. No one-sided cone is invariant | CORRECT AFTER REPAIR. The proofs of 3.1 and 3.3 hold. The short form "no polyhedral cone" is WRONG (4.3) |
| 3. dE/dT = −κψ_T(1)² ≤ 0; {E ≤ 0} is an invariant cone on smooth interiors | CORRECT for k² = 0.576, 0.697, and also 0.766. "Next smooth interiors" must stop there: at k² = 0.8615 E has two negative directions and {E ≤ 0} is not a convex cone (5.3) |
| 4. The proof needs (4.3) with an operator error below about 1.0 | CORRECT AFTER REPAIR as a sufficient route: the budget is 0.81 (extremum) and 1.14 (T = 4.86). As "what a proof needs" it is WRONG: a standard resolvent bound without a cone tolerates an error of 21 (6.2) |

I tried to show that claim 1 is an artifact. I failed. But the cone gives no advantage for a computer-assisted proof of the growing mode.

## 2. Claim 1: reproduction

2.1 **Quotient.** Time translation is h_u, with P h_u = e^H h_u. So P acts on the quotient. The gauge δφ(r_C) = 0 is ∫₀¹ δh dx = 0. So the quotient is the space of mean-zero functions, with
 P₀f = Pf − (∫Pf) h_u/φ_u(r_C).
- This needs φ_u(r_C) ≠ 0 on the slice. It holds at both slices.
- It is a representation of the quotient map, so it is P-invariant. The L² norm is a choice: it is the norm of this representative, not the quotient norm.
- V vanishes on translations, so ℓ is well defined. After integration by parts ℓ contains only ∫f. So ℓ is bounded on L² [P].
- I use mean-zero polynomials of degree below n. These spaces are nested. Images are not projected.

2.2 **Two discretizations.**
- Spectral: library flow, my quotient, my ℓ (`repro.py`). The library's linearization agrees with a complex-step derivative of its nonlinear right side to 2.5e−16.
- Rays: my own linear code (`rcommon.py`, function `rays`). The nodes move along ingoing rays. Data are arbitrary piecewise linear functions on 100 to 1200 nodes. There is no polynomial truncation. The background values still come from the library.
- The two maps agree on smooth data to 3e−4 at 800 rays.

2.3 **Spectral results** at T = 4.755, γ = 1.5 [N].

| nodes | n = 16 | 32 | 48 | 64 | 80 | 100 |
|---|---|---|---|---|---|---|
| 64 | +0.384 | 0.359 | | | | |
| 96 | 0.384 | 0.359 | 0.330 | | | |
| 128 | 0.384 | 0.359 | 0.330 | 0.305 | | |
| 160 | 0.384 | 0.359 | 0.330 | 0.305 | 0.295 | 0.290 |

- Other backgrounds, n = 48: +0.342 (96 nodes), +0.335 (my own new tuning with 160 nodes), +0.331 (family 2).
- T = 4.86, γ = 1.24: 0.388, 0.340, 0.324, 0.313 for n = 16 to 64. These are the author's values.
- One positive eigenvalue of Q in every case. ℓ(Px₀) = 94.1. ‖P₀‖ = 133.4 at T = 4.755 and 137.9 at T = 4.86.

2.4 **Dependence on the slice.** With γ = 1.5 fixed (n = 32):

| T | 4.56 | 4.66 | 4.706 | 4.735 | 4.755 | 4.776 | 4.805 | 4.856 | 4.957 |
|---|---|---|---|---|---|---|---|---|---|
| margin | −1.20 | −0.90 | −0.21 | +0.24 | +0.36 | +0.39 | +0.38 | +0.28 | +0.004 |

- So the extremum of the central field is only 0.02 to 0.05 from the edge of the window for fixed γ. If γ is fitted, the window is 4.60 to 4.95, as the file states.

2.5 **Degree → infinity.** The margin has a positive limit [N].
- Ray discretization, all grid functions: +0.264, 0.263, 0.260 for 400, 800, 1200 rays (family 2: +0.266). At T = 4.86: +0.279, 0.277.
- Link between the two methods: the ray form restricted to degree < 16, 32, 64, 100, 200, 300 gives 0.363, 0.340, 0.296, 0.285, 0.272, 0.269. (The normalization ‖Q‖ of the full space is used, so small degrees differ slightly from 2.3.)
- The slow decrease has a cause. The ray from x = 0.40 reaches the center at the end. P₀*P₀ has a jump there, and the minimizer is not smooth near x = 0.40 and x = 0.45 (the point of ℓ). So the convergence is algebraic.
- Edges of the t interval at 1200 rays: 325 to 1820 (T = 4.755) and 347 to 2784 (T = 4.86). So the multiplier bounds are 42.7 (rate 2.179) and 52.8 (rate 2.302).

2.6 **Rough directions.** The cone is compatible with them.
- P is a weighted transport along rays plus integral operators with bounded kernels on a bounded interval. The integral part is compact on L² [P, using a smooth background]. So P₀ is bounded on L².
- The essential norm of Pᵏ is the supremum over rays of (local factor) × (stretch)^{1/2}. The essential spectral radius is the value at the cone ray, because every other ray leaves the domain in finite time [P]. It is exp((⟨a⟩ + (1−⟨a⟩)/2)H).

| k | local factor at cone, rate | value at cone per half echo | supremum over rays, per half echo | singular values 5, 10, 20 of Pᵏ |
|---|---|---|---|---|
| 1 | 0.3854 | 3.29 | 5.09 | 5.11, 5.06, 5.05 |
| 2 | 0.3847 | 3.29 | 4.93 | 24.1, 24.0, 23.9 |
| 3 | 0.3832 | 3.28 | 4.55 | 90.7, 90.3, 86.3 |

- So the essential spectral radius is 3.3 and the essential norm is 5.1. The cone needs values below √t = 18 to 42.
- On rough directions the form in (4.2) is (t − 26)‖f‖²/(γ‖x₀‖²) or larger. In units of the margin this is +0.91. Only two to four eigenvalues lie below it (0.26, 0.62, 0.91, ...). So the limit in 2.5 is a discrete eigenvalue, not a value that continues to fall.
- A norm with one derivative more or less would also work for this argument. The L² norm is not special.

2.7 **From the matrix inequality to the cone.** The use is correct. Statement [P]: let Q(f) = ℓ(f)² − c‖f‖² and Q(Pf) ≥ tQ(f) + m‖f‖², with t ≥ 0 and m > 0, for all f in L².
- 2.7.1 If Q(f) ≥ 0 and f ≠ 0, then Q(Pf) > 0. This is the easy direction of the S-lemma. The converse is needed only for "not invariant".
- 2.7.2 Q(f) ≥ 0 and f ≠ 0 imply ℓ(f) ≠ 0. So {Q ≥ 0} without 0 has two components, separated by the sign of ℓ. Each is connected, and P is continuous. So one check, ℓ(Px₀) > 0, fixes the sign for all.
- 2.7.3 t < 0 is not allowed and is not used.
- 2.7.4 In infinite dimensions "> 0 for all f ≠ 0" is not sufficient. The uniform m is necessary. The file has it in (4.3), not in (4.2).

2.8 **From the cone to the multiplier.** Correct theorem [P]. Under 2.7, with ℓ(Px₀) > 0:
- 2.8.1 The uniform m puts P(K) in a smaller cone whose diameter in the Hilbert metric of K is finite. By Birkhoff's theorem P contracts this metric. So there is one eigenvector r in the interior of K, with a real eigenvalue λ > 0, and λ is simple. Iteration of Q gives λ² ≥ t for every allowed t.
- 2.8.2 There is a P-invariant complement N, closed, with N ∩ K = {0}. On N, −Q ≥ m′‖f‖²: if f_n is in N, ‖f_n‖ = 1, and Q(f_n) → 0, then Q(Pf_n) ≥ m/2 > 0, which contradicts Pf_n in N. So −Q is an equivalent norm on N, and the spectral radius on N is at most √t for every allowed t.
- 2.8.3 So 4.2.2 of the file is right: no bound on the essential spectrum is needed. It is a result. The file does not state its best consequence: the rest of the spectrum modulo translation has modulus ≤ 18.0. So exactly one multiplier exceeds 18.0 (rate 1.68), apart from translation (5.6).
- 2.8.4 λ ≠ e^H, so λ is also a multiplier of the full map.

## 3. Is the cone circular?

3.1 **Existence has no content.** For every P with a simple dominant real eigenvalue, Q = (left vector)² − (small constant)(adapted norm)² works. In the plain L² norm it does not always work: with the exact left vector it fails at T = 5.3 and 5.4 (−0.07 and −1.3).

3.2 **x₀ is not an axis.** Q = ℓ² − ‖f‖²/(γ‖x₀‖²). So x₀ enters only through the number γ‖x₀‖². The cone is
 {f : ‖f‖ ≤ C·V_f(0.45 r_C)}, with one constant C.
- Its axis is the Riesz vector of ℓ, not h. The half angle is 45.8° (47.7° at T = 4.86). If x₀ is replaced by the true mode or by the Riesz vector of ℓ, with the constant fitted, the margin does not change beyond the grid of constants (0.393, 0.386, 0.383).
- So "built about the amplitude perturbation" is wrong. The amplitude perturbation is one member of the cone.
- The content is one inequality: V at one radius controls the L² size, and this property is reproduced after a half echo.

3.3 **Distances to the exact vectors** (angles in L² modulo translation) [N].

| T | h to the growing mode | V(0.45) to the left vector | growing mode to left vector | margin of V(0.45), constant fitted |
|---|---|---|---|---|
| 4.245 (family 1) | 52.9° | 36.4° | 61° | −0.31 |
| 4.50 | 83.3° | 30.9° | 50° | −0.15 |
| 4.755 | 26.8° | 25.5° | 42° | +0.39 |
| 4.86 | 20.1° | 24.7° | 44° | +0.34 |
| 5.20 | 71.5° | 35.8° | 27° | −0.34 |
| 5.60 | 28.5° | 44.7° | 69° | −0.48 |

- The exact left vector gives 0.51 and 0.42 at the two good phases.

3.4 **Random functionals at a fixed angle from the exact left vector** (T = 4.755, 60 samples per entry, constant fitted; two spectral decays).

| angle | 10° | 20° | 25° | 30° | 40° | 50° |
|---|---|---|---|---|---|---|
| works | 100 %, 100 % | 98 %, 77 % | 78 %, 63 % | 42 %, 42 % | 0 %, 23 % | 0 %, 3 % |

- So V(0.45) works because it is about 25° from the left vector. A random functional with this overlap works in about 60 to 80 % of the trials. The margin of V(0.45) is above the random median (+0.08 to +0.13).
- Other simple functionals with this constant scan: V(0.35) and V(0.6) fail, V(1) works (+0.13 to +0.17; +0.32 at T = 4.86). δφ(0.45), δφ(0), f(0), f(1), and ∫xf fail.

3.5 **Answer.** The statement is not circular in logic: the cone does not contain the computed eigenvectors, and the inequality implies the mode. It is circular as evidence or explanation: the radius, the constant, and the phase were selected by the same computed P, and success is explained by the overlap with the left vector. The non-trivial fact is this one: at phases 4.6 to 4.95, V at 0.45 r_C is close to the left leading vector.

3.6 **What the cone gives beyond an eigenvalue computation.**
- An explicit open set of data, {‖f‖ ≤ C·V_f(0.45)}, all of which grow at rate ≥ 2.18. An eigenvalue does not give an explicit set.
- A lower bound on the growth with constants that hold from the first half echo on.
- It does **not** give better robustness (6.2).

3.7 The sampling test (84,689 data) adds nothing. The matrix inequality on the same space implies it.

## 4. Claim 2

4.1 **Proof of 3.1 in the file: CORRECT.** I checked each step by hand.
- ∂_rDΦ = Dδh − qδh follows from [∂_r, D] = −q∂_r. The terms are −qΦ/r + ½δḡh′ + (δg−δḡ)(h−φ)/(2r). δg contains one local term θgΦ/r and an integral of Φ. So abs(∂_rDΦ) ≤ C(abs(Φ) + ‖Φ‖_{L¹}). DΦ = 0 inside the inner ray. Gronwall gives the claim.
- The two reflections cancel in V, because V is bilinear in (background, perturbation).
- 3.3 holds for finitely many **pointwise differential** conditions, with one highest order and an interior point. The interior point must be strict uniformly near the cone. The file states this assumption (7.5).

4.2 **Numerical check with my ray code** (T = 4.86, 1600 rays).

| V-bump at x, width | max before | min after, at x | max after |
|---|---|---|---|
| 0.93, 0.04 | 1.000 | −6.35, 0.815 | 0.0000 |
| 0.93, 0.02 | 1.000 | −6.10, 0.814 | 0.0000 |
| 0.98, 0.01 | 0.998 | −5.71, 0.944 | 0.0000 |

- {δh_r ≥ 0}: a smoothed step at 0.93 has an image with δh_r = −45. {δh_r ≥ 0, δh_rr ≥ 0}: a smoothed kink at 0.93 has an image with minima −0.59 and −3.66. Both cones fail.
- All powers: members of each of the three cones have growing components of both signs. Examples for V-bumps: −934 at x = 0.20, +2502 at 0.45, −395 at 0.70. So no power of P maps the cone into itself. This confirms 1.4 of the file for these three cones.

4.3 **The short form is wrong.** Two polyhedral cones are invariant or nearly so:
- 4.3.1 The half space {f : e(f) ≥ 0}, with e the left leading vector, is invariant under P. It is one one-sided condition. It is not pointwise and it contains lines.
- 4.3.2 The author's own 4.3.5, abs(f − ℓ(f)x₀) ≤ dωℓ(f), is an intersection of half spaces. It is polyhedral in the wide sense, and the file reports it as invariant.
- Correct statement: "no cone given by finitely many one-sided pointwise differential conditions, under the assumptions of 3.3". For P² and higher powers the exclusion is numerical.

## 5. Claim 3

5.1 **Proof: CORRECT** [P]. With ∂_u = (κ/r_C)(∂_T + x∂_x) and dr_C/du = −κ, (3.1) becomes κψ_xT = ((ḡ/2 − κx)ψ_x)_x + r_C²Fψ. The multiplication by ψ_T gives κψ_T(1)²/2 = −½ dE/dT, because α(1) = 0 and ψ(0) = 0. It uses constant κ and coefficients that depend on x only. It does not use α ≥ 0; the count of negative directions does.
- Equation (3.1) follows from ∇ₐ(ρ∇ᵃV) = UρV and the substitution ψ = √ρV. I took the formula for U from FLOQUET_COUNT.md. The identity below tests it.

5.2 **Counts** [N]. Identity: three random data. Negative directions: polynomials of degree < 12, 16, 22. Independent count: zeros of the center-regular solution of (αψ_x)_x + Fψ = 0, plus one if it changes sign in the logarithmic tail at the cone.

| k² | identity, relative error (64 nodes) | negative directions | zeros + tail | rates above 1 (REVIEW_COUNTING.md) |
|---|---|---|---|---|
| 1/3 | 6e−11 | 0, 0, 0 | 0 + 0 | 0 |
| 0.57613 | 9e−12 | 1, 1, 1 | 0 + 1 | 1 |
| 0.69688 | 2e−9 | 1, 1, 1 | 1 + 0 | 1 |
| 0.76559 | 2e−10 | 1, 1, 1 | 1 + 0 | 1 |
| 0.86151 | 5e−7 (48 nodes) | 2, 2, 2 | 1 + 1 | 2 |

5.3 The number of negative directions equals the number of rates above 1, not the index n of the interior. For n = 6 it is 2. Then {E ≤ 0} contains a plane, so it is not a convex cone. It stays forward invariant.
- At k² = 1/3 the set {E ≤ 0} is {0}. "No cone" is correct.
- φ_u has no zero on any of these five interiors.

5.4 **Where φ_u = 0.** √ρ = g/(r abs(φ_u)) has a simple pole. For smooth V with V ≠ 0 there, ψ ~ 1/s, and F has a double pole with positive sign. So ∫Fψ² diverges and E is not defined on smooth perturbations. If V = 0 to third order, ψ ~ s² and E is finite, but this class is not preserved. On the threshold solution the zero is on the slice at T = 5.36, 5.42, 5.60, and 4.50 (x = 0.95, 0.71, 0.42, 0.13). There is none at T = 4.86, 4.95, and 5.00. This agrees with the file.

5.5 **Threshold solution: the failure is confirmed.** E has 2 negative directions modulo translation at T = 4.86 and 4.95. So {E ≤ 0} is not a convex cone, before any question of invariance. The best margins are −0.23 and −0.25. My script gives explicit data with E(f) < 0 and E(Pf) > 0. I did not repeat the version with the field-shift quotient (5.4.4 and 5.4.5 of the file).

## 6. Claim 4 and the feasibility of a proof

6.1 **Budget of the cone inequality** (1200 rays) [N].

| slice | largest absolute margin, at t | ‖P₀‖ | admissible ‖δP₀‖ |
|---|---|---|---|
| T = 4.755, γ = 1.5 | 295, 1010 | 133.4 | 0.81 (0.6 %) |
| T = 4.86, γ = 1.24 | 476, 1464 | 137.9 | 1.14 (0.8 %) |

- The bound used is ‖Q‖(2‖P₀‖ε + ε²) ≤ margin. With a fitted constant, V(0.45) gives at most 0.92 and 1.16.
- The bound assumes that Q is exact. A relative error of about 1.5 % in Q alone (spectral, degree < 48) uses the full margin. A proof should fix ℓ and C as explicit rational data. The quotient depends on φ_u of the true background, so this error must be included too.

6.2 **The same conclusion needs no cone and has a budget 25 times larger.**
- Let σ be the minimum over abs(z) = 50 of the smallest singular value of P₀ − z on L². For ‖δP‖ < σ no spectrum crosses this circle. The number of eigenvalues outside, counted with multiplicity, stays 1. The operator is real, so this eigenvalue is real [P; standard]. Its sign follows from the same homotopy.
- σ = 21.49 at 400 and 800 rays, 21.50 spectral. At T = 4.86 it is 20.3. The circle was sampled at 9 and 25 points. σ is 1-Lipschitz in z, so a proof needs a finer sampling.
- The value 21.5 exceeds the essential norm 5.1. So the rough part can be treated as error. The cone budget 0.81 does not permit this. There the rough part must be kept inside the form.

| degree < | ‖P₀ − ΠP₀Π‖ | margin of the finite matrix at abs(z) = 50 | eigenvalue outside |
|---|---|---|---|
| 6 | 46.0 | 23.6 | 98.99 |
| 8 | 15.4 | 21.8 | 100.13 |
| 10 | 9.0 | 21.4 | 99.76 |
| 16 | 5.1 | 21.5 | 100.02 |

- So a 7 × 7 matrix with a total operator error below 21 is sufficient for "one real multiplier above 50 modulo translation". That is rate > 2.27. This is a stronger bound than that of the extremum cone, with weaker requirements.

6.3 **What must be enclosed.**
- 6.3.1 The background. Reiterer and Trubowitz (arXiv:1203.3766, Commun. Math. Phys. 368, 143, 2019) prove that a real analytic solution exists near Choptuik's numerical one, in a neighborhood that includes the past light cone. The abstract says that they do not study perturbations [Q]. They use integer arithmetic and publish code and data [search summary]. Their gauge and variables differ from this file. So an explicit error bound in Bondi variables, or a new proof as a periodic problem in (T, x), is needed. The floating-point tuned evolution in `lib.py` cannot be the basis, because the growing mode amplifies its errors.
- 6.3.2 The period and the past cone r_C(T), with error bounds.
- 6.3.3 The linear flow over a half period. The operator is transport plus Volterra-type integrals along rays. The rough part has an explicit bound (essential norm 5.1). For the finite part one needs images of 7 to 15 smooth data with residual bounds.
- 6.3.4 The error of the background enters P₀ through Gronwall factors. ‖P₀‖ = 133 is moderate. High precision is available because the background is analytic.
- 6.3.5 The finite step, 6.2 or (4.3), is a small interval computation.

6.4 **Frameworks.** The radii-polynomial method (Newton–Kantorovich in weighted Fourier–Chebyshev coefficients) fits the background. Validated Floquet methods (Castelli and Lessard) treat finite-dimensional periodic systems. A decomposition into a coercive part plus a finite-rank part fits P₀; recent proofs on instability of self-similar fluid profiles use this structure [search summaries only]. Interval Taylor models in time are possible, but a Galerkin residual bound in (T, x) avoids the wrapping effect.

6.5 **Structure of the effort.** Three parts: (a) the background with explicit bounds: the hard part, with a precedent; (b) a residual estimate for the linear flow with a rough remainder: a new but standard type of estimate, with a budget near 15 % of ‖P₀‖ by 6.2; (c) the matrix step: small. The cone form requires part (b) at 0.6 to 0.8 % and removes nothing from (a). For a proof of the growing mode I recommend 6.2. The cone is useful only if the explicit set of growing data is the goal.

## 7. Errors by severity

| severity | item | section |
|---|---|---|
| medium | 4.7 calls (4.3) "what a proof needs". A resolvent bound proves a stronger rate with a budget of 21 | 6.2 |
| medium | x₀ is presented as the axis. It enters only through one number | 3.2 |
| medium | "no polyhedral cone" (summary form) is false; 1.3 in the file is correct under its assumptions | 4.3 |
| small | bounds 43 and 54 are for finite degree and a coarse t grid; the limits are 42.7 and 52.8 | 2.5 |
| small | the limit of the margin is 0.26 and 0.28, not "near 0.3" | 2.5 |
| small | budget 0.81 and 1.14, not 1.0 | 6.1 |
| small | (4.2) needs a uniform margin in L² | 2.7.4 |
| small | the energy cone does not extend to all smooth interiors | 5.3 |
| small | the extremum slice is close to the edge of the window at fixed γ | 2.4 |

## 8. Not checked

- 8.1 No interval arithmetic. The limits in 2.5 and σ in 6.2 are floating point.
- 8.2 The ray code uses background values of the library. I did not build an independent background from a periodic boundary value problem. The new 160-node background uses the same method.
- 8.3 The remaining 18 linear cones of table 3.5.2, the cones on characteristic data, and the values r₁, r₂, r_∞.
- 8.4 The semidefinite search 4.6, the pointwise cone 4.3.5, and the controls 4.5.
- 8.5 The derivation of U and ρ for V (taken from FLOQUET_COUNT.md; tested only through 5.2).
- 8.6 The version of E with the field-shift quotient on the threshold solution.
- 8.7 The text of Reiterer and Trubowitz beyond the abstract. The papers in 6.4 were seen only as search summaries.
- 8.8 The compactness and essential-radius arguments in 2.6 are short hand proofs without a second reader.

## 9. Files (`review_cone/`)

rcommon.py (quotient, spectral and ray maps, forms), repro.py (2.3, 2.4), bg160.py (new background), raytest.py and limit.py (2.5, 3.4), ess.py (2.6), circular.py (3.2, 3.3), claims23.py (4.2, 5), budget.py (2.5, 6.1), resolvent.py and finite.py (6.2). In limit.log, the three lines "P^k ... norm on data orthogonal to degree<40" contain leakage of the growing mode and must not be read as essential norms; ess.log replaces them.
