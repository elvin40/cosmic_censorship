# The end point of the jump curve (2026-12-29)

> **Prior-work note (2026-12-29, from PRIOR_WORK_3.md Section 1).** The second echoing solution is ANTICIPATED by the public repository nmoinvaz/choptuik-large-d (eleven echoing solutions in D dimensions; unrefereed). Do not present it as new.


Model: spherically symmetric Einstein–massless real scalar field, 4 dimensions, Ric = 2 dφ dφ. One author, no second reader. All numerics are double precision and not certified. Scripts and data: `lead/`.
Labels: PROVED (complete argument here), FORMAL (argument with an unproved step), NUMERICAL ONLY, REFUTED.

## 1. Results

1.1 **Notation.** u = proper time at the center. u* = time of the singular point O. T = −log(u*−u). r_C = radius of the past light cone C of O, t = −log r_C, x = r/r_C. h = ∂_r(rφ), so h = φ at the center. φ_c = φ at the center. a = μ/(1−μ) on C, ⟨·⟩ = mean over t. "Threshold solution" = the known solution of period 3.4455. c = direction on the 2-sphere of parameter directions, A = amplitude. (i,j) = the direction coordinates of `examples/thrmap.py`, N = number of ingoing rays.

| no. | statement | label |
|---|---|---|
| 1.2 | The topological argument is correct in the form 2.2: continuity of the echo phase on the whole threshold set is impossible for three or more parameters. By itself it does not force a new state. A discontinuity from two separate collapse events is enough. | PROVED from the Borsuk–Ulam theorem (genus form), given the listed hypotheses |
| 1.3 | An **end** of the jump curve, where the jump of u* goes to zero, cannot be a datum that approaches the threshold solution. | FORMAL (2.5) |
| 1.4 | The jump curve is real and its end is real. End: (i,j) = (1.9444, 1.8322) at N = 1500 and (1.9448, 1.8328) at N = 3000. Direction (0.8884, 0.3341, 0.3148), A = 2.718. | NUMERICAL ONLY |
| 1.5 | **Near the end the evolution approaches a second discretely self-similar solution.** After half a period φ → −φ. Half period 3.84 ± 0.02, so **P = 7.68 ± 0.04**. It is not the threshold solution, and it is not continuously self-similar. | NUMERICAL ONLY, two resolutions |
| 1.6 | Its center field swings by 8.21 per half period. This is the "drift by 8.5". | NUMERICAL ONLY |
| 1.7 | It has three growing modes besides symmetries: rates about 2.9 to 3.0, 1.6 to 1.8, and 1.1 to 1.2 per unit of t. | NUMERICAL ONLY; the count relies on 4.4 |
| 1.8 | Its smooth exterior shows no trapped sphere and μ decreases outward. So it appears to be naked. | NUMERICAL ONLY |
| 1.9 | A boundary value solver did **not** converge to it. The evidence is evolution only. | open, see 4.6 |

1.10 **Plain meaning.** The known threshold solution appears not to be the only smooth echoing solution of this model. A second one with a period 2.23 times longer appears when three parameters are tuned instead of one. It is much more unstable, so it supports the open lemma and does not contradict it.

## 2. The topological argument

2.1 **Hypotheses.** V = a 3-dimensional linear space of smooth data, seen up to a fixed ingoing ray v₁. D = data whose evolution is regular until v₁ reaches the center. T = data with a trapped sphere before that. D and T are open and disjoint. Both are invariant under φ → −φ. D contains a neighborhood of 0. Ω = the component of D ∩ V that contains 0.
- (H1) Ω is bounded. (Every direction must leave Ω at a finite amplitude. All 181 sampled directions do. It is not proved.)
- (H2) Every datum in ∂Ω approaches the family of threshold solutions. The known family is {phase in the circle ℝ/P₀} × {field shift in ℝ}; the scale is the same as the phase.
- (H3) The phase q: ∂Ω → ℝ/P₀ is continuous.

