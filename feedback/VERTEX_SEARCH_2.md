# Second search for smooth self-similar vacuum vertices: no continuous symmetry, and echoing axisymmetric twist-free vertices (2026-12-31)

One author (AI), no second reader. Scripts, logs, and data: `vertex_search_2/`.
Levels: **PROVED**, **NUMERICAL** (degree n in y, highest Fourier mode M in s), **FORMAL** (count), **CITED**, **CONJECTURE**, **OPEN**.
[VS] = VERTEX_SEARCH, [AX] = AXIS_SEARCH, [H] = HIDDEN, [EC] = EXACT_CATALOGUE, [Mod] = MODULI, [BC] = BOTH_CONES, [VV] = VACUUM_VERTEX, [SI] = SHEAR_INEQUALITY, [ST] = STRAIN_TRAP.
O = vertex, N = past cone, K = homothety field, L_K g = 2g. "Smooth" = the metric is smooth across N.

## 0. Results

**No candidate found.** Every nonflat solution that converged is a known hidden one.

| no. | statement | level |
|---|---|---|
| 0.1 | The class proposed first (homothetic, twisting, only the axial Killing field) is **not** new: three searches cover it (1.1). The smallest classes without a search are (A) homothetic, no axis, invariant under a finite rotation or reflection group; (B) echoing, axisymmetric, twist-free | from the files |
| 0.2 | **Class A:** 7,209 random seeds, 17 finite groups. 401 converged nonflat solutions: 392 have the invariants of Kasner metrics, 9 have one more independent invariant and are consistent with g_ε. **No solution has more than two independent curvature invariants**, so none without a Killing field was found | NUMERICAL, n = 6, 8, 10 (4, 6, 8 and 8, 10, 12 for some groups) |
| 0.3 | **Groups of the cube and tetrahedron (O_h, O, T_d, T_h, T):** 2,566 seeds. All converged runs are flat. Runs that keep curvature have residual ≥ 1.3·10⁻² | NUMERICAL, n = 8 to 12 |
| 0.4 | Zero modes of Kasner (−1,2,2)/3 without axis: 3 in the class C₂, 2 in D₂, 0 in D₂ₕ. This agrees with the three known modes of [Mod] Proposition 3 (b) | NUMERICAL, n = 6 and 8, one resolution per group |
| 0.5 | **Class B:** 372 random seeds, 80 runs with prescribed echo strength and period. No echoing solution. **This is weak evidence.** The same solver did not find the known echoing scalar solution from random seeds (0 of 496 seeds; only 62 of them started at the correct amplitude) | NUMERICAL, (n,M) up to (10,7) |
| 0.6 | An echoing deformation of Kasner at first order: no isolated frequency with a zero mode was seen for 0.2 ≤ ω ≤ 20. The lower bound decreases algebraically with n, so it is not a proof | NUMERICAL, n = 6 to 20 |

**Plain meaning.** We looked for a self-repeating collapse of pure gravity with no rotation symmetry at all. We found only the old solutions, which have extra symmetry and are covered. We also looked for a collapse that repeats in steps. We did not find one, but this second test is not strong: it also missed a known solution of a similar type with matter.

**Implication:** the data support the statement "a smooth homothetic vacuum vertex has a Killing field that moves the vertex", also without an axis. The echoing case stays open. **Verdict: good for censorship in the homothetic case, neutral in the echoing case.**

---

## 1. Classes, equations, count

### 1.1 What was excluded before

