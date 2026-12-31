# The limit of the sequence of echoing solutions: report on IDEAS_ASTRA.md Section 4 (2026-12-30)

> **Prior-work note (2026-12-30, PRIOR_WORK_4.md G).** The plateau state on the cone (Wyman's solution) and the exponents −1 ± i√3 are already public in the repository nmoinvaz/choptuik-large-d; credit it. The constant 2 log(2+√3) and the limit statement were not found in the searches run.

Model: spherically symmetric Einstein–massless real scalar field, Ric = 2 dφ dφ, 3+1 dimensions unless stated. One author, no second reader. Code and data: `ladder/`.

**Labels.** PROVED = complete argument here. SYMBOLICALLY VERIFIED = exact algebra by script. NUMERICAL = double precision, no enclosure. FORMAL = argument with unproved steps. CITED = taken from a source. UNVERIFIED = not checked.

**Notation.** n = number of the solution. t = −log r_C on the past light cone C. P = period, H = P/2. a = μ/(1−μ) on C, F = dφ/dt on C, Θ = rφ_r on C along the outgoing cones. x = r/r_C. "Plateau state": μ = 1/2, abs(F) = 1. λ₀ = 2+√3. c∗ = 2 log(2+√3) = 2.6339157938.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | The exact solution (4.1) of the claim is correct. Its phase-plane orbit is **not new**: it is the straight line that joins P₁ and P₋₁ at k² = 1/3 in Christodoulou 1994, Theorem 3.1. I did not find the closed metric, nor its role as a limit of echoing solutions. | CITED; SYMBOLICALLY VERIFIED |
| 1.2 | **k² = 1/3 is forced.** For 0 < k < 1 a self-similar solution that connects the two plateau states exists only for k² = 1/3. This gives the missing reason for the value c∗. | PROVED (Section 4) |
| 1.3 | The limit P(1−⟨a⟩) → c∗ holds under three stated hypotheses. | PROVED UNDER HYPOTHESES (Section 5) |
| 1.4 | Solution 4 at D = 4 now converges on two grids: P = 15.0114 ± 0.0003, ⟨a⟩ = 0.824505. The old value 14.99 ± 0.03 is consistent. On a third, finer grid the iteration fails (6.1.1). | NUMERICAL, two grids |
| 1.5 | **Solution 4 has 7 growing modes, all real:** 3.2127, 2.4421, 2.0138, 1.5582, 1.2037, 0.8279, 0.5279. So the count is 1, 3, 5, 7 = 2n−1. Rates below 0.2 are not resolved for n = 4. | NUMERICAL, two grids |
| 1.6 | The cone profile converges to the exact solution without any fitted parameter. Largest error of a in a window of length 3: 0.14, 0.010, 0.0008 for n = 2, 3, 4, and 0.0002 for the candidate n = 5. | NUMERICAL |
| 1.7 | **The derivation of the period step fails.** The steps of P are 3.6287, 3.6865, and about 3.72. They move away from 2π/√3 = 3.6276. The same formula is wrong by 23 % to 140 % in dimensions 5 to 7. | NUMERICAL; data for D > 4 CITED |
| 1.8 | The linearized equation (4.8) is correct. Its solutions are Legendre functions, and the connection matrix is explicit (Section 7). | SYMBOLICALLY VERIFIED |
| 1.9 | **The proposed mechanism for 2n−1 does not work as stated.** A fixed frequency is not preserved from one transition to the next, so one 2×2 transfer matrix cannot describe the modes. | algebra PROVED on the exact solution; NUMERICAL on n = 4 |
| 1.10 | The exact solution exists in every dimension D ≥ 4, with k² = 1/(D−1). | SYMBOLICALLY VERIFIED for D = 4 to 7; orbit for all D |

1.11 **Plain meaning.** The outer part of the higher echoing solutions is now understood: it is a chain of copies of one explicit solution. The inner core is not understood. The core decides the period and the number of growing modes. So the value 2.6339 is explained, but the sequence itself and the count 2n−1 are not.

## 2. Verdicts, line by line

| part of Section 4 | verdict | reason |
|---|---|---|
| (4.1) metric and field | CORRECT | all Ricci equations and the wave equation (`quick_exact.py`, `ladder/dgen.py`) |
| (4.2) μ and a; ends at μ = 1/2; middle μ = 1/4, a = 1/3 | CORRECT | `sym1.py` |
| singular center | CORRECT | r → 0 with μ ≥ 1/4, so the curvature grows like 1/r² |
| dt = (1 − z/√3) dq on an incoming ray | CORRECT | `sym1.py` |
| ∫(1−a)dt = log(2+√3) | CORRECT | `sym1.py` |
| (4.3) limit of P(1−⟨a⟩) | CORRECT AFTER REPAIR | conditional; Section 5 gives the hypotheses. The condition in the text ("convergence and negligible remaining defect") is the right one, but the text gives no reason for k² = 1/3. Section 4 does |
| table in 4.2, row 4 | CORRECT AFTER REPAIR | the difference is +0.000520 with the converged solution. It is a true difference and not an error of the background |
| (4.4) two identities on C | CORRECT | `sym1.py`; tested in Section 6 |
| (4.5) radial equation | CORRECT | `sym1.py`. At k = 1/√3 it is Christodoulou's θ-equation on the line, θ_s = (θ²−1)(θ+√3), after θ → −θ |
| tables in 4.3 | not repeated | replaced by the test with converged solutions (6.2). The conclusion holds |
| plateau metric; exponents −1 ± i√3 | CORRECT | the state is the known Wyman (1981) "other" solution. The exponents are in the literature (3.4) |
| (4.6) Y_TT = Y_ρρ + 3Y | CORRECT | `sym4.py`: e^{aρ+bT} with b² = a²+2a+4. The relation is also in the public repository, for all D (3.4) |
| (4.7) step π/√3 | WRONG as an explanation | the text itself says that the derivation is missing. The data for n ≤ 5 at D = 4 and the published data for D ≥ 5 contradict it (6.4). The limit of the step at D = 4 is not known |
| (4.8), both intermediate identities, gauge invariance of D | CORRECT | `sym3.py`: (4.8) equals −1 times the first linearized constraint |
| (4.9) and its form in z₀ | CORRECT | direct |
| "reconstruction … not checked" | now checked | determinant 2k²(k−2). The reconstruction is possible except at k = 0 and k = 2 |
| no bounded solution at η² = 2 | CORRECT | the integral identity is complete |
| 4.6.1 three-part transfer matrix | WRONG in the stated form | 7.3 |
| 4.6.2 one half-turn per step, two crossings | UNCHECKED, no support | needs (4.7) and 4.6.1. The number √3Δρ is a phase in ρ, and no relation between Δρ and H was given |
| 4.6.3 sign reversal gives a pair | UNCHECKED | no calculation is given |
| symplectic structure, Maslov index | UNCHECKED | the scalar Wronskian is conserved in one transition. This does not give a symplectic structure for the full problem |

## 3. Literature

### 3.1 Identification
**KNOWN FAMILY, THIS ROLE NEW**, more exactly:
- The **orbit** is KNOWN. Christodoulou, Ann. of Math. 140 (1994) 607, Theorem 3.1, pp. 637–638: for k² = 1/3 the curves S₋₁⁺ and U₁⁻ "coincide with the straight line joining P₋₁ and P₁". I use the statement as quoted in `papers/CHRISTODOULOU_1994.md` 2.5. That file was made from the page images. I did not reopen the pages.
- The **closed metric** (4.1) and the constant log(2+√3): NOT FOUND.
- The **role** as limit of echoing solutions: NOT FOUND.

### 3.2 Coordinate map
Christodoulou's system (his (1.1a), (1.1b)), s = log(−r/u):
- α_s = α[(θ+k)² + (1−k²)(1−α)]
- θ_s = kα(kθ−1) + θ[(θ+k)² − (1+k²)]

The map is: k = 1/√3, φ → −φ, homothety ∂_ξ, and
- θ = −(z + 1/√3)/(1 + z/√3), α = 3 + √3 θ.
- z = −1 is P₁ (θ = 1) and z = 1 is P₋₁ (θ = −1).

The line lies in α > 0, where the homothety is spacelike. So the solution has no center line of the self-similar kind and no past light cone of its own. In Brady's variables (gr-qc/9409035, eq. (2.24)) it joins the stationary points y = 1/2, z± = 1/(1 ± √(4π)κ), at 4πκ² = 1/3.

### 3.3 What the sources contain

| source | contains | does not contain |
|---|---|---|
| Christodoulou 1994 | the orbit; at k² = 1/3 also the smooth interior, a flat stiff Friedmann solution | the metric of the line in closed form; any limit statement |
| Brady 1995, gr-qc/9409035 (text read: Sections II, III, IV, Appendices B, C) | both stationary points, and that they are saddles for 4πκ² < 1 | any orbit between them; the value 1/3 |
| Brady–Choptuik–Gundlach–Neilsen, gr-qc/0207096 | the closed interior at 4πκ² = 1/3 | the line |
| Husain–Martinez–Núñez, gr-qc/9402021 | a solution conformal to a static one | not the same: its ratio g_rr/r² is not constant |
| Roberts 1989; Oshiro–Nakamura–Tomimatsu, gr-qc/9402017; Wang–de Oliveira, gr-qc/9608063; Frolov, gr-qc/9806112 | closed solutions of the Roberts class (k = 0) and extensions | k² = 1/3 |
| Oliveira-Neto–Takakura, gr-qc/0307053, gr-qc/0309099; reviews 2101.00266, 2110.11289 | the static solutions, and Wyman's solution with φ linear in time, which is the plateau state | the transition |
| An–Zhang, 1509.07956; Zhang–An, 1509.07954 (abstracts only) | the same type of system with a potential or in higher dimension | UNVERIFIED for the line |

### 3.4 The public repository nmoinvaz/choptuik-large-d
I downloaded the notes at commit 31e1715 (2026-12-29), searched all of them, and deleted them.
- It has the plateau state in every D, the relation (4.6) in every D, and the statement that the deviation from the plateau decays and then grows as r^γ e^{±ΛT} (`notes/EVEN_SPACING.md`, Section 3). **These must be credited.**
- It says that the relation "does not select λ" and that the value of the step is not explained. Section 4 below selects λ.
- It tests and rejects the half-turn explanation of the step, "0 of 13 D" (its Section 2, row (b)). This is the explanation (4.7).
- I found no transition solution, no value log(2+√3), and no k² = 1/3 connection. Words searched: heteroclinic, homoclinic, saddle connection, cosh, 1/√3, 2+√3, k² = 1/3, plateau.

### 3.5 Extent of the search
About 34 distinct queries: 19 web, 7 arXiv, 4 INSPIRE, 1 zbMATH, 1 Zenodo, 2 GitHub. The arXiv and INSPIRE queries often returned nothing, so their weight is small. Exact Solutions of Einstein's Field Equations (Stephani and others) was not checked. **Do not call the metric new without that check.**

## 4. Why k² = 1/3

**Theorem A [PROVED; it is also a consequence of Christodoulou's Theorem 3.1].** Let 0 < k < 1. In the region α > 0 there is an orbit from P₁ = (2/(1−k), 1) to P₋₁ = (2/(1+k), −1) if and only if k² = 1/3. It is the line segment α = 3+√3θ.

Proof. Let ℓ(θ) = 2(1+kθ)/(1−k²), the line through both points, and δ = α − ℓ. The algebra is in `sym1.py` and `sym2.py`.
- 4.1 On δ = 0: δ_s = 2(3k²−1)(1−θ²)/(1−k²)². For k² = 1/3 the line is invariant, and θ_s = (θ²−1)(θ+√3) < 0 on abs(θ) < 1. This gives the orbit. Now let k² ≠ 1/3 and σ = sign(3k²−1).
- 4.2 Both points are saddles, with exponents (k ± √(4−3k²))/(1−k) at P₁ and (−k ± √(4−3k²))/(1+k) at P₋₁. The linear system in (δ, 1−θ) at P₁ has the diagonal entries m = −2(2k+1)/(1+k) < 0 and p = 2(1+2k−k²)/(1−k²) > 0, and off-diagonal entries with product of sign σ. So the positive exponent is larger than m. Hence the unstable branch with θ < 1 has δ/(1−θ) of sign σ.
- 4.3 At P₋₁ the diagonal entries are m = 2(2k−1)/(1−k) for δ and p = −2(k²+2k−1)/(1−k²) for 1+θ. The product of the off-diagonal entries has sign −σ. If σ < 0, the negative exponent is smaller than m. If σ > 0, it lies between m and p, and m − p = 2(3k²+3k−2)/(1−k²) > 0 because k > 1/√3. So it is again smaller than m. Hence the stable branch with θ > −1 has δ/(1+θ) of sign −σ.
- 4.4 In the strip abs(θ) < 1 an orbit crosses δ = 0 only toward the side of sign σ. So the unstable branch of P₁ cannot reach P₋₁ inside the strip.
- 4.5 Exits from the strip. For kθ < 1 the θ-nullcline is α = ν(θ), the α-nullcline is α = A(θ), and ν − A = (θ+k)(θ²−1)/(k(1−k²)(1−kθ)). At θ = 1, θ_s = k(2 − (1−k)α). At θ = −1, θ_s = k(2 − (1+k)α).
  - For θ > 1 the set W₊ = {θ_s > 0} cannot be left: on its boundary α = ν > A, so α_s < 0, which leads into W₊. For kθ ≥ 1, θ_s > 0 everywhere.
  - For θ < −1 the set W₋ = {θ_s < 0} cannot be left: on its boundary α = ν < A, so α_s > 0.
  - σ > 0: the orbit has δ > 0. It cannot exit at θ = 1. At θ = −1 it enters W₋.
  - σ < 0: the orbit has δ < 0. It cannot exit at θ = −1. At θ = 1 it enters W₊.
  - In W₊ and W₋, abs(θ) increases, so the orbit does not come back. The other unstable branch of P₁ starts in W₊. ∎

4.6 For the limit problem: **if** the transition region of the sequence converges to a self-similar solution that joins the two plateau states, **then** it is (4.1). No free number is left. For a formal self-similar connection with any k, the integral of 1−a is log((1+k)/(1−k)). So P(1−⟨a⟩) measures k: tanh(P(1−⟨a⟩)/4) = 0.573173, 0.576863, 0.577437 for n = 2, 3, 4, against 1/√3 = 0.577350.

4.7 **Why self-similar?** In the limit the transition front is long in log r (length of order H) and has a fixed width in q. So a shift along the front should be a symmetry in the limit [FORMAL].

### 4.8 All dimensions
With Ric = N dφ dφ, N = D−2, X = d(log r)/dq, Y = dφ/dq at fixed ξ:
- X′ = 1 − X² − Y² − k² + 2kXY, Y′ = N(k − XY). Plateau states (X, Y) = ±(k, 1).
- The line Y = X/k is invariant if and only if (N+1)k² = 1.
- Solution: k = 1/√(D−1), r = e^{−ξ} cosh(Nkq)^{1/N}, ds² = r²[N²/(N²−1)(−dq²+dξ²) + dΩ²], φ = −kξ + log cosh(Nkq)/(Nk). [SYMBOLICALLY VERIFIED for D = 4 to 7]
- 1/(D−1) is the known value for the stiff Friedmann solution.
- **Independent test [FORMAL prediction, CITED data].** On C the defect 1−F² decays with the rate −2√(D−1)−2 and grows with 2√(D−1)−2 when it is small. At 1−F² = 0.1 the exact profile gives −6.45, −6.82, −7.00, −7.49 at D = 7, 8, 8.5, 10. The repository measured −6.11 (n = 5), −6.46 (n = 6), −6.51 (n = 6), −6.32 (n = 6). At D = 8 and 8.5 the value moves toward the prediction from n = 5 to n = 6. The agreement is 5 to 7 % at D ≤ 8.5 and only 16 % at D = 10. The leaving rate is predicted as 2.85 at D = 7; measured 2.8 to 3.2.

## 5. The limit law

**Theorem B [PROVED UNDER HYPOTHESES].** Let a_n, F_n belong to echoing solutions with φ → −φ after H_n. Assume:
- (H1) H_n → ∞, and there is one transition per half period, at time t_n.
- (H2) a_n(t_n + ·) → a∗ uniformly on compact sets, where a∗ is the cone profile of a self-similar solution (0 < k < 1) that joins the two plateau states.
- (H3) sup_n ∫ abs(1−a_n) dt over {abs(t−t_n) > R} in one half period tends to 0 as R → ∞.

Then k² = 1/3 and P_n(1−⟨a_n⟩) → 2 log(2+√3).

Proof. Theorem A gives a∗. P_n(1−⟨a_n⟩) = 2∫(1−a_n)dt over a half period centered at t_n. (H2) gives convergence on abs(t−t_n) ≤ R, and (H3) removes the rest. ∎

- 5.1 (H3) follows from abs(1−a_n) ≤ Ce^{−c·dist}, where dist is the distance to the nearest transition. The exact rates are 2√3+2 after and 2√3−2 before a transition.
- 5.2 Not proved: existence of any member at D = 4 for n ≥ 2, existence for all n, (H1), (H2), (H3).

## 6. Test against data

### 6.1 Solver
`full.py` is new and shares no code with `third/`. It solves for the whole field at once: Chebyshev elements in arsinh(x/ε), differences of order 8 or 12 in t. C is an interior point of the grid, so smoothness at C is enforced on both sides. It does not use the mass flux relation on C. That relation then holds to 3e−7 or better, which is an independent check.

| n | P, this work | P, other source | P(1−⟨a⟩) | mass flux error |
|---|---|---|---|---|
| 2 | 7.69630852 | 7.69630852 (`SECOND.md`) | 2.60894474 | 4e−9 |
| 3 | 11.3249724 | 11.324972345 (repository) | 2.63099281 | 2e−9 |
| 4 | 15.011528; finer grid 15.011491 | 14.99 ± 0.03 (`THIRD.md`) | 2.634436; 2.634436 | 1e−7; 2e−7 |

Solution 4 needed a continuation method (`hom.py`), because plain Newton iteration stops. 

6.1.1 **A failure to report.** Steps at convergence are 1e−9 for n = 3 and 2e−6 for n = 4 on the two grids above (residual 1e−9). On a third grid (560 × 277 points) the residual fell to 5e−8, but P wandered between 15.0111 and 15.0115, and then the iteration diverged (`s4.log`). I attribute this to poor conditioning in double precision: the linear systems lose more digits with n and with the grid. I did not prove this. So I give P₄ = 15.0114 ± 0.0003. The conclusions in Section 6 need only two digits of the differences. A final result for n ≥ 4 needs higher precision.

**Solution 5 is a candidate only.** Start: the center field extrapolated in n from solutions 2 to 4. The continuation reduced the residual by a factor of about 40 in two runs, and then stopped. P = 18.7317 before the last steps and 18.7316 after them, P(1−⟨a⟩) = 2.63416 to 2.63415. The largest residual is not zero, so all digits for n = 5 are provisional. The guess in `THIRD.md` was P = 18.63. A grid with more points gave no improvement.

### 6.2 Profile on C and in the interior (`cmp.py`)
The clock is set at F = 0. Nothing else is adjusted. Window: abs(t−t₀) < 1.5.

| n | largest error of a | P(1−⟨a⟩) − c∗ | 1 − max a | min a − 1/3 |
|---|---|---|---|---|
| 2 | 1.4e−1 | −0.024971 | 0.086753 | +9.4e−4 |
| 3 | 1.0e−2 | −0.002923 | 0.008452 | +5.2e−4 |
| 4 | 8.2e−4 | +0.000520 | 0.0013015 | −2.2e−4 |
| 5 (candidate) | 2.1e−4 | +0.000242 | 0.000159 | −8.5e−5 |

Interior at the same time, (4.5) started from the value at C:

| r/r_C | n = 4: θ, exact θ | n = 4: μ, exact μ | n = 5: θ, exact θ |
|---|---|---|---|
| 0.7 | 0.76111, 0.76088 | 0.27694, 0.27679 | 0.75808, 0.75804 |
| 0.4 | 0.34531, 0.34468 | 0.27126, 0.27109 | 0.33612, 0.33617 |
| 0.3 | −0.0939, −0.0990 | 0.35247, 0.35233 | −0.1116, −0.1116 |
| 0.2 | −0.7498, −0.7556 | 0.4677, 0.4653 | −0.7580, −0.7629 |
| 0.1 | −1.043, −0.993 | 0.514, 0.499 | −0.984, −0.993 |
| 0.05 | −0.943, −1.000 | 0.206, 0.500 | −1.225, −1.000 |

So the exact solution holds down to the core. The core starts near r/r_C = 0.15 for n = 4 and near 0.07 for n = 5. Inside the core the profile is different.

### 6.3 Rate of convergence
- The error of the profile falls by 14, 12, and 4 per step. The first two factors are near e^{(2√3−2)ΔH} = 14 to 15, the effect of the next transition. The third factor uses the candidate.
- P(1−⟨a⟩) − c∗ changes its sign between n = 3 and n = 4. So one exponential or one power cannot fit it. **I give no rate for it.** A geometric extrapolation from n = 2, 3, 4 gives 2.6351, but n = 5 goes back toward c∗ and contradicts it.
- **Plateau depth.** The decay after a transition and the growth before the next one have rates 2√3+2 and 2√3−2. Their balance gives 1−max a ∝ e^{−2H/√3} [FORMAL], exponent 1.1547. Measured exponents: 1.284, 1.015, 1.13 per step. The mean over n = 2 to 4 is 1.148.

### 6.4 Period step
| step | ΔP | ΔP/(2π/√3) |
|---|---|---|
| 2 → 3 | 3.62866 | 1.0003 |
| 3 → 4 | 3.6865 ± 0.0003 | 1.0162 |
| 4 → 5 (candidate) | 3.720 | 1.026 |

- The agreement at the first step is not repeated. The step grows. There is no sign of convergence to 3.6276.
- In other dimensions the same formula is 2π/√(2N−N²/4), N = D−2. It gives 3.24, 3.14, 3.24 at D = 5, 6, 7. The published steps are 2.63, 1.88, 1.37. From D = 10 on the exponent is real, but the even steps continue. **So the coincidence at D = 4 is not a law.**

### 6.5 Plateau length
Time per half period with a > 0.8: 1.413, 3.256, 5.106, 6.968. The steps are 1.843, 1.851, 1.862. The steps of H are 1.814, 1.843, 1.860. So from n = 3 on all additional time is plateau time, and the length is linear in H. The swing of φ on C grows by the same amount: 1.802, 1.842, 1.860.

## 7. Linearization and the number of growing modes

### 7.1 Connection matrix of the exact transition [SYMBOLICALLY VERIFIED, checked by integration]
For perturbations ∝ e^{κξ}, Y = cosh(y)^{1/2} D, y = 2q/√3:
- Y_yy = [m² + ¼ sech² y] Y, m² = ¾((κ−1)² + 2).
- Solutions: Legendre functions of tanh y with degree −1/2 and order ∓m.
- The solution e^{my} at y → −∞ becomes A e^{my} + B e^{−my} at y → +∞, with
  **A = Γ(1+m)Γ(m)/Γ(m+½)², B = −1/sin(πm).**
- For imaginary m, abs(A)² − abs(B)² = 1. So the transition is not free of reflection for any frequency.
- Exceptional values: κ = 0 and κ = 2 (the reconstruction fails), and integer m (the two exponentials are resonant).

### 7.2 Growing modes of the solutions (`modes.py`)
Eigenvalues of the linearized operator by shift and invert, with φ → −φ after H. The scheme has false eigenvectors that alternate in sign in time. They have a high-frequency fraction near 1, against 4e−4 or less for all modes in the table, and are rejected.

| n | growing modes | number |
|---|---|---|
| 2 | 2.87742, 1.76137, 1.11295 | 3 |
| 3 | 3.09253, 2.19063, 1.67934, 1.12753, 0.71262 | 5 |
| 4 | 3.2127, 2.4421, 2.0138, 1.5582, 1.2037, 0.8279, 0.5279 | **7** above 0.2 |
| 5 (candidate background) | 3.148, 2.471, 2.121, 1.722, 1.432, 1.10, 0.85, 0.55; then 0.42 to 0.44 | at least 8, all real; open below 0.45 |

- 7.2.1 For n = 4 two grids agree to 2e−5. Shifts at 0.4, 1, 2, 3, 4, 5 with 14 eigenvalues each show no other mode above 0.2. **Below 0.2 the n = 4 spectrum is not resolved:** complex pairs with positive real part appear (0.05 ± 0.20i on one grid, 0.07 ± 0.32i on the other), with high-frequency fractions 0.07 and 0.3. They change with the grid and the shift. I treat them as numerical errors, but I did not prove it. For n = 2 and 3 the region down to rate 0 is resolved.
- 7.2.2 The code also gives the time shift 1−⟨a⟩ (0.17551 against 0.17549), the rate 0, and the field shift at ±iπ/H.
- 7.2.3 For n = 3 a new method now confirms the rate 0.71262, which had one method only in `THIRD.md` 2.4.5. No complex pair with positive real part appears.
- 7.2.4 For n = 5 the ninth real rate moves from 0.441 to 0.421 between two grids, and a pair 0.356 ± 0.184i moves to 0.337 ± 0.173i. So a count of 9 is possible, but it is not established.

### 7.3 Why one transfer matrix is not enough
- 7.3.1 [PROVED on the exact solution] Let V be the null coordinate of the plateau that is zero on C, V = T + ρ. On the two sides of the transition, V = (1 ∓ 1/√3)(q − ξ). So V is multiplied by (1+k)/(1−k) = 2+√3, and the outgoing coordinate U is divided by it. The transition acts as a boost between the two plateaus. The factor is the exponential of ∫(1−a)dt.
- 7.3.2 A wave e^{pV + 3U/(4p)} on one plateau therefore becomes a wave with p/(2+√3) on the next one (plus the reflected part). Equation (4.8) is diagonal in κ, but κ is measured along the front, and consecutive fronts have different directions in the plateau. **So the frequency changes at every transition.** The full problem couples p, p/λ₀, p/λ₀², and so on, and the core. It is a functional equation, not a 2×2 problem.
- 7.3.3 [NUMERICAL, `local.py`] On C, a mode with a fixed plateau frequency would have a constant local growth rate. The top mode of solution 4 has the local rate 5.5 after a transition, and it falls to 3.2 through the plateau (mean 3.21). The two lowest modes go from about −4 to 1.45. This last value is the rate 2√3−2 = 1.464 with which the plateau is left.
- 7.3.4 So the ratio test of Section 4.6.4 cannot be done with one pair of coefficients per mode. I did not compare such ratios, because they are not defined.

### 7.4 Can a plateau explain the top rates?
- 7.4.1 A regular self-similar solution with k > 1 has no past cone and tends to the plateau state. Published work on the plateau describes the core as such a solution with slowly changing k (repository, `notes/STEP_FIXED_D.md`).
- 7.4.2 With an infinite plateau around it, its real growth rates accumulate at **1 + √(3(k²−1))** [FORMAL, double root of b² = a²+2a+4 in the moving frame; NUMERICAL to 0.2 %: 2.697, 4.000, 5.899 for k = 1.4, 2, 3]. A longer plateau gives more growing modes. This is a natural reason why the number grows with n.
- 7.4.3 It does not give the numbers. The mean k is 2.05 for n = 4, and with a cutoff at C the largest rate is above 4, not 3.21. The core is not close to one fixed k: its local value runs from 0.1 to 4.5 during the plateau.
- 7.4.4 The top rates are 2.674, 2.877, 3.093, 3.213, and 3.15 (candidate). **No limit is established.** Nothing here predicts it.

### 7.5 Status of the count
| step | status |
|---|---|
| counts 1, 3, 5, 7 at D = 4 | NUMERICAL; for n = 4 only above rate 0.2 |
| more plateau gives more growing modes | FORMAL |
| exactly two more per step | not explained |
| odd starting value 1 | not explained |
| Sturm or Maslov argument | no symplectic form and no monotone crossing known. Complex pairs in higher dimensions (repository) speak against a Sturm argument |

## 8. The cleanest theorem

8.1 **Provable now, without numerical input.** (i) The exact transition solution in every D ≥ 4. (ii) Theorem A: in the self-similar class the connection exists only for k² = 1/3. (iii) The connection matrix of 7.1. (iv) Theorem B, the conditional law P_n(1−⟨a_n⟩) → 2 log(2+√3). Parts (i), (ii), and (iv) are proved here, without a second reader. Part (iii) needs a short written proof from the Legendre connection formulas and the reconstruction outside κ = 0, 2.
- Probability that 8.1 survives a careful referee: 95 %. Novelty is modest, because (ii) is in Christodoulou's theorem.

8.2 **Harder and useful.** For all large n there is an echoing solution with cone profile within ε_n of the chain of exact transitions. Remaining hypotheses: a regular core that matches the plateau, control of the frequency change of 7.3, and a nondegenerate matching condition. The core problem has no small parameter that I can see.
- Probability of a proof with present tools: about 5 %. A computer-assisted proof for n = 2 or 3 alone is much more realistic.

8.3 **The number of growing modes, 2n−1.** No conditional theorem is ready. A proof needs the operator of 7.3.2.
- Probability that 2n−1 is true at D = 4 for all n: about 85 %. Probability of a proof soon: under 3 %.

## 9. Meaning for censorship

- 9.1 **No limit in the usual sense [the statements 9.1 to 9.4 on the sequence are conditional on Section 5].** The sequence does not accumulate at another echoing solution, because P → ∞. In the variables scaled to C, it converges near C to (4.1), outside a core that shrinks relative to r_C.
- 9.2 **The limit (4.1) is not a solution from regular data.** Its center is singular at all times. The singular set r = 0 has a past null part, from which outgoing rays start, and a future null part, where incoming rays end. So it is "naked" only in the trivial sense that a singular boundary exists in the past. It has no past light cone of an isolated singular point.
- 9.3 It is analytic for r > 0. μ is at most 1/2, so there is no trapped sphere.
- 9.4 **Its own instability.** The plateau has waves e^{aρ+bT} with b² = a²+2a+4. With a = −1+iκ, b = √(3−κ²). So it has a continuum of growing perturbations for abs(κ) < √3, and not a finite number.
- 9.5 The members are naked for n = 1, 2, 3 (`SECOND.md`, `THIRD.md`). For n = 4 I did not compute the exterior.
- 9.6 The number of growing modes increases along the sequence. So higher members need more tuned parameters and are less relevant for generic data. **This supports censorship for generic data and proves nothing.** There is no sign of a stable naked solution in the sequence.

## 10. Not checked

- 10.1 No interval arithmetic and no second reader. The proof of Theorem A was written and checked by one author only; its algebra is checked by script.
- 10.2 Solution 5 with a converged residual, and all its digits. The spectrum of solution 4 below 0.2.
- 10.3 Exterior of solution 4. Modes in the class φ → +φ after H.
- 10.4 Christodoulou's pages directly, An–Zhang in full, and the book of Stephani and others.
- 10.5 The numbers of the repository.
- 10.6 The entry points for (H1) to (H3) of Theorem B.

## 11. Files (`ladder/`; run inside the folder with `../.venv/bin/python`)

- 11.1 Algebra: `sym1.py` (solution, cone, line), `sym2.py` (Theorem A), `sym3.py` (linearization), `sym4.py` (plateau, connection matrix), `dgen.py` (all dimensions).
- 11.2 Solver: `full.py`, `blk.py` (linear algebra), `start.py`, `ref.py`, `hom.py` and `ref5.py` (continuation), `h5.py` and `seed5.py` (solution 5; `seed5.py` failed). `t1.py` and `t2.py` are self-checks.
- 11.3 Analysis: `cmp.py`, `plat.py`, `modes.py`, `local.py`, `core.py`, `cav.py`, `center.py`, `look.py`.
- 11.4 Solutions: `s2r.npz`, `s3.npz`, `s4r.npz`, `s4a.npz`; candidates for n = 5: `s5t.npz`, `s5d.npz`, `s5e.npz`. Logs: `m*.log`, `s*.log`.