2.2 **Theorem.** (H1), (H2), and (H3) cannot hold together. PROVED:
- ∂Ω contains no point of D (it would be interior to a component) and no point of T (T is open and disjoint from D). So ∂Ω consists of threshold data.
- φ → −φ maps ∂Ω to itself and q to q + P₀/2, because the threshold solution has this symmetry. So e^{2πiq/P₀} is an odd continuous map from ∂Ω to the circle.
- The boundary of a bounded symmetric open neighborhood of 0 in ℝⁿ has genus n. So for n = 3 it has no odd continuous map to the circle. ∎
- This version needs no unique threshold on each line, and no continuous tuned amplitude. The original version with A(c) is the special case in which ∂Ω is a graph over the sphere.

2.3 **Target space.** The field shift is a second coordinate in ℝ, and it is odd. ℝ can be contracted, so it adds no obstruction and removes none. The map to the circle alone is sufficient.

2.4 **What it does not force.** (H2) can hold everywhere while (H3) fails. Cause: the stable manifold of the threshold solution returns near itself.
- 2.4.1 Let Σ₁ = data whose first focusing event is critical. On its dispersal side the evolution continues, and a second event can be critical later: Σ₂. Σ₂ ends on Σ₁ along a curve. There u* and the phase jump by finite amounts, and every datum still approaches the threshold solution.
- 2.4.2 If this curve is closed, for example around a disc K and its mirror image −K, everything is consistent. The phase from the outside then has odd winding on the boundary of K, and the phase inside K has winding 0. So **the minimal conclusion is: either a threshold datum with another end state, or a jump between two collapse events.**
- 2.4.3 Check with the data of `examples/data/thrmap5.jsonl` (`wind.py`): 28 closed grid loops around the jump region have winding 1, with every phase step below 0.2 P₀.

2.5 **Why an end of the curve is special [FORMAL].** Suppose the datum p at an end approaches the threshold solution. Near p, Σ₁ is a smooth surface, and u* and the phase are continuous on it. The exterior of the threshold solution has max μ = 0.335 at all small scales. So after a near-critical first event no second event can occur in the small-scale region, uniformly near p. But the gap of u* tends to 0 at p. Contradiction. So p has a different end state, or p has none. The unproved step is the uniform control of the exterior for nearly critical data.

2.6 **Correction of the count in the brief.** The threshold set has codimension one. On a 2-parameter family of threshold data, isolated points are met by states with **three** growing modes in total. States with two growing modes occupy curves there.

2.7 **SCAN.md 3.2.** Same geometry, different place. There the line crosses the surface "inner event critical" inside the region of collapse. So the first trapped sphere jumps from the outer to the inner location. It is the surface Σ₁ continued behind an outer collapse. It is ordinary two-event behavior, with no special state.

## 3. Jump curve and end point

3.1 **Codes.** `ev2.py` (rays with fixed labels, no change of grid) and `ev4.py` (the same with step sizes that depend smoothly on the data). A ray is dropped discontinuously in `thrmap.py` and `ev2.py`. This makes the outcome discontinuous in A at a relative level near 1e−8 and gave false thresholds close to the end point. `ev4.py` removes this: outcomes are ordered down to changes of 1e−18 in the restart parameters.

3.2 **Structure.** On one side of the curve the first event is critical. On the other side it disperses and a second event is critical. The critical ingoing rays are different, for example v = 3.35 and 5.52 at j = 1.80.

| j | 1.76 | 1.78 | 1.80 | 1.82 | 1.829 | 1.831 | 1.8316 | 1.8320 | 1.8322 |
|---|---|---|---|---|---|---|---|---|---|
| gap of u*, N = 1500 | 0.455 | 0.340 | 0.208 | 0.083 | 0.0289 | 0.0107 | 0.0052 | 0.0014 | 0.0001 |
| gap of u*, N = 3000 | | | | | 0.0347 | 0.0181 | | 0.0089 | |

