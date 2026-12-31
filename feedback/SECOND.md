# The second echoing solution: boundary value test (2026-12-29)

> **Prior-work note (2026-12-29, from PRIOR_WORK_3.md Section 1).** This solution is ANTICIPATED: the public repository nmoinvaz/choptuik-large-d (AI-assisted, unrefereed; commits dated 2026-12-25/26) lists eleven echoing solutions in D dimensions. Its solution 2 is solved at D = 3.93125 and 4.13125 (interpolated period 7.69631 at D = 4; ours 7.69630852). Remaining additions here: the direct solve at D = 4, the three D = 4 rates, the exterior. Do not present the solution as new.


Model: spherically symmetric Einstein–massless real scalar field, 4 dimensions, Ric = 2 dφ dφ. One author, no second reader. All results are NUMERICAL ONLY (double precision, no interval arithmetic) unless a line says otherwise. Code and data: `second/`.

## 1. Verdict

1.1 **CONFIRMED (numerically).** The state reported in LEAD.md is a discretely self-similar solution that is smooth at the center and on the past light cone C. Newton iteration started from the evolution data converges to it. The result is stable under refinement and under every change of numerical choice that I tried. The same solver first recovered the known solution from 1 % and 5 % errors.

| quantity | converged solution | LEAD.md (evolution) | known threshold solution, same code |
|---|---|---|---|
| period P | **7.69630852** | 7.68 ± 0.04 | 3.4454524022 |
| behavior after P/2 | φ → −φ (imposed) | φ → −φ | φ → −φ (imposed) |
| ⟨a⟩ | 0.66101349 | 0.659 | 0.3861447 |
| range of a on C | 0.3343 to 0.9132 | 0.33 to 0.91 | 0.2696 to 0.5033 |
| max μ inside C | 0.5495 (at x = 0.23) | 0.5505 | 0.5328 |
| swing of φ at the center | 8.207 | 8.21 | 4.373 |
| growing modes (rates) | 2.87742, 1.76137, 1.11295 | 2.9–3.0, 1.6–1.8, 1.1–1.2 | 2.674078 |
| smooth exterior | naked | appears naked | naked |

1.2 **Plain meaning.** The known threshold solution is not the only smooth echoing solution of this model. A second one exists, up to the limits of floating point evidence. It has three unstable directions, so it appears only when three parameters are tuned.

1.3 **Notation.** r_C = radius of C, t = −log r_C, x = r/r_C, y = 1 − x, H = P/2. h = ∂_r(rφ), θ = h − φ. g, ḡ = metric functions, ḡ₁ = ḡ on C, G = g/ḡ₁, B = ḡ/ḡ₁, M = G − B, μ = 1 − B/G. On C: B = 1, G = 1 + a. ⟨·⟩ = mean over t. K = number of odd harmonics in t.

## 2. The boundary value problem

2.1 **Equations.** h_t = (B − x)h_x + Mθ/x, xφ_x = θ, xB_x = M, xG_x = Gθ². Symmetry: h, φ change sign after H; G, B repeat after H.

2.2 **Center.** Free functions: φ(t,0) and N(t) = B(t,0) = G(t,0). The equations then fix a power series in x, to every order. I use order 14.

2.3 **Cone C.** Free function: φ₁(t) = φ on C.
- 2.3.1 a comes from the periodic solution of n′ = (1 + φ₁′²)n − 1, n = 1/(1+a).
- 2.3.2 Write h = Σ h_k(t)y^k, and the same for the other fields. The order k of the h equation is
 h_k′ − ((k+1)a − k)h_k = R_k, where R_k contains only lower orders of h and known orders of φ, B, G.
- 2.3.3 The homogeneous solution of this equation is the term that a non-smooth part would add at order k. I take the unique antiperiodic solution at every order k (orders 10, 14, and 18). So the coefficient of the non-analytic branch is zero by construction. No grid is involved.

2.4 **The non-analytic branch.** Its exponents are [⟨a⟩ + iπ(2j+1)/H]/(1−⟨a⟩). For this solution they are **1.94997 ± 2.408 i(2j+1)**.

