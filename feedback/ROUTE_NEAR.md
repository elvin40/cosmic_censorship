# Weak cosmic censorship near spherical symmetry (2026-12-30)

Model: Einstein–massless real scalar field, 3+1 dimensions, Ric = 2 dφ dφ. One author, no second reader. Code and data: `route_near/`.

**Labels.** PROVED (short argument here). CITED (I opened the source at the cited passage). NUMERICAL (floating point, no error bounds). FORMAL (argument with unproved steps). CONJECTURE. UNVERIFIED (not opened, or from memory).

**Notation.** Solution n = the n-th spherical echoing solution of THIRD.md. C = past light cone of the singular point, r_C = its radius, t = −log r_C, P = period, H = P/2, ⟨a⟩ = mean of a = μ/(1−μ) on C. Rate = growth exponent per unit of t. Phase = argument of the half-period multiplier divided by π. Polar = even parity, axial = odd parity.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Solution 1: every physical non-spherical mode that I resolved decays** (polar l = 1 to 4, axial l = 2 to 4). The slowest is polar l = 2 with rate **−0.0174**. This agrees with the published value −0.02. | NUMERICAL |
| 1.2 | **Solution 2 has growing non-spherical modes.** Polar l = 2 has two complex pairs with rates **+0.6064** and **+0.2707**. Growth also occurs for polar l = 1, 3, 4 and axial l = 2 to 5. | NUMERICAL, two coordinate systems |
| 1.3 | **Solution 3 also has growing non-spherical modes:** polar l = 2 near +0.769, axial l = 2 at +0.570, axial l = 3 at +0.592. The list is not complete. | NUMERICAL |
| 1.4 | So the claim "2n−1 growing modes" is false outside spherical symmetry for n = 2 and 3. For solution 2 the number of growing real directions is **at least 157**, not 3 (Section 4.4). | NUMERICAL |
| 1.5 | No trapped null geodesic was found inside C for n = 1, 2, 3. So growth is expected to stop at a finite l. For the test field on solution 2 it stops near l = 7 or 8. | NUMERICAL; the conclusion for large l is FORMAL |
| 1.6 | The sources conflict on solution 1 only at large deformation. Linear theory gives decay. Three simulation papers report growth and two centers of collapse for strongly deformed data. | CITED |
| 1.7 | I found no publication on non-spherical modes of solutions 2 and 3. | short search (Section 2.4) |

1.8 **Plain meaning.** The first solution keeps its role near spherical symmetry: one tuned parameter is enough. The higher solutions are much more unstable than the spherical count says. This does not hurt censorship, because more growing directions make a set thinner. But it removes the proposed description of all naked data near spherical data by manifolds of codimension 2n−1.

## 2. Literature

### 2.1 Linear theory for solution 1

Martín-García and Gundlach, gr-qc/9809059. CITED.
- 2.1.1 Main statement: "We find that all nonspherical perturbations decay."
- 2.1.2 Method: Gerlach–Sengupta gauge-invariant variables, rescaled by r^l at the center. Finite differences in similarity coordinates up to C, no boundary condition at C, evolution over about 10 periods. For 50 and 100 points they checked the largest eigenvalue of the one-period matrix.
- 2.1.3 Slowest mode: polar l = 2, "λ ≃ −0.07 × (1/∆) + 0.3 × (2πi/∆) ≃ −0.02 + 0.55i".
- 2.1.4 Axial l = 1: "All l = 1 odd perturbations are therefore pure gauge", given regularity at the center.
- 2.1.5 Polar l = 1: the variables are only partly gauge-invariant. They set k = 0 and use the remaining freedom to make the scalar perturbation O(r³) at the center.
- 2.1.6 Large l: "We can therefore affirm that all values of l decay, even though we have checked this explicitly only for the lowest few values." The reason given is the term −l u in the equations. This is not a proof. They also report a numerical instability at high l and high resolution, and entries marked "noisy".

