# The sequence of echoing solutions at D = 4 (2026-12-30)

Model: spherically symmetric Einstein–massless real scalar field, Ric = 2 dφ dφ, 4 dimensions unless stated. One author, no second reader. Code and data: `third/`.

**Labels.** OURS = computed in `third/` or `second/`. THEIRS = repository nmoinvaz/choptuik-large-d on GitHub, commit 042699e (2026-12-29), read as web pages only; I did not run or check their code. NUMERICAL = double precision or their stated numerics, no proof. CLAIMED = their statement, not checked here. FORMAL = an argument with unproved steps.

**Notation.** n = number of the solution. t = −log r_C, r_C = radius of the past light cone C. P = period, H = P/2. a = μ/(1−μ) on C, ⟨·⟩ = mean over t. e = ⟨a⟩/(1−⟨a⟩). Rate = growth per unit of t. All solutions here satisfy φ → −φ after H.

## 1. Results

| no. | statement | status |
|---|---|---|
| 1.1 | **Solution 3 exists at D = 4: FOUND, but not new.** P = 11.324972, ⟨a⟩ = 0.767682. THEIRS (2026-12-26): 11.324972345442. | OURS, NUMERICAL |
| 1.2 | It has **5 growing modes, all real**: 3.0925, 2.1906, 1.6793, 1.1275, 0.7126. | OURS, NUMERICAL; one of my checks disagrees (2.4.4) |
| 1.3 | It is naked: the integration reaches the future light cone of the singular point without a trapped sphere. | OURS, NUMERICAL |
| 1.4 | **Solution 4 at D = 4: candidate**, P = 14.99 ± 0.03, ⟨a⟩ = 0.8242 ± 0.0004. Four starts agree. It is not converged like solutions 1 to 3. THEIRS stops at D = 5 for this solution. | OURS, NUMERICAL, weaker |
| 1.5 | **The sequence is regular from n = 2 on.** P(1−⟨a⟩) = 2.1150, 2.6089, 2.6310, 2.6344. The period grows by about 3.64 per solution. | OURS, NUMERICAL, four members |
| 1.6 | **Likely limit:** ⟨a⟩ → 1, P → ∞. On C the solution stays longer and longer near the state a = 1, abs(dφ/dt) = 1, μ = 1/2. | supported by the data; not proved |
| 1.7 | Every complete count so far is odd: 1, 3, 5 at D = 4. All of THEIRS equal 2n − 1. | NUMERICAL; no proof |

1.8 **Plain meaning.** Each new solution contains one more piece of a fixed length in which the light cone looks like one special scale-invariant state. The field then reverses its direction. So the members differ mainly in how long they wait before the reversal. Each member needs two more tuned parameters than the one before, if 1.7 continues.

## 2. Solution 3 at D = 4 (OURS)

### 2.1 Methods
- 2.1.1 `dn.py` [new]. The field at the center and the period fix the interior. I integrate from the center to C along the lines v/u = const. These are timelike for every solution. The residual is the difference from the analytic series at C. It recovers solution 1 from errors of 15 % in 6 of 6 runs and solution 2 from errors of 5 % in 6 of 6 runs.
- 2.1.2 `twom.py`: the two-sided solver of `second/two.py` with proper time at the center as time coordinate, on the lines of 2.1.1. At fixed t the harmonics decay about 10⁴ times more slowly at harmonic 32. For this reason the original solver failed with 48 harmonics.

### 2.2 Convergence
K = number of odd harmonics, σ = matching line.

| K | σ | matching residual | P | ⟨a⟩ |
|---|---|---|---|---|
| 32 | 0.3 | 6.4e−6 | 11.324918 | 0.7676810 |
| 40 | 0.3 | 1.6e−6 | 11.324968 | 0.7676821 |
| 48 | 0.3 | 1.6e−6 | 11.324971 | 0.7676822 |
| 48 | 0.4 | 2.8e−6 | 11.324971 | 0.7676822 |
| 56 | 0.4 | 7.2e−7 | **11.324972349** | **0.7676822** |