2.5 **The exponent near 2.**
- 2.5.1 The homogeneous equation at order k = 2 has mean rate 3⟨a⟩ − 2 = −0.017. This rate is zero at ⟨a⟩ = 2/3.
- 2.5.2 **There is no resonance for this symmetry.** The homogeneous solution is multiplied by e^{(3⟨a⟩−2)H} after H. Resonance with an antiperiodic function needs the factor −1. The factor is positive for every ⟨a⟩. So h₂ exists and is unique also at ⟨a⟩ = 2/3, and no logarithm appears. The same holds for every order k. (Short complete argument.)
- 2.5.3 The converged ⟨a⟩ = 0.66101349 differs from 2/3 by 0.0057. This is far more than the numerical error (about 1e−8). So there is no relation to 2/3.
- 2.5.4 Because all frequencies in 2.4 are nonzero, the non-smooth term oscillates in log y. This makes it easier to separate from a smooth term than a pure power 1.95.

2.6 **Can the evolution approach an interior that is not smooth at C?** [FORMAL] In an evolution from smooth data, the third y-derivative at C obeys a linear equation with mean homogeneous rate 4⟨a⟩ − 3 = −0.356 and a bounded source. So it stays bounded. A limit with a term y^{1.95} has an unbounded second derivative. So the limit must be smooth at C. This agrees with the result. The convergence of the evolution itself is not proved.

## 3. The solver (`two.py`)

3.1 **Shooting from both ends.** Unknowns: Fourier coefficients of φ(t,0), N, φ₁, and H. The two marches meet on a line, where h, φ, G, and B must agree. There is one equation more than needed. The mass flux identity makes it redundant for a true solution. Gauss–Newton iteration, exact Jacobian.

3.2 **Lines x = const cannot be used.** For the second solution B − x changes sign inside C. So lines x = const are not timelike everywhere, and a march in x is singular. I march along lines dX/dt = X − (1−σ)B_ref(t,X), 0 < σ < 1. These move inward with the fraction 1−σ of the light speed of a reference metric. σ = 0 is C and σ = 1 is the center. The reference metric affects only the coordinates.

3.3 **An error that I corrected.** The first version did not project the cone equations on the K harmonics. This gave false large sensitivities in the highest harmonics. The final version is a Galerkin method.

3.4 **A second error that I corrected.** The step control of the Jacobian march looked only at the base solution. So the columns of the highest harmonics were wrong (up to 100 % at K = 16).
- 3.4.1 The converged solutions do not depend on this. Their residual comes from the nonlinear march, not from the Jacobian. I repeated the refinement for K = 12 to 48 with the corrected code: P is the same (7.6963085225 at K = 48).
- 3.4.2 All numbers in 5.5 and the counts in 6.2 come from the corrected code, except where stated. Sections 4.2, 5.2 (K = 64), 5.3, and 5.7 were made before the correction.

## 4. Validation on the known solution

| K | matching residual | P | ⟨a⟩ |
|---|---|---|---|
| 16 | 1.2e−8 | 3.4454524022 | 0.3861447 |
| 24 | 5.8e−10 | 3.4454524022 | 0.3861447 |
| 32 | 3.9e−10 | 3.4454524022 | 0.3861447 |
| 48 | 9.7e−11 | 3.4454524022 | 0.3861447 |

- 4.1 The known value is 3.445452402. The difference is 2e−10.
- 4.2 **Start errors** (random relative error in all unknown functions and in P, K = 16, 8 starts each): 1 %: 8 of 8 recovered. 3 %: 4 of 8. 5 %: 5 of 8. 10 %: 1 of 7. The failures at 3 % and 5 % are 3 stops with large residual and 4 starts for which the march does not exist. No failed run has a small residual (all above 5e−3).
- 4.3 **Independent check** (`load.py`, `compare.py`): the solution is interpolated to polynomials in x and inserted in the equation of `examples/dss.py`, with no lines and no series. Residual rms: 4e−4, 4e−6, 1e−7 for 64, 96, 128 nodes. Mass flux identity: 2e−5, 1e−7, 9e−9.
- 4.4 Growing mode: multiplier 100.1535 (known 100.153466). Future cone: mean a = 1.47107e−6 (known 1.4710e−6).

## 5. The reported state

5.1 **Start.** The evolution data give a matching residual of 2.6e−3 with P = 7.70. No amplitude or field shift was adjusted. Newton steps at K = 32: 5e−3, 5e−4, 2e−6, 1e−7.

