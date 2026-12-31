# How the infinite family of echoing solutions is organized (2027-01-01)

> **Correction (2027-01-01).** The value 34 degrees in Section 6.5 is refuted: one step of the grid search jumped over a pole at z = -sqrt(3), and along the refined path the angle reaches 180 degrees. See `COMPLEX_CONES.md`, results 2 and 3.

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, criteria exist for single echoing (discretely self-similar) solutions, but there is no statement on how the infinite family of echoing solutions is organized. A uniform description of the family would allow uniform arguments.

**Result.**
1. **The zero-drift solutions 2, 3, 4, … do not approach a homoclinic orbit. They approach a scaling limit** [NUMERICAL]. The path of the core, divided by the half period H, converges to one fixed curve. Along this curve the core runs slowly through the self-similar solutions with regular center and drift k > 1, from about 4.6 down to 1.4. The theorems on periodic orbits near a homoclinic orbit do not apply: their first hypothesis, a hyperbolic equilibrium, fails (Proposition 1, PROVED HERE).
2. **Hopf bifurcation from a self-similar solution: refuted** numerically for 0.06 ≤ K ≤ 0.74 with frequencies up to 6; the model also has no parameter in which the smooth self-similar solutions form a curve.
3. **There is a formula for the limit of the leading rate.** For the limit operator, the rate tends to 1 + (√3/H)·(longest proper time along paths outside the core curve), for every core curve (Theorem A, PROVED HERE for the limit operator). This number is the mean of 1+√(3(k²−1)) over the slow motion of the core. It is 3.63 with the curve of solution 6 and about 3.75 after extrapolation. The computed rates 2.877, 3.093, 3.213, 3.289, 3.343 lie below it and increase. They do not decide the limit (fits give 3.57 to 3.88).
4. **The same formula, without a fitted number, gives the local growth of the leading mode on C** at nine phases: 5.42, 4.74, 4.13, 3.63, 3.22, 2.96, 2.77, 2.63, 2.51. Measured on solution 6: 5.36, 4.67, 3.96, 3.55, 3.26, 3.03, 2.84, 2.65, 2.34. An isolated leading eigenvalue of an equilibrium would give a constant.
5. **The uniform statement is reduced to one invariant cone** (Section 4). Given invariance, the growth has to be known only up to factors e^{o(H)}, because the available exponent is about 2.6H. Invariance through the passage of the front is still open.
6. **Renormalization theory:** its Schwarz-lemma contraction gives the stable directions, not the unstable one. So it does not supply the missing step. Two of its ideas can be used: compactness plus a limit object, and complex cones on a path in complex time (Section 6).

**Implication:** "a list of cases" can be replaced by "one limit curve plus an error estimate" for all long zero-drift periods, but the error estimate through the front is missing. No growing mode is proved for any exact solution.
**Verdict: good for the structure of the family, bad for the homoclinic hypothesis, neutral for the two conjectures.**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `family_structure/`. [L] LADDER, [MC] MODECOUNT, [CU] CONE_UNIFORM, [CL] CONE_LONG_PERIOD, [CR] CORE_REFLECTION, [IF] INDEX_FORMULA, [CE] CONE_FROM_EQUATION. [CLD] = public repository nmoinvaz/choptuik-large-d (unrefereed, commit 729e811 of 2026-12-31; notes read).

---

## 1. Data

`survey.py`, `table.py`, `table.log`. Solutions 2 to 5 are converged. **Solution 6** is an iterate of the run in `solution_6/` (residual 2.5·10⁻⁷, Newton iteration not finished; its P still moves in the third decimal). **Solution 7** is approximate: its period is an input. Solution 1 has no plateau; its values are from OPEN_PROBLEM.

### 1.1 Zero drift

| solution | P | step of P | κ | P(1−κ) | time per half period with a_C > 0.8; > 0.99 | min core radius ρ_c | max \|k\|; mean \|k\| at the center | Z/H |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.4455 | – | 0.386 | 2.115 | no plateau | – | – | – |
| 2 | 7.69631 | 4.251 | 0.66101 | 2.60894 | 1.41; 0 | 0.1149 | 3.63; 2.13 | 2.011 |
| 3 | 11.32497 | 3.6287 | 0.76768 | 2.63099 | 3.26; 0.40 | 0.0372 | 4.11; 2.08 | 2.061 |
| 4 | 15.01140 | 3.6864 | 0.82450 | 2.63444 | 5.11; 2.35 | 0.0117 | 4.46; 2.05 | 2.074 |
| 5 | 18.68421 | 3.6728 | 0.85903 | 2.63398 | 6.94; 4.16 | 0.00367 | 4.64; 2.03 | 2.080 |
| 6 (iterate) | 22.3522 | 3.668 | 0.88216 | 2.63390 | 8.78; 6.00 | 0.00116 | 4.79; 2.01 | 2.083 |
| 7 (approx.) | 26.006 | input | 0.89872 | 2.63390 | 10.61; 7.82 | 0.00039 | 4.51; 1.99 | 2.081 |

k = dφ_c/dT_c is the central drift, T_c = −log\|u\|. Z = √(3U\|V\|) on the core curve ([MC]).

*Growing rates* (each has the sign of the leading multiplier; shift omitted; coarse part of the spectrum not listed):