- 3.2.1 N = 3000 also gives 0.0139 at 1.8315 and 0.0036 at 1.8325. The end moves by 0.0006 in j from N = 1500 to 3000. Second-order extrapolation gives (1.9449, 1.8330). Beyond the end, u* and v are continuous in i.
- 3.2.2 EXAMPLES.md 5.4.2 put the end near j = 1.8268, A = 2.724, with a last jump of 0.05. That is a point on the curve before the end.

3.3 **Continued zoom.** At the end point double precision allows about 10 units of T. I then took the outgoing slice of the best run, at T = 1.6, 6.5, and 10.3, and started a new 3-parameter family from each slice. Each family again has a jump curve with an end. This avoids quadruple precision.

| extremum of φ_c | −3.87 | +4.37 | −4.00 | +4.21 | −4.00 | about +4.1 |
|---|---|---|---|---|---|---|
| T | 3.02 | 5.98 | 9.82 | 13.65 | 17.47 | 20.8 to 21.0 |

- 3.3.1 For N = 3000 in the last stage: 4.21 at 13.65, −4.00 at 17.43 to 17.48, 4.08 at 20.84. The last interval depends on u*.
- 3.3.2 max μ is 0.54 to 0.55 in every swing.

## 4. The state at the end point

4.1 **Test of repetition** (`field4.py`). For the run closest to the end I minimized the rms of h(T+H,x) + h(T,x) − const over 0 ≤ x ≤ 1, with free H, constant, and reference ray.

| N | window in T | H (in T) | H (in t) | constant | rms | rms of h (constant removed) |
|---|---|---|---|---|---|---|
| 1500 | 11.4 to 16.8 | 3.84 | 3.852 ± 0.002 | 0.204 | 0.0081 | 0.78 |
| 3000 | 11.4 to 16.8 | 3.84 | 3.857 ± 0.004 | 0.204 | 0.0069 | 0.78 |
| 1500 | 12.2 to 17.6 | 3.84 | 3.859 ± 0.008 | 0.208 | 0.0104 | 0.78 |

The constant is the free field shift. The grid step of H is 0.02. So the full profile repeats with a sign change to about 1 %. The fields from N = 1500 and 3000 agree to rms 0.001 or better.

4.2 **Comparison with the candidates** (`drift.py`).

| candidate | prediction | measured | verdict |
|---|---|---|---|
| self-similar, n = 1 | dφ_c/dT = 0.759, constant; one growing mode | 1.66 to 2.87 between extrema, mean 2.15, then the sign reverses | REFUTED |
| self-similar, n = 2 | 0.835, constant | same | REFUTED (profile not compared) |
| homogeneous, k² = 1/3 | 0.577 | same | REFUTED |
| profile of n = 1; k² = 1/3 | mismatch → 0 | smallest rms 0.46; 0.49 | REFUTED |
| threshold solution with field shift | mismatch → 0 | smallest rms 0.13, median 0.26 over all phases | REFUTED |
| two threshold events | period 3.4455, swing 4.4 | period 7.68, swing 8.21 | REFUTED as the state at the end; correct on the curve |
| no special state | time before echoes stays bounded | grows as the end is approached, through three half periods and three restarts | REFUTED |

a on C varies between 0.33 and 0.91 in one half period. In a continuously self-similar solution it is constant.

4.3 **Data of the second echoing solution.**

| quantity | value |
|---|---|
| period P; behavior after P/2 | 7.68 ± 0.04; φ → −φ |
| ⟨a⟩ | 0.659 (0.653 to 0.660 from different half periods) |
| max μ inside C | 0.5505 |
| swing of φ_c | 8.21 |
| max μ at x = 1, 2, 3, 5, 8, 12 | 0.478, 0.400, 0.334, 0.252, 0.187, 0.142 |
| rates (4.4) | 2.9 to 3.0; 1.6 to 1.8; 1.1 to 1.2 |
| largest rate / ⟨a⟩ | about 4.5 |

