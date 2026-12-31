# Search for a return to dispersal at larger amplitude (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. Scripts, tables, and logs: `window/`. One author, no second reader. All numerics are double precision and not certified.

## 1. Verdict

1.1 **NO WINDOW IN SEARCHED REGION.** A window means collapse at s₁ and dispersal at s₂ > s₁ on one line s·h₀. The region and the detection limits are in Section 3. This is not a proof.

1.2 Three lines first showed a second change of outcome, in one code only, within 2e−6 of the threshold. The second code does not confirm it at 800, 1600, or 3200 rays. I count these runs as unresolved, not as windows (Section 5).

1.3 **Main numbers.**

| quantity | value | value at a window or violation |
|---|---|---|
| threshold curves followed, 400 rays | 82 planes of data, 78,484 lines | |
| jumps of the threshold, or two different roots on one line | 0 | at least 1 |
| changes of the critical ray along the curves ("corners") tested | 412 | |
| largest jump of ln s* at a corner, dn.py | 8.4e−13 | the size of the window |
| direct scans in s | 9,840 lines, 3,237,360 runs, all with one change | 3 changes |
| steepest threshold curve in the three-parameter family of LEAD.md | slope 3.733 | infinite |
| smallest κ/(2(e^K−1)), K ≥ 2.4 | 4.48 | negative |
| smallest κ/(2(e^K−1)), all searches | 1.011 | negative |

1.4 **Plain meaning.** More amplitude did not bring back dispersal in any resolved test. The places where this was most likely were tested directly: two regions that are critical at the same time, and data close to the second echoing solution. A very narrow window close to a threshold is still possible.

## 2. Method

2.1 **Symbols.** s* = threshold on a line. v = initial radius of an ingoing ray. v_c = critical ray. K = blueshift integral on a ray at its arrival at the center. κ = dK/d ln s. N = number of rays. I = inner pulse, O = outer pulse.

2.2 **Threshold curve in a plane (`fold.py`).** Take two profiles B₁ and B₂. The line of angle α is s(cos α·B₁ + sin α·B₂). α in [0,π) covers all ratios and both signs. s*(α) is found by bisection.
- 2.2.1 If the threshold curve turns back in s, then some lines have three roots. A bisection that follows the curve must then jump from one branch to another. So a window on a connected threshold curve gives a jump of s*(α).
- 2.2.2 Angle grid: 1°. Intervals are halved until |Δ ln s*| ≤ 0.002, or until the width is below 1e−11. An interval that stays above 0.002 is a jump. On each line of the 1° grid and at each new midpoint, the root is found from the left and from the right neighbor, and the two roots are compared.
- 2.2.3 *Corners.* If v_c changes by more than 0.08 between neighbors, α is bisected to a width of about 3e−14. The jump of ln s* there is measured. These are the double thresholds, where the referee expects a window if one exists. The step 0.002 does not limit the test there.

2.3 **Direct scans.** On each plane: 120 angles, s from 0.3 s* to 3 s* in steps of 0.7 %, 320 rays. These scans also see isolated regions that are not connected to the main curve.

2.4 **Where a window can be.** The inner region does not depend on the outer data. If it collapses, the outcome is collapse. So a window can lie only between s* and the threshold of the inner rays.

2.5 **Codes.** `dn.py` = the referee's scheme. `ev.py` and `red.py` = the author's scheme (author of SCAN.md). They differ in unknowns, step rule, and treatment of the center.

2.6 **Classifier.** Dispersal: every ray of the domain reaches the center. Collapse: max μ ≥ 0.995, or the run stops with a non-finite value. The second case needs care (Section 5.3).

## 3. Region searched

3.1 **Planes, 400 rays** (`out/`, `fold_400.log`). Pulse (c,w) = Gaussian in φ with center c and width w, scaled to its own threshold.

| set | planes | content | corners | steepest slope of ln s*(α) |
|---|---|---|---|---|
| two pulses | 32 | I = (1, 0.3); O with c = 1.6, 2, 2.5, 3, 3.5, 4, 5, 6.5 and w = 0.15, 0.3, 0.6, 1.2 | 105 | 0.997 |
| critical pulse inside the main pulse | 6 | I = (0.3,0.08), (0.45,0.1), (0.6,0.15); O = (1,0.3), (1.5,0.5) | 39 | 0.970 |
| oscillating outer packet | 12 | c = 2.5, 3.5, 5; wave number 4, 9; two phases | 50 | 0.956 |
| three to five pulses | 20 | random centers, widths, and signs; inner group against outer group; each member at 0.7 to 1 of its own threshold before the sum | 110 | 1.502 |
| near the second echoing solution | 12 | planes through the two ends of the jump curve, (1.9448,1.8328) and (1.104,0.9656), six directions each; extra angles down to 1e−7 from the end | 108 | 3.708 |

