# Search for more smooth echoing interiors (2026-12-29)

Model unless stated: spherically symmetric Einstein–massless real scalar field in 4 dimensions, Ric = 2 dφ dφ. One author, no second reader. Everything here is NUMERICAL ONLY (floating point) unless a line says FORMAL. Code and data: `examples/`.

## 1. Results

1.1 **No second smooth echoing interior of our model was found.** The search recovers the threshold solution from random starts and gives no other solution. This is evidence for a limited region (Section 5), not a proof of uniqueness.

1.2 **New data in neighboring models:** two one-parameter families of smooth echoing interiors in spacetime dimension D (Section 4). They are not solutions of our model, except at D = 4.

1.3 **Notation.** C = past light cone of the singular point, r_C = its radius, t = −log r_C, x = r/r_C. h = ∂_r(rφ), θ = h − φ. a = μ/(1−μ) on C, ⟨·⟩ = mean over t. P = period in t. λ = growth rate per unit of t. "Alternating" means φ → −φ after P/2. e = ⟨a⟩/(1−⟨a⟩).

| no. | model | solution | P | ⟨a⟩ | max μ inside | growing modes (rates), without symmetries | largest λ/⟨a⟩ | smooth exterior |
|---|---|---|---|---|---|---|---|---|
| 1.4 | real scalar, D = 4 (ours) | threshold solution, known | 3.445452 | 0.386145 | 0.5328 | 1: 2.67408 | 6.925 | naked |
| 1.5 | real scalar, 3.6 ≤ D ≤ 10 | threshold family, known for 3.05 ≤ D ≤ 5.5 | 3.467 to 2.521 | 0.387 to 0.320 | 0.695 to 0.075 | 1: 2.95 to 2.195 | 6.23 to 7.8 | not computed for D ≠ 4 |
| 1.6 | two real scalars (complex field), D = 4 | rotating solution of Hirschmann and Eardley, known | 3.280275 | 0.397072 | 0.4331 | 3: 2.5833, and 0.2587 ± 3.5022i | 6.506 | naked |
| 1.7 | two real scalars, 4 ≤ D ≤ 8 | the same family in D; I did not look for it in the literature | 3.280 to 2.605 | 0.401 to 0.365 | 0.433 to 0.075 | 3 at every D | 5.80 to 6.51 | not computed for D ≠ 4 |

- 1.8 In 1.6 and 1.7 the two fields rotate into each other, φ₁ + iφ₂ = e^{iωt}f(x). Each field echoes, but the metric is continuously self-similar.
- 1.9 In all these examples the largest rate is at least 5.8⟨a⟩. So the lemma holds on all of them, and none of them tests it near the limit. The second pair in 1.6 has a rate below ⟨a⟩ (ratio 0.65).

## 2. The boundary value problem

2.1 **Equation.** On outgoing cones, with b = θ/x, log g = ∫₀ˣ y b² dy, ḡ = (1/x)∫₀ˣ g dy, and ḡ₁ = ḡ(x=1),
 (2.1) h_t = (ḡ/ḡ₁ − x) h_x + (g − ḡ) b/ḡ₁, 0 ≤ x ≤ 1.
The coefficient of h_x is positive at the center and zero at x = 1. So no boundary condition is given at either end.

2.2 **Unknowns.** h(t,x) with period P, and P. Class A: alternating. Class B: h = κt + H(t,x) with H periodic and an unknown constant drift κ.

2.3 **Smoothness at C.** SMOOTH_NAKED.md 2.1: near C a periodic solution has the form
 h = (smooth) + (1−x)^e·(positive periodic factor)·c, where c is a periodic function of one ray label.
The solution is smooth at C exactly when c ≡ 0. For ⟨a⟩ < 1/2 the exponent e is below 1. For ⟨a⟩ > 1/2 it is above 1, and at ⟨a⟩ = 1/2 it equals the exponent of the smooth linear term. The statement is proved there for C¹ and ⟨a⟩ < 1/2, and is FORMAL otherwise.

