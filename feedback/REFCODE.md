# Reference evolution code and recheck of the near-threshold numerics (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. Labels as in RATIO.md: y = cone, v = ingoing ray, both equal to the initial radius. K = −log ∂_v r, κ = s∂_sK. s* = threshold on a line. All statements are numerical, in double precision, and not certified. One author, no second reader. Scripts and logs: `refcode/`.

## 1. Results

1.1 **The findings of the audit on `review_scan/dn.py` are correct.** The first-cell coefficient is 1/8 and must be 1/12. With one cell left, μ < 1/2 for every g. Two further facts are new here:
- `dn.py` returns "all rays arrived" with K = ∞ on the last ray (Section 2.3).
- With its quadrature, μ ≥ 0.995 is possible only at spheres with r/Δr ≥ 100 (Section 2.2).

1.2 **The defects did not change any main conclusion that I rechecked.** A new code, with other unknowns, a correct center, and an unused field equation as error monitor, gives the same results.

| no. | claim | verdict |
|---|---|---|
| (a) | κ ≥ 2(e^K − 1) at arrival and at interior labels | **CONFIRMED** on 58 lines, to 0.9999 of threshold. Smallest ratio with K ≥ 0.02 **CHANGED**: 1.0054 → **1.0008** |
| (b) | e^{−K} concave along lines; barrier ratio 2.7 to 2.9 on the critical ray | **CONFIRMED**. Margin 0.256. Near threshold the ratio is 2.70 to 2.76 |
| (c) | the gap shrinks at the predicted rate; the trapped sphere forms first | **CONFIRMED** on 45 of 48 lines (47 with clustered grids). Median unresolved band 3.8e−8 at 1001 and 2001 rays |
| (d) | one change of outcome per line | **CONFIRMED** on all 414 lines and 3 two-pulse lines, at the sampled amplitudes |
| (e) | K at arrival is midpoint convex | **CONFIRMED** on 96 pairs at 0.999 and 93 pairs at 0.9999 of threshold |
| (e) | counterexample at interior labels, −0.01365 | **CONFIRMED**, all digits |
| (f) | largest decrease-to-increase ratio 0.9997 | **CONFIRMED** |

1.3 **Plain meaning.** The older codes had real errors at the center. But these errors were small where the campaign used the codes with enough cells. No tested result depends on them. The tests are still samples. They do not prove an inequality, and they do not exclude an interval of naked amplitudes that is shorter than the unresolved band.

## 2. The defects, and a survey of the codes

### 2.1 First cell (`cells.log`, `validate.log`)
Data h = bv, b = 1e−3. Table: rate divided by the exact value b²(v−y)/12.

| code | cell 1 | cell 2 | cell 3 | cell 5 | last cell (2 rays left) |
|---|---|---|---|---|---|
| `dn.py`, `ratio/core.py` | **1.500** | 1.125 | 1.056 | 1.020 | **1.500** |
| `scan/ev.py` (`geom`) | **0.750** | 0.938 | 0.972 | 0.990 | rate 0 with one ray left |
| `review_four/s4.py` | 1.000 | 1.000 | 1.000 | 1.000 | **1.500** |
| `refcode/ref.py` | 1.000000 | 1.000000 | 1.000000 | 1.000000 | 1.000000 |

- `ev.py` has an error of the other sign. It uses g − ḡ, and its first-cell coefficient is 1/16.
- `dn.py` overestimates and `ev.py` underestimates the blueshift near the center. So their agreement is some evidence that this one error is small. It says nothing about errors that they share.

### 2.2 Limit on μ
- With two rays, ḡ = (1+g)/2, so μ = ½ − 1/(2g) < ½. Reproduced: 0.338 where the exact value is 0.499, and 0.50000 where it is 0.958.
- *General form.* The trapezoid rule gives r_jḡ_j ≥ Δr_j g_j/2. So **μ_j ≤ 1 − Δr_j/(2r_j)**. The test μ ≥ 0.995 needs r_j/Δr_j ≥ 100, and μ ≥ 0.99 needs 50. A smaller collapse is seen only when Δr has already become small, or through an overflow.

