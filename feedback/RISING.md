# Search for a smooth echoing interior whose central blueshift never decreases (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, 4 dimensions. One author, no second reader. Code and data: `rising/`.
Labels: PROVED, FORMAL (argument with unproved steps), NUMERICAL (double precision, no enclosure), CITED, OPEN.
Notation of REFLECT.md. U = −log(proper time to the singular point O). C = past cone of O, t = −log r_C, y = 1 − r/r_C. a = μ/(1−μ) on C, ⟨a⟩ = its mean, **e = ⟨a⟩/(1−⟨a⟩)**. h = ∂_r(rφ). K = number of harmonics. "Rate" = dK_c/dU. "Rising" = rate ≥ 0 at all times.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **No C^∞ (analytic) echoing interior with oscillation and rising K_c was found.** 792 starts, two symmetry classes, 113 end states refined. | NUMERICAL, not a proof of absence |
| 1.2 | **With finite smoothness such interiors exist, and some appear naked.** Best example: φ → −φ after P/2, P = 18.86, rate ≥ 0.0455, h of class C^{5,0.88} at C, and the exterior reaches the future cone of O without a trapped sphere. | NUMERICAL (Section 5) |
| 1.3 | **A fifth echoing solution, outside the known sequence:** φ → φ + 2.0236 after P = 3.94045. It is analytic at C to numerical accuracy. | NUMERICAL, two formulations (Section 4) |
| 1.4 | Solution 1.3 is not a counterexample. Its K_c falls 23.5 % of the time (smallest rate −0.856), and trapped spheres form outside C. | NUMERICAL |
| 1.5 | Solution 1.3 has **two** growing modes, 2.563 and 0.746. So "the number of growing modes is odd" is not a general rule for smooth echoing solutions. | NUMERICAL, three grids |
| 1.6 | The closest candidates are near solution 4: rising, exterior reaches the future cone, and a non-analytic part of relative size about 1e−4. It does not go to zero under refinement. | NUMERICAL (Section 6) |
| 1.7 | Smooth rising interiors without oscillation exist: the self-similar states k² = 1/3, 0.5761, 0.6969, 0.7656, …. No echoing branch starts from the first four of them by a small oscillation. | NUMERICAL; the states are CITED; their exteriors are trapped (LIMITS.md) |

1.8 **Plain meaning.** The search missed for exactly smooth solutions. But it was not a broad clean miss. If one allows five derivatives in place of all derivatives, the open class is not empty. So no argument that uses only a few derivatives at the past cone can close the class. The search gives only weak evidence that the C^∞ class is empty.

## 2. The boundary value problem

2.1 **Unknowns.** φ_c(U) = κU + periodic function with period P. κ = 0 and only odd harmonics in the alternating class. The central field fixes the interior.

2.2 **Condition at C.** Near C, h = (power series in y) + y^e·Ψ, where Ψ is periodic in t and in log y along the rays. Ψ is fixed by one periodic function of one variable. Smoothness is Ψ = 0. [FORMAL; the exponents are those of SECOND.md 2.4]

2.3 **Count [FORMAL].**

| class | unknowns | conditions | difference |
|---|---|---|---|
| φ → −φ after P/2 | 2K coefficients + P − (origin of time) = 2K | Ψ odd: 2K | 0 |
| φ → φ + κP | 2K coefficients + P + κ − (origin of time) = 2K+1 | Ψ with its mean: 2K+1 | 0 |
| no symmetry, κ = 0 | 2K | 2K+1 | −1 |

- So solutions are expected to be isolated in the first two classes. An asymmetric solution must be expected to have a drift.
- The constant in φ is a symmetry and is not counted. κ is not removable by it: κ ≠ 0 means that φ changes by κP in each period.
- Smallest singular value of the Jacobian for solution 1.3: 2.2e−3, constant for K = 12 to 32. For solution 1 inside the drift class: 2.4e−2. So both are isolated numerically. A small drift does not start at solution 1.
- The self-similar states are exceptions. They are zeros for every P.