| class (regular center, metric smooth across N) | status | level |
|---|---|---|
| homothetic, no twist of K, or data close to flat | flat | PROVED ([VV] Corollary 2, [BC] Theorem 1; echoing near flat included) |
| homothetic, axis, second Killing field | flat, g_ε, g_j; all hidden | PROVED ([H] Theorems 1, 2) |
| homothetic, axis, rotation data only on N | none | PROVED ([VS] 6) |
| homothetic, axis, with or without twist, no second Killing field | none found in 1,839 + 1,295 seeds, and over 3,000 external seeds; not on an analytic curve through a known solution | NUMERICAL, OUTLINE |
| family F(ε,c), one Killing field, no axis for c ≠ 0 | hidden below the threshold c\* | computer proof, not refereed |
| **homothetic, no axis, no Killing field** | **no search** ([VS] 7.7 (a) and 8.4 item 5 list it as open) | – |
| **echoing, strong field** | **no search.** Published threshold evolutions are only approximately echoing | – |

### 1.2 Class A: equations
- g = e^{2s}G_ab(y), K = ∂_s, y in the unit ball of ℝ³, Ric(g) = 0 (ten equations, no gauge fixing).
- A finite group Γ ⊂ O(3) acts on y, and G is Γ-invariant. The components of G are polynomials in y, projected on invariants.
- *Center:* regular because G is smooth at y = 0.
- *Past cone:* |y| = 1 is spacelike, so N lies inside the ball. The rough branch at N is not in the basis. This is the condition of [SI] 4.2: its coefficient is zero. No boundary condition is imposed.
- *Domain:* one cell of Γ. This makes three-dimensional problems small (34 to 875 unknowns).
- First angular number of a nontrivial perturbation: ℓ = 2 for D₂ₕ, D₂, D_n, C_n; ℓ = 3 for T_d, T; ℓ = 4 for O_h, O, T_h. So for the last five groups the Weyl tensor vanishes at the center, and Kasner is not in the class.

### 1.3 Class B: equations
- g = e^{2s}G_ab(s; ρ², z), G periodic in s with frequency ω = 2π/Δ. No twist: seven functions. With reflection z → −z, or without.
- Unknowns: Fourier coefficients in s (modes up to M) times polynomials of degree n, and ω.
- This is the formulation before reduction. The reduction to 2+1 gravity with a scalar, □_γ log λ = 0, Ric(γ) = ½λ^{−2}dλ⊗dλ, is equivalent ([H] (2.1)), but it is singular at the axis. So I did not use it.

### 1.4 Count [FORMAL]
- *Class A.* The center leaves one electric and one magnetic constant for each invariant harmonic. Smoothness at N gives the same number of conditions. Index 0. **So solutions are expected at isolated points, if any, for each Γ.** Known curves (g_ε, F) are exceptions.
- *Class B.* For each ℓ the center leaves one periodic function, and N gives one periodic condition. ω is one more unknown, and the origin of s is one more symmetry. **So solutions are expected at isolated periods.**

## 2. Solver and controls

2.1 *Method.* Collocation at Gauss points (3 more than the degree in each direction, 3M+3 or more times), least squares, Levenberg–Marquardt with exact Jacobian (complex step). "Residual" = L² norm of the coordinate components of Ricci at the nodes. "Fine residual" = the same on a different, finer grid.
2.2 *Seeds.* −ds²+Σa_i²(dy_i+c_iy_ids)² with random c_i in [0.25, 2.2] plus random invariant polynomials (amplitude 0.1 to 1). For about 75 % of the seeds in class A a lower bound on the curvature is imposed first and then removed. In class B the same is done with the echo strength.
2.3 *Invariants.* X = |Riem|²τ⁴/16 at the center, τ = proper time to O. For Kasner X = −p₁p₂p₃ (maximum 4/27 = 0.1481). "Rank" = number of independent functions among |I|, arg I, J²/I³. Rank 4 is sufficient for "no Killing field". A small rank is only necessary for symmetry.

2.4 **Controls**

