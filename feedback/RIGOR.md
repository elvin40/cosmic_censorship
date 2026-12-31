# Which echoing solutions can be proved with a computer on a desktop computer (2026-12-30)

> **Update, same day: Section 10 replaces the estimates of 1.8 and 7.1.** **Section 11: the full run for solution 2 is complete and the argument closes. One growing mode of solution 1 is also enclosed.** Nothing here has had an independent review.

Model: spherically symmetric Einstein–massless real scalar field, 4 dimensions, Ric = 2 dφ dφ. One author, no second reader. Code and data: `rigor/`.

**Labels.** PROVED = a short complete argument here, or a cited theorem. RIGOROUS = exact integer or ball arithmetic, or a hand bound; correct if the program is correct. NUMERICAL = floating point without error control. ESTIMATE = my extrapolation.

**Notation.** RT = Reiterer–Trubowitz, arXiv:1203.3766, Comm. Math. Phys. 368 (2019) 143. K = half period, P = 2K. μ_RT = the constant of RT: null coordinates scale by e^(−2πμ_RT) in a half period. a = μ/(1−μ) on the past light cone C, ⟨a⟩ = its mean over t = −log r, e = ⟨a⟩/(1−⟨a⟩).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | RT already give ⟨a⟩ for solution 1. The identity is ⟨a⟩ = 1 − 2πμ_RT/K. So ⟨a⟩ = 0.38614472517241371827888451388… and e = 0.62904847609376706100615798724…, with errors below 1e−78. | PROVED, given RT (Section 3) |
| 1.2 | The existence and the mode count of solution 1 are not new targets. At least three later claims of both exist, not refereed. | literature |
| 1.3 | For solutions 2 and 3 in 4 dimensions I found no existence proof and no proved mode count. | literature search, not a proof of absence |
| 1.4 | Solution 2 is confirmed by a second, independent solver. P = 7.6963085225141584, ⟨a⟩ = 0.66101349289491458. | NUMERICAL |
| 1.5 | An explicit finite set of numbers solves the RT equations for solution 2 up to a defect below 5.6e−21 in a weighted norm. | RIGOROUS |
| 1.6 | With 1.5, the existence of a zero of the RT system near solution 2 follows from **one** linear bound: the inverse of the linearized operator has norm at most 8.90e6. The computed value is 1.52e5. | implication RIGOROUS; the value 1.52e5 NUMERICAL |
| 1.7 | A test of the missing bound succeeds on all 113 sampled columns of the infinite matrix. It needs a dense matrix of size 13932 only. | NUMERICAL |
| 1.8 | Existence of solution 2 is therefore feasible on a desktop computer, in days of computation, not months. | ESTIMATE (Section 7) |
| 1.9 | Solution 3 did not converge in this formulation. | NUMERICAL, negative |

1.10 **Plain meaning.** The exponent e of solution 1 is now a rigorous number at no cost. Solution 2 is not proved. What is missing for the main step is one bound, and the test shows no obstacle. The theorem would be the first existence proof in 4 dimensions for an echoing solution other than Choptuik's, as far as I found.

## 2. Prior work

### 2.1 What RT prove
I read the TeX source (introduction, main result, Sections 3 to 5 in the parts used here).

| question | answer |
|---|---|
| Existence | Yes. A real analytic solution with φ → −φ after a half period, close to an explicit data file |
| Region | u₊ < 0, u₊ < u₋ < −u₊/81. This is the interior of C, C itself, and a thin neighborhood outside. The center is regular |
| Regular across C | Yes, real analytic across C |
| Period enclosed | Yes. K = 1.7227262011139106749857559727881918622210… and μ_RT = 0.16830707896344996951013497904285742072100…, both ± 1e−80 |
| Field enclosed | Yes, within 2^(−277) of the data file in a weighted norm |
| Local uniqueness | Not stated formally. They say that a technical version follows from the contraction |
| Perturbations | Nothing. "We do not study perturbations" |
| Other echoing solutions | Nothing |
| Rest of the exterior, future light cone | Nothing |
| ⟨a⟩ | Not mentioned. It follows from K and μ_RT (Section 3) |

- 2.1.1 Method: Fourier series in time and Chebyshev series in space, quadratic equations, contraction in a weighted sum norm, integer arithmetic only.
- 2.1.2 Cost in their words: "a few thousand CPU hours" (2010 equipment). The finite part has 654,375 columns, and a second check has 26,868,000 columns.
- 2.1.3 Two of their four large output files are not on arXiv.

### 2.2 Later rigorous claims, none refereed

| work | date | claim |
|---|---|---|
| Gonçalves, Zenodo 25547669 | 2026-12-22 | Exactly one physical growing mode of the RT solution. Uses RT for existence |
| Hernanz, github marcoshernanz/critical-collapse | 2026-12-21 | Own existence proof, three multipliers outside radius 3/5 (two are symmetries). 9 processor hours on an M4 laptop, 3.4 hours elapsed |
| Matuzas, Zenodo 25566023 | 2026-12-23 | Own existence proof, four multipliers of modulus at least 0.7 (three are symmetries) |
| Kuang, physics-commons issue 8444 | 2026-12-26 | Own existence proof, count, threshold in C^k |
| Gonçalves, Zenodo 25582424 | 2026-12-23 | Existence of solution 1 in 5 dimensions, with the RT program. About one year of processor time |
| Anonymous ("Neko2333OWO"), Zenodo 24226610 | 2026-11-14 | Exterior of the RT solution |
| Moinvaziri, github nmoinvaz/choptuik-large-d | to 2026-12-29 | Solution 1: existence for every real D ≥ 175. **Solution 2: existence for D ≥ 10,002** and in infinite dimension. Mode counts 1 and 3 in infinite dimension; count 1 for D ≥ 772 |

- 2.2.1 At D = 4 the last repository has solutions 2 and 3 as numerics only. Since 2026-12-27 it also lists five modes of solution 3 at D = 4, with the same rates as THIRD.md. That is not a proof.
- 2.2.2 I read the statements and the README files today, and used the referee report `papers/ZENODO_THRESHOLD.md` for the first, second, third, and fourth. I ran none of the programs.
- 2.2.3 Channels searched: arXiv, web search, Zenodo (6 queries), GitHub (5 queries), and the findings list of the last repository. Searches for period 7.696 and for a computer-assisted proof of a second solution gave no 4-dimensional existence proof. This field changes within days. Repeat the search before a long run.

## 3. The mean of a for solution 1

3.1 **Lemma [PROVED].** Let u₋ and u₊ be null coordinates that are analytic near C, with C = {u₋ = 0}, and that scale by e^(−2πμ_RT) when r scales by e^(−K). Then ⟨a⟩ = 1 − 2πμ_RT/K.