⟨a⟩ > 1/2, so this example is outside the range ⟨a⟩ < 1/2 of SMOOTH_NAKED.md Theorem 1. Theorem A of FEEDBACK.md (rough exterior perturbations) covers it if its hypotheses hold.

4.4 **Growing modes.**
- 4.4.1 Linearized half-period map on the evolved field, polynomials in x (`floq.py`). Three real multipliers stand apart: (7.0 to 7.3)e4, 710 to 750, and 77 to 84 for the first half period, for 32, 40, and 44 nodes and N = 1500 and 3000. Other half periods give rates 2.94 to 3.03, 1.58 to 1.72, and 1.13 to 1.20. A window that reaches T = 18.3 at N = 3000 has left the solution and gives a merged pair; I do not use it.
- 4.4.2 Control: the same code gives 100.149 and 2.878 on the known threshold solution (known: 100.153 and 2.879).
- 4.4.3 Complex pairs with rate 0.70 to 0.87 also appear. They move with the number of nodes and the size of the interval. The known solution shows the same kind of false pair (1.83 ± 0.27i). I do not count them, but I did not exclude a true one.
- 4.4.4 Direct growth in the evolution (`growth.py`): a change of the first parameter grows by −(5.5 to 6.9)e4 per half period, rate 2.84 to 2.90. A change of the second, with the first retuned, grows by −(610 to 930), rate 1.67 to 1.78. These two do not use polynomials.
- 4.4.5 Gap law: gap ~ (distance to the end)^ν gives 1/ν = 0.88 to 1.23 in seven fits (`gapfit.py`). This agrees with the third rate, with low accuracy. It is close to 1, the rate of a time shift. The identification with a third physical mode rests on 4.4.1 and on the need to retune the third parameter at every stage.
- 4.4.6 Three tuned parameters were sufficient at every stage. This agrees with 2.6.

4.5 **Exterior.** The neighbor that disperses has max μ = 0.550 (N = 1500) and 0.567 (N = 3000) in the whole run. The outward profile of max μ is the same in three overlapping windows to 3 digits. This is evidence for a naked exterior. By SS_EXTERIOR.md a self-similar end state would instead have trapped spheres near O. I did not solve the periodic exterior problem: `smooth_naked/ext.py` starts from a first-order expansion, and with ⟨a⟩/(1−⟨a⟩) = 1.93 the rough term is too close to second order.

4.6 **Failed confirmation by a boundary value solver.** I tried the global Newton solver of `examples/dss.py` with two damping rules (`newt3.py`, `newt4.py`), a solver on an interval that crosses C (`ext.py`, `newF.py`), and least-squares solvers (`gn.py`, `lm.py`). The first two find many end points with P = 5.6 to 10 that move under refinement. They are not solutions. The least-squares solvers also leave the known threshold solution when started from it (P = 4 to 5), so they cannot decide. The reason is that functions with a small rough part at C satisfy the equations almost exactly at these resolutions. **So 1.5 is supported by the evolution only.**

## 5. Consequences

5.1 **Uniqueness.** "The threshold solution is the only smooth echoing interior" is refuted numerically, subject to 4.6. The negative search of EXAMPLES.md 5 does not conflict: its Section 5.5 excludes P above about 6 and ⟨a⟩ near or above 1/2.
5.2 **The lemma** ("every smooth echoing naked interior has a growing direction") gets a second example in our model, with three growing modes. It is not a counterexample. An argument that assumes exactly one growing mode, or ⟨a⟩ < 1/2, does not cover it.
5.3 **Threshold set.** At codimension three (in the space of data) the threshold set contains data that do not approach the known solution. Data on this stratum appear to be naked. So "all threshold data approach the threshold solution" is false, if 1.5 is correct.
5.4 **More solutions are plausible.** With a larger number of parameters the same argument, applied to the two known states, may require further ones. I did not carry it out.