| solution | rates |
|---|---|
| 1 | 2.674 |
| 2 | 2.877, 1.761, 1.113 |
| 3 | 3.093, 2.191, 1.679, 1.128, 0.713 |
| 4 | 3.213, 2.442, 2.014, 1.558, 1.204, 0.828, 0.527 |
| 5 | 3.289, 2.610, 2.237, 1.841, 1.532, 1.208, 0.940, 0.68 (from [CL]); lower ones not resolved |
| 6 (iterate) | 3.343, 2.731, 2.398, 2.044, 1.769, 1.481, 1.239, 0.984; lower ones not resolved |
| 7 (approx.) | 3.371, 2.811, 2.514, 2.188, 1.943, 1.679, 1.463, 1.220; lower ones not resolved |

**The organizing pattern.** The following numbers are *equal* for all zero-drift solutions: two plateaus per period (one with θ = 1, one with θ = −1), two zeros of θ on C, two zeros of the central drift, and the shape of the front. Only the length of the plateau changes. From solution 3 on, the increase of H per solution equals the increase of the plateau time to 0.6 %. So the solutions do not differ by visits, zeros, or winding. They differ by the number of half waves between core and C ([MC] Section 6), which no topological count of the background detects (agrees with [IF] 4.1).

### 1.2 Drift

| solution | P | \|drift\|/P | κ | rates | smooth self-similar K_{n−1}, its rates (COUNTING 4.2) |
|---|---|---|---|---|---|
| (2,1) | 3.9405 | 0.514 | 0.550 | 2.564, 0.746 | 0.576: 1.064 |
| (3,1) | 4.5814 | 0.695 | 0.682 | 2.451, 1.054, 0.558 | 0.697: 1.242, 0.669 |
| (4,1) | 5.1534 | 0.782 | 0.758 | 2.372, 1.219, 0.736, 0.429 | 0.766: 1.339, 0.814, 0.495 |
| (5,1) | 5.6521 | 0.832 | 0.806 | 2.315, 1.311, 0.872, 0.562, 0.349 | 0.809: 1.399, 0.907, 0.624, 0.395 |
| (6,1) | 6.087 (6.187) | 0.864 | 0.838 | 2.274, 1.366, 0.963, 0.680, 0.456, 0.295 | 0.840: 1.440, 0.972, 0.715, 0.510, 0.329 |
| (3,2) | 9.2289 | 0.521 | 0.730 | 2.558, 1.473, 1.183, 0.554 | – |

- **The spectrum of (n,1) is the spectrum of K_{n−1} plus one large rate** [NUMERICAL]. The differences of the matched largest rates are 0.32, 0.19, 0.12, 0.09, 0.07. This extends [IF] 3.4, which compared only κ. It explains N(n,1) = (n−1)+1: one mode is added by the reversal.
- (n,1) has one plateau per period, 0 zeros of θ on C, and two zeros of the central drift.

---

## 2. Test of the hypotheses

### 2.1 (a) Hopf bifurcation from the self-similar family: REFUTED in the tested range
1. *There is no parameter in the model.* In D = 4 the solutions that are smooth at C form a discrete set K₀ = 1/3 < K₁ = 0.576 < … (COUNTING 4.1). A local bifurcation needs a curve of solutions. The interiors between the K_n are not smooth at C.
2. *No crossing on the continuous family either.* The spectral function γ(iω;K) has no zero for 17 values 0.06 ≤ K ≤ 0.74 and 0.001 ≤ ω ≤ 6 (`index/imag_axis.log`; numerical, computed for [IF], not repeated). The echo frequencies 2π/P are 1.82, 0.82, 0.55, … for solutions 1, 2, 3 and 1.59 to 1.03 for (n,1). All lie in this range. For K > 0.74 the computation fails, so there the test is OPEN.
3. *Zero drift is excluded for a local reason* [HEURISTIC]. A solution that branches from the state with drift k has a mean drift close to k. For zero drift the state is k = 0, which is flat. Small data disperse, so a state close to flat space is not the state of a collapse.
4. *Where Hopf occurs* (CITED): Hirschmann and Eardley, gr-qc/9511052, in a family of sigma models: "a Hopf-type bifurcation" near κ = 0.0754. There a continuous coupling exists. The complex scalar field is on the unstable side.

### 2.2 (b) Homoclinic or heteroclinic structure: right on C, wrong in the state space
**What fits.** On C alone the solution alternates between the states a = 1, θ = ±1, ζ = ∓1 through the exact transition k² = 1/3 ([L] Theorem A). The defect 1−a decays with rate 2√3+2, grows with rate 2√3−2, and has depth e^{−2H/√3} ([L] 6.3). This is a heteroclinic cycle in the values on C.

**What does not fit.**

> **Proposition 1 [PROVED HERE; uses R1 Theorem 2].** *Let A = 1+3J be the generator of the linearized flow at the plateau state on bounded continuous functions of s = log x ≤ 0. Every number in {λ : \|λ−5/2\| ≤ 3/2, λ ≠ 1} is an eigenvalue, with the eigenfunction e^{αs}, 1+α = 3/(λ−1). These eigenfunctions are smooth at C. The spectrum is the closed disk.*
> *Proof.* J e^{αs} = e^{αs}/(1+α) for Re α ≥ 0. The map α ↦ 1/(1+α) sends Re α ≥ 0 onto the disk \|z−½\| ≤ ½ without 0. For \|z−½\| > ½ the equation (z−J)f = g is z f = g+w, w′ = −w+f, that is, w′ = (1/z−1)w+g/z with Re(1/z) < 1. It has exactly one bounded solution on s ≤ 0, so z is in the resolvent set. ∎