3.2 *Proof.* The field equation is ∂₊∂₋r = (∂₊r)(∂₋r)·a/r. On C, ∂₋r ≠ 0, so ∂₊ log|∂₋r| = a ∂₊ log r. Follow C over one half period. Then log r changes by −K. The function ∂₋r scales by e^(−K + 2πμ_RT), so its logarithm changes by −K + 2πμ_RT. The right side integrates to −K⟨a⟩. ∎

3.3 `mean_a.py` evaluates this in ball arithmetic (Arb) from the two printed RT bounds. Result, with error below 6e−80 for ⟨a⟩ and 3e−79 for e:
- ⟨a⟩ = 0.38614472517241371827888451388003657928601263470536749024015723769368…
- e = 0.62904847609376706100615798724940359437957166950425202738675764372129…

3.4 The relation is implicit in earlier numerical work (exponent 2πμ_RT/K in Zenodo 23645466 as reported in ZENODO_THRESHOLD.md). I claim no novelty for it.

## 4. What is feasible

| target | status | method | desktop computer |
|---|---|---|---|
| (a) Solution 1, interior and ⟨a⟩ | **Done** by RT and Section 3 | none needed | done |
| (b) Solution 2, existence, P, ⟨a⟩ | **New and feasible** | RT equations; exact defect; columnwise approximate inverse (Section 6) | yes, days |
| (b′) Solution 3, existence | Probably feasible, more expensive | Same, or integration in time | unknown; not tested successfully |
| (c) Count for solution 1 | Claimed four times | none needed | not a target |
| (c′) Count for solutions 2 and 3 | New, larger than (b) | Same bound on a closed contour of the spectral parameter, then removal of symmetry and constraint-violating roots | probably, weeks for solution 2 |

4.1 **Alternative method for (b).** Hernanz and Matuzas integrate in time and close the period by multiple shooting. This avoids the large matrix. For solution 2 the half period is 2.23 times longer and the product of the three growing multipliers is 4.1e9 (solution 1: 100). I did not test this route.

## 5. The computation for solution 2

5.1 **Formulation.** Unknowns: μ_RT and four functions ω₁…ω₄ of (τ, ξ), 2π-periodic or antiperiodic in τ, analytic in ξ across the center and across C. RT reduce the field equations to a system SΩ⁺ = 0 with as many equations as unknowns, plus constraints that are checked afterward.

5.2 **Checks of my programs.**
- 5.2.1 RT print the weighted defect of their first data file as at most 2209·2^(−32). My exact program gives 2208.008·2^(−32).
- 5.2.2 My solver gives 2K = 3.44545240222782134997160 for solution 1 in a box of 64 × 140 coefficients. RT: 3.44545240222782134997151. The difference is 9e−23.
- 5.2.3 The linearization of solution 1 has the roots 0, 0.168307 (translation), 0.401025, and 0.041419, as in Gonçalves.

5.3 **Start.** `convert.py` maps our solution (Bondi-type grid, `second/sol/second_grid.npz`) to RT coordinates. Newton then uses only the RT equations.

5.4 **Convergence (NUMERICAL).**

| box (time × space coefficients) | P | method |
|---|---|---|
| 64 × 80 | 7.69553290 | double precision |
| 96 × 112 | 7.69630893 | double precision |
| 144 × 160 | 7.69630852 | double precision |
| 160 × 200 | 7.6963085225141584006 | exact defects |
| 180 × 280 | 7.6963085225141584379 | exact defects |
| `second/`, 48 and 64 harmonics | 7.6963085225 | other formulation |

- 5.4.1 This closes the open point 9.2 of SECOND.md: a second independent solver converges, with the same P and ⟨a⟩.
- 5.4.2 The constraints, which this solver does not impose, hold to 2e−15.
- 5.4.3 Small boxes are bad for this solution. The linear system amplifies truncation errors by about 1e5 to 1e6.

5.5 **Rigorous defect.** The file `data/sol2_180x280.pkl` stores integers over 2^300. `exact.py` evaluates SΩ⁺ on its full support in integer arithmetic. Norm: Σ κ₁^m κ₂^n (|Re|+|Im|) over all indices.

| κ₁, κ₂ | defect δ | allowed bound for the inverse |
|---|---|---|
| 1, 1 | 1.79e−26 | not usable (needs κ₂ > 1) |
| 65/64, 1.10 | **5.52e−21** | **8.90e6** |
| 1.02, 1.15 | 1.92e−15 | 2.54e4 |
| 1.02, 1.20 | 3.85e−10 | 80 |
| 65/64, 1.25 | 4.99e−5 | none |

The coefficients fall by about 1.33 per index n. So κ₂ must stay below about 1.33, and a larger κ₂ needs a larger box.

## 6. The Newton–Kantorovich inequality

6.1 **Setting.** ω̄, μ̄ = reference, O = principal part, 𝒰(λ,v) = v + O⁻¹(λa + Av) = the full linearized operator after division by O. β = a bound for ‖𝒰⁻¹‖.

6.2 **Statement.** Let Y = K₂δ and c = K₂((1+K₁)/2 + 3). If 4β²Yc < 1, then SΩ⁺ has a zero within R = 2βY of the reference, unique in that ball. The reason: the quadratic remainder has Lipschitz constant at most 2cR on the ball of radius R.

6.3 **Constants, norm (65/64, 1.10).**

| constant | value | source | label |
|---|---|---|---|
| δ, defect | ≤ 5.52e−21 | integer arithmetic | RIGOROUS |
| K₁, norm of the linear lower-order term | 20.96 | RT, hand bound | RIGOROUS |
| K₂, norm of O⁻¹ and of O⁻¹ times its μ-derivative | 202.3 | RT, hand bound | RIGOROUS |
| 3, norm of the quadratic term | 3 | RT, hand bound | RIGOROUS |
| allowed β | ≤ 8.90e6 | 6.2 | RIGOROUS |
| β, finite section 48 × 64 | 1.506e5 | dense inverse | **NOT rigorous** |
| β, finite section 64 × 80 | 1.517e5 | dense inverse | **NOT rigorous** |

- 6.3.1 With β = 1.52e5 the left side of the condition is 2.9e−4 and R = 3.4e−13. This would give P = 7.69630852251 ± 9e−12, ⟨a⟩ = 0.661013492895 ± 1e−12, and e = 1.9499699222 ± 4e−11. **These three enclosures are conditional on β.**
- 6.3.2 Same program for solution 1: β = 281 (κ₂ = 1.10) and 166 (κ₂ = 1.25). RT prove 258 for a related finite matrix, κ₂ = 1.25.
- 6.3.3 So solution 2 is about 500 times more sensitive than solution 1. Exact arithmetic pays for this easily.

6.4 **Why β is not rigorous yet.** The inverse was computed in floating point and for a finite section. The modes outside the section were not bounded.

6.5 **Test of the missing bound.** Take the inverse on a core of 56 × 72 coefficients and the identity outside. For a unit vector e, iterate and record the relative residual. If the residual is below 1 for **every** e, 𝒰 is invertible with an explicit bound.