2.4 **Count [FORMAL].** The interior is fixed by one periodic function, φ at the center. c ≡ 0 is one equation per Fourier coefficient. The unknown P balances the free choice of the origin of t. So solutions are expected to be isolated.
- 2.4.1 In class B the constant part of φ is free, and κ balances it. So a solution without symmetry is expected to have κ ≠ 0. "Periodic without drift and not alternating" is one condition too many.
- 2.4.2 Gundlach made the same count in 1995 (6.1).

## 3. Solvers and validation

3.1 **Global solver (`dss.py`).** h is a polynomial in x and a Fourier sum in t. Damped Newton iteration on all values and P, with exact Jacobian. A term (1−x)^e is not a polynomial, so only smooth solutions converge under refinement.

3.2 **Reduced solver (`shoot.py`).** Unknowns: Fourier coefficients of φ at the center, P, and κ. The interior comes from the march of `echoing/per.py`. The residual is c at all times, measured near C after the leading smooth term is subtracted, and divided by the size of the center function. It is valid for e < 2, that is ⟨a⟩ < 2/3, and it is unreliable near ⟨a⟩ = 1/2.

3.3 **Threshold solution under refinement** (`final.py`, `data/threshold_final.json`). nt = nodes on half a period.

| nt, nx | P | ⟨a⟩ | rate | residual of (2.1) on a finer grid | residual of the mass flux equation |
|---|---|---|---|---|---|
| 24, 48 | 3.443473 | 0.385915 | 2.67681 | 7e−3 | 1.1e−4 |
| 32, 64 | 3.445510 | 0.386151 | 2.67403 | 8e−4 | 1.0e−5 |
| 48, 80 | 3.445454 | 0.386145 | 2.67407 | 4e−5 | 9e−7 |
| 64, 96 | 3.44545233 | 0.38614472 | 2.67408 | 5e−6 | 8e−8 |

- 3.3.1 Known values: P = 3.4454524, and multiplier 100.153466 (ZENODO_THRESHOLD.md). Mine is 100.1534.
- 3.3.2 The mass flux equation (∂_u − ½ḡ∂_r)m = −r²((∂_u − ½ḡ∂_r)φ)²/g is not used by the solver. So it is an independent check.
- 3.3.3 Exterior (`smooth_naked/ext.py` with these cone data): naked, max μ = 0.3348, max abs(θ₀) = 0.4633. ⟨a⟩ on the future cone is 1.47100e−6. The published value is 1.4710e−6. SMOOTH_NAKED.md 3.1.3 had 1.409e−6; the difference there came from the short input table.
- 3.3.4 Other multipliers of modulus above 1: 2.87918, rate 0.61386 = 1−⟨a⟩. This is the shift of the reference ray (time translation), a symmetry. The multipliers ±1 are the phase and the field shift. A pair of modulus 1.7 to 1.9 changes its argument with every grid. It lies below e^{⟨a⟩P/2} = 1.945, the limit for perturbations that are rough at C. I do not count it.

3.4 **Recovery from wrong guesses** (`basin.py`). The center function (5 harmonics) and log P are changed at random by a relative size s.

| s | 0.1 | 0.2 | 0.4 | 0.8 |
|---|---|---|---|---|
| recovered | 8 of 8 | 8 of 8 | 4 of 8 | 0 of 8 |

Each recovered run gives P = 3.445454 and rate 2.6741 at 48 × 80. The start periods of the first two columns are 2.96 to 3.81. The global solver alone needs a guess within 5 to 10 %.

3.5 **Error found and corrected.** The first version of the reduced solver used the mean of a over proper time at the center in place of the mean over t. Then the residual was too small by a factor that grows with the distance from the center. It produced false candidates with ⟨a⟩ = 0.3 to 0.45, among them one with P near 20. With the correct mean the residual of that candidate is of order 1. The affected runs are in `data/uniform_mean_weight/`. Do not use them.

## 4. Families in neighboring models