- 2.2.1 My error estimate is 2e−6 in P. The agreement with THEIRS to 4e−9 is better than that and partly accidental.
- 2.2.2 **Independent check** (`cross.py`): the center field of the K = 48 solution in `dn.py` gives a residual of 2.0e−7. A 3 % change of the center field gives 3.6e−6, and at another matching line 1.7e−5 against 2.3e−7.
- 2.2.3 The mass flux equation on C is not used by `dn.py`. Its error falls linearly to 4e−5 as the line approaches C.
- 2.2.4 **Not a multiple of a known solution.** 3P₁ = 10.336 and 3P₂ = 23.089. A multiple would also have the same ⟨a⟩ (0.386 or 0.661).

### 2.3 Other data
max μ inside C = 0.5483. Range of a on C: 0.3339 to 0.9915. Swing of φ at the center: 11.77; on C: 4.77.

### 2.4 Growing modes

| method | rates |
|---|---|
| determinant, analytic at C, K = 32 | 3.092515, 2.190651, 1.679329, 1.127535, 0.712615 |
| same, K = 40 | 3.092523, 2.190622, 1.679349, 1.127515, 0.712627 |
| half-period map on polynomials in x, 96 nodes | 3.0920, 2.1922, 1.6772, 1.1289 |
| same, 160 nodes | 3.0927, 2.1903, 1.6795, 1.1274 |

- 2.4.1 The time shift is a symmetry with exact rate 1−⟨a⟩ = 0.232319. The code gives 0.232323.
- 2.4.2 **Above rate 1** the second method shows exactly these four modes, all real. Below 1 it shows complex pairs that move with the grid. They are perturbations that are rough at C.
- 2.4.3 **Between 0.4 and 1.4** I computed the smallest singular value of the full linear system on 153 points with 0 ≤ Im z ≤ π/H. It vanishes only at 0.7126 and 1.1275, both real. The points between 0.08 and 0.32 show only the time shift. So there is no complex pair at the resolution of this grid (0.06 to 0.09).
- 2.4.4 **A check that disagrees.** The winding number of the determinant for 0.4 to 1.4 is 7, not 2. This determinant uses three of the four matching equations, so it can have false zeros. The full system has no other zero there or in the part of the contour above π/H. I therefore use 2.4.3. I did not locate the false zeros. A winding count up to rate 5 was stopped, because its derivative is noisy at Re z = 5.
- 2.4.5 The mode 0.7126 has only the first method. A first scan with step 0.1 missed the mode 3.09 and suggested four modes. The second method corrected this.

### 2.5 Exterior
Sup μ outside is 0.498, the value on C. μ falls to 0.471, 0.358, and 0.232 near x = 2, 5, and 12. On the future cone the mean of a is 5.0576e−3 (solution 2: 1.029e−3, solution 1: 1.471e−6). K = 32 and 40 and two start values agree.

## 3. What the repository contains (THEIRS)

### 3.1 Period and range of each branch
Files: `hp/data/solutions_all_D.csv`, `README.md`, `notes/LOW_D_MATH.md`, `notes/LADDER_LAW.md`. NUMERICAL.

| n | lowest solved D | period at the row nearest to D = 4 | period at D = ∞ |
|---|---|---|---|
| 1 | not collected | D = 4: 3.4454524022 | 1.643893745 |
| 2 | 3.00009 | D = 3.93125: 7.8409322783; D = 4.13125: 7.4243174429 | 1.496022781 |
| 3 | 3.0017 | D = 4: 11.324972345442 | 1.385298618 |
| 4 | 5 | D = 5: 11.16955146 | 1.298614211 |
| 5 | 6.25 | D = 6.25: 9.81863088 | 1.228212336 |
| 6 | 7.4 | D = 7.4: 8.87401500 | 1.169417644 |
| 7 | 9.7 | D = 9.7: 6.86986095 | 1.1192519 |
| 8 | 11.6 | D = 11.6: 6.03001048 | 1.0757192 |
| 9 | 17.7 | D = 17.7: 4.09204350 | 1.0374245 |
| 10 | 18 | D = 18: 4.25407157 | 1.003357 |
| 11 | 20 | D = 20: 4.02835327 | 0.972766 |