| solution | core size | sampled columns | residual after the first step | after the last step |
|---|---|---|---|---|
| 1 | 4584 | 20 | up to 2.45 | at most 0.17 (5 steps) |
| 2, first sample | 13932 | 40 | up to 99 | at most 0.35 (8 steps) |
| 2, second sample | 13932 | 73 | up to 102 | at most 0.013 (14 steps) |

- 6.5.1 The slowest columns of solution 2 are near m = 24 to 32, n = 81 to 121.
- 6.5.2 For large m or n the first step alone is a contraction. For solution 2 it fails for about 35,000 pairs (m, n), up to m ≈ 136 and n ≈ 346. That is about 124,000 real columns (interpolated from a table of 42 points, `region2.log`).
- 6.5.3 This is a sample, not a proof. It uses the norm (1.02, 1.20) with field weights 1, 3.23, 0.22, 0.76. The final proof must use one norm for 6.3 and 6.5: either repeat 6.5 at κ₂ = 1.10, or enlarge the box to lower δ.

## 7. What a full proof still needs

### 7.1 Existence of solution 2
1. All columns of 6.5 in the region of 6.5.2, with rounding control (ball arithmetic, or double precision with proved error bounds).
2. A hand bound for all columns beyond that region. RT have such a bound, but it is crude. It needs a version that uses the size of each coefficient of the reference.
3. The same two steps for the constraint system of RT (two functions in place of four). It shows that the constraints hold.
4. Conditions (b) and (d) of RT, Section 2Dpre: the period is not shorter, and an inequality that keeps the metric regular. In floating point the smallest value of the expression in (d) is 0.415 on −1 ≤ ξ ≤ 1, so the margin is large.
5. A second reader for the RT hand bounds, which I use as stated.

**Cost [ESTIMATE].** One application of the operator takes 0.045 processor seconds in a 200 × 320 box. So 124,000 columns with 8 steps need about 12 processor hours in floating point, plus the core solves. Rounding control can cost a factor 5 to 20. The total is about 60 to 300 processor hours, so 0.5 to 3 days on 16 free cores. Memory: about 1.6 GB per core matrix. The direct RT method would need several million columns for the same solution, so it is not usable here.

**Does a desktop computer suffice?** Yes, by this estimate.

### 7.2 Mode count of solution 2
- 7.2.1 The bound of 7.1 is needed along a closed contour in the right half plane. Gonçalves used 174 discs for solution 1. Without savings between neighboring discs this is up to 174 times 7.1.
- 7.2.2 Then symmetry roots and roots that violate the constraints must be removed, by the argument of Gonçalves.
- 7.2.3 ESTIMATE: weeks on a desktop computer. A rigorous lower bound is cheaper: enclose the three known real modes one by one. This gives "at least three growing modes" at a few times the cost of 7.1.

### 7.3 Solution 3
- 7.3.1 Newton in the RT formulation stalled: residual 2.5e−4, step 0.13 to 0.26, box 128 × 160. I do not know if the box is too small or the start is too poor.
- 7.3.2 This does not contradict THIRD.md, where two other solvers converge. No cost estimate is possible from this.

### 7.4 Order that I suggest
1. Hand bound 7.1.2, on paper.
2. Solution 1 as a complete test. Its result is known, so it checks the program.
3. Solution 2, existence.
4. "At least three growing modes" for solution 2.

## 8. Not checked
- 8.1 No second reader. No independent implementation of the exact defect, except the comparison 5.2.1.
- 8.2 The hand bounds K₁, K₂, and 3 are quoted from RT. I read their statements and short proofs but did not derive them again.
- 8.3 113 columns of 6.5 out of infinitely many.
- 8.4 The estimates in Section 7 are extrapolations. The largest uncertainty is the hand bound 7.1.2.
- 8.5 The programs in 2.2.

## 9. Files (`rigor/`, run inside the folder with `.venv/bin/python`; packages in `requirements.txt`)
- 9.1 `rt.py`: RT equations, linearization, Newton. Running it checks solution 1. `ref/RefA.dat`: data file of RT, from arXiv; do not redistribute.
- 9.2 `exact.py`: defect in integer arithmetic. Running it reproduces the printed RT number. `refine.py`: Newton with exact defects; it saves every step and resumes. `conditional.py`: Section 6.3. `mean_a.py`: Section 3.
- 9.3 `convert.py` (our grid to RT), `conv3.py` (grid of solution 3), `solve.py`, `export.py`, `check4d.py` (constraints and condition (d)).
- 9.4 `spec.py` (roots), `inv.py` (finite sections of the inverse), `columns.py`, `perron.py`, `region.py`, `neumann.py` (Section 6.5). None of these is rigorous.
- 9.5 Logs: `refine2*.log`, `inv.log`, `neumann2.log`, `neumann2b.log`, `region2.log`, `conditional.log`, `conv3c.log`.
- 9.6 Reproduce: `mean_a.py`; `exact.py`; `conditional.py data/sol2_180x280.pkl 65/64 11/10 151700` (minutes).

---

# 10. Second session (2026-12-30): one norm, high frequencies, column program, pilot

This section replaces the estimates of Section 7.1. Same labels as before.

## 10.1 Results

| no. | statement | label |
|---|---|---|
| 10.1.1 | The bound for all high frequencies **closes**. Outside an explicit finite list, every column of T = O⁻¹A has norm at most 0.95. The list has 44,763 index points, that is 88,879 columns. | RIGOROUS (10.4, under the assumptions of 10.5.3) |
| 10.1.2 | One norm now serves the defect and the columns. In it, the argument closes if the inverse of the linearized operator has norm below 1.50e7. | RIGOROUS (10.2) |
| 10.1.3 | The same bound closes for the constraint system of RT. Its list has 5,659 points, 11,118 columns. | RIGOROUS, same assumptions |
| 10.1.4 | The column program works and agrees with the numbers of RT for solution 1. | validated (10.5) |
| 10.1.5 | Pilot: all sampled columns of solution 2 pass with residual bound below 0.5. Sampled: 346 in the main system from the final list, 98 in the constraint system. | RIGOROUS for these columns only |
| 10.1.6 | Full run: about 3 to 5 processor hours on a desktop computer. **It was not started.** | measured rate times list length |

10.1.7 **Plain meaning.** No step known to me now blocks the existence proof of solution 2. What remains is a short computation, one argument of RT to adapt, and an independent review. **Existence is still not proved.** One failing column in the full run would need a larger box or a new idea.

## 10.2 The common norm