4.1 **Dimension D** (`dim.py`). Only radial powers change. With N = D − 2: φ = (N/2)x^{−N/2}∫y^{N/2−1}h, ḡ = (N−1)x^{1−N}∫y^{N−2}g, and the last term of (2.1) becomes ((N−1)(g−ḡ) + (N/2−1)ḡ)b/ḡ₁. Here a = (N−1)(g/ḡ − 1) on C.

| D | P | ⟨a⟩ | max μ | rate λ | 1/λ | λ/⟨a⟩ |
|---|---|---|---|---|---|---|
| 3.8 | 3.46595 | 0.38358 | 0.606 | 2.789 | 0.3585 | 7.27 |
| 4 | 3.44545 | 0.38614 | 0.533 | 2.6741 | 0.37396 | 6.93 |
| 4.5 | 3.34113 | 0.38712 | 0.397 | 2.5092 | 0.39853 | 6.48 |
| 5 | 3.22170 | 0.38410 | 0.309 | 2.4206 | 0.41313 | 6.30 |
| 6 | 3.00948 | 0.37317 | 0.205 | 2.3252 | 0.43007 | 6.23 |
| 7 | 2.84275 | 0.35988 | 0.148 | 2.2728 | 0.43999 | 6.32 |
| 8 | 2.71179 | 0.34614 | 0.114 | 2.2386 | 0.44671 | 6.47 |
| 10 | 2.52108 | 0.31979 | 0.075 | 2.1951 | 0.45556 | 6.86 |

- 4.1.1 Every member has one growing mode. The branch has no turning point in this range, so it does not return to D = 4 as a second solution.
- 4.1.2 Comparison with arXiv:2602.10185: P(5) = 3.22176, 1/λ(5) = 0.41322, and a maximum of P of 3.46677 at D = 3.756. Mine: 3.22170 (equal on two grids to 1e−7), 0.41313, and 3.466 at D = 3.7 to 3.8. The difference at D = 5 is larger than their stated error of 1e−5. I did not find its cause.
- 4.1.3 For D = 3.6 and 3.7 the x-resolution is low (last coefficients 6e−4, 1e−4), and P there has about 3 digits. At D = 3.5 the solver fails at this resolution. Files for D > 10 have rounding errors in the spectrum; do not use them.

4.2 **Two scalar fields** (`u1.py`, `u1_exterior.py`). 6000 random starts at 28 nodes and 6000 at 44 nodes in x give one confirmed solution, 1.6: ω = 1.9154447. Hirschmann and Eardley report a pair of oscillating unstable modes in addition to the main one, in agreement. The exterior is naked: max μ outside = 0.2842, a on the future cone = 8.49e−7, for four starting settings.
- 4.2.1 All other raw hits disappear when nx increases. I did not search for solutions with drift or with a periodic metric in this model.

4.3 **A smooth echoing family from oscillations of the self-similar interiors?** (`css.py`) A small oscillation can only start where a pair of rates ±iω crosses the imaginary axis.
- 4.3.1 In our model the smooth self-similar interiors are isolated, and COUNTING.md 4.2 finds no complex rate with positive real part for n = 1 to 7. So there is no parameter and no pair.
- 4.3.2 I followed the first two members in D: n = 0 for 3.2 ≤ D ≤ 10 and n = 1 for 3.4 ≤ D ≤ 10. All rates that converge are real. So no such family starts there. For n ≥ 2 the grid (52 nodes) is not sufficient.
- 4.3.3 This agrees with the amplitude gap of ECHOING.md 3.1 at D = 4. That theorem concerns oscillations about flat space. An oscillation about a member with n ≥ 1 is not excluded by it.

## 5. Search evidence in our model

5.1 **Reduced solver, corrected** (`search.py`). Random center functions with 5 harmonics, amplitude 0.4 to 5, start period 0.8 to 10 (logarithmic), three rates of decay of the coefficients, and in 35 % of the cases another dominant harmonic. In class B half of the starts have drift. Then 10 harmonics, then the global solver on two grids.