2.4 **Solver** (`gen.py`): the equations of `third/dn.py`, extended to the drift class. The residual is h minus its power series at C, on a line at depth y ≤ 0.33 inside the disk of convergence. For the drift class this disk can be small (0.09 for k² = 1/3), because a singularity lies close outside C. The matching depth is chosen for each state.

2.5 **Rate of K_c** by (2.1) of REFLECT.md, integrated in the same march.

2.6 **Controls.**
- Rates of REFLECT.md 4.4: 0.0425, 0.2307, 0.419 against 0.0425, 0.2308, 0.419.
- Smooth self-similar states: 0.3333335 and 0.5761319 (known: 1/3, 0.57613). At integer e the series has a resonance; these sign changes are not solutions.
- Solution 1: residual 1e−2, 2e−8, 3e−11, 4e−14 for K = 12, 16, 24, 32, P = 3.44545. Solutions 2 and 3 also recovered.
- Largest decrease of K_c for solutions 1, 2, 3: 0.2438, 0.1957, 0.1124. Known: 0.244, 0.196, 0.122.

## 3. The search

3.1 "Normalized residual" c = residual / (y^e × field size). For weak fields c = 1.

| starts | number | result |
|---|---|---|
| slow tones A cos ωU + weak harmonics, ω 0.25 to 2.1, rising at the start; plain Newton | 45 | 32 to flat space; the others drift into the region P = 11 to 15 |
| same, normalized residual | 60 | no zero |
| random alternating shapes, P 2 to 25 | 60 | solution 1 |
| solutions 1 and 2 with period stretched by 0.74 to 3.7 and changed shape | 105 | solutions 1, 2, 3, flat space |
| drift class, slow oscillation, rising at the start | 105 | 42 of 45 plain runs end at k² = 1/3 |
| drift class, random | 237 | solution 1; **solution 1.3 from three independent seeds**; k² = 1/3 |
| homotopy R(u) = s·R(u₀), s from 1 to 0, from rising rough interiors | 90 | alternating: 34 to flat space, 11 stop. Drift: 44 of 45 to k² = 1/3 |
| minimum of c with a penalty on negative rate | 90 | Section 6 |

3.2 113 end states with small c were refined at K = 12, 16, 24, 32. The residual falls spectrally only for solution 1 (and multiples of its period), solution 2, solution 1.3 (and its double period), and more slowly for solution 3. All others stop at c = 1e−2 to 2e−5.

3.3 **Homotopy paths.** Rising interiors deformed toward smoothness either lose the oscillation or move to long periods and large ⟨a⟩. On these paths K_c rises at 203 computed points with ⟨a⟩ > 0.8, up to ⟨a⟩ = 0.871 (e = 6.7).

3.4 **No branch at the self-similar states** (`linear.py`). A small oscillation of frequency ω about a smooth state k gives a non-analytic part S(ω). A branch needs S(ω) = 0. For ω from 0.1 to 12, min abs(S) = 2.3, 20, 130, 700 for the first four states.

## 4. The new solution with drift

4.1 **Data.** P = 3.940445, κ = 0.513557, κP = 2.02363, ⟨a⟩ = 0.549714, a on C from 0.193 to 0.912, max μ inside 0.549, e = 1.221. Harmonics 1, 2, 3, 4 of φ_c have amplitudes 1.686, 0.554, 0.027, 0.136.

4.2 **It is not a known solution in other variables.** Adding a constant to φ does not change κ. ⟨a⟩ does not depend on coordinates, and it is 0.386, 0.661, 0.768, 0.824 for solutions 1 to 4. The mean of dφ/dt on C is nonzero, and it is zero for all of them. Odd and even harmonics are present.

4.3 **Convergence, first formulation.**

| harmonics | 12 | 16 | 24 | 32 |
|---|---|---|---|---|
| c | 7e−4 | 9e−5 | 5e−6 | 3e−7 |
| relative size of the last harmonics | 2e−3 | 3e−4 | 2e−5 | 1e−6 |
| P | 3.9405 | 3.9404 | 3.9404 | 3.940445 |

 Two seeds, refined independently, agree in P to 1e−10.

