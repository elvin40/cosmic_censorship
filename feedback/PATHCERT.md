# Computer-assisted check of the path sφ_c for one central field (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Code and outputs: `pathcert/`.
Labels: PROVED (argument here or in the cited file), CERTIFIED (inequalities checked with controlled rounding, given the lemmas of Section 3), NUMERICAL ONLY (floating point), DESIGNED (not run).

## 1. Results

1.1 **Notation.** U = −log(−u), u = proper time at the center. V = label of an ingoing ray = value of U when it reaches the center. l = V − U. C = past cone of the singular point = the limit l → ∞. R = r/abs(u), R_C = its value on C. Q = ∂_l R at fixed U. ν = −∂_u r. a = μ/(1−μ), μ = 2m/r. K = aν/R. G = ν + RK. h = ∂_r(rφ), θ = h − φ. D₋ = ∂_l − ∂_U = derivative along an ingoing ray, away from the center. ⟨a⟩ = mean of a on C over one period in −log r. H = half period.

1.2 **The central field (exact definition).** ω = 119513/65536, period P = 2π/ω = 3.44544, φ_c(U) = 10⁻⁴ Σ [A_k cos(kωU) + B_k sin(kωU)], with

| k | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| A_k | −4276 | 1305 | −515 | 200 | −74 |
| B_k | −17882 | 2147 | −417 | 68 | 2 |

It alternates (odd k only). sup abs(φ_c) ≤ M₀ = 2.18317 and sup abs(φ_c′) ≤ 3.35938. Its largest distance to the tuned threshold central field, with time rescaled to the same period, is 0.0043 (NUMERICAL ONLY).

1.3 **Theorem (i).** *For every real s in [0.4375, 1], the interior with central field sφ_c exists up to C, with R_C ≤ 1.577 and ⟨a⟩ ≤ 0.829. So η = 0.171.* **CERTIFIED on the whole interval**, given PATH.md 2.1 and 3.1 to 3.3 and the two lemmas of Section 3.
- 0.4375·M₀ ≤ 0.9552 < 1. So PATH.md 3.4 covers 0 < s ≤ 0.4375, with ⟨a⟩ ≤ s²M₀² ≤ 0.913.
- **Together: for every s in (0,1] the interior exists up to C, R_C is finite, and ⟨a_s⟩ < 1.** This is assumption (G) of PATH.md 5.2 for this φ_c. So (A1) of ECHOING2.md 2.1 holds on the path (PATH.md 4.1 to 4.3).

1.4 **Statement (ii)** (the determinant criterion of BARRIER.md 1.6, one simple growing rate for every s): **not certified, not piloted.** Design and obstacles: Section 6.

1.5 **Plain meaning.** For one explicit central field, close to the threshold one, no multiple between 0 and 1 makes the past cone go to infinite radius or makes ⟨a⟩ reach 1. The statement about growing directions is still numerical for strong fields.

## 2. Method

2.1 **Equations** (from PATH.md 2.1): R_l = Q, ν_l = KQ, (R²K)_l = Gθ²Q, (Rφ)_l = hQ, D₋h = −Kθ, D₋Q = (K−1)Q. At l = 0: h = φ = sφ_c, ν = Q = ½, R = K = 0. All right sides are polynomial. So the residual of a polynomial approximation can be computed exactly.

2.2 **Periodicity.** φ and h change sign after H, and R, ν, K, Q do not change. The infinite time range becomes one half period in U.

2.3 **Approximate solution** (`solve.py`, floating point, no rigor needed). Panels of length ¼ in l. On each panel: a trigonometric polynomial in U (harmonics up to 49 or 57) times Chebyshev polynomials in l (degree 18 or 20) and in s (degree 8). So one run covers an interval of s, not one value.

2.4 **Residuals** (`cert.py`). The coefficients are integers times 2⁻⁸⁰. Products are exact (python-flint, integer polynomials). Truncated terms and rounding go to tracked error bounds, for the function and for its derivative in l. The supremum of a residual is bounded by the sum of absolute values of its coefficients. Q is the exact derivative of R. h, φ, ν, K, R are continuous from panel to panel, exactly. The jump of Q is bounded and used.

2.5 **Error propagation** (`errprop.py`): Lemma 1 on cells of size 1/64 in U and l.

2.6 **Tail** (`cert.py`, function tail, ball arithmetic): Lemma 2 at l = l₀ on 1500 cells of the half period.