| control | result |
|---|---|
| Jacobian against differences, including ω | 5·10⁻¹⁰ |
| isotropic scalar-field cosmology, exact | residual 2·10⁻¹² (0.67 without the scalar) |
| Kasner disturbed by an s-dependent perturbation, class B, (6,4) | returns to Kasner, X = 2.370372/16, variation of X 3·10⁻⁷, fine residual 10⁻⁶ |
| Kasner from random seeds | found in each class that contains it. In D₂ₕ also other exponents, X from 0.1374 to 0.1481. J²/I³ = 9X/8 holds to 4·10⁻⁵ in all 83 solutions |
| g_ε from random seeds | rank 2 in D₂d (7) and D₄ (2) |
| zero modes of Kasner (`kasker.py`): changes of arg I and J²/I³ along null vectors | C₂: 0.057, 0.028, 0.023, then 7·10⁻⁴. D₂: 0.034, 0.010, then 6·10⁻⁴. D₂ₕ: below 5·10⁻⁴ |
| **F(ε,c) with c ≠ 0** (rank 3) | **not found from random seeds, and not reached by a finite step along the zero modes.** The solver returned to small amplitude |
| **echoing scalar solution, Δ = 3.44545** | **random seeds: 0 of 496, of which 62 started at the correct amplitude.** With its approximate central field given (7 to 9 harmonics): ω stays at 1.8235 to 1.8236 at (20,19), known value 1.82363; residual 6·10⁻⁴. After release at (26,29): Δ = 3.4419 (error 0.1 %), residual 2·10⁻⁵, fine residual 2·10⁻³. At lower resolution the run drifts away (Δ = 3.65 to 4.0), because solutions that are not smooth at N have equally small residuals |

So the solver is reliable for homothetic solutions of moderate degree. For echoing solutions it can confirm a good guess, and it cannot search.

## 3. Runs

### 3.1 Class A (`finite.py`; data `runs/g_*.jsonl`, `runs/g4_*.jsonl`)
"Not converged": residual ≥ 3·10⁻³ at the last level. The last column is the smallest residual among these.

| group | seeds | flat | Kasner invariants (rank 1) | rank 2 | rank 3, 4 | not converged | smallest residual there |
|---|---|---|---|---|---|---|---|
| O_h | 600 | 569 | 0 | 0 | 0 | 31 | 1.4·10⁻² |
| O | 594 | 569 | 0 | 0 | 0 | 25 | 8.7·10⁻² |
| T_h | 564 | 540 | 0 | 0 | 0 | 24 | 1.0·10⁻¹ |
| T_d | 482 | 457 | 0 | 0 | 0 | 25 | 2.7·10⁻² |
| T | 326 | 311 | 0 | 0 | 0 | 15 | 8.6·10⁻² |
| D₄ₕ | 600 | 516 | 8 | 0 | 0 | 76 | 1.2·10⁻² |
| D₃d | 472 | 438 | 14 | 0 | 0 | 20 | 5.7·10⁻² |
| D₂d | 324 | 210 | 46 | 7 | 0 | 61 | 9.5·10⁻³ |
| D₄ | 397 | 249 | 49 | 2 | 0 | 97 | 2.0·10⁻² |
| D₃ | 410 | 376 | 7 | 0 | 0 | 27 | 7.7·10⁻² |
| D₂ₕ | 487 | 309 | 83 | 0 | 0 | 95 | 1.5·10⁻² |
| D₂ | 231 | 139 | 51 | 0 | 0 | 41 | 1.7·10⁻² |
| C₄v | 720 | 626 | 17 | 0 | 0 | 77 | 1.1·10⁻² |
| C₃v | 405 | 374 | 8 | 0 | 0 | 23 | 1.1·10⁻² |
| C₂v | 182 | 115 | 33 | 0 | 0 | 34 | 1.3·10⁻² |
| C₂ (n = 4, 6, 8) | 162 | 94 | 27 | 0 | 0 | 41 | 2.4·10⁻² |
| C_i (only y → −y) | 253 | 148 | 49 | 0 | 0 | 56 | 5.5·10⁻² |
| **sum** | **7,209** | **6,040** | **392** | **9** | **0** | **768** | |