5.2 **Refinement.** Every row starts again from the evolution data.

| K | matching residual | P | ⟨a⟩ | relative size of the highest harmonics at the center |
|---|---|---|---|---|
| 12 | 4.5e−5 | 7.6954949 | 0.66097868 | 1e−4 |
| 16 | 5.9e−6 | 7.6962517 | 0.66101108 | 4e−5 |
| 24 | 5.3e−7 | 7.6963081890 | 0.66101348 | 3e−6 |
| 32 | 8.6e−8 | 7.6963085201 | 0.66101349 | 3e−7 |
| 48 | 9.3e−10 | 7.6963085225 | 0.66101349 | 5e−9 |
| 64 | 1.2e−10 | 7.6963085225 | 0.66101349 | 8e−10 |

5.3 **Changes of the numerical choices at K = 48.** P stays at 7.69630852 in all of them, with changes of at most 6e−9.
- 5.3.1 Matching line σ = 0.1, 0.2, 0.3, 0.5.
- 5.3.2 Series at C used up to σ = 0.01, 0.02, 0.04, and order 10, 14, 18.
- 5.3.3 Series at the center up to 1−σ = 0.01, 0.02. Tolerance 1e−11, 1e−13. Time grid 144, 192.
- 5.3.4 Another reference metric for the lines.

5.4 **Independent check on polynomial grids** (rms over the grid; the solver does not use these).

| x-nodes | 64 | 96 | 128 | 176 | 224 |
|---|---|---|---|---|---|
| evolution equation, K = 48 | 2e−2 | 1.9e−3 | 1.6e−4 | 5.2e−6 | 5.1e−6 |
| mass flux identity, K = 48 | 3e−3 | 2.3e−4 | 1.7e−5 | 3.7e−7 | 1.9e−7 |

- 5.4.1 At 224 nodes the first residual is 3e−4, 5e−6, and 1.1e−6 for K = 32, 48, 64. So the last plateau is the cut in K.
- 5.4.2 An earlier version of this check stopped at 3e−3. The cause was too few interpolation nodes (90) in the check itself. With 160 or more it falls as above.
- 5.4.3 The solver uses the mass flux equation on C (2.3.1) and nowhere else. Inside C the identity is a test.

5.5 **Isolated.** The smallest singular value of the Jacobian, with the origin of t fixed, is 4.1e−3, 2.7e−3, and 2.5e−3 at K = 16, 32, and 48. So the solution is locally unique. The next Newton step at K = 48 is 2e−7 in the unknowns and 5e−11 in P. These are estimates, not bounds.

5.6 **Comparison with the evolution.** rms of the difference of h on 0 ≤ x ≤ 1: 0.0047, with rms of h 1.58. This is 0.3 %, below the stated accuracy of 1 %.

5.7 **Region of convergence.** It is smaller than for the known solution. From random 1 % errors 5 of 8 runs come back. The other three stop with residual 1.5e−4 (P already 7.6962), 1.7, and 2.1. No other solution was found by these runs.

5.8 **Why the earlier solvers failed (LEAD.md 4.6).** At fixed x near 0.1 the harmonics in t decay slowly: harmonic 47 is 7e−4 of the largest, and harmonic 95 is 6e−6. Global solvers with 20 to 40 harmonics at fixed x do not resolve this. Along the lines of 3.2 the decay is much faster. I also started the global solver of `examples/dss.py` from the converged solution with 32 × 72 and 40 × 88 nodes. It did not converge there: it moved to P = 8.13 and 8.03 with residuals 2e−2 and 6e−3. I attribute this to the missing harmonics, but I did not test it with 100 or more time nodes. So a converged run of a second, independent solver is still missing.

## 6. Growing modes (`modes.py`, `count.py`)

6.1 **Method.** Perturbations e^{zt}d(t,x) with d antiperiodic. This covers all multipliers of the half-period map. Smoothness at C is imposed by the same series. A mode is a zero of the determinant of the linear matching problem.

| K | rates | shift of the reference ray (symmetry, exact value 1−⟨a⟩) |
|---|---|---|
| 16 | 2.87745, 1.76132, 1.11287 | 0.33892 |
| 24 | 2.877418, 1.761371, 1.112949 | 0.338986 |
| 32 | 2.877418, 1.761371, no value | 0.338987 |

