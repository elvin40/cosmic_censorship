# Decreases and increases of the blueshift rate along a ray (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. One author, no second reader. Scripts and logs: `ratio/`.
Labels: PROVED (argument given here), FORMAL (scaling argument), NUMERICAL (double precision, not certified). Everything is NUMERICAL unless a label says otherwise.

Notation as in `review_scan/dn.py`: cone label y, ray label v, K(y,v) = blueshift integral on ray v up to cone y, K_c(y) = K(y,y). s* = threshold on a line, ε = 1 − s/s*. κ = s∂_sK at fixed labels (y,v), κ_c(y) = κ(y,y).
P(y) = sum of the increases of s∂_sK_y along the ray up to cone y. M(y) = sum of the decreases. So κ = P − M. ρ = max of M/P over cones and rays.
v_K = ray with the largest arrival value K(v,v). G(r,c,w) = pulse profile of `scan/ev.py`.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | The small values of ρ in the first test are reproduced. They are special to rays that arrive before or near the first strongly blueshifted ray, or to ε not small. | NUMERICAL |
| 1.2 | **There is no bound M ≤ cP with c < 1.** On rays outside a nearly critical core, ρ → 1 as s → s*. Largest resolved value 0.9995 (ε = 1e−9). | NUMERICAL |
| 1.3 | Rate of approach: P ~ ε^{−(1−γ)}, κ ~ ε^{−(1−2γ)}, 1 − ρ ~ ε^{γ}, γ = 0.374. The measured exponents are close to these; one line has not reached the κ exponent (Section 4). | FORMAL + NUMERICAL |
| 1.4 | ρ < 1 in all tests at fixed labels. The running total κ(y,v) was never negative. So K is ordered on the way, not only at arrival. | NUMERICAL |
| 1.5 | Stronger, and the best supported inequality: **κ(y,v) ≥ 2(e^{K(y,v)} − 1) at every (y,v)**, that is **M ≤ P − 2(e^K − 1)**. Smallest ratio 1.0000, reached for weak fields. | NUMERICAL |
| 1.6 | "Decreases occur only near arrival" is false. Outside a nearly critical core, most of M lies far from arrival, just after the core disperses (85 % and 98 % at r > v/2 on two lines, 90 % at r > v/5 on a third). | NUMERICAL |
| 1.7 | Near arrival the clock, radius, and measure terms cancel exactly at leading order. The sign of s∂_sK_y is the sign of s∂_s(h_v(y,y)²). | PROVED (5.1) |
| 1.8 | Comparison at fixed radius on the ray removes most of the cancellation (0.99 becomes at most about 0.1 on three of the four lines followed to ε = 1e−9), but **K at fixed radius is not ordered**: it decreases with the amplitude near the second echoing solution. | NUMERICAL, two methods |
| 1.9 | The midpoint gap (Hessian version) behaves in the same way: ρ up to 0.99, final value always positive. | NUMERICAL |

**Plain meaning.** The hope was that the decreases are a small correction. They are not. Close to the threshold, a far ray receives a large increase and then an almost equal decrease. The small remainder is what keeps K ordered. So a proof that estimates increases and decreases separately must fail. A proof must use the cancellation.

## 2. Method and reproduction

2.1 `ratio/core.py` evolves the scheme of `dn.py` together with its exact s-derivative. Checks: K agrees with `dn.py` to 7e−16. The derivative agrees with a difference quotient to 2e−6 of 21. ρ agrees between both methods to all printed digits.
2.2 For ε ≤ 0.01 the grid is clustered at the critical ray (scale 0.3ε^{0.374}). Rays with few cells are left out (index below N/25 or N/12).
2.3 Reproduction with finite steps at 401 rays: ρ = 3.9e−5 (0.6 → 0.8), 3.5e−6 (0.9 → 0.95), 3.4e−3 (0.98 → 0.995) for the first data kind; 7.6e−6, 3.6e−5, 1.5e−4 for the second.