4.4 **Second formulation** (`second.py`): collocation in (t, r/r_C) with the operators of `ladder/full.py`. C is an interior grid point, so smoothness holds on both sides. It starts from the first solution, and its Newton iteration converges to 1e−12.

| grid | 49×46 | 65×61 | 81×78 | 97×89 | 129×97 |
|---|---|---|---|---|---|
| P | 3.89979 | 3.94814 | 3.94251 | 3.94056 | 3.93986 |
| κ | 0.51128 | 0.51337 | 0.51365 | 0.51362 | 0.51359 |
| error of the mass flux identity (not imposed) | 1e−3 | 2e−4 | 4e−5 | 3e−5 | 1e−5 |

 The agreement is 1.5e−4 in P. This formulation converges slowly at fixed r/r_C, as in SECOND.md 5.8.

4.5 **Central blueshift.** Rate from −0.856 to 1.789, mean 0.5497. Largest decrease of K_c: 0.2765. It falls 23.5 % of the time.

4.6 **Growing modes** (second formulation, all modes with real part above 0.02): 2.5629, 0.7458, and the time shift 0.4503 (exact 1−⟨a⟩ = 0.4503). The two finer grids agree to 6e−4. **Count: 2.** No symmetry φ → −φ holds here, so this does not contradict 2n−1 for the known sequence.

4.7 **Exterior: trapped** (`trap.py`, direct evolution with `refcode/ref.py`). At four phases a trapped sphere forms at r/r_C(0) = 0.29, 0.42, 0.32, 0.24, on rays 16 to 27 % outside C. The two grids agree to 3 % or better, and the result does not change with the accuracy of the cone data (checked at two phases). The control k² = 1/3 is trapped too, as known.

## 5. Finite smoothness: rising and apparently naked

5.1 For any central field, h has the term y^e. So h is C^m at C with m < e. A large ⟨a⟩ makes the interior smoother, without any condition. Rising K_c is an open condition. So one can look for rising interiors with large e.

5.2 **Examples**, all with φ → −φ after P/2. "Exterior" = march from the power series at C to the future cone (`ext.py`).

| example | P | e | class of h at C | smallest rate | exterior |
|---|---|---|---|---|---|
| φ_c′ = ±1.4, rounded square wave | 9.5 | 2.33 | C^{2,0.33} | 0.026 | reaches the future cone |
| φ_c′ = ±1.3 | 11 | 2.47 | C^{2,0.47} | 0.0726 | same, 2 settings |
| φ_c′ = ±1.3 | 13 | 3.34 | C^{3,0.34} | 0.0597 | same, 2 settings |
| near solution 4 (L_33) | 12.84 | 3.88 | C^{3,0.88} | 0.0137 | same, 2 settings |
| near solution 4 (known4) | 14.08 | 4.35 | C^{4,0.35} | 0.0017 | same, 2 settings |
| homotopy state HT_25 | 18.86 | 5.88 | **C^{5,0.88}** | **0.0455** | same, 4 settings, max μ = 0.507 |
| homotopy states HT_0, HT_6 | 20.5, 21.2 | 5.76, 6.51 | C^5, C^6 | 0.247, 0.136 | march stops; OPEN |

5.3 **Checks.**
- An older independent interior code (`echoing/per.py`) gives the smallest rate 0.0598 (P = 13), 0.0726 (P = 11), and 0.0024 (P = 14.08). In the last case the mean is 0.8129 against 0.8130. For HT_25 it gives 0.0457 and the mean 0.8546, equal to ⟨a⟩ (`best5.py`).
- **Direct evolution cannot confirm nakedness here.** It shows a trapped sphere late. That time moves from t = 3.2 to 6.8 when the cone data become more accurate, and the naked solution 3 behaves in the same way. So these spheres come from the amplification of data errors by growing modes. I first counted HT_0 and HT_25 as trapped for this reason, and I withdraw that.
- So nakedness in 5.2 rests on one method, `ext.py`. The method reproduces the naked exteriors of solutions 1 and 2.