| class | starts | threshold solution | residual above 0.05 after stage 1, or no interior | other end points, ⟨a⟩ < 0.49 | other end points, ⟨a⟩ ≥ 0.49 | other solutions |
|---|---|---|---|---|---|---|
| A, alternating | 270 | 19 | 90 | 76 | 85 | 0 |
| B, periodic with free drift | 223 | 15 | 99 | 41 | 68 | 0 |

- 5.1.1 The hits of the threshold solution start from P = 1.8 to 4.2.
- 5.1.2 In class B the solver does not impose φ → −φ. In every hit the even harmonics and the drift vanish by themselves (to 1e−4 or better). So the alternating symmetry was not an assumption that hides neighbors.
- 5.1.3 **Separation.** With 10 harmonics the residual of the threshold solution is 5e−5. With ⟨a⟩ < 0.49, the smallest residual of any other end point is 1e-03 (P = 4.63, ⟨a⟩ = 0.489).
- 5.1.4 **Harmonic test** (`recheck.py`). The best other end points have ⟨a⟩ = 0.505 to 0.556 and residual 6e−6 to 7e−4 with 10 harmonics. With 16 and 22 harmonics the residual rises to between 2e−3 and 5e−2 for all 19 of them. For three threshold hits it decreases: 5e−5, 4e−7, 6e−8. So these end points are not solutions. They lie where the reduced residual is unreliable (3.2).
- 5.1.5 One start in class B converged on one grid to a point with ⟨a⟩ = 36 and an overflow in μ. It fails on the second grid, and I reject it.

5.2 **Global solver from random starts, no condition on ⟨a⟩** (`direct.py`). 3000 starts in class A and 1500 in class B: 5 raw hits, none survives two refinements. This has little weight, because the solver also did not hit the threshold solution.

5.3 **Excited solutions.** No solution with more nodes in x, or with the period P₀/3, P₀/5, or a longer basic period, was found. (3P₀ and 5P₀ are the threshold solution itself.)

5.4 **Search by evolution** (`thrmap.py`, `defects.py`, `zoom.py`, `endpoint.py`, `drift_fit.py`).
- 5.4.1 Idea [FORMAL]. Take initial data A(c₁f₁ + c₂f₂ + c₃f₃) with c on the unit sphere, and tune A to the first collapse. If all these data approach the threshold solution, and if the tuned amplitude and the singular time are continuous in c, the echo phase is a continuous map q from the sphere to a circle with q(−c) = q(c) + P/2. By the Borsuk–Ulam theorem there is no such map. So in every such family either the singular time jumps, or some data approach a different object. That object would have at least two more growing directions than the threshold solution.
- 5.4.2 Result. The singular time jumps along a curve. There the first of two focusing events is critical. This curve has an end near c = (0.8888, 0.3341, 0.3137) with A = 2.724. At the curve the jump of u* decreases from 0.51 to 0.05 toward the end. A second code resolution (900 rays in place of 600) confirms the jump at one point of the curve.
- 5.4.3 Near the end, φ at the center moves in one direction by about 8.5 before the usual echoes start. The usual swing is 4.45. This state does not repeat, and a logarithmic drift does not fit it with a stable rate. The available range is two units of −log(u*−u).
- 5.4.4 So the end point needs a different explanation than the threshold solution, or a second jump that I do not see. I did **not** identify it as a self-similar or echoing solution. It is the most concrete place to look for one.

5.5 **What is not covered.** ⟨a⟩ close to 1/2 or above; P above about 6; center functions that need more than about 10 odd harmonics; solutions that have a narrow region of convergence. The threshold solution was hit in only about 7 % of the starts, so a solution with a ten times smaller region could be missed.

## 6. Literature on echoing solutions of the scalar field