2.7 **A posteriori against a priori.** A pure interval march in l would need a very small step, because the bounds grow by up to about 10⁸ from l = 0 to l = 8.5 (Section 5). With residuals near 10⁻¹¹ this growth is acceptable. The degree-8 polynomial in s removes the factor from the s-width. With small s-boxes and no polynomial, about 10⁸ to 10⁹ boxes would be necessary near s = 1.

## 3. The two lemmas

3.1 **Lemma 1 (error bound on l ≤ l₀) [PROVED].** A tilde marks the approximation. Residuals: ε_Q = D₋Q̃ − (K̃−1)Q̃, ε_h = D₋h̃ + K̃θ̃, ε_φ = R̃φ̃_l − Q̃θ̃, ε_ν = ν̃_l − K̃Q̃, ε_K = (R̃²K̃)_l − G̃θ̃²Q̃. Let e_h = abs(h−h̃), e_φ = abs(φ−φ̃), e_θ = e_h + e_φ, e_K = abs(K−K̃), q = log(Q/Q̃), Γ = log(G/G̃), q̄ = max of abs(q) over the cone up to l. Then:
- 3.1.1 *Ray, h.* D₋(h−h̃) + K(h−h̃) = K(φ−φ̃) − θ̃(K−K̃) − ε_h. This is exact. K ≥ 0. So abs(h−h̃) grows at most at the rate Ke_φ + abs(θ̃)e_K + abs(ε_h), and K also damps it.
- 3.1.2 *Ray, q.* D₋q = K − K̃ − ε_Q/Q̃.
- 3.1.3 *Cone, φ.* R(φ−φ̃) = ∫(h−h̃)Q + ∫(h̃−φ̃(l))(Q−Q̃) − ∫ε_φ. This uses R̃ = ∫Q̃. So e_φ ≤ e^{2q̄}R̃⁻¹∫[Q̃e_h + abs(h̃−φ̃(l))Q̃(e^{abs(q)}−1) + abs(ε_φ)].
- 3.1.4 *Cone, G.* (log G)_l = θ²Q/R, and G̃_l = G̃θ̃²Q̃/R̃ + ε_ν + ε_K/R̃. So abs(Γ) ≤ ∫(Q̃/R̃)[e^{2q̄}δ₂ + θ̃²(e^{2q̄}−1)] + ∫abs(ε_ν + ε_K/R̃)/G̃, with δ₂ = e_θ(2abs(θ̃) + min(e_θ, D_s l + abs(θ̃))) ≥ abs(θ² − θ̃²).
- 3.1.5 *Cone, K.* e_K ≤ e^{2q̄}R̃⁻²∫{G̃Q̃[e^{abs(Γ)+abs(q)}δ₂ + θ̃²(e^{abs(Γ)+abs(q)}−1)] + abs(ε_K)} + (e^{2q̄}−1)K̃.
- 3.1.6 *Center.* D_s = s·sup abs(φ_c′). abs(θ) ≤ D_s l, because h and φ lie between the minimum and the maximum of sφ_c on [U,V] (PATH.md 3.1). θ̃, K̃, and ε_K vanish at l = 0, so they are at most l times the bound of their l-derivative. All quotients are then bounded.
- 3.1.7 *Closing.* On one l-cell, assume bounds ĥ, q̂ that are strictly larger than the values at the start of the cell. If 3.1.1 to 3.1.5 give back smaller bounds, then by continuity the errors never reach ĥ, q̂. In this cell r stays bounded, so the solution exists there (PATH.md 3.3). Induction over the cells gives existence and the bounds for l ≤ l₀. ∎

3.2 **Lemma 2 (tail) [PROVED].** Let the solution exist for l ≤ l₀. A subscript 0 marks values on l = l₀, which are functions of U. Put β = ν₀/R₀, S = Q₀/R₀, and for a continuous, piecewise C¹, H-periodic function q(U) > 0:
 T = (sM₀(1+q) + abs(φ₀))², J = (1+a₀)(e^{Tq}−1)/T − q.
If
 (3.1) **q′ < β(1 − e^{J−q}) − S for all U,**
then the solution exists for all l, R < R₀e^q for all l ≥ l₀, so R_C ≤ max R₀e^q, and
 (3.2) ⟨a⟩ ≤ (1/H)∫₀^H [(1+a₀)e^{Tq} − 1] β e^J dU.