- *Consequences.* All rates have real part ≥ 1. The unstable space is infinite-dimensional, there is no isolated or simple leading eigenvalue, and there is no gap. The plateau state is also not a state with a regular center (θ = 1 for all x > 0, but θ(0) = 0), and there κ = 1, so the gap 1−κ of L5 is zero.
- *The two exponents on C are members of this disk or its continuation and not leading eigenvalues.* The rate 2√3−2 belongs to α = 2√3+2, and −(2√3+2) belongs to α = −(2√3−2), which is unbounded at s → −∞.

**The state itself does not come to rest.** In a homoclinic limit the time near the equilibrium grows, and the state there differs from the equilibrium by exponentially small terms. Here the central drift k at equal *fractions* of the half period is (`table.log`):

| time from arrival of the front in the core, in units of H | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|
| solution 3 | 2.56 | 3.77 | 2.85 | 2.38 | 2.13 | 1.94 | 1.74 | 1.54 |
| 4 | 4.45 | 3.26 | 2.71 | 2.45 | 2.19 | 1.92 | 1.69 | 1.47 |
| 5 | 4.08 | 3.07 | 2.80 | 2.48 | 2.16 | 1.92 | 1.70 | 1.44 |
| 6 (iterate) | 3.65 | 3.06 | 2.88 | 2.46 | 2.16 | 1.92 | 1.70 | 1.43 |

For solutions 5 and 6, k is the same function of (time)/H from 0.5 on, within 1 %; solution 4 agrees within 2 %. **The core moves along the one-parameter family of regular self-similar solutions with k > 1 at a speed of order 1/H.** Each of them tends to the plateau state for x → ∞. This is a slow passage along a family of equilibria that is not normally hyperbolic (each has a continuum of growing rates up to 1+√(3(k²−1)), [L] 7.4.2, FORMAL and NUMERICAL).

*Credit.* For D from 8.5 to 20, [CLD] (`notes/STEP_FIXED_D.md`) states that the core is "a self-similar solution with a slowly changing drift, not one exact solution", that the leaving side has no limit orbit for its solutions 3 to 7, and that a Shilnikov mechanism with three tested frequencies "is not supported". `notes/REVERSAL_CORE.md` states for D = 4, solutions 1 to 4, that the fields near the center follow the self-similar solution of the momentary rate. The collapse under division by H for solutions 3 to 7 at D = 4 (Section 3) was not found there. At D = ∞ that repository has a limit curve of the center for large frequency (`notes/LADDER_LAW.md`: curvature flow in the Minkowski plane, a solution of Halldórsson). It is a related object and predates this report.

### 2.3 Period steps
- *Exact law ΔP = 2π/√3 = 3.6276* (static exponents −1±i√3 of the plateau): REFUTED. The steps 3.6864 and 3.6728 differ by 0.059 and 0.045; the error of P is below 10⁻³. (Already refuted in [L] 6.4.)
- *Asymptotically constant steps:* supported. 3.6864, 3.6728, 3.668.
- *Law from the half-wave count.* If each solution adds two half waves at rate 0, then ΔP = 4/G(c), G(c) = (1/π)[√(c²−s²)+s·arccos(−s/c)], s = 1/log(2+√3), c = Z/H ([MC] 6.6 in the limit) [HEURISTIC]. With the measured c: 3.701, 3.688, 3.682, 3.679 for solutions 3 to 6. A step belongs to two solutions; with c of the earlier one the formula is too large by 0.015, 0.015, 0.014, and with c of the later one by 0.001, 0.009, 0.011. So **one number, c ≈ 2.08, fixes the step, and the step is asymptotically constant if and only if c converges.** The number c itself is not derived (OPEN).

### 2.4 (b) for the family (n,1)
- log(multiplier) is linear in P: rate = 1.741+3.246/P for all five solutions, with errors below 0.0013 [NUMERICAL]. This is the form of a periodic orbit near a homoclinic orbit with leading rate 1.74. The largest rate of K_n for K → 1 extrapolates to 1.65 to 1.78 (three laws in 1−K) [HEURISTIC].
- *Against it:* (i) the base state K_{n−1} changes with n, and there is one solution per n; so this is not a sequence of orbits near one homoclinic orbit. (ii) A long periodic orbit near a homoclinic orbit to an equilibrium with m growing directions has m or m−1 growing multipliers (standard, quoted from memory). Here the number is one *larger* than that of K_{n−1}. (iii) P(1−κ) = 1.77, 1.46, 1.25, 1.10, 0.99 does not settle.
- **Status:** "K_{n−1} plus one reversal" describes the data. A homoclinic theorem for it does not apply.

### 2.5 (c) Period-adding and Farey order: no support
- The Farey sum rule for periods fails: P(3,2) = 9.229 against P(2,1)+P(1,1) = 7.386; P(3,3) = 11.325 against P(2,2)+P(1,1) = 11.142; P(2,2) = 7.696 against 2P(1,1) = 6.891.
- The drift per unit time of (n,1) increases to 1 and is not a rational function of n that I could identify.
- (n,m) are positions in a list and not rotation numbers ([IF] 4.1). Only six drift solutions are known, with m ≤ 2. **REFUTED as an exact rule for periods, otherwise undecided.**

---

## 3. The scaling limit

### 3.1 The core curve
Plateau metric ds² = r²[2(−dT²+dρ²)+dΩ²], r = e^ρ, φ = T, U = T−ρ, V = T+ρ. All plateaus lie in one flat plane, and a half period is the boost (U,V) → (LU,V/L), L = 2+√3 ([MC] Section 3, FORMAL). Core curve in units of H, for one half period:

| | s/H = 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|
| T/H, solution 4 | 0.20 | 0.35 | 0.50 | 0.64 | 0.78 | 0.92 | 1.09 | 1.34 |
| T/H, 5 | 0.21 | 0.36 | 0.50 | 0.65 | 0.79 | 0.92 | 1.08 | 1.34 |
| T/H, 6 | 0.21 | 0.36 | 0.51 | 0.65 | 0.79 | 0.92 | 1.08 | 1.35 |
| ρ/H, 4 | −1.22 | −1.27 | −1.32 | −1.38 | −1.45 | −1.52 | −1.62 | −1.79 |
| ρ/H, 5 | −1.23 | −1.28 | −1.33 | −1.39 | −1.45 | −1.52 | −1.61 | −1.79 |
| ρ/H, 6 | −1.23 | −1.28 | −1.33 | −1.39 | −1.45 | −1.52 | −1.61 | −1.79 |

> **Observation [NUMERICAL].** *The curves for solutions 4 to 7 agree to 0.01. They tend to a fixed curve γ. Z/H lies between 2.05 and 2.13 on 80 % of it, so γ is close to the hyperbola U\|V\| = const, with a deviation of 4 % that does not decrease.*

- Near the two ends (arrival of the front in the core) Z/H is 1.65, 1.76, 1.82, 1.86, 1.89 for solutions 2 to 6. This is an end layer whose share of H decreases.
- Along γ, dT/dρ = −k. The slope of the curve and the measured k agree (2.3 against 2.46 at 0.5; 1.6 against 1.70 at 0.8).

### 3.2 The leading rate for an arbitrary core curve
**Limit operator** ([CU] (2.1) with total reflection): ∂_U y = ¾∫_{V_c(U)}^V y dV′, V_c(U) ≤ V ≤ 0. The perturbation of the mass is xm = Y e^{t}, y = Y_V.

Let γ: (0,∞) → (−∞,0) be continuous, nondecreasing, γ(LU) = γ(U)/L, and V_c(U) = Hγ(U/H). For m ≥ 1 let ℓ_m be the supremum of ∫√(dU dV) = ∫√(dT²−dρ²) over nondecreasing curves V(U) with γ ≤ V ≤ 0 over m consecutive periods. ℓ_{m+n} ≤ ℓ_m+ℓ_n, so ℓ = lim ℓ_m/m exists.

> **Theorem A [PROVED HERE, for the limit operator].** *Let r_H be the spectral radius of the map over one boost on bounded functions, in the normalization of Y. Then (1/H) log r_H → √3 ℓ as H → ∞. So the leading rate tends to* **1+√3 ℓ**, *and ℓ > 0 for every γ.*
>
> *Proof.* 1. *Expansion.* The operator is positive. For the datum 1 the Picard series gives y(U,V) = Σ_n(¾)ⁿ·vol{U > U₁ > … > U_n, V ≥ V₁ ≥ … ≥ V_n, V_i ≥ V_c(U_i)}. The norm of the map over m periods is the supremum of y. y and Y differ by a factor L per period, which is e^{O(1)}.
> 2. *Upper bound.* Scale by H. Divide each period into N intervals ΔU_i, and round the values of the chain at the interval ends to a grid of width δ in V, scaled with the boost. The number of patterns is at most C(N,δ)^m, independent of H. The chains of one pattern in one interval contribute at most Σ_n(¾H²ΔU_i(ΔV_i+2δ))ⁿ/(n!)² ≤ exp(√3 H√(ΔU_i(ΔV_i+2δ))). The sum of √(ΔU_iΔV_i) is at most the value of an increasing curve that lies above γ−ω, where ω → 0 as N → ∞ and Nδ → 0. γ is bounded and bounded away from 0 on a period, so γ−ω ≥ (1+Cω)γ, and rescaling V changes the value only by the factor √(1+Cω). Hence limsup (1/H) log r_H ≤ limsup (1/(mH)) log‖T_H^m‖ ≤ √3ℓ_m/m for every m.
> 3. *Lower bound.* Take a curve over m periods with value above ℓ_m−ε. Multiply V by 1−ε and smooth it, so that it is strictly increasing and stays inside. Cover it by N boxes with corners on the curve. The chains inside the boxes give at least ∏_i Σ_n(¾H²ΔU_iΔV_i)ⁿ/(n!)² ≥ exp(√3HΣ√(ΔU_iΔV_i)−o(H)). To return to a neighborhood of the starting point, hold V fixed while U grows; this moves the boost-invariant product UV back toward γ and costs at most C periods, C independent of m. So T_H^{m+C}1_B ≥ exp(H√3(ℓ_m−2ε)−o(H))1_B for a small interval B, and r_H is at least the (m+C)-th root. Let H → ∞, then m → ∞, ε → 0.
> 4. The curve UV = −ε₀ with ε₀ < min\|Uγ\| gives ℓ ≥ √ε₀·log L > 0. ∎

- *Check with the exact case* γ = −c²/(3U): ℓ = c log L/√3 and the rate is 1+c log L, the limit of the Bessel condition ([CU] Theorem 1, [MC] (4.4)).
- *Meaning.* Plane waves of Y_UV = ¾Y grow by e^{√3τ} along a timelike path of proper time τ. The mode follows the longest path that stays outside the core. If this path is γ itself, dT = k dT_c gives

> **(3.1) leading rate → (1/H)∫[1+√(3(k²−1))] dT_c over one half period.** [consequence of Theorem A if the longest path is γ]

 So the combination of plateau data is not a saddle eigenvalue. It is the *time average of the edge of the continuous spectrum of the momentary core*.