- 3.1.1 All eleven branches are said to extend to D = ∞ (CLAIMED).
- 3.1.2 For solution 4 at D = 4 they print only a cost forecast, no value.
- 3.1.3 I found no printed cone average at any D. They define it in `notes/LOW_D_MATH.md`.

### 3.2 Mode counts

| n | D | count | rates, or largest rates | source |
|---|---|---|---|---|
| 1 | 4 | 1 | | `findings.csv` F067 |
| 2 | 8 | 3 | 2.883, 1.920, 1.213 | taken from PRIOR_WORK_3.md 5.1.5; I did not reopen the page |
| 2 | 55 | 3 | 1.95126; 2.23685 ± 0.76369i | `notes/MODES_FINITE_D.md` |
| 3 | 58 | 5 | 1.87048; 2.76886 ± 1.57615i | same; an earlier report of 7 is not reproduced |
| 4 | 90.3 | 7 | 1.88985; 3.28140 ± 2.58755i | same |
| 5 | 104.6 | 9 | 1.87399; 3.78482 ± 3.43701i | same |
| 1 to 11 | ∞ | 1, 3, 5, …, 21 | 2 is one of the rates | `notes/MODES_6_7.md` |

For n = 3 they give no count at or near D = 4, so 1.2 adds to their data.

### 3.3 Reading limits
I read the pages through an automatic text reader. The numbers in 3.1 were returned as table rows. I did not read the whole repository. Other relevant statements can exist in it.

## 4. Sequence analysis

### 4.1 Data at D = 4 (OURS)

| quantity | n = 1 | n = 2 | n = 3 | n = 4 (candidate) | steps |
|---|---|---|---|---|---|
| P | 3.445452 | 7.696309 | 11.324972 | 14.99 ± 0.03 | 4.25, 3.63, 3.66 |
| ⟨a⟩ | 0.386145 | 0.661013 | 0.767682 | 0.8242 | |
| e | 0.62905 | 1.94997 | 3.30445 | 4.69 ± 0.01 | 1.321, 1.354, 1.38 |
| P(1−⟨a⟩) | 2.115009 | 2.608945 | 2.630993 | **2.634406** | 0.494, 0.0220, 0.0034 |
| largest a on C | 0.50329 | 0.91325 | 0.99154 | 0.9985 | |
| smallest a on C | 0.2696 | 0.3343 | 0.3339 | 0.3338 | |
| max μ inside C | 0.5328 | 0.5495 | 0.5483 | 0.545 to 0.549 | |
| max μ on C | 0.3348 | 0.4773 | 0.4979 | 0.4996 | limit 1/2 |
| swing of φ on C | 0.986 | 2.968 | 4.770 | 6.60 | 1.98, 1.80, 1.83 |
| largest abs(dφ/dt) on C | 0.817 | 0.972 | 0.9982 | 0.9997 | |
| time per period with a > 0.9 | 0 | 0.95 | 5.11 | 8.78 | |
| top rate | 2.6741 | 2.8774 | 3.0925 | 3.21 | 0.203, 0.215, 0.12 |

- 4.1.1 **Quality of n = 4.** `dn.py` with 20 and 24 harmonics from four starts gives P = 14.966 to 15.009. The two-sided solver did not converge. The errors of P and ⟨a⟩ are strongly correlated, so P(1−⟨a⟩) is much better known than either: three approximations agree to 3e−6.
- 4.1.2 An extrapolation from THEIR ratios P₄/P₃ at D = 5, 6, 7 gives P₄ = 15.04 at D = 4. Direct polynomial extrapolations of P₄ are useless: they scatter from 13 to 23.