The rows K = 16 and 24 are confirmed with the corrected code (3.4). The row K = 32 is from the code before the correction. There the third mode did not converge (step 2e−3), and I did not repeat it.

- 6.1.1 Multipliers of the half-period map: 64392, 878.3, 72.44. With polynomials (LEAD.md method) on the converged solution: 64396, 878.7, 72.39 at 64 nodes.
- 6.1.2 Exact value 1−⟨a⟩ = 0.33898651 at K = 32. The code finds it to 7 digits. This is a test of the linearization.

6.2 **Count.** The winding number of the determinant gives the number of zeros in a region, for all frequencies.
- 6.2.1 Rates from 0.72 to 5: exactly 3 (K = 12; K = 16 with the code before 3.4). These are the three modes. **So there is no complex pair in this range.** The pairs of LEAD.md 4.4.3 are false.
- 6.2.2 Rates from 0.08 to 0.72: 1 (K = 12). This is the symmetry.
- 6.2.3 Control on the known solution (K = 10): 1 zero in 0.8 to 5, 1 in 0.45 to 0.8, and 0 in 0.1 to 0.45. All three are correct.
- 6.2.4 A first version of the count missed full turns of the phase and was invalid. The final version uses the logarithmic derivative. Before the correction 3.4 the last control gave 1 in place of 0.

6.3 The largest rate divided by ⟨a⟩ is 4.353 (known solution: 6.925).

## 7. Exterior (`exterior.py`)

7.1 I march from the analytic series at C along lines that move inward with 1+η times the light speed. η = 0 is C, and η → ∞ is the future light cone of O.

7.2 **Result: naked.** The march reaches η = 1e10 with sup μ = 0.4773, which is the value on C. μ decreases outward: 0.462, 0.385, 0.313, 0.229, 0.167, 0.125 near x = 1.2, 2, 3, 5, 8, 12. On the future cone the mean of a is 1.02894e−3 (known solution: 1.471e−6), and the largest value is 1.57e−3.
- 7.2.1 These values do not change for three start values of η, two orders of the series, and two tolerances. K = 32 and 48 give the same maximum of a (1.566e−3) and the same sup μ.
- 7.2.2 The older march at fixed x fails here for the reason in 3.2. Its stop is not a trapped sphere.
- 7.2.3 ⟨a⟩ > 1/2, so Theorem 1 of SMOOTH_NAKED.md does not apply. The result here is a direct integration.

## 8. Consequences

- 8.1 "The known threshold solution is the only smooth echoing interior" is refuted numerically.
- 8.2 The solution is an example for the lemma "every smooth echoing naked interior has a growing direction", with three growing modes. It is not a counterexample.
- 8.3 An argument that assumes ⟨a⟩ < 1/2, or exactly one growing mode, does not cover all smooth echoing naked interiors.

## 9. Not checked

- 9.1 No proof and no interval arithmetic. The rapid decay in 5.2 is the input that such a proof needs.
- 9.2 No second reader. No second independent solver has converged (5.8). The check in 5.4 uses independent code for the equations, but not an independent solution process.
- 9.3 Modes with rate above 5 or below 0.08.
- 9.4 Whether other evolution families reach the same solution.
- 9.5 Solutions without the symmetry φ → −φ, and further solutions.
- 9.6 I did not reread the papers of Gundlach for this work. The method follows the description in the brief.

## 10. Files (`second/`, run inside the folder with `../.venv/bin/python`)

- 10.1 `load.py`: loader, sampling, and self-check. `from load import load, sample; s,u=load('sol/second_K64.npz')`. Running it checks both solutions.
- 10.2 `sol/second_K12` to `K64.npz`: solutions. `sol/second_grid.npz`: h, φ, G, B on 192 times × 161 values of x. `sol/thr_two.npz`: known solution.
- 10.3 `two.py` (solver), `refdata.py` (start values and lines), `test_jac.py`, `validate.py`, `lead.py`, `refine.py`, `basin.py`, `compare.py`, `hi.py`, `smin.py`, `oldsolver.py`, `modes.py`, `count.py`, `count2.py`, `zeros.py`, `z1.py`, `scan2.py`, `exterior.py`. Logs have the same names. `old_jacobian_logs/`: runs before the correction 3.4 (includes the variations of 5.3).