- *Numerical check of Theorem A* (`limitop.py`). With the core curve of solution 6 scaled to H = 11.2, 22.4, 44.7, 89.4, 178.8 the discretized operator has the rates 3.089, 3.309, 3.446, 3.533, 3.578; the limit is 3.630. Control with constant U\|V\|, exponents 4.131, 10.993, 33.753 against the Bessel values 4.127, 10.982, 33.687.

### 3.3 Comparison with the computed solutions

| | 3 | 4 | 5 | 6 (iterate) | extrapolation in 1/H |
|---|---|---|---|---|---|
| 1+√3ℓ from the core curve of this solution (`eikonal.py`) | 3.485 | 3.565 | 3.605 | 3.630 | 3.76 |
| mean (3.1) from the central drift (`kmean.py`) | 4.111 | 4.035 | 3.981 | – | 3.76 |
| 1+(Z/H) log L | 3.714 | 3.732 | 3.740 | 3.743 | 3.75 |
| **measured leading rate** | 3.093 | 3.213 | 3.289 | 3.343 | see below |

- Three ways to read the limit give the same extrapolated number, about 3.75. They use the same backgrounds and are not independent.
- *Extrapolation of the measured rates is not decisive* (`laws.log`). Two-parameter laws fitted to solutions 3 to 5 and tested on solutions 6 and 7: A+B/H (the form for an isolated leading eigenvalue) has the limit 3.59 and errors −0.005 and +0.002; A+B H^{−2/3} has 3.79 and errors +0.003 and +0.017; the Bessel form has 3.86 and errors +0.006 and +0.022. **The first law predicts better.** Theorem A gives corrections of the order H^{−2/3} from the turning point and 1/H from the front and the reflection, with opposite signs. Both sizes are comparable here. So the measured rates agree with a limit in 3.6 to 3.9 and do not confirm 3.75.
- **The local growth on C decides between the two pictures** (`eikonal.py`, `table.py`). d log m/dt at x = 1 for the leading mode, against 1+dS/dt, S(U) = max over the core curve of [√3·(proper time along γ)+√3·(proper time from γ to C)]:

| time since the front, in units of H | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| measured, solution 4 | 4.22 | 4.81 | 3.96 | 3.57 | 3.28 | 3.04 | 2.80 | 2.56 | 2.23 |
| measured, 5 | 4.93 | 4.70 | 3.96 | 3.56 | 3.27 | 3.03 | 2.83 | 2.61 | 2.29 |
| measured, 6 (iterate) | 5.36 | 4.67 | 3.96 | 3.55 | 3.26 | 3.03 | 2.84 | 2.65 | 2.34 |
| **predicted from the curve of 6** | 5.42 | 4.74 | 4.13 | 3.63 | 3.22 | 2.96 | 2.77 | 2.63 | 2.51 |

 No number is fitted. The largest difference is 7 %. The measured growth is a function of (time)/H. For an equilibrium with a simple leading eigenvalue it would be constant on the plateau. **So the homoclinic form is refuted for the mode as well** [NUMERICAL].

---

## 4. What would follow for all long periods

### 4.1 The theorem for homoclinic orbits and its hypotheses
CITED: Homburg and Sandstede, survey "Homoclinic and heteroclinic bifurcations in vector fields" (author preprint opened: Hypotheses 2.1 to 2.4, Sections 3.6, 5.1.2, Theorem 5.4, Section 6.7). Single-round periodic orbits of long period T exist for a unique parameter value μ(T) (their (3.22)). Infinitely many periodic orbits at one parameter value need a saddle-focus with \|Re ν^s\| < ν^u (Theorem 5.4).

| hypothesis | here |
|---|---|
| hyperbolic equilibrium (Hyp. 2.1) | **fails**: Proposition 1; κ = 1 |
| simple leading eigenvalues (Hyp. 2.3) | **fails**: a disk of eigenvalues |
| nondegenerate homoclinic orbit (Hyp. 2.2) | no such orbit (Section 5) |
| infinite dimensions: sectorial generator (Section 6.7) | **fails**: transport equation, essential rate ρ_p → 1 as κ → 1 |
| symmetries | φ → −φ exchanges the two plateaus (allowed); the shift has rate 1−κ → 0, so it becomes neutral in the limit |

So no version of Shilnikov's theorem or of Lin's method that I know applies. The replacement is Theorem A.

### 4.2 The uniform statement
> **Theorem B [PROVED HERE, conditional; input L5].** *Let Z_n be zero-drift echoing solutions with H_n → ∞, let T_n be the half-period map modulo the shift, σ_n = ±1. Assume there are closed cones K_n, bounded functionals f_n ≥ 0 on K_n, elements ψ_n ∈ K_n with f_n(ψ_n) > 0, and numbers g_n with:*
> *(G1) invariance: σ_nT_nK_n ⊂ K_n;*
> *(G2) growth of one element: σ_nT_nψ_n−g_nψ_n ∈ K_n;*
> *(G3) liminf (1/H_n) log g_n > 1.*
> *Then N₁ ≥ 1 for all large n. If the core curves of Z_n converge to γ and ψ_n, g_n can be taken from the limit operator up to factors e^{o(H_n)}, then (G3) holds.*
> *Proof.* f_n((σ_nT_n)^jψ_n) ≥ g_n^jf_n(ψ_n), so the spectral radius of T_n modulo the shift is at least g_n, with rate above 1 for large n. ρ_p < 1, so L5 gives a smooth eigenvector of rate above 1, which is no coordinate mode. For the last sentence, Theorem A with the factor e^{H} from xm = Ye^{t} gives log g_n = (1+√3ℓ)H_n+o(H_n), and ℓ > 0. ∎