- The value of X can differ from the Kasner value in C₂, C₂v, C₃v, C₄v. There the line y = 0 is not fixed by the symmetry, and it can be another orbit of K. Rank 1 still holds.
- *Refinement to n = 12, 14* (`refine2.py`): D₂d/253: residual 2.9·10⁻³ → 1.9·10⁻⁴ → 3.2·10⁻⁶, X → 0.1480, rank 2. D₂d/273: 2.4·10⁻⁶, rank 2. D₂d/20: 1.0·10⁻⁴, X = 0.130 → 0.137, third singular value 6·10⁻⁴: slow, rank 2. D₂d/83: a narrow spike at the center, not resolved, X jumps (0.18, 0.15, 0.21). It is not a candidate: the fine residual is 0.04 to 78. It is counted in the column "rank 1".
- *Identification of rank 2 with g_ε:* by class (twist, axis) and rank only. No direct comparison with the formula was made.

### 3.2 Prescribed curvature, groups of the cube and tetrahedron (`pinscan.py group`)
Curvature strength A ≥ A₀ (rms of |Riem|²V²/16 at ten interior points, V = g(K,K)). 6 seeds each. Smallest residual at n = 8, 10, 12:

| group | A₀ = 0.02 | 0.1 | 0.5 |
|---|---|---|---|
| O_h | 0.084, 0.058, 0.044 | 0.16, 0.059, 0.041 | 0.084, 0.079, 0.044 |
| O | 0.15, 0.055, 0.031 | 0.094, 0.060, 0.030 | 0.18, 0.094, 0.067 |
| T_h | 0.093, 0.079, 0.057 | 0.11, 0.068, 0.043 | 0.12, 0.071, 0.075 |
| T_d | 0.12, 0.11, 0.082 | 0.031, 0.020, 0.017 | 0.047, 0.033, 0.030 |
| T | 0.17, 0.071, 0.036 | 0.14, 0.044, 0.030 | 0.13, 0.072, 0.037 |

One step in n multiplies the residual by 0.84 (median of 90 ratios, smallest 0.35). At Kasner the factor is 10⁻² to 10⁻³. For A₀ = 2 the condition was not enforced (the runs went to flat space); these rows are not used.

### 3.3 Class B, random seeds (`echo.py`)

| batch | seeds | flat | homothetic, nonflat | residual > 6·10⁻² at (6,3) | reached (8,5) | reached (10,7) |
|---|---|---|---|---|---|---|
| with reflection | 208 | 180 | 13 | 4 | 3 | 1 (seed 1010: residual 1.2·10⁻², nearly flat, X = 0.0008) |
| without reflection | 164 | 135 | 0 | 24 | 1 | 0 |

The start frequency was in [1.2, 14]. This contains Δ ≈ 0.5 to 0.6 of the published evolutions. The other seeds stop between these thresholds. No run keeps an echo (variation of X above 0.002) with residual below 10⁻².

### 3.4 Class B, prescribed echo strength E₀ (rms variation of X at the center) and frequency (`pinscan.py echo`)
4 seeds each. Smallest residual at (10,7):

| ω | E₀ = 0.03 | 0.1 | 0.3 | 1 |
|---|---|---|---|---|
| 1.5 | 0.003 | 0.018 | 0.022 | 0.021 |
| 2.5 | 0.034 | 0.012 | 0.022 | 0.032 |
| 4 | 0.021 | 0.024 | 0.030 | 0.025 |
| 6.5 | 0.013 | 0.019 | 0.031 | 0.028 |
| 11 | 0.016 | 0.019 | 0.095 | 0.046 |

- The residual falls by the factor 0.82 per level (median of 79, smallest 0.34). There is no sharp minimum in (ω, E₀).
- In most of the best runs the median curvature is 10⁻³ or less while X at the center is large. **So the solver satisfies the condition with a narrow spike at the center in nearly flat space.** This is the structure of [VS] 7.5.