### 2.3 Validity of the returned state (`overflow.log`, `last.log`)
- *Success with an infinite blueshift.* Data cut at R below the critical ray (the last ray is singular first). Just below its own threshold, `dn.py` returns code 0 with K = ∞ on the last ray and max μ = 0.50 to 0.52. The same occurs on the lines ker, rand1, and rand2 on [0,R].
- *Overflow counted as collapse.* On 11 lines, 9 to 19 of the 23 runs above threshold (offsets 1e−1 to 1e−12) end with code 9 at 401 rays, and 4 to 17 at 1601 rays. On line ker this starts at offset 1e−3. The threshold searches count them as collapse.
- The predictor is tested only for finite values, and the corrected state only at the next step. Both statements of the audit are correct.

### 2.4 Survey

| code | center | order | classifier | unresolved runs |
|---|---|---|---|---|
| `review_scan/dn.py` (used by `pairing/`, `ratio/`, `sharp/`, `sharp2/`, `analytic/`; copies in `atoms/`, `window/`, `order_proof/`) | trapezoid, h at center exact, first cell 1.5 | 2 | μ ≥ 0.995 | code 9; every nonzero code is "collapse" in the threshold searches (`ev_lines.thr`, `core.thr`) |
| `scan/ev.py` | h extrapolated linearly, trapezoid, first cell 0.75 | 2 | μ ≥ 0.99; dispersal if ≤ 4 rays are left | code 9; `bis` counts it as **not** collapse; `lines.py` reports it |
| `lead/ev4.py` (there is no `scan/ev4.py`) | as `ev.py` | 2 | μ ≥ 0.9; dispersal if ≤ 4 rays are left | code 9 |
| `redshift/red.py` | as `ev.py` (imports `geom`) | 2 | μ ≥ 0.99; dispersal if ≤ 4 rays are left | code 9; `pairing/indep.py` counts it as collapse |
| `pairing/jet.py`, `pair.py` | scheme of `dn.py` | 2 | as `dn.py`; `pair.py` stops at μ ≥ 0.9999 | as `dn.py` |
| `ratio/core.py` | scheme of `dn.py` with derivative | 2 | μ ≥ 0.995; NaN also stops | no value returned; in `thr` "collapse" |
| `sharp/gap.py` | `dn.py` and `ev.py`, with a count of cells | 2 | as these, and ≥ 20 cells to the maximum of μ | excluded from the gap, but "collapse" in the bisection |
| `sharp/twofield.py` | scheme of `dn.py` | 2 | μ ≥ 0.995 | "collapse" |
| `sharp2/race2.py` | `dn.py` | 2 | μ ≥ 0.995 | overflow (−2) is counted on the trapped side of the bisection |
| `review_four/s4.py` | 4-point rules, exact first cell; last cell 1.5 | 4 | **none**: only "finite" or "not finite" | every failure is "collapse" |
| `refcode/ref.py` | 4-point rules; correct also with 2 or 3 rays | 4 | three classes (3.4) | belong to no side |

So no earlier code verified a trapped sphere. All of them stop where ∂_v r → 0.

## 3. The reference code (`ref.py`)

### 3.1 Formulation
Double-null coordinates (u,v). The center is the diagonal u = v. Both labels are functions of one uniform variable x, with the same map. Unknowns on each ingoing ray:
- r_x − r_x(u=0);
- X = (rφ)_x;
- k = r_x/(1−μ) = Ω²/(−4r_u). It is positive on both sides of a marginally trapped sphere.

On each cone, from the center: r = ∫r_x, φ = r^{−1}∫X, ϑ = X − r_xφ (= rφ_x), m = ∫ϑ²/(2k), w = 2mk/r², r_u = −r_x(center)·exp∫w, ζ = rφ_u = −∫r_uφ_x.