6.1 **Uniqueness.** I found no theorem and no global numerical search.
- 6.1.1 Gundlach gr-qc/9507054 [read, the section on the count and the solver]: "By this count we expect solutions to be locally unique, with a discrete spectrum." And: "A global search for all solutions that may exist is desirable, but not possible with the present algorithm."
- 6.1.2 Gundlach gr-qc/9604019 [read, Section on the construction]: "at most a discrete set of solutions", "I have constructed one such solution. Locally it is unique."
- 6.1.3 Reiterer–Trubowitz arXiv:1203.3766 [read, only the passage on uniqueness]: existence near the numerical solution; they say that they do not formally state local uniqueness.
- 6.1.4 Ecker, Ecker, Grumiller, Jechtl arXiv:2602.10185 [read through an automatic text summary]: a family for real D > 3, data for 3.05 ≤ D ≤ 5.5. They assume uniqueness pragmatically. They mention that uniqueness fails in the limit of large D.
- 6.1.5 I found no report of a second echoing solution, or of one with more growing modes, for one real massless scalar field in spherical symmetry. The search was five queries and two arXiv listings.

6.2 **Neighboring models.**
- 6.2.1 Higher D: Sorkin–Oren hep-th/0502034 [abstract], 4 ≤ D ≤ 11, by evolution. Taves–Kunstatter 1105.0878 [abstract].
- 6.2.2 Complex field and curved target with coupling κ: Hirschmann–Eardley gr-qc/9511052 [abstract] report a Hopf bifurcation of the self-similar family. Liebling gr-qc/9805043 [read, introduction] puts it at κ ≈ 0.075 and studies the solution with three growing modes. An echoing family is expected to start there. I did not compute it.
- 6.2.3 SU(2) sigma model: Lechner et al. gr-qc/0112008 [abstract]: an echoing solution ends on two self-similar solutions, with a period that tends to infinity. Husa et al. gr-qc/0002067 [abstract]: echoing for couplings 0.2 to 100.
- 6.2.4 Yang–Mills field: Gundlach gr-qc/9610069 [abstract], period 0.73784; echoing only asymptotically.
- 6.2.5 Frolov gr-qc/9908046 [abstract]: perturbations of the self-similar Roberts solution break to an oscillation of period 4.44. This is an approximation, not a solution.

## 7. Use for the lemma

7.1 The two families in 4.1 and 4.2 are test data for any argument. An argument that uses only scaling and smoothness must also hold on them.
7.2 The case 1.6 has three growing modes and a naked exterior. So "naked and smooth" does not imply "exactly one growing mode" in the two-field model.
7.3 The next search that I recommend: (7.3.1) start from the Hopf point κ ≈ 0.075 of the curved target, follow the echoing family in κ to κ = 0, and test whether it ends on a solution with one real field; (7.3.2) study the end point of 5.4.2 in quadruple precision.

## 8. Not checked

- 8.1 No second reader. No interval arithmetic.
- 8.2 Nakedness for D ≠ 4.
- 8.3 The difference at D = 5 (4.1.2).
- 8.4 The end point (5.4). Its tuning uses double precision and first-collapse data only.
- 8.5 n ≥ 2 in 4.3.2.
- 8.6 The reduced residual near and above ⟨a⟩ = 1/2. A solution there would be missed by 5.1.
- 8.7 Papers marked [abstract] were not opened.

## 9. Files (`examples/`, run inside the folder with `../.venv/bin/python`)

- 9.1 Load a solution: `from load import load; p, u = load(D)`. `u[:p.n]` is h on (time node, x node), `u[p.n]` is 1/P. For alternating solutions only half a period is stored. `load.py` also runs a self-check of the residuals.
- 9.2 `sol/threshold.npz` (64 × 96, with t, x, h, center function), `sol/threshold_center.json` (P and Fourier coefficients of φ at the center), `sol/thr_D*.npz`, `sol/u1_*.npz` (two fields: H = real and imaginary part, w = ω), `sol/css_K*.npz` (self-similar, n = 0 and 1).
- 9.3 Code: dss.py, shoot.py, guess.py, search.py (`REG=3e-6 python search.py alt|per 0 N`), direct.py, recheck.py, cand5.py, summ.py, basin.py, final.py, dim.py, css.py, u1.py, u1_exterior.py, thrmap.py, defects.py, look.py, zoom.py, endpoint.py, drift_fit.py. thr.py is an early test. longperiod.py belongs to 3.5.
- 9.4 Data: `data/*.jsonl`, one line per start; all searches skip finished lines.