5.4 **Conjecture [FORMAL].** Rising naked echoing interiors exist in every class C^m. Reason: ⟨a⟩ → 1 along long periods, and the examples 5.2 reach e = 5.88. I have no proof, and nakedness fails or is undecided for some long periods.

5.5 **Consequence.** REFLECT.md 4.3 already had rough examples (e < 0.5). The new point is the number of derivatives. The Theorems 1 to 5 of DRIFT.md use m derivatives with m·c ≥ A+3. This is consistent: they need many derivatives, and that cannot be avoided completely.

## 6. How close to exact smoothness

6.1 **Smallest c with rising K_c** (local minimization, penalty enforced on a 4 times finer grid).

| start | P, e at the minimum | c, constrained | c, without the constraint |
|---|---|---|---|
| solution 1 | 3.55, 0.65 | 0.025 | 4e−14 |
| solution 1.3 | 4.35, 1.31 | 0.039 | 3e−7 |
| solution 2 | 7.8, 1.99 | 8e−4 to 1.2e−3 | 7e−8 |
| solution 3 | 10.5, 2.99 | 0.013 | 1e−6 |
| solution 4 | 14.05, 4.34 | 4e−4 to 1e−3 | about 1e−4 (not converged) |
| L_33, near solution 4 | 12.79, 3.86 | **1.4e−4** | 5e−5, then K_c falls (rate −0.89) |

- These values do not change from K = 12 or 16 upward. They are local minima. The global minimum can be lower.
- For solutions 1, 2, 3, and 1.3 the gap between the last two columns is large. So near these solutions no smooth rising one exists at this resolution.
- **Near solution 4 the test is weak.** The unconstrained residual is not much smaller there. The Jacobian has a singular value of 1e−8, and solution 4 itself does not converge in this formulation.

6.2 **The residual of L_33 is real** (`trunc2.py`). With accurate extrapolation to C it falls from 4e−7 at y = 0.25 to 6e−10 at y = 0.05. c stays between 0.8e−4 and 2.8e−4, as expected for y^e times an oscillation. The truncation of the series is below 1e−13 there.

6.3 **Two errors that I corrected.** (i) The first constraint held only at the grid nodes, and K_c fell between them (rate −0.5). All values above use the finer grid. (ii) The first extrapolation to C had an error of 4e−8, close to the residuals near solution 4.

## 7. Why slow oscillation is not smooth [FORMAL]

- 7.1 *Weak field.* In flat space h = φ_c on each incoming ray. At C it is a function of log y that oscillates without limit. So the whole field is non-analytic, c = 1. Only a nonlinear effect of order one can remove it. This agrees with the amplitude gap (ECHOING.md 3.1).
- 7.2 *Slow variation.* The interior is close to self-similar states with k = abs(φ_c′)(U). Smoothness holds only at isolated k: k² = 1/3, 0.576, 0.697, …. A slow passage from +k to −k spends a long time at other values and creates a non-analytic part. A long stay at one of the smooth values gives trapped spheres (DRIFT.md Theorem 5).
- 7.3 So P and the shape must have scale one. Solutions 2, 3, 4 have long periods 7.7, 11.3, 15.0, but they reverse φ_c′ in a time of order one. K_c falls during these reversals.
- 7.4 **There is no lower bound for the frequency 2π/P.** It is 1.82, 0.82, 0.55, 0.42 along the sequence. So the comparison of one frequency with ω\* = 2.106 (REFLECT.md 3.4) does not explain the drops of solutions 2 to 4. The duration of the reversal is the relevant quantity.
- 7.5 *What is missing:* a proof that a smooth reversal is always fast enough to make K_c fall. The examples in 5.2 show that such a proof must use smoothness beyond C^5.
- 7.6 Trend (no law): the largest decrease is 0.244, 0.196, 0.112, about 0.1 for n = 1 to 4, and K_c falls 32, 14, 7, 5 % of the time. The value for n = 4 is not converged (four approximations: 0.095 to 0.126). If the decrease tends to 0 with n, that is not a counterexample by itself.