- 10.2.1 |v| = Σ_i g_i Σ_{m,n∈ℤ} κ₁^{|m|} κ₂^{|n|} (|Re v_mn| + |Im v_mn|) with κ₁ = 1.005, κ₂ = 1.15, g = (1, 3, 0.3, 1.1). On pairs, |(λ, v)| = |λ| + |v|. The program uses the double precision values of these numbers.
- 10.2.2 The weights g_i do not change the norm of operators that act on each field separately. So ‖O⁻¹‖ and ‖O⁻¹·(derivative of O in μ)‖ are at most K₂ = (2/μ)(1+q)/(1−q), q = 1/κ₂ (RT). Here K₂ = 138.1.
- 10.2.3 ‖SΓ₁‖ ≤ (2q/(1−q²))·max((g₂+g₃)/g₁, 2) = 23.54.
- 10.2.4 ‖SΞΓ₂(v,w)‖ ≤ C‖v‖‖w‖ with C = 1.667, from the triangle inequality over all terms.
- 10.2.5 A larger data set (190 × 380 coefficients, `data/sol2_190x380.pkl`) lowers the defect.

| constant in this norm | value | label |
|---|---|---|
| defect δ | ≤ 4.18e−21 | RIGOROUS |
| c = K₂((1+‖SΓ₁‖)/2 + C) | 1924 | RIGOROUS |
| allowed β = ‖𝒰⁻¹‖ | < **1.50e7** | RIGOROUS |

## 10.3 Reduction to columns

- 10.3.1 T = O⁻¹A, 𝒰(λ,v) = v + Tv + λO⁻¹a. A unit vector e has one nonzero coefficient, 1 or i, at field j and indices (m₀,n₀).
- 10.3.2 Let V be the linear map that sends each unit vector e to a chosen x_e with finitely many coefficients. If ‖e − 𝒰x_e‖ ≤ Z‖e‖ and ‖x_e‖ ≤ B‖e‖ for all e, with Z < 1, then ‖1 − 𝒰V‖ ≤ Z and ‖V‖ ≤ B. For a weighted sum norm, the norm of an operator is the supremum over unit vectors.
- 10.3.3 So 𝒰V is invertible and 𝒰 is onto. 𝒰 is a compact perturbation of a map of index 0 (O⁻¹ is compact on this space and A is bounded). So 𝒰 is invertible, and ‖𝒰⁻¹‖ ≤ B/(1−Z). ∎
- 10.3.4 For high frequencies x_e = e. Then the residual is Te and B = 1.

## 10.4 The bound for high frequencies

Notation: L(m,n) = im/2 + μ(n+1). O⁻¹ = (recursion) ∘ L⁻¹ ∘ (1 − shift). The shift is by one index n (by two for ω₁).

**10.4.1 Outer region (hand proof).** Let e be at (m₀,n₀) with m₀ ≥ M or n₀ ≥ N. Then

‖Te‖/‖e‖ ≤ a·max(k(2/(M−M_r)), k(1/(μ(N−N_r−1)))) + μG·max(k(2/M), k(1/(μ(N/2−1))) + q^{N/2−2}K₂), k(s) = 2s(1+q)/(1−q).

Here a = 46.57 bounds ‖2SΞΓ₂(ω̄,·)‖, G = 23.54, and M_r × N_r = 190 × 380 is the size of the reference.

*Proof.*
1. RT: O⁻¹ applied to a vector with support in {m ≥ M′ or n ≥ N′} has norm at most 2(1+q)/(1−q)·max(2/M′, 1/(μ(N′−1))) times the norm of the vector. The reason is that L⁻¹ acts before the recursion, and the recursion has factors of modulus at most 1.
2. The product with ω̄ moves indices by less than M_r and N_r. This gives the first term.
3. SΓ₁ keeps m. It moves n to n₀−1−2k with weight 2q^{1+2k}. The part with n ≥ N/2 has the bound of step 1. The part with n < N/2 has weight at most q^{N/2−2} times ‖SΓ₁‖, and ‖O⁻¹‖ ≤ K₂. This gives the second term. ∎

With M = 3712 and N = 10598 the value is **0.8854 < 0.95**.

**10.4.2 Middle region (block bounds, `far.py`).** For m₀ ≥ 64 and n₀ ≥ 150 the coefficients of Ae relative to (m₀,n₀) depend only on the parity of n₀. The position enters only through 1/L and the recursion factor f = (−im/2 + μn)/L.
1. On a block of positions, L lies in a disc of radius d = δm/2 + μδn about its center value L_c (δm, δn = half widths). So |1/L − 1/L_c| ≤ d/(|L_c|(|L_c|−d)) and |f − f_c| ≤ 2d/(|L_c|−d).
2. The recursion t_n = (w_n − w_{n+1})/L_n − f_n t_{n+1} runs with a center and a radius: r_n = |w_n − w_{n+1}|·rad(1/L) + r_{n+1} + rad(f)·|t_{n+1}| + rounding. This uses |f| ≤ 1.
3. Weights fall by q per step, so the radii stay summable. Below depth 148 a geometric series bounds the rest.
4. For m₀ < 64 or n₀ < 150 the reflections at m = 0 or n = 0 matter. There the program takes that index one by one, with both phases, and still uses blocks in the other index.
5. Coefficients of ω̄ outside 64 × 100 contribute at most 0.0019 to every column.
6. A block with bound > 0.95 is halved. A single point with bound > 0.95 goes to the list for 10.5.

**Result.** Threshold 0.95 for both systems.

| | main system | constraint system |
|---|---|---|
| outer region | m₀ ≥ 3712 or n₀ ≥ 10598 | m₀ ≥ 2197 or n₀ ≥ 4825 |
| hand bound there | 0.8854 | 0.8659 |
| blocks evaluated | 203,016 | 23,760 |
| largest accepted bound | 0.94999… | 0.94993 |
| points left for 10.5 | 44,763 | 5,659 |
| columns left (phases 1 and i) | **88,879** | **11,118** |
| largest m, n in the list | 184, 473 | 72, 189 |

The earlier estimate was 124,000 columns. An independent random sample of single points predicted 89,600.

## 10.5 The column program (`cols.py`, `kern.c`)

- 10.5.1 The vector x_e comes from a floating-point iteration (GMRES with the inverse of a 56 × 72 core block). Its quality needs no proof.
- 10.5.2 Then 𝒰x_e is computed for the exact double precision numbers x_e. Every step is a finite sum of products in plain C loops, without a library: transform in τ, product, inverse transform, recursion. The error bound is the standard one, γ_n Σ|a||b| with γ_n = nu/(1−nu), carried through the recursion with |f| ≤ 1.
- 10.5.3 What the rigor assumes: IEEE arithmetic, a correct compiler, sin, cos, and power functions accurate to a few units in the last place (the allowance is about 16 or more), and no bug.
- 10.5.4 Omitted coefficients of ω̄ are bounded with K₂. The program picks one of four sizes, up to 150 × 260.
- 10.5.5 Output: one line per column in a jsonl file. A restarted run skips finished lines.

**Validation on solution 1.**