### 2.2 Nonlinear simulations

| Source | Statement | Status |
|---|---|---|
| Choptuik, Hirschmann, Liebling, Pretorius, gr-qc/0305003 | Axisymmetric. "some evidence that a single ℓ = 2 spherical harmonic perturbation does not decay with time; rather it grows at a rate of roughly 1/10" of the spherical one. Bifurcation into two centers for ε² = 3/4 and 5/6, not for ε² ≤ 2/3. They allow a marginally stable mode "rendered unstable by numerical approximation". | CITED |
| Baumgarte, 1807.10342 | Small deformations: damped oscillations, consistent with 2.1. Large deformations: "the deviations become unstable and grow". The damping coefficient "may even change the sign" in the nonlinear regime. | CITED |
| Marouda and others, 2402.06724 | Complex field, twist-free. At high asphericity the center of collapse bifurcates on the axis. | CITED (abstract) |
| Gundlach, Baumgarte, Hilditch, 2404.15839 | Solution 1 persists for moderately non-spherical data. The non-spherical part is almost linear. More deformed data could not be evolved. | CITED |
| Marouda and others, 2511.04649 | Complex field with e^{imφ}. Period about 0.42 for m = 1 and 0.09 for m = 2. "neither extremality nor bifurcation occur in the complex scalar field model". These threshold solutions are not spherical. | CITED (abstract) |
| Healy and Laguna, 1310.1955 | Deformation with Y₂₁, exponent near 0.37, only hints of echoing. | CITED (abstract record) |

### 2.3 Reviews and angular momentum
- 2.3.1 Gundlach, Hilditch, Martín-García, 2507.07636, Section V A. CITED. Mode stability "suggests that the Choptuik solution remains the critical solution in a finite neighbourhood of spherical symmetry". The apparent contradiction "was resolved by further numerical time evolutions": decay for small deformation, growth for large deformation. An effective rate increases with the deformation, "eventually becoming positive". But 2404.15839 sees much smaller changes at the same deformation. So the size of the nonlinear effect is still disputed.
- 2.3.2 The 2007 version, 0711.4620: not opened. UNVERIFIED.
- 2.3.3 Gundlach, gr-qc/9711079. CITED. The method is dimensional analysis with a leading axial l = 1 perturbation. For the fluid p = ρ/3 the exponent of the angular momentum is 0.799 with an oscillation.
- 2.3.4 For the scalar field, angular momentum appears only at second order. The review gives the exponent 0.76 (from Garfinkle and others; not opened). Check: with our l = 2 rate, (2 + 2·0.0174)/2.67408 = 0.7609. This agrees.

### 2.4 Work from 2026, including AI-produced work

| Source | Statement | Status |
|---|---|---|
| Gonçalves, "No Unstable Polar Quadrupole Mode for Choptuik's Critical Spacetime", Zenodo 24845615 (2026-12-05) | Solution 1, polar, l = 2: every Floquet mode with Re s ≥ 0 in a stated class is pure gauge. Computer-assisted, with explicit conditions on the inputs. Other l and the axial sector are not covered. Not refereed. No human expert has checked it. | CITED (record page); proof not checked |
| nmoinvaz/choptuik-large-d, `notes/L2_MODE.md` | Solution 1 at large dimension D: the l = 2 mode is exactly marginal at D = ∞. The correction is about −3.03/n, so it is stable at large D. Conditional. | CITED; not checked |
| Same repository, README and `GAMMA.md` | 2n−1 growing modes for solution n, spherical modes only. "Non-spherical modes are not covered." | CITED |
| Kuang; Hernanz; Matuzas | Threshold hypersurface near solution 1, in spherical symmetry only. | from LIT.md and PRIOR_WORK_3.md. I opened only Hernanz's README. Kuang's page returned an error today |