Evolution:
 (3.1) (r_x)_u = w r_u, X_u = w r_uφ, k_u = kζ²/(r r_u).

- The third equation is the **ingoing** constraint. The older codes obtain g from the **outgoing** constraint on every cone. The new code uses that one on the first cone only.
- So the outgoing constraint is an independent check on every sphere: c = r_x/k − (1 − 2m/r) must be 0. At the center it says k = r_x.
- Nothing is divided by r_x. So the scheme passes through r_x = 0 into the trapped region.

### 3.2 Why this form
- The center stays on a grid point for all time. No ray is dropped and no radius is moved.
- All integrands are smooth in x at the center. ϑ and w vanish there to known order. So one-sided four-point rules keep order 4 in the first cell. For cones with 2 or 3 rays the rule for m uses the known double zero. This removes the factor 1.5.

### 3.3 Integration
Runge–Kutta 4 over two cells. Truncated Taylor series in one parameter give exact derivatives in s up to third order. Grids: uniform, or clustered at the critical ray.

### 3.4 Three classes (`classify`)
Each amplitude is run with N and 2N−1 rays.
- **VERIFIED REGULAR:** all rays arrive, abs(c) < 0.01 on every sphere, and K at arrival agrees to 1 % on the two grids.
- **VERIFIED TRAPPED:** on a cone with a regular center there is a sphere with r_x/k < −0.02 and 1 − 2m/r < −0.02, at least 12 cells from the center. Also abs(c) < 0.01 on all rays up to that sphere on all earlier cones. r_u < 0 holds by construction. Both grids must find it, with radii within a factor 2.
- **UNRESOLVED:** all other runs. They never move a bracket.
- Outer rays that change too fast in one step are dropped in the trapping test. This is exact by causality, because outer rays do not influence inner ones.

### 3.5 What it still shares with the other codes
The labels, the characteristic geometry, and the use of double precision. It shares the idea "Runge–Kutta over two cells, four-point rule" with `s4.py`, but no code. "Verified" means two grids and a small constraint error. It does not mean a computer-assisted proof.

## 4. Validation

### 4.1 Convergence on dispersing data (`validate.log`)
Data v·exp(−((v−1.2)/0.35)²), R = 3. Largest change at four rays from N to 2N−1.

| s/s* | N | change of K | order | change of U(3) | order | max abs(c) | order |
|---|---|---|---|---|---|---|---|
| 0.3 | 129 | 6.5e−7 | | 1.5e−7 | | 1.4e−6 | |
| | 257 | 3.2e−8 | 4.4 | 8.4e−9 | 4.1 | 1.1e−7 | 3.7 |
| | 513 | 1.1e−9 | 4.9 | 4.5e−10 | 4.2 | 8.3e−9 | 3.8 |
| 0.9 | 129 | 1.1e−5 | | 3.6e−6 | | 2.2e−5 | |
| | 257 | 4.9e−7 | 4.5 | 2.0e−7 | 4.2 | 2.0e−6 | 3.4 |
| | 513 | 1.4e−8 | 5.1 | 1.1e−8 | 4.2 | 1.6e−7 | 3.7 |
| 0.99 | 129 | 1.7e−5 | | 9.4e−6 | | 5.3e−5 | |
| | 257 | 7.2e−7 | 4.6 | 5.1e−7 | 4.2 | 3.3e−6 | 4.0 |
| | 513 | 1.9e−8 | 5.3 | 3.3e−8 | 4.0 | 2.7e−7 | 3.6 |

- K agrees with `s4.py` to 1e−9 to 4e−13 (0.3 to 0.99 of threshold).
- Order is lost for data with a corner or a cusp. It is also lost if the last ray is itself singular.