| test | this program | reference |
|---|---|---|
| ‖x_e‖/‖e‖ for e = (ω₄)₁,₇ = i, norm of RT | 141.1845 | 141.187 (printed by RT, an upper bound) |
| exterior column (field 2, m = 212, n = 750), with RT's extra weights | 0.5365 | at most 0.5371 (printed by RT) |
| residual of 4 columns against exact integers and 600-bit balls (`check_arb.py`) | 0.19005, 0.00907, 0.02346, 0.02178 | 0.18993, 0.00834, 0.02326, 0.01964 |
| `far.py` at 14 single points against `rt.py` | agrees to 2e−4 or better | floating point |

In the third row the program must give an upper bound, and it does. Most of the excess comes from the omitted coefficients.

## 10.6 Pilot for solution 2

| sample (final program) | columns | largest residual Z | largest B = ‖x_e‖/‖e‖ | seconds per column |
|---|---|---|---|---|
| random from the full list | 200 | 0.440 | 2.2e3 | 0.112 |
| m ≤ 1, n < 90 (the worst region for B) | 146 | 0.487 | **5.98e4** | 0.074 |
| constraint system, random | 98 | 0.448 | 299 | 0.024 |

- 10.6.1 **A failure that I corrected.** In a first version 25 of 136 columns with m ≤ 1 had Z above 0.47, up to 2.27. The iteration had converged, but the box for x_e was too small. The program now repeats such a column with a larger box. All of the sampled ones then pass. The rigorous check found this; the floating-point residual did not.
- 10.6.2 The first pilot used 4 processes on 208 columns: 19 s elapsed, 40.6 s processor time, 0.20 s per column. Memory per process: 1.1 GB resident, of which 0.8 GB is the shared core matrix.
- 10.6.3 The rates in the table were measured later, with one process.
- 10.6.4 **If** the full run gives Z ≤ 0.95 and B = 5.98e4, then β ≤ 1.20e6 < 1.50e7 and the argument closes. The radius is then 1.4e−12, with P = 7.6963085225 ± 9e−11 and ⟨a⟩ = 0.6610134929 ± 1.1e−11. The argument still closes for every B up to 7.5e5.

## 10.7 Modal smoke test

- 10.7.2 First test: 150 points, 298 columns computed, 6 containers with 1 core and 2.5 GB each. All passed, Z ≤ 0.459. Elapsed 28 s after a 100 s build of the core matrix. Results were saved per column on the volume and locally in `data/smoke/`.
- 10.7.3 Second test with the corrected program: 30 columns, 0.283 s per column, all passed.
- 10.7.4 28 columns were computed on both machines. Z differs by at most 8e−4 and B by 2e−8, relative. The two processors use different kernels in the iteration, so small differences are expected.

## 10.8 Running the full run

- 10.8.2 A desktop computer is enough: the run takes about 1 to 3 hours with 4 processes.
- 10.8.3 Command: `rigor/run_full.sh`. It resumes after a stop.
- 10.8.4 Commands on Modal, inside `rigor/`:
 `modal run modal_cols.py --lst list_far2.json --out main --chunk 250 --workers 20`
 `modal run modal_cols.py --lst list_far2s.json --out sharp --chunk 250 --workers 20 --sharp 1`
- 10.8.5 The constraint system was tested only locally, not on Modal.

## 10.9 What remains after the full run

1. **Constraints.** RT's argument: ω^♯ solves the homogeneous system, so it vanishes if that system is invertible. The norm of ω^♯ is not known to be finite. RT solve this with slightly smaller weights. I did not write out this step for the operator 𝒰V used here. The replacement of the reference by the true solution changes the operator by an amount of the order of the radius 1e−12; this also has to be written out.
2. **Condition (b) of RT.** It follows from one coefficient: the m = 1 coefficient of ω₄ is about 0.53, far from 0. So every period of ω₄ is a multiple of 4π.
3. **Condition (d) of RT.** `cond_d.py`: the expression is at least 0.404 for abs(ξ) ≤ 1 and at least 1.16 for 1 < abs(ξ) < 1.0098. This uses grid values and derivative bounds. Its rounding is covered by an allowance of 1e−9, not by a proved bound.
4. **Independent review** of the hand proofs 10.3 and 10.4 and of `far.py`, `cols.py`, and `kern.c`. An independent program for a sample of columns exists only for solution 1 (`check_arb.py`).
5. The region of the theorem: the interior of the past cone, the cone, and a thin neighborhood (abs(ξ) < 1.0098).
6. This proves nothing about the mode count or the exterior.

## 10.10 Check of the constraint program
`test_sharp.py`: for solution 1 its linear operator has the roots 0.401 and 0.0414 + i/2 (modulo i). These are the two constraint-violating roots of the full system (5.2.3), as they must be.

## 10.11 Prior work, checked again on 2026-12-30
arXiv, Zenodo, GitHub, one web search, and the recent commits of nmoinvaz/choptuik-large-d. **I found no existence proof for solution 2 at D = 4.** That repository still claims it only for D ≥ 10,002. It continues to change daily.

## 10.12 New files
- `common.py` (norm, multiplier table), `far.py` (10.4), `cols.py` and `kern.c` (10.5), `nk.py` (final inequality), `cond_d.py`, `merge.py`, `finish.py` (coverage check), `run_full.sh`, `modal_cols.py`.
- `list_far2.json`, `list_far2s.json`: the column lists. `far2_*.json`, `far2s_*.json`: results by field.
- `validate1.py`, `check_arb.py`, `test_far.py`, `test_sharp.py`: checks. They need the core matrix: `cols.py core cfg1.json`.
- `sample.py`, `weights.py`, `pack.py`. Pilot results: `res/`, `data/smoke/`.
- Deleted to save space: the core matrices (rebuilt in about 1 to 2 minutes) and the 180 × 280 data. So the commands of Section 9.6 now need `data/sol2_190x380.pkl`.


---

# 11. Third session (2026-12-30): one growing spherical mode of solution 1

Input for Theorem A of NEXT_INTERIOR.md, which needs hypothesis (Y): at least one physical growing mode. Programs: `rigor/mode/`. Labels as before. OWN = my argument, no second reader.

## 11.1 Results

| no. | statement | label |
|---|---|---|
| 11.1.1 | **Solution 1 has a growing, physical, spherical mode.** Multiplier z = 100.1534656 ± 1.8e−6, rate 2.67407767 ± 1.1e−8 per unit of t, 1/rate = 0.373960716 ± 1.5e−9. | COMPUTER-ASSISTED, complete run (8,937 + 676 columns), given RT and 11.9 |
| 11.1.2 | The mode satisfies the constraints and gives a smooth solution of the linearized Einstein–scalar equations. It is analytic for abs(ξ) < 41/40, so across the past cone. | the same, with the hand arguments 11.4 and 11.5 [OWN] |
| 11.1.3 | It is not a gauge mode, not the scaling mode, and not the shift of φ, also not a sum of them. | hand proof 11.6 [OWN] |
| 11.1.4 | So hypothesis (Y) of Theorem A holds, under the assumptions of 11.9. | consequence |
| 11.1.5 | This does not say that the mode is the only one. It does not give algebraic simplicity. | not proved |