- 2.4.1 Search: arXiv abstracts (13 entries), web, GitHub repositories, code, and issues. The Zenodo search page and interface did not answer. So 1.7 is weak evidence of novelty.
- 2.4.2 **The conflict, stated exactly.** There is no disagreement on the linear rate: three independent computations (2.1, `step4/`, and this file) give −0.016 to −0.02. The disagreement concerns finite deformation. A cubic self-interaction with the destabilizing sign would explain all reports (Section 6.2). This is a CONJECTURE.

## 3. Equations and method

- 3.1 **Problem solved: the full coupled linear problem**, not only a test field. Bondi gauge with a regular center, polar equations (a) to (e) of `step4/STEP4.md` 6.2. Another file of this project checked them symbolically for general l.
- 3.2 Let r_C = 1 at the given time, x = r/r_C, and let G and B be the background functions g and ḡ divided by ḡ on C. With (x p)_x = x^l F for the scalar perturbation p, the test field obeys
 F_t = (B−x)F_x − lF + l B P_x + B_x(F − P − l(l+1)P), (x∂_x + l + 1)P = F.
 The axial sector is the same equation with F − P replaced by F + 3P. The polar sector has a second unknown for the shear, coupled through three radial integrals.
- 3.3 **Coordinates.** Lines x = const are not timelike everywhere for solutions 2 and 3. I use lines that move inward more slowly than light. No boundary condition is needed on C. Chebyshev nodes in space, fourth-order exponential integrator in time.
- 3.4 **Smoothness at C.** The spectrum depends on the function class. Perturbations that are rough at C have rates up to ⟨a⟩ − (k − 1/2)(1−⟨a⟩), if f = (xp)_x has k square-integrable derivatives at C (FORMAL, transport along C). The rates below are for perturbations that are analytic at C.
- 3.5 A mode is accepted only if it agrees between two spatial resolutions, two truncations, and two norms, or if its eigenvector is resolved to 10⁻⁶ or better in two runs. The full matrix also has unresolved grid modes with positive rates. They change with the resolution, and I reject them.
- 3.6 **Controls.**
 - 3.6.1 Spherical modes, l = 0, all three solutions: 2.6741; 2.8774, 1.7614, 1.1129; 3.0925, 2.1906, 1.6793, 1.1275, and 0.717 (known value 0.713, less converged). The time shift is found at 1.0000 (exact value 1).
 - 3.6.2 Polar l = 1 contains two gauge modes: a shift of the geodesic center. Geodesic deviation predicts two rates with sum 1. The prediction is 0.5 with phase 0.8670 (n = 1) and 0.0434 (n = 2). The wave code gives 0.5000 with 0.867 and 0.043.
 - 3.6.3 The u–θ Einstein equation is not used by the evolution. Its relative residual on both growing modes of solution 2 is 10⁻⁵ to 5·10⁻². It is below 3·10⁻⁷ on solution 1. The largest values occur at two of the five test times. I did not find out why. A run with fewer nodes gives at most 3·10⁻³ for the first mode.
 - 3.6.4 The solution 3 control found an error of mine (a factor applied twice in the coordinate speed). It is corrected. Solutions 1 and 2 were not affected.

## 4. Rates

### 4.1 Solution 1 (P = 3.44545, ⟨a⟩ = 0.38614)

| sector | this work: rate (phase) | published κ∆/∆ (2.1) |
|---|---|---|
| polar l = 1, physical | −1.04 (1.00), one resolution | −0.09, noisy (values −0.31 to −0.48 for κ∆) |
| polar l = 2 | **−0.0174** (0.295), −0.747 (0.937) | −0.020 |
| polar l = 3 | −0.4810 (0.385) | −0.48 |
| polar l = 4 | −0.875 (0.917), one resolution | −0.84 to −0.87 |
| axial l = 2, 3, 4 | −0.673, −0.956, −1.246 | −0.67, −0.95, −1.24 |
| test field l = 1, 2, 3 | −0.371, −0.641, −0.930 | none |