Proof.
- 3.2.1 On an outgoing cone with σ = log R − log R₀ in [0,q]: φ_σ = h − φ and abs(h) ≤ sM₀ give abs(φ) ≤ abs(φ₀) + qsM₀. So θ² ≤ T. From a_σ = (1+a)(θ²−a) and a ≥ 0: 1 + a ≤ (1+a₀)e^{Tσ}. From (log ν)_σ = a: ν ≤ ν₀e^J for σ ≤ q.
- 3.2.2 On the line l = l₀, R₀′ = R₀ − ν₀ + Q₀, because D₋R = ν − R. So B = R₀e^q satisfies B′/B = q′ + 1 − β + S.
- 3.2.3 Take a ray V and follow it with increasing U. Then R′ = R − ν. Suppose R ≥ B at some point with l ≥ l₀. At l = l₀, R = R₀ < B. So there is a last point U₂ with R = B, and after it R < B. So (R−B)′ ≤ 0 there. But 3.2.1 applies on the cone U₂ and gives (R−ν)/B ≥ 1 − βe^{J−q} > B′/B by (3.1). This is a contradiction.
- 3.2.4 So r is bounded on compact sets of l, and PATH.md 3.3 gives existence for all l. R_C ≤ R₀e^q.
- 3.2.5 On C, −d log r = (ν/R)dU, and R_C is periodic, so ⟨a⟩ = H⁻¹∫aν/R dU. Insert 3.2.1 with σ ≤ q and R_C ≥ R₀. ∎
- **There is no gap in the tail for sM ≥ 1.** The reason: only the short remaining distance q in log R is estimated with the crude bound of θ. For small q, (3.1) is q′ < β(1−a₀)q − S. A solution exists when the mean of βa₀ is below 1 and l₀ is large, because S decreases like e^{−(1−⟨a⟩)l₀}. So for every interior with ⟨a⟩ < 1 the check succeeds at some finite l₀.
- The function q is found in floating point. Only (3.1) and (3.2) are checked, in ball arithmetic.

3.3 **Cover in s.** The bounds hold for a whole interval of s, because s is a polynomial variable. No Lipschitz constant in s from PATH.md 4.2.1 is needed. Each box in s is divided into 4 sub-intervals for the cell bounds.

## 4. Certified numbers

4.1 Eleven boxes, 44 sub-intervals, no gap (`summary.py` compares the dyadic endpoints exactly).

R_C and ⟨a⟩ are rounded to the last digit shown; the exact values are in the json files.

| s | l₀ | largest residual | bound for h−h̃ | bound for log(Q/Q̃) | R_C ≤ | ⟨a⟩ ≤ |
|---|---|---|---|---|---|---|
| 0.4375–0.5 | 6.5 | 5.7e−12 | 4.7e−9 | 1.4e−8 | 0.6120 | 0.328 |
| 0.5–0.5625 | 6.5 | 6.9e−12 | 1.9e−8 | 5.7e−8 | 0.6571 | 0.416 |
| 0.5625–0.625 | 6.5 | 7.7e−12 | 8.8e−8 | 2.7e−7 | 0.7173 | 0.527 |
| 0.625–0.6875 | 7.5 | 9.1e−12 | 8.9e−7 | 3.8e−6 | 0.7918 | 0.546 |
| 0.6875–0.75 | 7.5 | 1.1e−11 | 5.3e−6 | 2.2e−5 | 0.8927 | 0.657 |
| 0.75–0.8125 | 8 | 1.4e−11 | 5.4e−5 | 2.0e−4 | 1.0158 | 0.683 |
| 0.8125–0.875 | 8 | 1.3e−11 | 7.8e−5 | 2.9e−4 | 1.1765 | 0.829 |
| 0.875–0.90625 | 8.5 | 1.4e−11 | 1.8e−4 | 6.5e−4 | 1.2512 | 0.626 |
| 0.90625–0.9375 | 8.5 | 1.4e−11 | 3.6e−4 | 1.3e−3 | 1.3493 | 0.658 |
| 0.9375–0.96875 | 8.5 | 1.5e−11 | 7.7e−4 | 2.7e−3 | 1.4575 | 0.696 |
| 0.96875–1 | 8.5 | 1.5e−11 | 1.7e−3 | 5.9e−3 | 1.5769 | 0.747 |

- 4.1.1 The bounds of ⟨a⟩ are not sharp (the computed ⟨a⟩ is at most about 0.40). A larger l₀ improves them where the error bound allows it.
- 4.1.2 In the first run the box 0.8125–0.875 was refused: (3.1) failed on one or more cells. The barrier q had been built with too small a reserve. After a change of this reserve all boxes passed, from the same stored residuals and cell bounds. The first results are in `pathcert/out/run1/`.