## 8. Prior work

- 8.1 **The drift ansatz is known:** Gundlach, gr-qc/9604019, writes φ = periodic + κτ and says that κ is determined by the equations. He then computes the case κ = 0. **Credit it.**
- 8.2 nmoinvaz/choptuik-large-d (commit 4ce40dc, 2026-12-29): eleven solutions with φ → −φ, and infinitely many smooth self-similar solutions ("without an echo"), the first with k² = 1/(D−1). In its README and in the eleven notes that I opened I found no echoing solution with drift.
- 8.3 Bizoń–Chmaj–Schmidt, gr-qc/0608102: an echoing solution with two growing modes in 5-dimensional vacuum. So an even count is known in another model.
- 8.4 Cicortas–Kehle, 2412.09540: naked echoing exteriors. The smooth interior is left open there.
- 8.5 **Number of searches: 29.** Web 8, arXiv 3, GitHub 11 (3 repository, 5 code, 3 issue queries; the last include Physics Commons), Zenodo 4, Hexagon 3 (no results). I found no solution with P = 3.94 and no statement like 1.2. The arXiv and web queries are weak tools for this. **Do not claim novelty without a stronger search.**

## 9. What this means for the open class

- 9.1 The class "rising echoing interiors, C^∞" stays OPEN. No example. The expected solutions are isolated, and rising is an open condition, so nothing excludes one.
- 9.2 The class "rising naked echoing interiors, C^5" is not empty [NUMERICAL, nakedness by one method]. An argument for naked amplitudes that needs drops of K_c therefore fails for C^5 data.
- 9.3 Drift does not help so far. The only oscillating smooth solution with drift is trapped and has drops. The self-similar smooth states rise and are trapped.
- 9.4 *Most useful next tests:* (i) solutions 4 and 5 with higher precision arithmetic, and the constrained problem near them; (ii) a second method for the exterior of HT_25; (iii) a systematic list of smooth solutions with drift.

| statement (my judgment) | probability |
|---|---|
| solution 1.3 exists | 97 % |
| it has trapped spheres outside C | 95 % |
| it has exactly two growing modes | 90 % |
| rising naked echoing interiors of class C^3 exist | 88 % |
| the same for C^5 | 78 % |
| no C^∞ oscillating naked echoing interior has rising K_c | 65 % |

## 10. Not checked

- 10.1 No proof, no interval arithmetic, no second reader.
- 10.2 Solution 1.3 in the RT formulation. Its modes with real part below 0.02.
- 10.3 The search used 8 harmonics. Shapes that need more at the start can be missed. Most long-period runs stop without convergence.
- 10.4 End states near P = 12 to 15 with c = 2e−5 to 4e−5 are not explained. I treat them as points of a nearly flat region of the residual near solution 4.
- 10.5 A planned scan of the minimum of c at fixed periods was not completed.

## 11. Files (`rising/`, about 5 MB; run inside after `. ./env.sh` with `$PY`)

`gen.py` (solver, rate, controls), `ctl.py` (controls), `search.py CLASS n0 n1 nproc` (starts; `st/CLASS.jsonl`, resumable), `summ.py`, `refine.py`, `cluster.py` (3.2; `refine.log`), `linear.py` (3.4), `second.py`, `ver.sh` (4.4, 4.6), `drops.py` (4.5, 7.6), `ext.py` (exterior), `trap.py`, `best4c.py`, `best4d.py` (evolution and its dependence on the data), `nakedrise.py`, `nr2.py`, `best.py`, `best4.py`, `best4b.py`, `ht_ext.py`, `lext.py`, `finite.py`, `trap2.py` (Section 5), `refc.py`, `push.py`, `near4.py`, `trunc.py`, `trunc2.py`, `deep.py` (Section 6). `st/ref_E_28.json`: solution 1.3. `st/rising_C4.npz`: example with e = 4.35. `st/old/`: constrained runs before the correction 6.3 (i).