### 4.2 Exact formulas
- *Rate on the first cone* against an ODE integration (relative tolerance 1e−12): relative error 4.1e−7, 2.5e−8, 1.6e−9, 1.0e−10 at 101, 201, 401, 801 rays.
- *Rate near arrival* (RATIO.md 5.1), evolved data at 0.9 of threshold: rate·12/(h_v²(v−y)) in the first cell is 1.086, 0.893, 0.932 at 401 rays and 1.019, 0.970, 0.981 at 1601 rays. The deviation is linear in v − y and goes to 0.
- *Mass* on the outer ray, from its flux: relative error 2.4e−5, 1.2e−6, 7.1e−8, 4.0e−9 at 129 to 1025 rays. Order 4.
- *Weak field at arrival, V = 1.* K₂ from the exact kernel (PAIRING.md 6.1). W₄ from `quick_w4.py`, which has order about 1, extrapolated from 401 to 3201 points.

| data | K₂ exact | K₂ code (401) | W₄ formula, extrapolated | W₄ code (401) | W₄ `s4.py` |
|---|---|---|---|---|---|
| Gauss | 0.1104944361 | 0.1104944360 | 0.0276561 | 0.0276563 | 0.0276563 |
| x | 0.0416666667 | 0.0416666667 | 0.0021418 | 0.0021412 | 0.0021412 |
| x² | 0.0777777778 | 0.0777777778 | 0.0055905 | 0.0055871 | 0.0055873 |
| two opposite | 0.1356247833 | 0.1356247824 | 0.0495953 | 0.0495956 | 0.0495956 |
| sin 12x | 0.7260987372 | 0.7260987010 | 0.80256 | 0.80296 | 0.80299 |

### 4.3 Threshold behavior (`crit.log`, `period.log`)
- *Threshold.* Control pulse: 0.227777427555 at 2001 and 4001 rays. The spectral code gave 0.227777427554514.
- *Echo period* in central proper time from three successive extrema. Single pulse: 3.4455, 3.4455 (3201 rays). Pair of opposite pulses: 3.4450, 3.4449, 3.4452. Known: 3.4455. The first two and the last values differ more, because the solution enters and leaves the critical regime there.
- *Exponent* from the largest central abs(dφ/dU) below threshold, 1−s/s* from 1e−3 to 1e−10, with one periodic term: 0.3739 and 0.3738. Known: 0.374.
- *Exponent* from the radius of the first trapped sphere above threshold: 0.371 and 0.384 (to 1e−10), 0.370 and 0.371 (to 1e−8). This radius depends on the grid by one step, so it is less accurate. These radii are from one grid.

## 5. Recheck

A value counts if two grids pass abs(c) < 0.01 and agree to 2 %. Otherwise it is unresolved.

### 5.1 (a) Inequality κ ≥ 2(e^K − 1)
58 lines: 13 of REVIEW_FOUR.md 6.3, 11 of PAIRING.md, 27 data of the optimizer of REVIEW_SCAN.md, and 7 optimizer chains of REVIEW_FOUR.md 6.2. The coefficients of these chains were not stored. I reran the chains, and they gave the same minimum. Exact derivatives in s, spheres at least 3 cells from the center.

| 1−s/s* | lines | min, K ≥ 1e−6 | min, K ≥ 0.02 | same, at arrival | min, K ≥ 0.3 | same, at arrival |
|---|---|---|---|---|---|---|
| 0.5 | 58 | 1.0000 | 1.0009 | 1.0096 | – | – |
| 0.1 | 57 | 1.0000 | **1.0008** | 1.0096 | 1.0418 | 1.150 |
| 1e−2 | 58 | 1.0000 | 1.0008 | 1.0097 | 1.0328 | 1.146 |
| 1e−3 | 58 | 1.0000 | 1.0008 | 1.0097 | 1.0320 | 1.149 |
| 1e−4 | 58 | 1.0000 | 1.0008 | 1.0099 | **1.0319** | 1.149 |
| 1e−6 | 14 of 15 | 1.0000 | 1.0018 | 1.0097 | 1.107 | 1.148 |
| 1e−8 | 13 | 1.0000 | 1.0109 | 1.0145 | 1.107 | 1.232 |