### 3.5 Echoing deformations of Kasner, first order (`kaslin.py`, `kaslin2.py`)
c(ω) = min |dRic h| (each unknown normalized) over h ~ e^{iωs} with unit relative change of X. X is constant on Kasner, so its change is gauge invariant. c = 0 for a zero mode.

| n | ω = 0.5 | 1 | 1.5 | 2 | 3 | 6 | 11 |
|---|---|---|---|---|---|---|---|
| 8 | 0.098 | 0.088 | 0.094 | 0.105 | 0.124 | 0.142 | 0.145 |
| 12 | 0.071 | 0.056 | 0.051 | 0.051 | 0.060 | 0.089 | 0.096 |
| 16 | 0.040 | 0.037 | 0.035 | 0.032 | 0.032 | 0.056 | 0.064 |
| 20 | 0.047 | 0.034 | 0.028 | 0.026 | 0.025 | 0.038 | 0.051 |

- 60 frequencies in [0.2, 20], n = 10 and 14: smooth curves (neighbors differ by less than 7 %), no isolated minimum. A smooth zero mode at an isolated ω would give a sharp minimum that falls faster than each power of n.
- The slow decrease is the behavior of a mode that is not smooth at N ([VS] 3 found the same at ω = 0). So this supports "no bifurcation to an echoing solution". It does not prove it. A mode that leaves X unchanged is not seen.
- Kasner with u = 1.7 and 3 (D₂ₕ, n = 6 to 10): 0.08 to 0.20 and 0.009 to 0.16 at n = 10, not converged in n. Not decided.

## 4. Visibility, stability, obstruction

4.1 *Visibility.* No new solution exists to test. The solutions found are Kasner (hidden, [VV] Proposition 3) and g_ε (hidden, [H] Theorem 2). So the exterior test, κ̄, the ray condition, and N were not recomputed. Known values: κ̄ = ⅔ for g_ε and Kasner (−1,2,2)/3, rate of the growing mode ⅔.

4.2 *Obstruction seen in class A.*
- The residual at fixed curvature does not decrease, except at solutions with rank ≤ 2. There is a gap between converged runs (≤ 3·10⁻³, and 10⁻⁵ to 10⁻¹² for most) and the others (≥ 9·10⁻³).
- If the group forbids a quadrupole at the center (cube, tetrahedron), nothing except flat space remains. **All curved vertices found have nonzero Weyl curvature at the center, with X ≤ 4/27.**
- Zero modes at Kasner are only those of F(ε,c). So breaking the symmetry of the known family leads to the known family.

4.3 > **Conjecture A (suggested by the data).** *Let g be a homothetic vacuum metric with regular center, smooth on a neighborhood of P∪N, that is invariant under a finite group Γ ⊂ O(3) which fixes the center and commutes with K. Then g is flat or has a Killing field that moves O.*
> **Special case, a better first target.** *If Γ contains the rotation group of the tetrahedron, then g is flat.*

- In the special case the Weyl tensor and the shear of the central congruence vanish on the central worldline. No proof is known. [ST] requires scale-invariant strain at least 1 in each foliation, and this can be satisfied away from the center.
- With Conjecture A, "hidden" needs in addition a classification with one Killing field. That classification is open.
- For Γ trivial the numerical support is C_i and C₂ only (415 seeds, n ≤ 8, and 20 of them n ≤ 10).

4.4 *Class B.* No nonexistence statement is suggested. The search is too weak (2.4).

4.5 **One line.** *Candidate not found in the class "homothetic, no axis, invariant under a finite group" (17 groups) and not found in the class "echoing, axisymmetric, twist-free" (weak search). For the hardest lemma (M4′: no open set of unenclosed ends) this removes nothing that was assumed. It supports restricting the exactly homothetic part of the lemma to known hidden vertices, and it leaves the echoing part without evidence.*

## 5. Three places where an error is most likely