## 6. Literature

- 6.1 Bizoń, Chmaj, Schmidt, gr-qc/0608102 [read through an automatic text summary]. Vacuum collapse in 5 dimensions with a ℤ₃ symmetry. The basins of three copies of the critical solution must have boundaries in the connected critical surface. So an attractor with two growing modes is predicted, and found: echoing period 0.395. They write that it is "tempting to conjecture" a countable family of echoing solutions with more and more unstable modes. **This is the closest prior work. Our argument is the version for a circle of phases.**
- 6.2 Porto Veronese and Gundlach, arXiv:2209.08404 [abstract]. Scalar field and gravitational waves in 4+1 dimensions: numerical support for an attractor of codimension two, by tuning two parameters.
- 6.3 Brady, Choptuik, Gundlach, Neilsen, gr-qc/0207096 [read in part]. The n = 1 solution has one growing mode, 1.065. "it contains an apparent horizon, and is therefore not at the black-hole threshold". So it is not expected here, and it does not appear. The brief called it a possible codimension-two state; in this model it has one growing mode.
- 6.4 Gundlach and Martín-García, arXiv:0711.4620 [partly read, by text summary of the first half]. Triple point of three critical solutions in Einstein–Yang–Mills; solutions with n growing modes in the sigma model; the threshold is "a smooth submanifold" by all indications. The 2025 version, arXiv:2507.07636 [first third, by text summary]: more than one critical solution for m = 0 "has not been observed".
- 6.5 Two searches found no use of the Borsuk–Ulam theorem for critical collapse, and no second echoing solution for one real massless field. This is not a complete search.

## 7. Not checked

- 7.1 No boundary value solution, no interval arithmetic, no second reader. This is the main gap (4.6).
- 7.2 All stages start from one family of initial data. An unrelated family was not tuned to the state.
- 7.3 The exact number of growing modes (4.4.3). The third rate has no direct measurement in the evolution other than the gap law.
- 7.4 The exterior problem for the exactly periodic solution (4.5).
- 7.5 (H1) and the uniform step in 2.5.
- 7.6 Restart slices of stages 2 and 3 come from runs with N = 1500. Only the last stage and the physical family were repeated with N = 3000.
- 7.7 Rays are cut at finite radius in the restart families. This does not affect the domain of dependence of the reported events.

## 8. Next step

A solver that enforces smoothness at C explicitly, with 100 or more nodes in x and 80 or more on half a period, started from `lead/sol/second_echoing.npz`. The threshold solution must be recovered from a 1 % error by the same code first.

## 9. Files (`lead/`, run inside the folder with `../.venv/bin/python`)

- 9.1 Solution from evolution: `sol/second_echoing.npz` (h on (t,x), 0 ≤ x ≤ 1.25, half a period; accuracy about 1 %; high harmonics cut at 40). Raw coefficients: `g3.npz`, `g3_3000.npz`.
- 9.2 Evolution: ev2.py, ev3.py, ev4.py (final). Physical family: scan1.py, pr.py, fix.py, gap2.py, prof.py. Restart families: slice.py, sliceB.py, zoom*.py, jump.py, jumpC.py, near.py, pj.py (stage 1); stage.py, mk.py, endp2.py (stages 2 and 3; the script for the stage 2 refinement was endp.py, now replaced by endp2.py).
- 9.3 Analysis: field.py, field4.py, guess2.py, floq.py, chk.py, growth.py, gapfit.py, exter.py, drift.py, wind.py, save.py.
- 9.4 Data: gap2 to gap6, j1 to j5, s2a, s2e, s3a, s3e, s3f (`*.jsonl`, one line per jump search with all tuned runs; finished lines are skipped on restart), map1.csv. In `j2.jsonl` the entries with v near 0.39 are false thresholds (3.1). gap2 to gap6 and j1, j2 were made with the older step rule.