- **CONFIRMED.** No ratio below 1 on any grid, also not on the coarse ones. The smallest is 1 + 4e−7, at K = 1e−6.
- The line of the old minimum (chain e36, 0.9): 1.0053 to 1.0054 on three grids. Old value 1.0054. CONFIRMED.
- **CHANGED:** the smallest value with K ≥ 0.02 is 1.0008, and with K ≥ 0.3 it is 1.032 (old: 1.0054 and 1.087). Data: `log1_M_0.001_0`, at (y,v) = (0.970, 0.999) and (0.994, 0.9996), near the end of the domain. So the old values were minima of a sample. The new ones are also not bounds.
- The two log lines of RATIO.md 5.4 at 1e−6: 801 and 1601 rays agree, minimum 1.00006 and 1.0003 (K ≥ 1e−6). This confirms REVIEW_FOUR.md 6.2.1, now on two grids.
- In the last column some lines have no agreement to 2 % (between 4 and 9 of them per row). The reason is that the ray at which K passes 0.3 moves from grid to grid. All these values are above 1.

### 5.2 (b) Concavity and barrier ratio
Same lines, exact third-order series.

| 1−s/s* | min of 1 − K_s²/K_ss, all labels | same, at arrival | abs(K_sss)/K_ss^{3/2} on the critical ray |
|---|---|---|---|
| 0.5 | 0.785 | 0.785 | 2.20 to 3.29 |
| 0.1 | 0.482 | 0.516 | 2.67 to 3.41 |
| 1e−2 | 0.346 | 0.446 | 2.67 to 3.36 |
| 1e−3 | 0.299 | 0.427 | 2.67 to 3.02 |
| 1e−4 | 0.273 | 0.423 | 2.66 to 2.93 |
| 1e−6 | 0.258 | 0.422 | 2.70 to 2.76 |
| 1e−8 | **0.256** | 0.421 | 2.73 to 2.75 |

- **CONFIRMED.** Old margins: 0.256 and 0.42. K_ss > 0 on every sphere with K > 1e−9 on every grid.
- *Domain error of `quick_barrier.py`.* With R = 4.5 in place of 3, its first line has ratio 3.04, 2.97, 2.70, 2.68, 2.73, 2.74, 2.74 at 1−s/s* = 0.5 to 1e−8. The critical ray moves from 1.84 to 3.01.
- In the last two rows I left out lines whose first singular ray is the end of the domain (three lines with the third echoing solution, and the two log lines at 1e−6). This is ordinary collapse of cut data. The ratio there is 2.11 to 2.86, and the smallest concavity margin at arrival is 0.27.
- The value on the critical ray still has a visible spread. A constant limit is not shown.

### 5.3 (c) Last verified regular and first verified trapped amplitude
48 lines of `sharp/gap.py`, 14183 tested amplitudes. r and b = relative distance of the two amplitudes from the threshold of the finer grid. Band = r + b. The band includes the shift of the threshold between the two grids. The old gap did not include it.

| grid (rays) | lines with both sides verified | median r | median b | median band | median factor from the previous grid |
|---|---|---|---|---|---|
| uniform 251, 501 | 44 | 6.1e−6 | 1.0e−5 | 1.7e−5 | |
| uniform 501, 1001 | 45 | 3.7e−7 | 3.4e−7 | 7.4e−7 | 25.5 |
| uniform 1001, 2001 | 45 | 1.8e−8 | 2.4e−8 | **3.8e−8** | 18.7 |
| uniform 2001, 4001 | 10 of 10 (selected lines) | 2.2e−9 | 1.6e−8 | 1.9e−8 | 6.4 |
| clustered 1001, 2001 | 47 | 2.7e−7 | 2.7e−8 | 2.5e−7 | 26 |