- 4.1.1 With 140 and 200 nodes the l = 2 rate changes by less than 10⁻⁴. The frequencies agree with the published ones.
- 4.1.2 **One disagreement:** polar l = 1. I find only the gauge pair and then −1.04. The published −0.09 is marked as uncertain by its own scatter. Both decay. I did not resolve the difference.
- 4.1.3 The rate falls by about 0.28 per unit of l for the test field and the axial sector.

### 4.2 Solution 2 (P = 7.69631, ⟨a⟩ = 0.66101): new

| l | polar: rate (phase) | axial | test field |
|---|---|---|---|
| 1 | +0.4024 (1.000), +0.2721 (1.000) | no wave mode | +0.3951 (0.138) |
| 2 | **+0.6064 (0.759), +0.2707 (0.537)** | +0.3152 (0.549) | +0.3578 (0.489) |
| 3 | +0.4794 (0.633), +0.2656 (0.175) | +0.2776 (0.171) | +0.3054 (0.878) |
| 4 | +0.3807 (0.114), +0.222 (0.742) | +0.2270 (0.740) | +0.2468 (0.719) |
| 5 | not decided | +0.170 (0.749) | +0.185 (0.312) |

- 4.2.1 Convergence of the polar l = 2 rates: 0.6064 and 0.2707 for 200, 240, and 260 nodes. The first set of coordinate lines (240 and 288 nodes) gives 0.6064 with weaker convergence, and 0.27 to 0.28 for the second mode. Halving the time step changes the first rate by 10⁻⁴.
- 4.2.2 For the test field at l = 6 a value near +0.12 is plausible but not converged. For l ≥ 7 no growing mode is accepted.
- 4.2.3 The gauge pair at rate 0.5 is not listed.
- 4.2.4 **Below the listed rates** the list is not complete. The code resolves nothing reliable below about −0.1.

### 4.3 Solution 3 (P = 11.32497, ⟨a⟩ = 0.76768): new, partial

| sector | rate (phase) | quality |
|---|---|---|
| test field l = 1 | +0.5969 (0.141) | three runs, two coordinate systems |
| test field l = 2 | +0.6168 (0.352) | same |
| test field l = 3 | +0.619 (0.785) | two resolutions in one system; 0.61 to 0.62 in the other |
| axial l = 2 | +0.5699 (0.110) | same as l = 1 |
| axial l = 3 | +0.592 (0.165) | two resolutions in one system |
| polar l = 2 | **+0.769 (0.669)** | converged in the first system; 0.767 to 0.771 by another extraction in the second |
| polar l = 3 | near +0.726 (0.70) | one run only: a candidate |

4.3.1 Polar l = 1 and l ≥ 4 are not decided. In every row of the table that is well converged, solution 3 grows faster than solution 2 in the same sector.

### 4.4 Count for solution 2
- 4.4.1 Each mode has 2l+1 values of m, and each complex pair counts twice.
- 4.4.2 Polar: 2·3 (l = 1, real multipliers), 4·5, 4·7, and 4·9, sum 90. Axial l = 2 to 5: 2·(5 + 7 + 9 + 11) = 64. Spherical: 3. Total **157**, a lower bound.
- 4.4.3 The count excludes the symmetries (time shift, translations, boosts).

### 4.5 Large l
- 4.5.1 In similarity variables, null geodesics with angular momentum form an area-preserving system in the plane. A periodic trapped orbit with exponent Λ would give rates near 1 − Λ/2 for all large l (FORMAL, conservation of wave action). Then infinitely many l would grow for Λ < 2.
- 4.5.2 Test (`geo2.py`): I iterated the half-period map on 62,400 starting points. After 5 half periods the survivors all start with q above 132 (n = 1), 325 (n = 2), and 176 (n = 3), where q measures how close to radial the ray is. These rays only drift away more slowly. No periodic orbit was found.
- 4.5.3 So growth at large l is not expected, for all three solutions. This is a grid search and not a proof.

## 5. What a proof needs