### 4.2 Simple laws at D = 4

| law | result |
|---|---|
| P linear in n | Supported for n = 2 to 4: P ≈ 3.643 n + 0.406, residuals ≤ 0.010, below the error of P₄. One free test only. **It fails for n = 1** by 0.60. |
| P(1−⟨a⟩) → constant | **Supported.** The limit is near 2.635. |
| e linear in n | Only approximately. The steps grow: 1.321, 1.354, 1.38. This follows from the first two laws, which give a step of 3.64/2.635 = 1.38. |
| P = power of n | Not supported: residuals up to 0.36. |
| max μ | No law. It is not monotone in n. A limit near 0.55 is possible. |
| top rate | No law supported. The steps are 0.203, 0.215, and about 0.12. |

- 4.2.1 **Prediction for a test:** P₅ ≈ 18.63 and ⟨a⟩₅ ≈ 0.8586 at D = 4.
- 4.2.2 The laws rest on three members plus one candidate. They are not established for large n.

### 4.3 The limit state
- 4.3.1 On C, dφ/dt and a satisfy n′ = (1 + φ′²)n − 1 with n = 1/(1+a). The constant solution with abs(φ′) = 1 is a = 1, μ = 1/2.
- 4.3.2 One spacetime with these cone data is
 ds² = −r²dτ² + 2dr² + r²dΩ², φ = τ/√2.
 It solves the field equations [checked by hand: both constraints and the wave equation]. It is scale-invariant, has μ = 1/2 everywhere, and is singular at r = 0.
- 4.3.3 At the time of largest a, solution 4 has μ = 0.4961, 0.5001, and 0.5002 at r/r_C = 0.11, 0.18, and 0.36. So a large part of the interior is near this state, not only C.
- 4.3.4 **Picture [FORMAL].** In each half period the solution approaches this state, stays for a time, and changes to its mirror image φ → −φ. As n grows, the stay grows by about 1.82 per half period and the transition keeps its shape. Then the integral of 1−a over a period converges, which is the law P(1−⟨a⟩) → 2.635. The increments of the swing on C, 1.80 and 1.83, agree with a stay at abs(φ′) = 1.
- 4.3.5 **Refuted guess.** The center during the stay is not the static regular core of this state. That core has max μ = 0.5436 and another profile (`core.py`). I did not identify the core.
- 4.3.6 Prior statement (THEIRS, `notes/EVEN_SPACING.md`, for D ≤ 30): the plateau is "the scale-invariant solution" on the past light cone, and the core at D = 11 to 20 is a drifting self-similar solution. So the picture is not new. The explicit numbers at D = 4 are ours.
- 4.3.7 I did not determine what selects the step 3.64.

### 4.4 Other dimensions (THEIRS, my differences)

| D | steps of the period between consecutive n |
|---|---|
| 5 | 2.628 (3→4) |
| 6 | 1.875 (3→4) |
| 7 | 1.362 (3→4), 1.370 (4→5) |
| 8 | 1.040 (mean 2→4), 1.042 (4→5), 1.043 (5→6) |
| 12 | 0.485 (3→4), 0.480 (4→5), 0.478 (5→6) |
| 20 | 0.1905 (4→5), then 0.1898 to 0.1891 up to 10→11 |

- 4.4.1 Equal spacing is therefore well supported at fixed finite D. This strengthens 4.2 at D = 4.
- 4.4.2 They propose the step 16 (D−2)^(−3/2) for high n, and about 15.3 (D−2)^(−3/2) at D = 7 to 9. At D = 4 our step times 2^(3/2) is 10.3. So this scaling is not supported at D = 4 for n ≤ 4.
- 4.4.3 **At D = ∞ the behavior is the opposite:** the period falls with n, to 0.4076 at n = 100. With ω = 2π/P, the steps of ω² fall from 3.03 to 2.51 for n ≤ 11 and average 2.12 between n = 75 and 100. They state that no law is established. The limits n → ∞ and D → ∞ do not commute, if both patterns continue.