**The finite set of facts for all long periods:**
1. *Limit curve.* The core curves, divided by H_n, are bounded and bounded away from C (0 < c₁ ≤ Z/H ≤ c₂). Convergence is not needed for (G3): only the lower bound c₁ is, since ℓ ≥ c₁ log L/√3.
2. *Front.* One front per half period, close to the exact transition of [L].
3. *Core.* At each time the core is close to a regular self-similar solution with drift k(t/H) > 1.
4. *Invariance (G1)* of one cone through plateau, front, and core, with constants independent of n. Candidates: K̂ of [CL], K_q of CENTER_TOOLS. **This is the missing step.**

- *What is gained.* Before, both invariance and growth were listed as estimates with bounded relative errors. Growth now needs only accuracy e^{o(H)}. This is far weaker than the bounded relative error, because the needed exponent is H and the available one is about 3.6H.
- *What is not gained.* Theorem A uses positivity of the limit operator. The exact transition multiplies the mass wave by a factor that changes sign outside a frequency window ([CU] 2.3), so the true operator is not positive. Terms of both signs of size e^{√3ℓH} could cancel. Without (G1) no lower bound of the spectral radius follows.
- *Not covered:* solutions 1 and 2 (no long plateau), all drift solutions, and any echoing solution that is not in a sequence of this type.

---

## 5. The limit objects and the stability statement

There is no homoclinic orbit. There are three different limits of Z_n, each in local convergence:

| frame | limit | regular center | past cone | trapped |
|---|---|---|---|---|
| scaled to C, time fixed from the front | the exact transition k² = 1/3 ([L] 4.1) | no, singular at all times | none of its own | no, 2m/r ≤ ½ |
| scaled to the core, at the fraction σ of the half period | regular self-similar solution with drift k(σ) > 1, plateau state at infinity | yes | none (SS_EXTERIOR 5.1.1) | no sphere seen: 2m/r ≤ 0.548 inside C on solutions 3 to 5 |
| scaled to the core, time fixed from the arrival of the front | a non-repeating solution that starts and ends near members of the previous class; largest drift about 4.6 | expected | none | not computed |

The first is an exact solution. Convergence in the second and third row is [NUMERICAL] and existence of the third is [OPEN].

**Meaning for the stability statement.**
- None of the limits is a collapse with a smooth past cone of its tip. So none is a further case of the stability statement, and none is a counterexample.
- κ_n → 1. Each set in (R1) has a uniform gap 1−κ, so it contains no sequence Z_n with H_n → ∞. **The long solutions leave every compact class of the campaign.** So a compactness argument on states with a regular center and a past cone cannot cover them. It must use the scaled curve γ and Theorem A.
- The limits in the second row have growing modes accumulating at 1+√(3(k²−1)) ([L] 7.4.2). Instability becomes stronger along the family, not weaker. This supports the stability statement for long periods and does not prove it.

---

## 6. Rigorous renormalization theory as a template

### 6.1 What was proved, and by which structure

| work | statement | contraction from | unstable direction from |
|---|---|---|---|
| Lanford 1982 (**not opened**: publisher pages refuse access; as described in math/9903201 and math/0702851) | existence and hyperbolicity of the period-doubling fixed point, computer-assisted | interval estimates in a Banach space of analytic functions | the same estimates: one eigenvalue enclosed outside the circle. Transversality by Eckmann and Wittwer |
| Sullivan (**not opened**; as described in 1005.4828, math/9903201) | a priori bounds; convergence for bounded type | Teichmüller-type metric on hybrid classes, compactness | – |
| McMullen, *Renormalization and 3-Manifolds which Fiber over the Circle* (author PDF opened: introduction, Chapters 5, 6) | "a bi-infinite tower T with bounded combinatorics and definite moduli admits no quasiconformal deformations"; exponential convergence R^n f → F | rigidity of the limit object (tower) plus "deep points" | – |
| Lyubich, Ann. of Math. 149 (1999), math/9903201 (opened: Sections 1, 2, 6) | hyperbolic horseshoe for **real bounded type**, dim E^u = 1 | "the Schwarz Lemma in Banach spaces" on the stable leaf, with a priori bounds | see 6.2 |
| de Faria, de Melo, Pinto, Ann. of Math. 164 (2006), math/0702851 (opened: abstract, introduction) | the same in C^r, r ≥ 2+α, α close to 1 | imported from the analytic case; the splitting is extended to the larger space | imported |
| Avila and Lyubich, 1005.4828 (opened: Section 1) | exponential contraction for **all** real combinatorics, every even degree | Schwarz lemma for the Carathéodory metric plus precompactness ("beau bounds") | not treated there |

*Correction to the task text.* The 1999 paper covers bounded combinatorial type. All types in the quadratic case are in a later paper of Lyubich (cited as [L4] in 1005.4828; not opened).

### 6.2 What gives the one unstable direction
In math/9903201 it does not come from the Schwarz lemma. It has two inputs:
1. *Codimension.* The stable set is a hybrid class, and hybrid classes have codimension one (Theorem 4.11: one critical point, straightening onto the Mandelbrot set). "Fixed points of the renormalization operator are not attracting. Proof. Otherwise the stable manifold would have codimension 0 rather than 1."
2. *No neutral direction.* If the spectrum lies in the closed disk and meets the circle, there are "slow small orbits" (Small Orbits Theorem). Combinatorial rigidity excludes them.