- 3.1.1 Total: 82 planes, 78,484 lines, 6,456,924 runs. **Jumps: 0. Lines with two roots: 0.**
- 3.1.2 Direct scans (2.3): 9,840 lines. Every line has exactly one change.
- 3.1.3 The ends in the last row come from 1500 and 3000 rays of another code. The end in my discretization can differ by about 1e−3 in the coordinates (i,j). So the planes pass near the end and not through it.

3.2 **Resolution of the curves.** 21 of the 82 planes were repeated with 800 rays (7,730 lines, 67 corners). No jump and no second root. The steepest slopes agree with 400 rays to 0.03 or better, for example 3.7084 against 3.7079. The angle grid is 3° and the step limit 0.005 in this repetition, so it counts fewer corners.

3.3 **Smallest detectable window, relative width in s.**

| place | limit |
|---|---|
| on a threshold curve, away from corners | 0.002 (0.005 at 800 rays) |
| at a corner, broad pulses | about 1e−7, from the range of non-finite stops |
| at a corner, narrow far outer pulse (w = 0.15 or 0.6, c ≥ 5) | about 1e−4 (5.3) |
| isolated region, not connected to the curve | 0.7 % in s, and only on the 9,840 scanned lines |

The jumps at corners are below 1e−12. This is the precision of the discrete problem. It is not the physical detection limit.

## 4. Results at corners

4.1 **Two codes, two more resolutions** (`check.py`, `check.csv`). For the widest corner on each of 76 planes: `dn.py` and `ev.py`, 800 and 1600 rays, 304 cases.
- 4.1.1 The corner was found again in all cases except the planes in_0.6_1.5_0.5 and three_7. Both codes at both resolutions lose it there.
- 4.1.2 The largest jump of ln s* is 9e−11, about the bisection tolerance 1e−10 of the starting points.
- 4.1.3 The codes do not always select the same corner if several are close together. So I do not compare the corner positions one by one.
- 4.1.4 2,960 lines beside these corners (offset 10^−1.5 to 1e−6 in α, 800 rays) were tested at 54 values of s, at distances 0.3 to 1e−7 from s*. 2,957 lines have one change. The other three are in Section 5.

4.2 **Shape of the curve at a corner.** At 409 of the 412 corners (400 rays), the slopes on both sides agree to 0.002 at the distances 1e−5 and 1e−7 in α. So the curve has no visible kink there. I did not examine the other three. This agrees with the sign found in SCAN.md 2.3 and with an exponent p < 1. With the opposite sign, the curve would turn back. FORMAL: I did not derive the sign.

4.3 **Larger domain.** 41 lines, one from every second plane, on a domain 1.5 times larger with 1200 rays. Runs at 0.9, 0.99, 0.999, and 0.9999 of s* all disperse. s* changes by −1.2e−3 to +7e−5; ray density doubles in the same test, so this includes the discretization error.

## 5. Near-threshold runs that are not resolved

5.1 **What appeared.** `ev.py` at 800 rays dispersed at one sampled s above s* on three lines: planes two_5_0.15, two_6.5_0.15, and two_6.5_0.6. The distance is at most about 2e−6. For the two runs that I listed, max μ is 0.976 and 0.977, and the neighbors stop with μ between 0.98 and 0.996.

5.2 **Recheck** (`bad.py`, `bad2.py`): 300 values of s at distances 1e−8 to 1e−4 above s*.

| rays | ev.py: dispersing runs above s*, sum of the 3 lines | largest distance | dn.py |
|---|---|---|---|
| 800 | 2 | 6e−7 | 0 |
| 1600 | 2 | 6e−8 | 0 |
| 3200 | 1 | 6e−7 | 0 |

- 5.2.1 The runs are isolated, and they occur on different lines at different resolutions. All have max μ between 0.975 and 0.979, far above the usual peak 0.53 of a dispersing near-threshold run. `bad.py` finds one more short interval on two_6.5_0.6 at 3200 rays, between 2e−8 and 3e−8 above s*.
- 5.2.2 Likely cause: a horizon smaller than the ray spacing. The rays pass the center before μ reaches 0.995. I did not prove this. The effect does not vanish at 3200 rays.
- 5.2.3 So these runs neither prove a window nor exclude one of relative width below about 2e−6.

5.3 **A limit of dn.py.** Just above s*, `dn.py` often stops with a non-finite value and not with μ ≥ 0.995. I count this as collapse.
- 5.3.1 Control pulse, 400 rays: only at distances below about 3e−8.
- 5.3.2 The three lines of 5.1: up to 5e−4. With max μ < 0.9 before the stop: up to 5.5e−5 (800 rays) and 3.4e−5 (1600 rays).
- 5.3.3 `ev.py` has no non-finite stop with max μ < 0.9 on these lines. It supports collapse there.
- 5.3.4 In the direct scans, 260 of 3,237,360 runs are non-finite stops with max μ < 0.9. They count as collapse.

## 6. Optimization

6.1 **Steepest threshold curve** (`climb.py`). CMA-ES maximizes |∇ ln s*| on the unit sphere of coefficients. A turning point needs an infinite value. The margin is 1/√(1+slope²). It must reach 0.