11.1.6 **Plain meaning.** Theorem A no longer needs an outside source for its input. It needs the RT theorem, our programs, and the hand arguments here. None of these programs or arguments has had an independent review. Under the project's trust rule this is still "claimed", because there is no Lean proof.

## 11.2 Statement

Let (μ, ω̄) be the solution of Reiterer–Trubowitz (RT), K its half period, κ = e^{−2πμ}. Let O = ∂_τ+μ(…) be RT's principal part and A = μSΓ₁+2SΞΓ₂(ω̄,·).

**Theorem 11 [COMPUTER-ASSISTED, given the RT theorem and the assumptions of 11.9].** *There are a real s\* in the interval of 11.7 and a function h = (h₁,…,h₄) ≠ 0 with the following properties.*
- *(i) L(s\*)h := (O+s\*)h+Ah = 0. h is analytic in τ and in ξ for abs(ξ) < 41/40. h₁, h₂, h₃ are 2π-periodic in τ, and h₄ changes sign after 2π.*
- *(ii) e^{s\*τ}h satisfies all linearized RT equations, also the constraints.*
- *(iii) It gives a spherically symmetric solution (δg,δφ) of the linearized Einstein–scalar equations on ℝ×{abs(x) < 41/40}, analytic also at x = 0, with Θ\*δg = z e^{−2K}δg and Θ\*δφ = −zδφ, z = e^{2πs\*} ≈ 100.15.*
- *(iv) (δg,δφ) is not a sum 𝓛_W(g₁,φ₁)+a(g₁,0)+b(0,1), for any vector field W of class C¹ on {τ ≥ 0, abs(x) ≤ ξ₁}, 1 < ξ₁ < 41/40.*
- *(v) So z is an eigenvalue of the half-period map S on Z^k of INTERIOR_PROOF.md, for each k ≥ 5, and the spectral space of z contains an element outside 𝒢+span(𝖲,𝖢). This is hypothesis (Y).*

## 11.3 Proof of (i): the eigenpair

1. *Approximation.* `eig.py` gives doubles s̄ and h̄ (110 × 220 coefficients), Re (h̄₄)₁,₀ = 1.
2. *Unknowns.* s\* = s̄+σ, h = h̄+v, Re (v₄)₁,₀ = 0. This is the slot of the unknown μ in Section 10. Multiply L(s\*)h = 0 by (O+s̄)⁻¹:
 𝒰(σ,v) := v+(O+s̄)⁻¹Av+σ(O+s̄)⁻¹h̄ = −r₀−(O+s̄)⁻¹(σv), r₀ = h̄+(O+s̄)⁻¹Ah̄.
 So 𝒰 has the form of 10.3 with h̄ in place of a.
3. *The shift.* O+s̄ has the recursion form of Section 10.4 with
 L = im/2+s̄+μ(n+1), f = (−im/2−s̄+μn)/L (for ω₁: μ(n+1) in place of μn, step 2).
 *Check:* RT write O_μ = I(B₀[im/2+μ(n+1)]+B₁[−im/2+μn]) with I the inverse of 1−(shift). Then s̄ = I(1−shift)s̄ adds s̄ to the first bracket and −s̄ to the second. ∎
 For s̄ ≥ 0: abs(μn−s̄) ≤ s̄+μ(n+1), so abs(f) ≤ 1. Also abs(L) ≥ μ+s̄. So all bounds of 10.4 and 10.5 hold with these L and f, and ‖(O+s̄)⁻¹‖ ≤ K₂ := (2/(μ+s̄))(1+q)/(1−q).
4. *Norm.* κ₁ = 1.01, κ₂ = 1.25, g = (1, 3, 0.3, 1.1).
5. *Column test.* The reduction 10.3 gives ‖𝒰⁻¹‖ ≤ β = B/(1−Z).
6. *Defect.* `r0x.py` evaluates L(s̄)h̄ in integers and (O+s̄)⁻¹ in ball arithmetic: ‖r₀‖ ≤ 2.85e−13, ‖h̄‖ ≤ 624.27.
7. *Background.* The program uses rounded coefficients of RT's file `RefAplusB.dat` (140 × 320). RT prove that the true solution is within 2^(−277) of the full file. The total distance in RT's norm is at most 3.3e−15. This changes (O+s̄)⁻¹A by an operator of norm at most b (value in 11.7). Here ‖(O+s̄)⁻¹·(derivative of O in μ)‖ ≤ (2/μ)(1+q)/(1−q), by RT's argument and step 3.
8. *Contraction.* With Y = β(‖r₀‖+b‖h̄‖) and R = 2Y, the conditions are Y+β(bR+K₂R²/4) ≤ R and β(b+K₂R) < 1. They hold (`final.py`). So there is a solution with abs(σ)+‖v‖ ≤ R. h ≠ 0 because Re (h₄)₁,₀ = 1. ∎

## 11.4 Proof of (ii): the constraints [OWN, uses RT's identity]

1. RT's identity (their \sharp system) is a differential identity between the functions Ω. It holds for all functions ω on open sets, periodic or not. It has the form 𝒦[ω]Ω^♯ = 𝓜[ω](selected equations).
2. Differentiate it at ω̄ in the direction e^{sτ}h. Both sides vanish at ω̄. So 𝒦[ω̄]δΩ^♯ = 𝓜[ω̄]δ(selected equations) = 0, by (i).
3. δΩ^♯ = e^{sτ}c, and c is in the symmetry class of RT's constraint system. So (O^♯+s+μ(…)+Γ₂^♯(ω̄,·))c = 0 at s = s\*.
4. c is built from h, ω̄, and first derivatives of h. h has a finite norm for (κ₁,κ₂) = (1.01, 1.25). So c has a finite norm for every pair of smaller weights. **I therefore test the constraint operator in the norm (1.005, 1.20).** No limit of weights is needed. This replaces RT's argument.
5. The column test for this operator gives an inverse bound β^♯. The change from s̄ to s\* and from the program data to the true background is at most b^♯+K₂^♯R, and β^♯(b^♯+K₂^♯R) < 1. So the operator is injective, and c = 0. ∎

## 11.5 Proof of (iii): back to the metric [OWN]