| place | check | result |
|---|---|---|
| A curved solution is missed because the solver falls to flat space | yield of known solutions; runs with prescribed curvature (3.2) | Kasner is found in up to 22 % of the seeds. **F(ε,c), c ≠ 0, exists in C₂ and was never found.** So solutions of this type can be missed. This is the main weakness |
| "Rank ≤ 2" is a numerical decision (threshold 0.02 or 30 × residual) | identity J²/I³ = 9X/8; refinement of the odd cases; zero-mode count | identity holds to 10⁻⁴ for all reflection-symmetric Kasner results with residual < 10⁻⁵. A solution with weak symmetry breaking (second singular value below 0.02) would be counted as Kasner |
| Small residual without smoothness at N, or a spike | fine grid; three levels; echoing scalar control | in class B a small residual alone is **not** a test of smoothness: at (26,25) runs with Δ = 3.69 had residual 2·10⁻⁴. In class A the converged runs decrease by 10⁻² or more per level |

## 6. Prior work
Three web searches on 31 December 2026 (Zenodo skipped). I read only search extracts, no full text.
- No construction of an exact echoing vacuum solution in 3+1 dimensions was found, and no search for homothetic vacuum vertices with a finite symmetry group.
- [2607.10843](https://arxiv.org/abs/2607.10843), [2305.17171](https://eprints.soton.ac.uk/491881/1/2305.17171v1.pdf): threshold evolutions of twist-free waves; no universal, exactly echoing solution. [1909.00850](https://arxiv.org/pdf/1909.00850): echo period about 0.55, approximate.
- [2503.17549](https://arxiv.org/pdf/2503.17549): a formulation for twist-free collapse.
**No claim of novelty.**

## 7. Resume information
- *Limits:* two processes were the rule. **Two incidents.** (1) `finite.py g_Ci Ci 6` used 6 GB (degree 10 without a small cell). I stopped it after 20 seeds and repeated the group with degrees 4, 6, 8 (2.4 GB). (2) Three processes overlapped for a few minutes at a time during short tests. All other measured runs stayed below 3 GB; the largest reading was 2.9 GB (`pinscan.py echo`).
- *Files* (run inside `vertex_search_2/` with `../.venv/bin/python`): `core.py` (solver, bases), `pins.py` (prescribed curvature and echo, rank), `finite.py tag group n0 seed0 seed1 seconds` (class A; it skips seeds already done), `finite.py show file`, `cls.py k` (table 3.1), `refine2.py group:seed`, `idkas.py`, `echo.py tag reflection seed0 seed1 seconds` (class B), `pinscan.py echo|group seconds`, `ptab.py file`, `kaslin.py`, `kaslin2.py` (output only in 3.5), `kasecho.py`, `kasker.py`. Shell scripts `all*.sh`, `q*.sh`: order of the batches.
- *Scalar controls:* `chop*.py`, `t_scalar.py`. `chop.py` was changed between runs: `chop.jsonl` (no prescribed amplitude, 120 seeds) and `chop_pin.jsonl` (145) were made before the equation □φ = 0 was added; `chop_over` (11) also. `chop_box` (13), `chop_near` (145), and `chop_amp` (62) use it. Only `chop_amp` starts at the correct amplitude (about 1.8). So the fair count is 0 of 62. `chop_v.py` and `chop_x.py` need start files that were deleted or are intermediate.
- *Seeds done:* class A: 0 up to the counts in 3.1, for each group. `eR`, `eN`: from 1000. `e1` (43 seeds, fewer time nodes) and `t_D2h` (40 seeds) are tests and are not counted.
- *Next steps.* (a) Class A with F(ε,c) as a start: evaluate the exact metric in ball coordinates and break its last symmetry. (b) Class B: prescribe the central field as a function of proper time (as in the scalar control), at (12,12) or more, and minimize over it. Reduce the equations first, or memory is the limit. (c) Try to prove the tetrahedral case of 4.3.