### 6.3 Comparison with the echoing solutions

| renormalization | echoing solutions | status |
|---|---|---|
| R holomorphic on germs | period map on states that are analytic in x | plausible near an analytic solution; not proved here |
| Schwarz lemma ⇒ stable directions contract | L5 and L^p estimates give this already | not needed |
| hybrid class of codimension one, from topology | "states that converge to Z have codimension N", N unknown | **the missing step itself.** A topological invariant that forces N ≥ 1 is not known. Zero counts fail ([IF] 4) |
| rigidity excludes neutral modes | – | OPEN |
| infinite family: precompactness plus towers | Z_n: scaled core curve γ, one flat plane, bi-infinite chain of plateaus related by the boost L | **a real analog** (6.4) |

- **So a Schwarz-lemma contraction cannot replace the growing mode.** Contraction in a holomorphic metric on states needs an invariant set of states. The period map has growing directions, so the only invariant sets are the stable ones.
- The Hilbert metric in CENTER_TOOLS acts on *perturbations* (a linear projective map) and gives a growing mode. That use has no counterpart in the proofs above, except the enclosure of Lanford.

*Analyticity of the echoing solutions.* CITED: Reiterer and Trubowitz, 1203.3766 (opened): "the existence of a real analytic solution, that we interpret as the solution observed by Choptuik", on a neighborhood of the past cone. The space is Fourier-Chebyshev series with geometric decay, that is, functions analytic in a complex strip times an ellipse. The proof is a contraction mapping around an approximate solution. "We do not study perturbations about the Choptuik spacetime". They warn of singularities in the complex domain. For solutions 2, 3, … no analyticity theorem exists.

### 6.4 "Uniform over an infinite family"
What replaced the list of cases there: (i) a priori bounds, so that all renormalizations lie in one compact set; (ii) limits are towers; (iii) towers are rigid; (iv) a contradiction argument on the compact set gives constants uniform over the family.

The analog here:

| there | here | status |
|---|---|---|
| a priori bounds | 0 < c₁ ≤ Z/H ≤ c₂, one front per half period, k(t/H) bounded | NUMERICAL, solutions 3 to 7 |
| tower | the flat plane with core curve γ, invariant under the boost L; exact transitions; regular cores with drift k(σ) | exact pieces known, the whole is FORMAL |
| rigidity of the tower | uniqueness of γ | OPEN. No equation for γ was found |
| conclusion on the compact set | Theorem A | PROVED HERE for the limit operator |

**The limit object is therefore not the homoclinic orbit, but the pair (γ, boost).**

### 6.5 Complex cones on a path in complex time
The positivity argument fails where d = (1+a)θ²−a < 0 (three times this number is the diagonal of the kernel for ∂_xδh). There is a theory of projective contraction for complex cones: Rugh, math/0610354 (opened: introduction): if \|Im A_{ij}Ā_{mn}\| < c ≤ Re A_{ij}Ā_{mn} for all indices, the matrix has a spectral gap; and Dubois, 0811.2930 (opened: introduction). *Idea:* on analytic perturbations the half-period map can be computed along a path in complex time that avoids the zeros of d.

**First test on the exact transition** (`complexpath.py`) [NUMERICAL]. With z = tanh(2q/√3): θ = −(√3z+1)/(√3+z), a = (1+z²)/(3−z²). d has the zeros −4.705, −0.900, −0.105, 2.246, and d ≥ −0.53 on [−1,1].
- **A path from z = −1 to z = 1 exists on which \|arg d\| ≤ 0.19π** (34°). It passes the upper half-plane at \|z\| ≈ 2.2 to 2.6. On the real path arg d reaches π.
- If the path must stay in \|z\| ≤ 1.6, the smallest possible value is 0.99π. For \|z\| ≤ 2.0 it is 0.22π.
- *Reason:* on short paths arg d turns by 2π, or the path crosses the interval between the zeros. The long path uses the poles at z = ±√3.
- *Limits.* (i) The path comes close to Im(2q/√3) = π/2, where the exact transition is singular (r = 0). The background must be analytic that far; this is known for no solution. (ii) d is only the diagonal of the kernel. On the exact plateau the kernel is negative off the diagonal although d > 0 (POSITIVE_SPLIT Proposition 1), so another variable is necessary. (iii) With complex time the rays leave the real x axis, so perturbations must be analytic in x too. (iv) Whether the complex cone can be closed over the half period is OPEN.

---

## 7. Conclusion

**Ranked list.**

| rank | direction | first concrete step | why |
|---|---|---|---|
| 1 | **Uniform long-period argument by scaling** (Theorems A, B) | On solutions 3 to 6, write the half-period map in the plane (U,V) and bound its difference from the limit operator with the exact front factor, in units of e^{√3τ}. The output is a table of "negative part / positive part" as a function of H. If it decreases, (G1) is a perturbation statement for large H | only route here that treats infinitely many solutions at once |
| 2 | **Equation for γ** | Compute the response of the regular self-similar core of drift k to an incoming plateau wave, and derive the law of motion dk/d(t/H). Test: c = 2.08 and k(σ) of Section 2.2 without a fit. The limit curve at D = ∞ in [CLD] is a guide | would give existence of the family, the period step 3.68, and rigidity of the limit object |
| 3 | **Complex cone** (6.5) | Compute numerically how far solution 1 continues analytically in complex time at the zero of θ. If the strip is wide enough, evaluate the full kernel of [CE] or of the variable N on such a path | would remove the obstruction at θ = 0 for single solutions; high risk |
| 4 | (n,1) as K_{n−1} plus one reversal | Compute (7,1), (8,1), and test the match of the spectra and the law 1.74+3.25/P | gives N ≥ 1 for infinitely many solutions from the proved rate of K_{n−1}. All of them are expected to be trapped, so the gain for censorship is small |