4.2 **Where rounding is controlled, and how.**
- Residuals: exact integers; sums of absolute values in double precision with inflation factors.
- Values on cells: double precision plus 10⁻¹² times the coefficient norm (an a-priori rounding bound, about 10 times larger than my estimate of the worst case), plus derivative bounds for the cell.
- Lemma 1 recursion: double precision on nonnegative numbers, each step multiplied by 1 + 10⁻¹⁰. It assumes that exp and expm1 of numpy are accurate to a few units in the last place. This is not ball arithmetic.
- Lemma 2: ball arithmetic (Arb).

## 5. Margins and tests

5.1 **Growth of the error bound** (NUMERICAL ONLY). Ratio of the bound of log(Q/Q̃) at l = 8 to equal small errors in all equations: about 10⁶ at s = 0.7 and 2·10⁸ at s = 1. The true growth is of order 1 to 10. The loss comes from absolute values. The error must stay below about 0.05. So the residuals must be near 10⁻¹¹ at s = 1.

5.2 **Smallest l₀ at which (3.1) can be satisfied** (NUMERICAL ONLY, steps of ½): 5 for s ≤ 0.625, 6.5 at 0.75, 7 at 0.8125, 7.5 at 0.875, 8 for 0.9375 ≤ s ≤ 1. The certificate uses 6.5 to 8.5.

5.3 **Certified reserve in (3.1),** divided by S: 2·10⁻⁴ to 0.07. It is small by choice: among six barriers the code keeps the one with the smallest bound of ⟨a⟩. With another choice the reserve is 0.09 to 0.27 on all boxes.

5.4 **Negative controls** (`neg.log`, one narrow s-interval at s = 0.711).

| change | result |
|---|---|
| none | passes |
| h changed by 10⁻³·(l−a)·sin 3ωU in one panel that starts at l = a (at most 2.5·10⁻⁴) | refused: (3.1) fails |
| K changed by 0.1 % in one panel | refused: Lemma 1 does not close |
| h and φ multiplied by 1.001 (another central field) | refused: Lemma 1 does not close |
| tail started at l₀ = 5 | refused: no barrier found |
| K at l₀ doubled | refused: no barrier found |
| barrier built with 0.9 S | refused by the ball arithmetic check |
| M₀ doubled (a weaker, true hypothesis) | passes with a larger bound of ⟨a⟩, as expected |

- The first version of the second control changed nothing, because the continuity step removes a change that is constant in l. I corrected the control.

5.5 **Second library** (mpmath intervals).
- Residuals of all five equations at 4 random points, s-box 0.9375–1, l in [0.75,1]: they agree with the integer polynomials within the tracked error, 20 of 20 (`iv.log`).
- (3.1) and (3.2) on all 1500 cells for the two sub-intervals that end at s = 0.75 and s = 1: they hold, with the same ⟨a⟩ to 2·10⁻⁴ (`tail2.log`).

5.6 **Second code.** The second-order march of `echoing/per.py` converges to the polynomials at order 2 at l = 6 for s = 0.45, 0.7, 1. At 1920 nodes the difference in (R, h, a) is at most 3·10⁻⁶ (`cross.log`).

5.7 **Test of Lemma 1.** The difference of two computed solutions for s and s + d is below the bound of Lemma 1 at every tested l, for s = 0.45, 0.7, 0.85, 1 (`cross.log`).

5.8 **Cost.** Full cover: about 1610 CPU-seconds. The wall time was 10 and 23 minutes in two runs with 8 processes. No remaining run is needed for (i). Every box writes its own file, and certified boxes are skipped.

## 6. Statement (ii): design, cost, obstacles

6.1 **What must change in the statement.** The criterion with one half period gives no information for s ≤ 0.7 (BARRIER.md 4.1). From `barrier/crit.log`, the bound G_m (m = number of half periods in the singular-value bound) with m = 4 and weight e^{0.6ξ} is below the top rate for s ≥ 0.6 (0.874 against 1.056). At s = 0.4 it is above it (0.511 against 0.454). So near s = 0.44 more half periods or another weight are needed. NUMERICAL ONLY.

6.2 **Steps [DESIGNED].**
- 6.2.1 Lemma 1 gives the background for l ≤ l₀. For the linear flow, h_ξ and its ξ-derivative are also needed up to C, with constants (PATH.md 4.2.1 has none). This is missing.
- 6.2.2 Linearize the system of 2.1 and use the same polynomial method for a finite set of initial functions.
- 6.2.3 Bound the rest of the space: the part near C, with rate ½(1+a), and high frequencies. The constant C_E of BARRIER.md 1.4 bounds only the test field. The metric response needs an explicit compactness bound. This is missing.
- 6.2.4 Check s₁s₂ of 𝒫^m and the sign of D for each box in s.