1. Write δω_i = e^{sτ}h_i, δω_i^− = δω_i, δω_i^+ = −Pδω_i for i = 2, 3, 4. All ten linearized functions Ω vanish: the ones with + by (i) and (ii), the ones with − by the reflection PΩ^σ = −Ω^{−σ}.
2. *δφ, δζ.* We need D^σδφ = δω₄^σ and D^σδζ = δω₃^σ. The integrability condition is D^−α^+−D^+α^− = μ(α^−+α^+). For α = δω₄, δω₃ it is the linearized equation Ω₄^+ = Ω₄^−, Ω₃^+ = Ω₃^−, which holds. The solution is unique up to a constant. Because s > 0, exactly one solution has the form e^{sτ}(bounded function): integrate from τ = −∞. I take this one. It is analytic and even in ξ. The shift of φ and the scaling of the metric are the two constants that this choice removes.
3. *δQ* := (δω₁−δω₂^−−δω₂^+)/(2ξ). The numerator is odd in ξ, so δQ is analytic and even. RT show for a solution ω that D^σ log(μ+Qξ²) = ω₂^σ−ω₃^σ follows from Ω = 0. The derivation is an identity that is linear in the Ω, with coefficients that are functions of ω. So its linearization holds.
4. RT's formulas for Ric−2dφ⊗dφ and □φ are linear in the Ω, with coefficients 1/ξ, x^i/ξ², x^ix^j/ξ³. So the linearized Einstein–scalar equations hold for ξ ≠ 0, and by analyticity everywhere. The metric is analytic in x, because ζ, Q are analytic functions of ξ² and RT's frame is polynomial in x.
5. *Half period.* h₄ changes sign and the other h_i do not. So δφ(τ+2π) = −zδφ(τ), δζ(τ+2π) = zδζ(τ), δQ(τ+2π) = zδQ(τ). With g₁ ∼ e^{−2Λτ} this gives (iii). In the sign convention of INTERIOR_PROOF.md 1.3 the multiplier is +z.
6. (δg,δφ) ≠ 0. Otherwise δζ = 0, δφ = 0, δQ = 0, so all δω_i = 0. ∎

## 11.6 Proof of (iv) and (v): not gauge, not scaling, not shift [OWN]

This expands INPUTS_YU.md 6.2, step 3. That sketch assumes that the gauge field W has the same multiplier as the mode. **This is not automatic, and step 3 below proves it.**

Suppose (δg,δφ) = 𝓛_W(g₁,φ₁)+a(g₁,0)+b(0,1) on 𝓡 = {τ ≥ 0, abs(x) ≤ ξ₁}.

1. *Spherical symmetry.* Average over rotations. W = W^−∂_−+W^+∂_+ in the coordinates u_±.
2. *Form of W.* In RT's form the (u₋,u₊)-part of the metric is −4e^{−2ζ}du₋du₊/(μ²(u₋+u₊)²), and μ is fixed. So δg has no du₋² and no du₊² component. Then ∂₋W^+ = 0 and ∂₊W^− = 0: W = α(u₋)∂₋+α̃(u₊)∂₊. At the center u₋ = u₊ and W is tangent to the center. So α̃ = α on the values that the center takes, u ∈ [−1,0).
3. *W has the same multiplier.* Θ maps 𝓡 into 𝓡. Put X = Θ\*W−zW. Apply Θ\* to the equation and use (iii):
 𝓛_Xg₁ = a(z−1)g₁, Xφ₁ = b(z+1).
 On the center X = X^τ∂_τ. φ₁ is 4π-periodic there, so ∂_τφ₁ has a zero with τ ≥ 0. So b(z+1) = 0. φ₁ is analytic and not constant on the center (INTERIOR_PROOF.md, Lemma 7.1). So X^τ = 0 on the center, and then (𝓛_Xg₁)(∂_τ,∂_τ) = 0 there. So a(z−1) = 0. Now X is a spherically symmetric Killing field that vanishes on the center. At a point of the center, ∇X is antisymmetric, invariant under rotations, and zero in the direction ∂_τ. So ∇X = 0, and X = 0 on 𝓡. So a = b = 0 and Θ\*W = zW.
4. *W = 0.* Θ(u₋,u₊) = κ(u₋,u₊). So α(κu) = κz·α(u), and κz = e^{2π(s−μ)} ≈ 34.8 > 1. The interval of u₋ on 𝓡 is [−1, ξ₁−1]. It contains 0 (the cone C) in its interior, and α is continuous there. So α(u) = (κz)^{−n}α(κⁿu) → 0, and α = 0 on this interval. By step 2, α̃ = 0 on [−1,0). For u ∈ [−1−ξ₁,−1), κu ∈ [−1,0), because κ(1+ξ₁) < 1. So α̃(u) = α̃(κu)/(κz) = 0. So W = 0.
5. So (δg,δφ) = 0. This contradicts 11.5, step 6. This proves (iv). ∎

*Remark.* The argument excludes pure gauge for every abs(z) > 1/κ = 2.879, z ≠ ±1. It uses that the region contains a neighborhood of the cone. On the open interior alone it fails.

**(v), the gauge V = 0.**
1. Solve □₁W₀+Ric₁W₀ = −V′(δg) with zero data at τ = 0. Then δ′ = (δg,δφ)+𝓛_{W₀}(g₁,φ₁) has V′ = 0 and satisfies the linearized constraints. Its data are in Z^k for every k, because the mode and W₀ are smooth on a ball larger than B.
2. Let 𝒢 ⊂ Z be the space of residual gauge elements. zδ′−Sδ′ is a Lie derivative and is in Z. So it is in 𝒢. By (iv), δ′ ∉ 𝒢+span(𝖲,𝖢). So z is an eigenvalue of S on Z/𝒢, with an eigenvector outside the image of span(𝖲,𝖢).
3. z is an eigenvalue of S on Z. abs(z) > 1 is larger than the essential spectral radius (INTERIOR_PROOF.md, Theorem 2). If S−z were invertible on Z, then S−z on the closed invariant space 𝒢 would be injective. It is Fredholm of index 0 there, because the essential spectral radius on 𝒢 is not larger. So it would be onto 𝒢, and S−z would be injective on Z/𝒢. This is a contradiction.
4. Let P_z be the spectral projection. It commutes with the quotient map. So P_zδ′ = δ′ modulo 𝒢, and P_zδ′ is in the spectral space of z, outside 𝒢+span(𝖲,𝖢). ∎

- This step uses two facts of the other files that I did not prove again: 𝒢 is closed (NEXT_INTERIOR.md 3.1), and Theorem 2 of INTERIOR_PROOF.md.
- If P_zδ′ is only a generalized eigenvector in Z, the space of z still contains a physical element. NEXT_INTERIOR.md 3.1 uses exactly this.

## 11.7 Numbers

| quantity | eigenpair system | constraint system |
|---|---|---|
| norm (κ₁, κ₂), g | (1.01, 1.25), (1, 3, 0.3, 1.1) | (1.005, 1.20), (1, 1.2) |
| hand bound, outer region | 0.855 for m₀ ≥ 1300 or n₀ ≥ 3712 | 0.837 for m₀ ≥ 1000 or n₀ ≥ 2197 |
| blocks | 28,969 | 10,707 |
| columns computed | **8,937, none missing** | **676, none missing** |
| largest residual Z of a column | 0.4501 | 0.306 |
| Z used (threshold for the other columns) | 0.95 | 0.95 |
| B | 258.8 | 8.93 |
| β = B/(1−Z) | 5174.2 | 178.5 |