Target for solution 1, CONJECTURE A: *in a space of smooth data without symmetry, near data that lead to solution 1, the naked data form a C¹ submanifold of codimension 1. On one side the solution disperses. On the other side it forms a black hole.*

| part | what is needed | nearest result | state |
|---|---|---|---|
| (a) nonlinear framework | Stability on a time-periodic background in similarity variables, quasilinear equations, no symmetry, with a gauge that does not lose derivatives | Wave maps without symmetry: Donninger–Moscatelli 2601.19516 (semilinear, stationary profile). Schwarzschild without symmetry on a codimension-3 set: 2104.08222. Kerr for small spin: 2104.11857. Kuang: spherical only | I found nothing for an echoing background |
| (b) modes | All l ≥ 1, uniform in l | 2.1 (numerical), Zenodo 24845615 (l = 2 polar, conditional) | open |
| (c) the cone C | Derivatives of high enough order at C | 5.1 | understood at the linear level |
| (d) the two sides | Exit from a neighborhood, then a trapped surface or dispersal | Kuang and Matuzas (spherical, claimed) | formal argument in 5.2 |
| (e) angular momentum | Small spin, and black hole stability with a scalar field | 2.3.3, 2104.11857 (vacuum) | open for the scalar field |

- 5.1 **The infinite energy at the cone is not a problem for smooth echoing solutions.**
 - 5.1.1 In `step4_check/` the infinite energy came from the rough term of Christodoulou's family. The echoing solutions here are analytic at C, and so are the modes.
 - 5.1.2 But low regularity is not enough. By 3.4 the rough part decays only if k > 1/2 + ⟨a⟩/(1−⟨a⟩). This gives k ≥ 2, 3, and 4 for n = 1, 2, 3. The required number grows by about 1.4 per solution (FORMAL).
 - 5.1.3 So a theorem for all n at once needs a regularity that increases with n, or C^∞.
- 5.2 **The two sides (FORMAL).** Let the non-spherical part have size ε at first. The spherical growing mode reaches size 1 at some time. The non-spherical part is then at most Cε, because all its rates are negative. The solution leaves along a compact family of spherical solutions. A trapped surface that forms in finite time persists under small perturbations. This works for solution 1 only. For n ≥ 2 the non-spherical modes also grow.
- 5.3 **Angular momentum.** Axial l = 1 has no linear wave mode in the scalar model. In the interior it is a gauge rotation. Spin comes from products of non-spherical modes. For solution 1 the ratio J/M² then decreases toward the threshold, since 0.76 > 2·0.374. For solution 2 it can grow, at rate up to 2·0.606.
- 5.4 **Within reach of a computer-assisted proof:**
 - 5.4.1 Mode stability of solution 1 for each fixed l in the test field and axial sectors: a compact operator on analytic functions, one unknown, and a spectral gap of at least 0.37.
 - 5.4.2 The polar sector for each fixed l. For l = 2 the gap is small: the multiplier over one half period has modulus 0.970.
 - 5.4.3 Large l: needs an estimate by hand. The absence of trapped geodesics gives the reason, not the proof.
 - 5.4.4 Existence of the growing l = 2 mode of solution 2. This needs an existence proof of solution 2 at D = 4 first. I know of none.
- 5.5 **Not within reach now:** parts (a) and (e).

## 6. What the route gives

### 6.1 Distance from the conjecture
- 6.1.1 Conjecture A covers only a neighborhood of data that already lead to solution 1. It says nothing about spherical naked data that approach no echoing solution. That is the open spherical problem.
- 6.1.2 For data near solution 2, thinness must be shown for orbits that leave along non-spherical directions. They can approach threshold solutions without symmetry, and these are unknown. So "the naked data near solution 2 are the stable manifold of solution 2" is not a complete description. The corresponding question already exists in spherical symmetry, where orbits can go from solution 2 to solution 1.
- 6.1.3 The route gives no information far from spherical data. The complex field shows that other threshold solutions exist there (2.2).