- **CONFIRMED.** Predicted factor per doubling: 20.5. Old median gap at 2000 cells: 3.0e−8 and 4.2e−8.
- The band became smaller on every line at every doubling of the uniform grid. No verified run was on the wrong side of the threshold.
- The factor 6.4 in the fourth row is from ten lines. Some of them (for example ker, rnd9, inner) were selected because their trapped side converges slowly. On control, the regular side falls by 18 and the trapped side by 2.6.
- *Slow lines.* On ker and rnd9 the trapped side falls by 2 to 3 per doubling, as in SHARP.md 6.2.2. With a clustered grid it is 130 and 170 times smaller (5.2e−5 → 3.9e−7, 1.4e−5 → 8.1e−8). So this is an effect of the grid.
- *Best band per line* at 1001 and 2001 rays: median 3.5e−8. Above 1e−5: rough profiles with p = 0.8, 1.05, 1.2 (1.4e−3, 1.4e−4, 3.6e−5), and the two log profiles (3.4e−5, 3.7e−5). The log profiles were unresolved before; they still have single unresolved runs farther out.
- **UNRESOLVED:** the profile with p = 0.3.
- *Trapped sphere first.* On these 47 lines the first verified trapped amplitude has a trapped sphere on a cone whose center is regular. So SHARP2.md 1.10 is **CONFIRMED** in this sense. I did not recompute the interval fractions "2 % to 55 %".

### 5.4 (d) One change of outcome per line
- *All 414 lines* (400 random lines of `adv.py`, L1 to L14), and the two-pulse lines q = 1.03, 1.08, 1.2. 121 amplitudes per line, 0.1 to 3 times the threshold, half of them at offsets 1e−4 to 0.3.
- 50457 runs. **Exactly one change on each of the 417 lines.** 349 runs (0.7 %) were unresolved at first. Finer or clustered grids resolved all of them, and each has the class of its side. **CONFIRMED.**
- Limit: a window between two sampled amplitudes would be missed (spacing 5.8 % far from the threshold).
- *Two naked amplitudes on one line* (`twopulse.log`), q = 1.08, 1201 and 2401 rays:

| amplitude | class | first trapped cone |
|---|---|---|
| s_R(1 − 1e−7), s_R = 0.90583 | regular | – |
| s_R(1 + 1e−7) | trapped | outer pulse |
| b(1 − 1e−7), b = 1.0000000 | trapped | y = 4.90, r = 0.27 |
| b | **unresolved** | – |
| b(1 + 1e−7) | trapped | y = 2.03, r = 0.001 |

- So both sides of b are trapped, but by different regions. The first trapped cone jumps from 4.90 to 2.03. ANALYTIC.md 7.1 is **CONFIRMED**. The amplitude b itself can never be verified by such a code. "One change of outcome" therefore does not mean "one naked amplitude".

### 5.5 (e) Midpoint convexity
- *Arrival.* Pairs, each datum at 0.9, 0.99, 0.999, and 0.9999 of its own threshold: 40 random pairs, 40 pairs of nearby data (relative distance 0.04 to 0.4, so the chord is almost tangent to the boundary), and 16 pairs of echoing profiles. Gap (K₁+K₂−2K_m)/(K₁+K₂), all rays.

| pairs | resolved at 0.9999 | smallest gap, all rays | K ≥ 0.02 | K ≥ 0.3 |
|---|---|---|---|---|
| random | 40 of 40 | 3.8e−5 | 6.7e−4 | 0.31 |
| nearby | 40 of 40 | 3.5e−8 | 4.1e−8 | 3.1e−7 |
| echoing | 13 of 16 (16 of 16 at 0.999) | 2.9e−3 | 2.9e−3 | 9.9e−3 |

- Three echoing pairs do not pass the error test on two grids at 0.9999. They are unresolved there.
- No negative value at any resolution. **CONFIRMED** on this sample. The small gaps of nearby pairs are proportional to the square of the distance. They are the same on both grids to 5 %.
- This is not a search. REVIEW_PAIRING.md made searches with `dn.py`; I did not repeat them.
- *Interior labels* (ATOMS.md 3.2): −0.01365 at y = 1e−8, 0.00088 at 1e−7, 0.01843 at 1e−6, 0.0792 at 1e−3, and 0.2132 at arrival. The values are the same at 601, 1201, and 2401 rays, with abs(c) ≤ 2e−6. **CONFIRMED.** K is not convex at interior labels.