| family | seeds | largest slope | margin | same data, 800 and 1600 rays |
|---|---|---|---|---|
| three-parameter family of LEAD.md | 4 | 3.7323 in all 4 | 0.259 | 3.7328, 3.7330 (3200: 3.7330) |
| 7 pulses, centers 0.25 to 4, width c/3 | 4 | 4.42 | 0.221 | 4.415, 4.413 |
| 8 pulses of width 0.15, centers 1 to 4.5 | 4 | 1.53 | 0.547 | 1.53, 1.53 |
| 8 pulses of width 0.35, centers 1 to 4.5 (family of SCAN.md 2.4.2) | 4 | 7.59 | 0.131 | 7.583, 7.585 |

- 6.1.1 In the three-parameter family all seeds find the same maximum. So this looks like the true maximum, and it is finite.
- 6.1.2 The last family gives 0.131. SCAN.md had 0.24. The seeds give 6.90, 7.59, 7.48, and 7.46. I do not claim that this is the minimum margin. These pulses overlap strongly and nearly cancel (s* is about 7 in units of single thresholds). This makes the slope large without a dynamical cause.
- 6.1.3 The plane of steepest slope was followed for each of the 16 results, |α| ≤ 0.15, step limit 0.001. No jump and no second root.

6.2 **Slope of K** (`kap.py`). This quantity does not depend on a basis. CMA-ES minimizes ρ = κ/(2(e^K−1)) over rays. Monotone K needs ρ ≥ 0. The stronger claim (E) of REDSHIFT.md needs ρ ≥ 1.
- 6.2.1 Families: one pulse with 5 oscillating pairs; 9 shells out to 11.5; 10 profiles near the center; pulses with one steep and one gentle side; the three-parameter family with 5 pulses; 5 packets with free centers, widths, and wave numbers. Three seeds each, 72 searches of about 1,020 data.
- 6.2.2 Smallest values, evaluated again with `dn.py` and `red.py` at 3200 rays on a grid clustered at the critical ray:

| condition | smallest ρ | code difference, largest of 18 |
|---|---|---|
| s with max K = 1.5, rays with K ≥ 1.2 | 1.923 (κ = 8.9) | 0.12 % |
| s with max K = 3, rays with K ≥ 2.4 | 4.484 (κ = 90) | 1.7 % |
| s = 0.99 s*, rays behind the critical ray, K ≥ 0.05 | 1.026 | 0.01 % |
| s = 0.9999 s*, same rays | 1.045 | 0.01 % |

- 6.2.3 The referee had no admissible data at K ≥ 3 and 2.337 at K ≥ 1.5. The first two rows extend this. They show ρ growing with K. At a turning point κ would go to 0 at large K. The searches go the opposite way.
- 6.2.4 The last two rows test the effect of a nearly critical inner region on later rays. No negative response was found.

6.3 **K beside corners** (`kcorner.py`). 462 lines at 400 and 800 rays: at the corner, at ±0.001 and ±0.03, and at the steepest point of each curve. 200 values of s from 0.1 s* to (1−1e−6)s*.
- 6.3.1 K never decreases between neighboring values of s, on any ray outside the central 4 % of the rays.
- 6.3.2 Smallest ρ at 800 rays with K ≥ 0.02: 1.011. At 400 rays five lines give smaller values (0 to 0.38) at K = 16 to 104. All five have ρ ≥ 1.012 at 800 rays. The cause is a singular ray between two grid rays, the error that the referee described.
- 6.3.3 K is also convex in s² in every test with K ≥ 0.02 and 1−s/s* ≥ 1e−4. Closer to s*, second differences are rounding noise.

6.4 No turning point was found. So the question whether K stays monotone beside one did not arise.

## 7. Not checked

- 7.1 Windows below the limits in 3.3, in particular within about 1e−4 of s* for narrow far outer pulses. A grid that is clustered at both critical rays would lower this limit.
- 7.2 Isolated regions of collapse or dispersal that are smaller than the scan spacing.
- 7.3 The exact end point where the second echoing solution appears. A tuned approach was not made here.
- 7.4 Thresholds with three simultaneous critical regions, except where the random planes pass near one.
- 7.5 61 of the 82 planes have no complete repetition at 800 rays. For most of them only the widest corner was repeated.
- 7.6 Data that are not in these families, rough data, and collapse outside the domain.
- 7.7 The optimizations are local searches with 3 or 4 seeds.
- 7.8 No proof of any sign.

## 8. Files (`window/`, run inside the folder with `.venv/bin/python`)

- 8.1 `fold.py`, `foldw.py`: threshold curves and direct scans; one file per plane in `out/`.
- 8.2 `check.py`, `bad.py`, `bad2.py`, `last.py`: rechecks (Sections 4 and 5).
- 8.3 `climb.py`, `kap.py`, `kcorner.py`: Section 6. `t2.py`: 5.3.1.
- 8.4 `dn.py`, `ev.py`, `red.py`: unchanged copies.
- 8.5 Results: about 5 MB. The Python environment `.venv` has 175 MB and can be deleted.