- Defect ‖r₀‖ ≤ 2.76e−13, computed with RT's own data file in place of the rounded one. ‖h̄‖ ≤ 624.27. K₂ = 19.97. b = 4.4e−13.
- Radius R = 2.85e−9. Constraint system: β^♯(b^♯+K₂^♯R) = 1.3e−5 < 1.

| quantity | enclosure | literature (INPUTS_YU.md Section 5) |
|---|---|---|
| s\* | 0.7331796597 ± 2.9e−9 | 0.7331796597; Gonçalves: [0.73316949, 0.73318983] |
| multiplier z | **100.1534655641 ± 1.8e−6** | 100.1534655640 |
| rate 2πs\*/K | **2.6740776696 ± 1.1e−8** | 2.6740776696 |
| 1/rate | **0.3739607160 ± 1.5e−9** | 0.3739607160 |
| κz (needed in 11.6) | 34.78545 ± 4e−6, larger than 1 | — |

The middle values agree with the literature in all digits shown. The error bounds are large compared with this agreement, because β is a crude bound.

**Cost.** Pilot: 35 columns. Eigenpair columns: 579 s of column time. Block bounds: about 15 minutes in one or two processes. Total below 1 processor hour. The estimate in INPUTS_YU.md was 3 to 5 hours.

## 11.8 Checks

1. **Independent evaluation.** For three columns (one with the σ term) `check_arb.py` computes the residual from integers and 600-bit balls. Exact: 0.353118, 0.152454, 0.019785. Bounds of `cols.py`: 0.353127, 0.153279, 0.019895. The bound is larger each time, as it must be.
2. `far.py` with the shift agrees with `rt.py` at 14 single points to 9 digits.
3. The operator without shift was checked in Section 10. The constraint operator has the known roots 0.0414 and 0.4010, both far from s\*. This agrees with its small β.
4. The double precision eigenvalue does not use a literature value except as a start. The start 0.7331796597 came from INPUTS_YU.md. The enclosure does not depend on the start.

## 11.9 Assumptions

1. **The RT theorem**, with its error bound 2^(−277) and its data file (published, computer-assisted, refereed; not checked by us).
2. **Hand formulas of RT:** the equations, the identity behind the constraint system, the reconstruction of the metric, and the bounds of O⁻¹.
3. IEEE double arithmetic, a correct compiler, plain C loops, and elementary functions accurate to a few units in the last place. FLINT/Arb and Python integers are correct.
4. **No bug** in `far.py`, `cols.py`, `kern.c`, `r0x.py`, `final.py`. Nobody else has read them. `far.py` and `cols.py` come from Section 10 with the shift added.
5. The hand arguments 10.3, 10.4, and 11.3 to 11.6. No second reader.
6. For (v): 𝒢 is closed, and Theorem 2 of INTERIOR_PROOF.md.

**What a reviewer should check first:** 11.4 step 2 (the linearized identity), 11.6 step 3, and the block bounds in `far.py`.

## 11.10 Files (`rigor/mode/`)
- `bg.py` (background from RT's file), `eig.py` (approximate eigenpair), `far.py`, `cols.py`, `kern.c`, `common.py` (as in Section 10, with the shift from the variable `SH`), `lists.py`, `finish.py`, `r0x.py` (defect), `final.py` (all constants and the enclosure), `check_arb.py`, `test_far.py`, `pilot.py`.
- Results: `res/m.jsonl`, `res/s.jsonl` (one line per column), `farm_*.json`, `fars_*.json`, `final.log`.
- The file `SH` holds the shift. Run with `SH=$(cat SH)`. The RT file (129 MB) was deleted after use; `r0x.py` needs it again.

## 11.11 Solution 2: the full run is complete and the argument closes

The lead started `run_full.sh` at 10:56. It finished at about 12:46. I ran the final checks. `finish.py` reports:

| system | columns needed | missing | largest residual of a computed column | Z used | B |
|---|---|---|---|---|---|
| main | 88,879 | **0** | 0.49993 | 0.95 | 59,773.41 |
| constraints, norm (1.005, 1.15) | 11,118 | **0** | 0.460 | 0.95 | 688.9 |
| constraints, smaller norm (1.004, 1.14) [added] | 11,783 | **0** | 0.460 | 0.95 | 714.5 |

- 11.11.1 `nk.py`: β = 1.195e6, below the allowed 1.501e7. **The argument closes**, with radius 1.38e−12.
- 11.11.2 139 of the 88,879 columns needed the larger box. No column failed.
- 11.11.3 **Item 10.9.1 is now resolved [OWN].** The same trick as in 11.4 is used. The solution has a finite norm for (1.005, 1.15). RT's quantity ω^♯ is built from it and its first derivatives, so it has a finite norm for (1.004, 1.14). I ran the constraint test again in that norm. The outer hand bound there is 0.886. The change from the reference to the true solution moves the operator by at most 4.0e−9, and β^♯ = 14,289, so the product is 5.7e−5 < 1. So the operator at the true solution is injective, and ω^♯ = 0.
- 11.11.4 RT's condition (b) holds because one coefficient is about 0.53 (10.9.2). Condition (d) holds with lower bounds 0.404 and 1.16 (10.9.3). The rounding of this check is covered by an allowance and not by a proved bound; the margin is large.

**Theorem 12 [COMPUTER-ASSISTED, under 11.9 items 2 to 5; the RT existence theorem is not used].** *There is a real analytic, spherically symmetric, discretely self-similar solution of the Einstein–massless scalar field equations in 4 dimensions, on the interior of the past cone of the singular point, on the cone, and in a neighborhood (abs(ξ) < 1.0098), with φ → −φ after half a period, and*

| quantity | enclosure |
|---|---|
| period P | 7.6963085225 ± 9e−11 |
| ⟨a⟩ on the past cone | 0.6610134929 ± 1.1e−11 |

*It is different from the Reiterer–Trubowitz solution, because the periods differ.*

- 11.11.5 It is locally unique: the only zero of the RT system within 1.38e−12 of the stored data, in the norm of 10.2.
- 11.11.6 **Not claimed:** the number of growing modes of solution 2, its exterior, or any statement on data.
- 11.11.7 **Not refereed and not reviewed.** Before any use: an independent reading of 10.3, 10.4, `far.py`, `cols.py`, and `kern.c`, and an independent program for a sample of columns of solution 2.
- 11.11.8 Files: `res/main_?.jsonl`, `res/sharp_?.jsonl`, `mode/res/t_?.jsonl`, `nk_final.log`, `final2.py`, `cfg2t.json`.

**Plain meaning.** The second echoing solution exists, if our programs and hand arguments are correct. The last prior-work check was earlier today (10.11). It found no other existence proof in 4 dimensions.

11.11.9 **Extra check on solution 2.** For four columns `check_arb.py` computes the residual with exact integers and 600-bit balls (indices m < 200 only). Exact: 0.07847, 0.22620, 0.44013, 0.06723. Bounds of `cols.py`: 0.08089, 0.22621, 0.44021, 0.06832. The bound is larger each time.