### 5.6 (f) Largest decrease-to-increase ratio (`pm.log`)

| 1−s/s* | 801 | 1601 | 3201 rays | old |
|---|---|---|---|---|
| 1e−4 | 0.92193 | 0.92193 | 0.92193 | 0.92193 |
| 1e−6 | 0.99228 | 0.99228 | 0.99228 | 0.99228 |
| 1e−8 | 0.99915 | 0.99915 | 0.99915 | 0.99915 |
| 1e−9 | 0.99968 | 0.99970 | 0.99970 | 0.99971 |

**CONFIRMED.** So there is no bound M ≤ cP with c < 1.

## 6. Which numerical claims can be used

6.1 **Safe** as numerical statements on the tested data:
- κ ≥ 2(e^K − 1) at all labels, and concavity of e^{−K} along lines, to 1e−4 from threshold on 58 lines and to 1e−8 on 13 lines.
- One change of outcome on the 414 lines and three two-pulse lines, at the sampled amplitudes.
- Trapped spheres on the upper side down to the listed distance b, on 47 lines.
- The interior-label counterexample, and the ratio 0.9997. Both are strict sign or size statements far above the error.
- Threshold values, echo period, and exponent.

6.2 **Changed:**
- 1.0054 (K ≥ 0.02) → 1.0008, and 1.087 (K ≥ 0.3) → 1.032. The numbers are not margins.
- The statement "3 lines unresolved" in SHARP.md 6.2.3 → 1 line.
- The slow decrease of the gap on ker and rnd9 is a grid effect, now shown directly.

6.3 **Must be labeled unresolved:**
- Every amplitude inside the band of its line. An interval of naked amplitudes shorter than the band (median 3.8e−8, up to 1.4e−3 on rough data) is not excluded.
- The profile with p = 0.3, and data that are only C⁰.
- Any dispersal verdict of `dn.py` with infinite or very large K on the last ray. Any collapse verdict that rests on code 9 or on a non-finite value alone.
- A constant limit of the barrier ratio.

6.4 **Rule for later work.** Use `classify` for outcomes. Do not use μ ≥ 0.995 as proof of a trapped sphere. If `dn.py` must be used, reject runs with a non-finite K at arrival, and do not use rays with fewer than about 20 cells.

## 7. Not checked

- 7.1 Searches (optimizers) with the new code. All lines come from older searches, so data that exploit a weakness of the new code were not sought.
- 7.2 General directions at interior labels, Hessian eigenvalues, Taylor coefficients of W (ANALYTIC.md 1.4), and convexity of √(v−y−r).
- 7.3 The fractions in the race test of SHARP2.md, and P > 1 of ANALYTIC.md 7.3.
- 7.4 The thresholds 0.01, 0.02, and 12 cells in the classes are choices. I did not vary them.
- 7.5 `indep2/sem.py` and `ordering/evo.py` (spectral codes) are not in the survey table. They use the outgoing constraint. Their center rule is of high order.
- 7.6 One run of `outcomes.py` stopped early. It was restarted, and all lines are complete.

## 8. Files (`refcode/`, run after `. ./env.sh` with `$PY`)

ref.py (code, classes), crit.py (threshold search, critical ray), lines.py (data). validate.py, w4c.py, cells.py, overflow.py, last.py, period.py (Sections 2 and 4). ab.py, ab_extra.py, sumab.py, chains.py (5.1, 5.2). gap.py (5.3). outcomes.py, retry.py, twopulse.py (5.4). convexity.py (5.5). pm.py (5.6). sumrest.py (summary of 5.3 to 5.5). Tables: `*.jsonl`, one line per run, resumed if a script is started again. t0.py and t1.py are first tests. Total size about 5 MB. crit.log was made before a change of the threshold search (runs with fast outer rays were first rejected); period.py uses the final version.