2.4 *143 lines, differential version* (`results.jsonl`; 11 lines of PAIRING.md, double thresholds, rough C¹, powers, logarithm, oscillating, strong core and weak far shells, bump at small radius plus linear φ, 8 phases of the second echoing solution, 49 data of the referee's optimizer):

| ε | median ρ (801 rays) | largest ρ, 401 | largest ρ, 801 | line |
|---|---|---|---|---|
| 0.5 | 3.4e−7 | 2.31e−4 | 2.34e−4 | echo1 |
| 0.2 | 2.3e−5 | 0.0212 | 0.0211 | echo6 |
| 0.05 | 4.0e−4 | 0.1325 | 0.1277 | bump at 0.05, sign −1 |
| 0.01 | 4.2e−3 | 0.4207 | 0.4201 | bump at 0.05, sign +1 |

2.5 *Finite steps, 25 lines* (`fin.jsonl`). Largest ρ at 401 and 801 rays:

| step s/s* | 401 | 801 | largest value on rays v ≤ v_K (801) |
|---|---|---|---|
| 0.6 → 0.8 | 0.0037 | 0.0037 | 4.6e−5 |
| 0.8 → 0.9 | 0.0355 | 0.0356 | 1.9e−5 |
| 0.9 → 0.95 | 0.0628 | 0.0627 | 8.0e−5 |
| 0.98 → 0.995 | 0.3996 | 0.3991 | 0.0010 |
| 0.995 → 0.999 | 0.6527 | 0.6524 | 0.0016 |
| 0.999 → 0.9999 | 0.8454 | 0.8449 | 0.0815 |

## 3. Largest ratios

3.1 **Data with the largest ρ** (line `ker_0.05_1_1.5`, R = 3):
 h₀(r) = s·[1.5·G(r,0.05,0.02)/max G + (1−2r)·exp(−(r/2.2)⁸)].
A small critical core at r ≈ 0.1, and a smooth field out to r ≈ 2.2. The largest ratio is on the ray v ≈ 2.2.

| ε | ρ at 401 | 801 | 1601 | P | κ there (extrapolated) |
|---|---|---|---|---|---|
| 1e−2 | 0.4207 | 0.4201 | 0.4200 | 0.144 | 0.083 |
| 1e−4 | 0.9213 | 0.9218 | 0.9219 | 1.95 | 0.152 |
| 1e−6 | 0.9893 | 0.9916 | 0.9921 | 33.4 | 0.257 |
| 1e−8 | 0.9932 | 0.9977 | 0.9988 | 611 | 0.51 |

On the ray v = 2.2 at ε = 1e−9: 0.99732, 0.99885, 0.99947. At ε = 1e−10 the runs give 0.9916, 0.9972, 0.9992; this case is not resolved.

3.2 **Other lines at ε = 1e−8** (401, 801, 1601 rays): double threshold (1,0.3), (6,2), opposite sign: 0.9865, 0.9939, 0.9958. Core at 1 and shell at 9: 0.9404, 0.9453, 0.9465. Second echoing solution, phase 1: 0.941, 0.913, 0.897 (not converged).

3.3 **Search** (`search.py`; CMA-ES of the referee, 5 bases, 2 seeds, 100 generations of 20). The largest K(v,v) is prescribed, so the search cannot use the threshold directly. Largest ρ:

| largest K(v,v) | all rays: 401, 801, 1601 | ε of this data | rays v ≤ v_K: 401, 801, 1601 |
|---|---|---|---|
| 0.3 | 0.0187, 0.0186, 0.0186 | 0.19 | 0.0159, 0.0159, 0.0159 |
| 0.7 | 0.1822, 0.1822, 0.1822 | 0.045 | 0.0944, 0.0945, 0.0945 |
| 1.2 | 0.7241, 0.7211, 0.7203 | 0.0011 | 0.3052, 0.3113, 0.3130 |
| 1.8 | 0.9207, 0.9209, 0.9208 | 1e−4 | 0.2370, 0.2389, 0.2392 |

- Coefficients: `ratio/best/`. The basis with a bump at small radius gives the largest value in the second column at each K.
- For K = 1.2 and 1.8 some searches in the last column used a tie between two rays with equal K. At higher resolution v_K moved to the other ray and ρ fell below 0.001. So the last column is a lower bound for the true maximum, and it is probably not close to it.
- So a bound ρ ≤ F(max K) is possible, but F must tend to 1.

3.4 **Rays up to v_K.** With one critical core, ρ on v ≤ v_K stays at or below 0.0034 for all ε from 0.3 to 1e−8 (22 lines, 401 and 801 rays). The typical value is 7e−4, and it does not grow. **This is not uniform over data.** If an inner core is almost critical and an outer ray is the first singular ray, ρ on the rays v ≤ v_K is large:
- line pair: 0.095 (1201 rays), constant for ε ≤ 1e−5;
- I(1,0.3) + 0.8109(1+δ)·O(3,0.5), each normalized to its threshold, ε = 1e−7: δ = 0.01 gives 0.370, 0.377, 0.379; δ = 0.001 gives 0.675, 0.735, 0.748 (301, 601, 1201 rays). The value grows as δ decreases.

## 4. Behavior as s → s*

4.1 *Fits* (`fit.log`; fixed far ray, ε = 1e−2 to 1e−9; P and κ extrapolated from 801 and 1601 rays; slopes for ε ≤ 1e−5):

| line, ray | slope of log P against log(1/ε) | of log κ | of log(1−ρ) | d log(1−ρ)/dK_max |
|---|---|---|---|---|
| bump at 0.05, v = 2.2 | 0.625 | 0.153 | −0.472 | −2.8 |
| double threshold (1),(6), v = 11 | 0.627 | 0.245 | −0.382 | −2.3 |
| core and shell at 9, v = 10 | 0.575 | 0.259 | −0.316 | −1.9 |
| inner packet at 0.45, v = 1.6 | 0.614 | 0.262 | −0.352 | −2.1 |
| scaling argument (4.2) | 0.626 | 0.252 | −0.374 | |

4.2 *Scaling argument* [FORMAL]. The last stage of near-critical evolution has size ε^γ and lasts central time ε^γ. Its s-derivative is of size ε^{γ−1}. So a change of s shifts the central time of all later cones by ε^{γ−1}ds. On a far ray, the rate profile moves along the labels by this amount. That gives an increase and then an equal decrease, both of size ε^{γ−1}. The shift alone does not change K. What remains is the energy of the last stage, of size ε^γ, times its shift. That gives κ ~ ε^{2γ−1}.
- In the first and third line the smaller power of κ or P is not yet dominant. The local slopes still move toward the predicted values.
4.3 Rays inside the critical region (v ≤ v_K, one core): ρ is bounded and small (3.4). Both P and M grow like 1/ε there.

## 5. Location and mechanism

5.1 **Near arrival [PROVED, for h regular and C¹ at the center].** K_y(y,v) = h_v(y,y)²(v−y)/12 + o(v−y).
- *Proof.* Let x = v − y → 0. Then λ → λ_c = e^{−K_c}, g → 1, r = λ_cx, θ = h_vx/2, Q = ∫θ²gλ = λ_ch_v²x³/12, each up to a factor or term of lower order. So e^{−K_c}Q/r² = h_v²x/12. ∎
- The three parts divided by the rate: clock −κ_c, radius +2κ_c, energy −κ_c + s∂_s log h_v². The terms with κ_c cancel. So the slow clock does not cause the decrease near arrival. The decrease occurs exactly on cones where the slope of h at the center decreases in size with s.
- If h_v(y,y) has a simple zero that moves with s, there are such cones on one side of the zero. So M > 0 for generic data of this kind. M ≥ 0 cannot be replaced by M = 0.
- Check: rate/(h_v²x/12) extrapolates to 0.976, 0.997, 1.003, 1.005 on four cones (6401 rays). The median clock part is −1.000κ_c. The median radius part is 1.97 to 2.03κ_c on most runs at 801 rays (range 1.97 to 2.07).

5.2 **Two regions** (`mech.log`, 801 rays). Share of M by r(y,v)/v:

| line | ε | rays | below 0.05 | 0.05–0.2 | 0.2–0.5 | above 0.5 | parts of M: clock, radius, energy |
|---|---|---|---|---|---|---|---|
| control | 1e−4 | v ≤ v_K | 1.00 | 0 | 0 | 0 | −0.57, +1.23, −1.67 |
| echo1 | 0.02 | v ≤ v_K | 1.00 | 0 | 0 | 0 | −0.59, +1.30, −1.72 |
| pair | 1e−4 | v ≤ v_K | 0.08 | 0.31 | 0.61 | 0 | −4.34, +2.27, +1.07 |
| bump at 0.05 | 1e−4 | v > v_K | 0 | 0 | 0.02 | 0.98 | −1.10, +0.03, +0.06 |
| double threshold (1),(6) | 1e−4 | v > v_K | 0.01 | 0 | 0.14 | 0.85 | −1.19, +0.11, +0.08 |
| echo1 | 0.02 | v > v_K | 0 | 0.10 | 0.77 | 0.13 | −3.87, +4.33, −1.46 |

- Near arrival the energy part is negative. μ is there between 1e−9 and 0.02, and K has at least 98 % of its final value in the cases that I inspected.
- Far from arrival the clock part −κ_cK_y is negative and carries the whole decrease. There r/v is up to 0.9, μ is 0.05 to 0.2, and K has only 25 % to 45 % of its final value on the first line.

5.3 **Inequalities that fail.**
- M ≤ cP, c < 1: fails (1.2). M ≤ cKP: the smallest possible c grows from 0.006 (ε = 0.5) to 64 (ε = 1e−6).
- ∂_yκ ≥ −Cκ·K_y: C has no bound. The rate can vanish to second order in θ while its derivative vanishes only to first order. The form with the square root of the energy, e^{−K_c}r^{−1}(Q/r)^{1/2}, also fails: C grows from 0.1 to 9e3.
- Decrease ≤ clock part, pointwise: fails near arrival (ratios above 1000).

5.4 **Inequality that holds in all tests.** κ(y,v) ≥ 2(e^{K(y,v)} − 1) for all y ≤ v. It says that (1 − e^{−K(y,v)})/s² is nondecreasing in s at fixed labels. At y = v this is (E) of REDSHIFT.md.
- 143 lines, ε = 0.5 to 1e−6, 401 and 801 rays, 2002 runs (`order.jsonl`). Smallest κ/K: 2.0000000.
- Smallest κ/(2(e^K−1)), for K > 1e−6: 1.0000 where the grid resolves the last ray.
- 77 runs gave values below 1. In all of them the violating ray is the last ray, on a grid that is not clustered there, with K(v,v) from 14 to infinity. I repeated these 41 cases on clustered grids. In 39 the violation is absent at 1601 rays (smallest ratio 1.00001). Two stay unresolved (logarithmic data `ref_log1_M_0.3_0` and `ref_log1_M_1.5_0` at ε = 1e−6; K on the last ray 3e53 and 7e6).
- The constant 1 is the weak-field limit, so it cannot be larger.

## 6. Comparison at fixed radius

6.1 On one ray, K = ∫A dr with A = μ/((1−μ)r). Here cones are labeled by the radius of the ray, as in CONVEX_PROOF.md 4.1. The central clock does not appear. Let ρ_r be the ratio of decreases to increases of s∂_sA at fixed r.
6.2 On most lines this removes the large cancellation: at ε = 1e−4 the bump line has ρ = 0.92 and ρ_r = 0.075. On far rays of the bump line, the double threshold, and the core with a shell at 9, down to ε = 1e−9, values extrapolated from 1201 and 2401 rays are at most 0.094 (`rdeep.log`). On line echo1 they are 0.18, 1.02, and 1.36 at ε = 1e−6, 1e−8, 1e−9 (not converged, but the same direction as 6.3). Values without extrapolation are wrong there: one run gave 1.60 at 601 rays and 0.28 at 2401 rays.
6.3 **It fails near the second echoing solution.** Line `fam1.9444_1.8322` (three-parameter family of LEAD.md, R = 7), ε = 1e−4, ray v = 6.33, r/v = 0.33, μ = 0.24, K = 0.285: κ at fixed radius is −4.6, and ρ_r = 2.85 and 2.80 at 301 and 601 rays.
- Check without derivative code (`rcheck.log`): K at fixed radius for ε = 1.05e−4 and 0.95e−4. Its change is −4.34e−5, −4.37e−5, −4.38e−5 at 401, 801, 1601 rays. At ε = 1e−6 it is −2.1e−5, −1.8e−5, −1.6e−5.
- In the same runs the change at fixed cone label is positive everywhere, and so is the change at arrival.
- **So K is ordered in s at fixed cone label and not at fixed radius.** Labels have the order but large cancellation. The radius has little cancellation on many lines but no order.

## 7. Midpoint gap (Hessian version)

7.1 Gap of the rate: K_y[a] + K_y[b] − 2K_y[(a+b)/2] (`fin.jsonl`).

| test | cases | largest ρ, coarse and fine grid | final value of the gap |
|---|---|---|---|
| one line, amplitudes 1−3ε, 1−2ε, 1−ε, ε = 0.2 | 25 | 0.0705, 0.0705 | positive |
| ε = 0.05 | 25 | 0.487, 0.477 | positive |
| ε = 0.01 | 25 | 0.854, 0.853 | positive |
| ε = 1e−3 | 25 | 0.978, 0.978 | positive |
| ε = 1e−4 | 25 | 0.9925, 0.9923 | positive |
| two different data, each at 0.5 of its threshold | 156 | 0.296, 0.291 | positive |
| at 0.9 | 156 | 0.526, 0.522 | positive |
| at 0.99 | 156 | 0.571, 0.567 | positive |

7.2 ρ < 1 in all cases, so convexity of K holds at each intermediate cone in these tests. The largest values come from the bump lines. No inequality with a constant below 1 is possible here either. No search was made for the midpoint gap.

## 8. Consequences for a proof

8.1 Do not estimate P and M separately. The difference is smaller than each by the factor ε^γ.
8.2 The large part is a shift of the central time. A useful formulation must remove it before estimates, and must keep the order. The radius of the ray removes it but loses the order (6.3).
8.3 For the first singular ray of data with one critical core, the decreases are below 0.4 % of the increases. A bound M ≤ cP can hold only under a condition that excludes a nearly critical inner core.
8.4 Target with the best evidence: 5.4.

## 9. Not checked

- 9.1 All runs use the scheme of `dn.py`. The largest values of ρ were not repeated with `red.py`, because that code uses other labels.
- 9.2 The search has 5 bases, 2 seeds, and max K ≤ 1.8. It is local. It did not minimize κ/(2(e^K−1)) at intermediate cones.
- 9.3 A search with ρ_r was started and stopped, because 6.3 already gives ρ_r > 1. No result of it is used.
- 9.4 The exponents in 4.1 come from four lines and one family of threshold solution. The second echoing solution has other rates; it was not fitted.
- 9.5 Values at ε = 1e−10, and echo lines for ε ≤ 1e−6, are not converged.
- 9.6 The two unresolved cases in 5.4.
- 9.7 Whether ρ stays small on rays before the first local maximum of K(v,v), for all data.
- 9.8 I did not check whether the fixed-label form of 5.4 was tested before in the other files of this folder.

## 10. Files (`ratio/`, run after `. ./env.sh` with `$PY`)

core.py (kernels, self-check), data.py (all lines), scan.py and show.py (2.4), near.py and shownear.py (3.4), top.py (3.1, 3.2), search.py and showsearch.py (3.3), fit.py (4.1), center.py (5.1), mech.py (5.2), order.py and viol.py (5.4), radius.py, radius2.py, showr.py, rtop.py, rdeep.py, rcheck.py (6), fin.py and showfin.py (2.5, 7). Logs and jsonl files have the names of the scripts; scan.py writes results.jsonl, and radius2.py writes radius.jsonl. Values of ρ_r in rtop.log at ε ≤ 1e−5 on far rays are not converged; use rdeep.log. The column "share of M on cones where center law gives a decrease" in mech.log changes with the grid and is not used.