## 5. Parity of the number of growing modes

| n | D = 4 (OURS) | finite D (THEIRS) | D = ∞ (THEIRS) |
|---|---|---|---|
| 1 | 1 (known) | 1 | 1 |
| 2 | 3 (`SECOND.md`) | 3 at D = 8, 55 | 3 |
| 3 | 5 | 5 at D = 48.8 to 63 | 5 |
| 4 | at least 5: 3.21, 2.44, 2.01, 1.56, 1.21 | 7 at D = 55 to 2935 | 7 |
| 5 | none | 9 at D = 105 to 2174 | 9 |
| 6 to 11 | none | none | 11 to 21 |

- 5.1 **Status: no counterexample; not proved.** All complete counts are odd and equal 2n − 1. For n = 4 at D = 4, modes below about 1.05 are hidden by rough perturbations in the method that I used. The count is open there.
- 5.2 **Why the parity can be constant [FORMAL].** Follow one branch in D. Complex rates come in conjugate pairs, so a pair that crosses zero real part changes the count by 2. The parity changes only when a real multiplier of the half-period map (with the sign change) crosses +1 or −1. At +1 the branch normally turns back in D; at −1 a branch without the symmetry normally splits off. Both values also carry a symmetry (time phase and field shift), so this needs care.
- 5.3 This explains why the parity stays constant on a branch. It does not explain why it is odd. The oddness then comes from the count at one D. Their certified counts are for n = 1 and 2 at D = ∞ (CLAIMED).
- 5.4 **The complex pairs do not themselves give the oddness.** At D = 4 all counted rates are real. At large D the same branches have pairs plus one real rate. So real rates meet and become pairs between D = 8 and D = 46 for n = 2.
- 5.5 No solution with 2 or 4 growing modes appeared. Only solutions with φ → −φ were searched here.

## 6. Search record

`search.py`, 8 harmonics, only the class φ → −φ.

| starts | number | start period |
|---|---|---|
| extrapolated from solutions 1 and 2, noise 5, 15, or 30 % | 200 | 3.8 to 22.4 |
| random shape, slope of the center field as in solutions 1 and 2 | 200 | 8.5 to 23.9 |

- 6.1 The end points that were stable under refinement are solutions 1, 2, 3, and the candidate 4. An end point near P = 9.7 is not a solution: its residual stays at 8e−6 from 16 to 32 harmonics.
- 6.2 Many runs stopped without convergence. So this does not exclude further solutions between the members.

## 7. Not checked

- 7.1 No proof, no interval arithmetic, no second reader.
- 7.2 Solution 4 with a converged two-sided solver, its full mode count, and its exterior.
- 7.3 Solutions 5 and up at D = 4, and the prediction 4.2.1.
- 7.4 The excess winding number (2.4.4).
- 7.5 Solutions without the rule φ → −φ.
- 7.6 THEIR numbers, other than the periods of solutions 1, 2 (by interpolation, PRIOR_WORK_3.md), and 3 at D = 4.

## 8. Files (`third/`, run inside the folder with `.venv/bin/python`)

- 8.1 Solvers: dn.py, twom.py, two.py (copy; one change in the step acceptance). Search: search.py, summ.py, refine3.py, p4.py.
- 8.2 Checks: cross.py, flux.py, basin3.py. Modes: modesm.py, roots.py, plane.py, axis.py, countm.py, flo.py. Exterior: exteriorm.py. Sequence: seq.py, laws.py, core.py, extrap.py.
- 8.3 Solutions: `sol/P3a_K56.npz` (n = 3, best), `sol/P3c_K32.npz`, `sol/P3a_K40.npz`, `sol/p4_*_K24.npz` (n = 4, field at the center only). Data: `data/`.
- 8.4 M2, M3, N, Q4, R4, v, and w files belong to failed or replaced settings.