### 6.2 Continuation outward
- 6.2.1 **Parameter in the equations.** The stable manifold depends smoothly on parameters while no multiplier crosses modulus 1. For solution 1 the first candidate is polar l = 2, which is already near 1.
- 6.2.2 **Nonlinear branch.** The l = 2 mode is a complex pair close to marginal. Its amplitude A obeys, at lowest order, A′ = −0.0174 A + cA³. If c > 0, a threshold solution without spherical symmetry exists at A² ≈ 0.0174/c. It has one more growing direction (after the action of rotations is removed). This would explain Baumgarte's growth at large deformation, and it would mark the edge of the neighborhood in Conjecture A. CONJECTURE; c has not been computed. For full l = 2 data there are five complex amplitudes, so several cubic coefficients appear.
- 6.2.3 **Along the sequence n.** The solutions are separate. The passage from n = 1 to n = 2 is not a continuous path at D = 4, so it is no bifurcation.
- 6.2.4 **Analyticity.** Analytic dependence can continue the threshold hypersurface as a set, but nothing prevents a fold or an end. I found no mechanism that reaches general data.
- 6.2.5 STAR4.md gives a warning: ordering by amplitude is probably false for general data. So no simple one-parameter picture is expected far from spherical symmetry.

## 7. Verdict

- 7.1 The route as stated must be changed. The codimension 2n−1 is wrong without symmetry for n = 2 and 3. The thinness claim itself is not contradicted.
- 7.2 **Concrete next theorem.** *For solution 1, all axial and polar perturbations with l ≥ 2 that are smooth at the center and on C decay, uniformly in l; for polar l = 1 the only growing modes are the two gauge modes.*
- 7.3 **Best first problem:** the axial and test field parts of 7.2, for all l. They are one scalar equation. The largest rate is −0.37 for the test field and −0.67 for the axial sector. The task has two parts: a verified bound for l ≤ l₀, and an energy or resolvent estimate for l > l₀. The second part is reusable for the polar sector.
- 7.4 Best numerical problem: the cubic coefficients of 6.2.2. They would decide the conflict of Section 2.2. This is a second- and third-order perturbation computation, or an axisymmetric evolution with small ε.

| statement | probability (my judgment) |
|---|---|
| growing non-spherical modes of solution 2 are real (confirmed by an independent code) | 96 % |
| same for solution 3 | 93 % |
| 7.3 provable with a serious computer-assisted effort | 65 % |
| 7.2 complete, polar sector included | 40 % |
| Conjecture A provable with present methods | 8 % |
| naked data are thin near **all** smooth spherical data, by this route | 1 % |
| a useful step toward general weak censorship | below 1 % |

## 8. Not checked

1. No interval arithmetic and no second reader. Both coordinate systems share the background data, the equations, and most of the code.
2. Nonlinear behavior. No statement here shows what happens after the growing modes of solution 2 become large.
3. Polar l ≥ 5 for solution 2; polar l = 1, 3 and l ≥ 4 for solution 3; decaying modes of both.
4. The published polar l = 1 rate (4.1.2).
5. Whether the rate at fixed l increases with n without bound.
6. Vacuum modes and other matter fields.
7. The proofs in the 2026 records.

## 9. Files (`route_near/`, run with `../pairing/.venv/bin/python`)

- 9.1 `near.py` (equations, half-period map; solution numbers 101 to 103 mean the second coordinate system), `altlines.py` (second coordinates).
- 9.2 Extraction of modes: `orth.py`, `sub.py`, `table.py`, `smooth.py`; `proj.py` and `check_mode.py` are early versions.
- 9.3 Controls: `gauge1.py` (3.6.2), `uth_derive.py` and `constraint.py` (3.6.3). Geodesics: `geo.py`, `geo2.py`.
- 9.4 `data/spec_*.json`: spectra of all final runs. `data/map_*`: only some half-period maps are kept. `near.py` recomputes the others in minutes. `log/`: run logs.