6.3 **Cost.** No pilot was made, so this is a guess: 100 to 200 initial functions × 4 to 8 half periods, each about as expensive as one background box, gives about 5 to 20 CPU-hours for one box in s. With 20 to 50 boxes: 100 to 1000 CPU-hours. On a desktop computer this is days. Checkpoints: one file per (box, initial function, half period). I do not recommend a launch before 6.2.1 and 6.2.3 are proved with constants and one box is measured.

6.4 A cheaper alternative: certify "no multiplier on the circle of radius e^{c(s)H}" and use the weak theorem for the count (REVIEW_THREE.md 2.1). It needs the same two missing items.

## 7. The endpoint s = 1

7.1 At s = 1 the certified interior is near the threshold solution but it is not the threshold solution. I expect it to be rough at C. No smoothness at C is claimed. For (i) nothing special happens at s = 1, so the certificate does not stop before it.

7.2 What is lost: the certified path ends at a nearby rough interior. So it does not connect to the mode that the other groups certify.

7.3 **Repair [DESIGNED].** Lemma 1 accepts an error in the central field. Near s = 1 an error of 10⁻¹¹ gives a bound of log(Q/Q̃) near 10⁻³ at l = 8 (`cross.log`). So take a published enclosure of the threshold central field and its period, with error at most about 10⁻¹¹. Replace φ_c by a trigonometric polynomial with about 40 to 50 harmonics inside this enclosure. Then the same run would certify (i) for sφ*, 0 < s ≤ 1, with φ* the exact threshold central field. The missing input is such an enclosure in our variables. The 9-harmonic field here is not close enough: 0.0043 is far outside what Lemma 1 allows.

## 8. Value, given the work of the other groups

8.1 They certify one solution (the threshold) and its modes (papers/ZENODO_THRESHOLD.md). Nothing here repeats that. Nothing here adds to the count of growing modes of the threshold solution.

8.2 What (i) adds: an explicit one-parameter family of alternating echoing interiors up to the past cone, from weak field to threshold strength, with a certified finite cone and ⟨a⟩ < 1. PATH.md 1.6 stops at sM = 1. The tail lemma is an analytic statement and works for any central field for which the check at a finite l₀ succeeds.

8.3 What (i) does not add: growing directions for strong fields, and naked exteriors for strong fields. By Cicortas–Kehle (arXiv:2412.09540) and REVIEW_THREE.md Section 4, naked exteriors exist for small s only. The bound on small s is not explicit.

8.4 What (ii) would add: the weak-field growing mode and the threshold mode are the same branch. This explains a known mode. It does not give a new instability theorem for the threshold solution.

8.5 **My judgment.** (i) alone is a supporting lemma, not a paper. It closes the existence part (G) for one path. (ii) is worth its cost only if the goal is the statement "every interior of an explicit strong-field family is unstable". For the threshold solution alone it is not needed.
- I made no new literature search for a certified family of this type.

## 9. Not checked

- 9.1 No second reader for Lemmas 1 and 2 or for the code. Read first: 3.1.3 to 3.1.5, 3.2.3, `errprop.py`.
- 9.2 The theorem depends on PATH.md 2.1 and 3.1 to 3.3 (equations, maximum principle, mass bound, local existence, and continuation). They have one author. I read the short proofs and used them. I did not rederive 3.3 in full.
- 9.3 The recursion of Lemma 1 was not repeated in a second interval library.
- 9.4 The a-priori rounding constant 10⁻¹² for the evaluation on cells is an estimate from the lengths of the sums, not a formal proof. In a test against 200-bit ball arithmetic at 24 points the largest error was 5.8·10⁻¹⁶ (`rounding.log`).
- 9.5 The code was changed three times during the work (more harmonics, damping in 3.1.1, choice of the barrier). The final results come from one complete run from zero with the final files (code hash b4f0c1b6ddce0435). They are identical to the results from the earlier stored data.
- 9.6 The intermediate files (185 MB) are deleted. `tail2` needs them.

## 10. Files (`pathcert/`, own `.venv`)

solve.py (approximate solution, definition of φ_c), cert.py (residuals, cells, tail; arguments: center and half width of the s-box, l₀, sub-intervals), errprop.py (Lemma 1), cover.sh (full cover; delete the json files in out/ to repeat), summary.py (table 4.1 and gap check), controls.py (iv, tail2, bound, march, neg), rounding.py (9.4), pilot1.py (5.1), pilot2.py (first version of the tail pilot, with a weaker inequality than 3.2). Logs have the same names. out/ has one json per box; out/run1/ has the first run.