**Refuted.**
- Hopf bifurcation from the self-similar family for 0.06 ≤ K ≤ 0.74 (numerical).
- Homoclinic orbit to the plateau state with Shilnikov-type theorems (Proposition 1; the state does not come to rest; growth on C is not constant).
- Period step 2π/√3 as an exact limit law; Farey sums of periods.
- Holomorphic contraction as a source of the growing mode.

---

## 8. Weak points and search record

**Weak points, most serious first.**
1. The scaling limit rests on four converged solutions, one iterate whose Newton iteration is not finished, and one approximate solution. The range of H is 5.7 to 13.
2. Theorem A concerns the limit operator with total reflection and without front phases. The link to the field equations is formal ([MC] Section 3). It underestimates the rates at finite H (3.09 against 3.343 for solution 6).
3. The measured rates alone favor the law A+B/H with limit 3.59. The argument for 3.75 is the agreement of the local growth on C, which has errors up to 7 %.
4. The comparison at 0.1 H and 0.9 H is influenced by the front. The core curve uses the constant 0.12 for the effective core radius from [MC]; its effect vanishes as 1/H.
5. The proof of Theorem A is written briefly: rounding of chains (step 2) and the return path (step 3) should be checked first.
6. The count "m or m−1" in 2.4 is quoted from memory. I did not find the sentence in the survey.
7. Theorem B restates the open step (G1). It does not weaken it.
8. The imaginary-axis test for K > 0.74 is missing.
9. `out/p6.json` was computed from a file of a running job, which that job later removed. It must be repeated with the final state of solution 6.

**Search record** (arXiv texts read as HTML or PDF in a temporary folder and deleted).

| source | opened | used for | comparison |
|---|---|---|---|
| Lechner, Thornburg, Husa, Aichelburg, gr-qc/0112008 | full text, by keyword | "a heteroclinic loop bifurcation … where two fixed points (CSS) collide with a limit cycle (DSS)" at η ≈ 0.17; Δ = −(2/λ)ln(η−η_c)+const, fitted coefficient within about 7 % of 2/λ | there: a coupling parameter, a self-similar state with *one* growing mode, *one* echoing solution. Here: none of the three. So it is not a precedent for this family |
| Aichelburg, Bizoń, Tabor, gr-qc/0512136 | full text, by keyword | the same transition as a homoclinic loop bifurcation, with Shilnikov's conditions λ₁ > 0 > λ₂ > λ₃, λ₁+λ₂ > 0 | hypotheses fail here (Proposition 1) |
| Thornburg and others, gr-qc/0012043 | first page | episodic self-similarity | not used further |
| Hirschmann, Eardley, gr-qc/9511052; Liebling, gr-qc/9805043 | by keyword | Hopf-type bifurcation at κ ≈ 0.075 | coupling parameter; complex field |
| Frolov, gr-qc/9908046 | abstract, first page | "argues" that the Roberts solution breaks to echoing with period √2·π = 4.44 | an argument on perturbations of one solution, no family |
| Bizoń, Chmaj, Schmidt, gr-qc/0608102 | introduction, by keyword | second echoing solution with two growing modes, 5-dimensional vacuum | a discrete symmetry there; no sequence |
| Ecker, Ecker, Grumiller, 2601.14358 | by keyword | "infinite family of DSS solutions" at large D with a free function and free period; a constraint on the period at next order | not the family n = 1, 2, 3, …; I saw no mode count |
| Critical spacetime crystals, 2602.10185 | about half of the text, by an extraction tool | "In practice, only a single such solution exists" | contradicts the higher solutions computed in this project and in [CLD] if meant for all periods; I did not read the context in full |
| [CLD], notes STEP_FIXED_D (most), LADDER_LAW (parts), REVERSAL_CORE, LIMIT_CURVE_SECOND, LIMIT_CURVE_CENTER, CHAIN_FINITE_D, GROWING_MODES_LOW_D (first parts) | yes | slowly drifting core; no Shilnikov pair; limit curve at D = ∞ | **closest prior work**; credited in 2.2. Its rate notes were not read completely, so a formula like (3.1) could be there |
| Homburg, Sandstede survey | parts named in 4.1 | hypotheses | 4.1 |

- *Not opened:* Lanford 1982; Sullivan; Lyubich's later paper on all types; Eckmann and Wittwer; Shilnikov's papers; Glendinning and Sparrow; Gaspard; Lin; Sandstede's original papers; Chow and Deng on semiflows.
- *Channels:* six web queries, five arXiv API queries (three returned nothing), the arXiv texts above, GitHub (one repository). The channels Zenodo and INSPIRE were not used.
- **No novelty is claimed.** Not found in this search: the collapse of the core curve under division by H at D = 4, Theorem A, the average formula (3.1), and the match of the spectra of (n,1) and K_{n−1}.

## 9. Files (`family_structure/`; run there with `sh run.sh`)
`survey.py` (one JSON file per state in `out/`; skips finished states), `table.py` (Sections 1, 2.2, 3.1, 3.3), `laws.py` (steps, fits, drift family), `eikonal.py` (longest path, local growth on C), `limitop.py` (Theorem A, with the Bessel control), `kmean.py` (mean (3.1), largest 2m/r), `complexpath.py` (6.5), and the logs with the same names.
