# Solution 6, converged on two grids, and the margins of the cone (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. The cone method proves this for single echoing solutions of the spherically symmetric Einstein-scalar model if several margins hold. Whether the margins stay bounded for long periods rested on solutions 6 and 7, which were not converged. A converged solution 6 decides whether one margin (the product outside the core) rises with the period.

**Result.**
1. **Solution 6 is converged on two grids:** P = 22.391777 and 22.392533, κ = 0.882372 and 0.882376, leading rate 3.3375 and 3.3378. The residuals are 3.2·10⁻⁷ and 2.2·10⁻⁸. The old range 22.2 to 22.35 for P does not contain the solution [NUMERICAL].
2. **The product outside the core rises with the period:** 0.044, 0.034, 0.038, 0.056 for solutions 3 to 6. The value for solution 6 was 0.059 and is now 0.0564 and 0.0565 on the two grids. For solution 7 (approximate) it is 0.12 to 0.13 [NUMERICAL].
3. **The exact flow and the core kernel in the quotient fall from solution 5 to 6:** 0.0016 to 0.0010, and 0.703 to 0.655. The projective diameter is flat or falls (0.073 to 0.066). The margin (K3) contains the product and rises from 0.063 to 0.080 (needed < 1). The margins (K2), (K3), (K4) of Theorem 1 of CENTER_TOOLS hold for solution 6 at w₀ = 0.1 and 0.3, and m\* > 0.
4. **A small residual does not show convergence here.** An extrapolated field with a prescribed, wrong period (P = 22.352) has the residual 6·10⁻⁷. That is below the limit 5·10⁻⁶ of the task. The tests that count are the last Newton step, a second grid, and the resolution near the past cone C.
5. **Solution 5 is corrected:** P = 18.68817 on two new grids that differ by 7·10⁻⁶. The values 18.6850 and 18.6842 of CONE_LONG_PERIOD are wrong by 3·10⁻³ and 4·10⁻³.
6. **Solution 7 is not converged.** Its rows are approximate.

**Implication:** The rise of the product is a property of the solutions and not an effect of unconverged backgrounds. The present estimate of the outer region gets worse for long periods. The exact flow does not: its ratio falls by a factor 1.6 from solution 5 to 6. So the obstacle is the estimate, and it must be replaced before a statement for all long periods is possible. Solution 6 itself satisfies the margins.

**Verdict: good** for solution 6 (converged, margins hold); **bad** for a bound that is uniform in the period with the present estimate.

One author (AI), no second reader. All numbers are NUMERICAL, without enclosure. "Residual" is the maximum of |h_t−f| between the time nodes and on a finer x grid, as in CONE_LONG_PERIOD. Scripts and logs: `solution_6/`.

---

## 1. Converged backgrounds

| solution, state | nodes in x; time elements × stages | P | κ | P(1−κ) | residual between time nodes | residual on a finer x grid | last Newton step (rms) |
|---|---|---|---|---|---|---|---|
| **6, s6A** | 463; 110 × 9 | **22.391776983** | 0.882371895 | 2.63390230 | 9.3e−8 | 3.2e−7 | < 1e−14 |
| **6, s6B** | 476; 126 × 8 | **22.392532759** | 0.882375869 | 2.63390221 | 1.4e−8 | 2.2e−8 | < 1e−14 |
| 6, s6C | 547; 124 × 9 | 22.391722647 | 0.882371609 | 2.63390230 | 1.2e−7 | 4.1e−7 | 7e−11, stopped |
| 5, s5C | 400; 95 × 9 | 18.688166401 | 0.859056049 | 2.63398400 | 8.6e−8 | 3.0e−7 | 8e−17 |
| 5, s5D | 419; 110 × 8 | 18.688172996 | 0.859056099 | 2.63398400 | 1.1e−8 | 1.9e−8 | < 1e−14 |
| 4, s4D | 358; 80 × 9 | 15.011519051 | 0.824505697 | 2.63443608 | 6.8e−8 | 2.4e−7 | < 1e−14 |
| 4, s4E | 362; 95 × 8 | 15.011519230 | 0.824505699 | 2.63443608 | 9.2e−9 | 1.4e−8 | < 1e−14 |
| 3, s3D | 286; 70 × 8 | 11.324972345 | 0.767682187 | 2.63099281 | 1.0e−8 | 1.1e−8 | < 1e−14 |

**Solution 6, comparison of the grids.**

| quantity | s6A | s6B | difference |
|---|---|---|---|
| P | 22.391777 | 22.392533 | 7.6e−4 |
| κ | 0.8823719 | 0.8823759 | 4.0e−6 |
| leading rate; next rates | 3.3375; 2.7261, 2.3942 | 3.3378; 2.7264, 2.3946 | 3e−4 |
| core radius min ρ_c | 0.001166 | 0.001164 | 2e−6 |
| lower; upper core value at shift 0.9 | −3.775; 4.460 | −3.777; 4.461 | 0.002 |

- The third grid s6C agrees with s6A to 5·10⁻⁵ in P and differs from s6B by 8·10⁻⁴. So the error of P is about 10⁻³. This is much larger than for solution 5 (7·10⁻⁶). I have no explanation for the difference between s6B and the two other grids.
- **s6C is not finished:** I stopped it before the last step, because its memory reached the limit. Its last step was 7·10⁻¹¹.
- *Period steps:* 3.6865, 3.6767, 3.7036 (A) or 3.7044 (B). They are not monotone. This is a reason for caution, and it led to the test in Section 3.

## 2. Method, and why the earlier runs did not converge

**Double-double arithmetic is sufficient.** The rounding amplification for solution 6 is about 10¹⁶ if the trend of CONE_LONG_PERIOD continues (not measured); this leaves about 15 of 31 digits. I kept the collocation formulation, which solves for all times together. Higher precision was not needed. Three other things prevented convergence.

1. **The mesh near C.** I split the Newton step by the place of the residual (`bands.py`, mesh with 421 nodes and two elements for x > 0.18):

| residual kept only at | maximum of the scaled residual | rms of the resulting change of the solution |
|---|---|---|
| x < 0.0064 (core) | 5.5e−10 | ≤ 3.3e−10 per band |
| 0.0064 to 0.052 | 2.4e−10 | 2e−9 to 1.6e−7 |
| 0.052 to 0.17 | 3.9e−10 | 8.9e−5 |
| **0.17 to 1** | 6.3e−10 | **1.4e−2** |

   An error near C acts about 10⁷ times more strongly than an error in the core. The reason is that perturbations near C grow while they move inward. The new meshes have 8 to 10 short elements for x > 0.05. For solution 5 this alone moved P by 4·10⁻³.
2. **The start field.** The old march (order 4) had an error of 6·10⁻⁷ at the sharpest time. The extrapolated central field had noise of 10⁻⁸ in the high harmonics. `march.py` uses a method of order 8 and continues the geometric spectrum of the central field. The residual of the start field fell from 3.6·10⁻⁴ to 6·10⁻⁷.
3. **The Newton iteration has a small region of convergence.** The quadratic terms are large: a smooth error of 0.006 gives a next step of 0.035. Steps for s6A (rms): 5.8e−3, 3.5e−2, 2.0e−3, 1.4e−4, 8.8e−6, 6.2e−8, 9.9e−11, 4.9e−14. So the end is quadratic.

*Runs that did not converge, for the record* (`logs/try_*.log`): Newton from t6b, from the old and the new start fields on the meshes without short elements near C, and an iteration that alternates a Newton step with a march from the center. The start of s6A is the field after four steps of the last iteration. A run with the same start on the same mesh that stored part of the step in single precision also left the solution.

*The linear algebra is faster:* a double-precision LU per element with iterative refinement in double-double replaces the double-double LU. It agrees with the old step to 7·10⁻⁸ (`tstep.py`; the old step has the same rounding of the result).

## 3. Checks

1. **March from the center** (`marchcheck.py`). The central field of the converged state is the only input.

| state | maximum of \|march − state\| over all nodes | for x > 0.9 | κ from the march; from the state |
|---|---|---|---|
| s5D | 3.0e−10 | 9.1e−11 | 0.859056099096; 0.859056099096 |
| s6A | 7.9e−10 | 2.1e−10 | 0.882371894602; 0.882371894620 |
| s6B | 4.2e−10 | 4.0e−10 | 0.882375868825; 0.882375868755 |
| s6C | 4.0e−10 | 1.5e−10 | 0.882371609166; 0.882371609143 |

   The field of s6A is smooth at C to 1·10⁻¹⁰ (difference from the analytic series, 1−x up to 0.37).
2. **What the march does not show.** Smoothness at C is a weak test. The nonsmooth modes are (1−x)^p with p = κ/(1−κ), which is 6.1 for solution 5 and 7.5 for solution 6. So they are small near C also for wrong fields. For solution 5, at 1−x ≤ 0.275, the difference is 2.8·10⁻¹¹ for s5C, 2.4·10⁻¹⁰ for the old state s5B, and 9.8·10⁻¹⁰ for an extrapolated central field with an error of 1 %. So the test separates these three at this distance, but not at 1−x ≤ 0.05, where CONE_LONG_PERIOD used it. **For solution 6 the test does not separate** the converged field from the extrapolated one with P = 22.352: both are at the noise level 10⁻¹⁰. The evidence for the period is therefore the Newton convergence on the grids and check 3.
3. **Is there a second solution near P = 22.35?** With the factor 1+β in one term of the equation, each period has a solution (h,β) near s6A (`betaH.py`). Solutions of the true equation are the zeros of β.

| P | 22.350 | 22.360 | 22.370 | 22.380 | 22.388 | 22.3918 | 22.420 |
|---|---|---|---|---|---|---|---|
| β·10³ | 1.318 | 1.003 | 0.687 | 0.371 | 0.119 | 0 | −0.889 |

   β is almost linear with one zero. So this branch has no second solution for 22.35 ≤ P ≤ 22.42. The value at 22.42 is from an iteration that I stopped at the step 1.3·10⁻⁴. Other branches are not excluded.

## 4. Quantities of CENTER_TOOLS

Scripts are copies with the same parameters (LAB = 6, TH = 0, SM = 1, β = 0.5). "Old" is the value in CENTER_TOOLS. Solutions 3 and 4 use s3D, s4D; 5 uses s5C.

| quantity | 3 | 4 | 5 | **6 (A; B)** | old value for 6 | changed? | solutions 3 to 6 |
|---|---|---|---|---|---|---|---|
| **outer product, w₀ → 0** | 0.0441 | 0.0342 | 0.0376 | **0.0564; 0.0565** | 0.059 | by −4 % | falls to 4, **then rises** |
| same, doubled time steps | 0.047 (old) | 0.036 (old) | 0.0371 | **0.0555** (A) | – | – | same |
| exact flow, outer | 0.0046 | 0.0025 | 0.0016 | **0.0010; 0.0010** | 0.0010 | no | **falls** |
| exact flow, core | 0.0127 | 0.0066 | 0.0037 | 0.0022; 0.0022 | 0.0023 | no | falls |
| core kernel in the quotient, ℓ | 0.864 | 0.767 | 0.703 | **0.655; 0.655** | 0.660 | by −1 % | **falls** |
| same, ℓ^T | 0.376 | 0.383 | 0.418 | 0.442; 0.442 | 0.434 | by +2 % | rises slowly |
| core kernel, old label | 0.862 | 1.448 | 2.200 | 3.262; 3.261 | 3.06 | by +7 % | rises |
| projective diameter Δ of K̂ | 0.161 | 0.089 | 0.073 | **0.067; 0.066** | 0.061 | by +9 % | **falls** |

- **The product.** From solution 5 to 6 it rises by the factor 1.50. The grids of solution 6 differ by 0.2 %, and the time steps change it by 2 %. So the rise from 5 to 6 is well above the errors seen. The rise from 4 to 5 (10 %) is not certain: the old state s5B gives 0.0340 with the same script, and the value depends on the time step at which t_s falls.
- *Period errors do not matter for it:* the product was 0.059 at P = 22.25 and is 0.056 at P = 22.39.
- *Projective diameter.* It is a maximum over a sample that depends on the grid. Different states of one solution give differences of up to 10 % (solution 3: 0.147, 0.149, 0.161). So "falls" holds for solutions 3 to 5, and from 5 to 6 the change has the size of this uncertainty.

**Margins of Theorem 1, solution 6** (weight δ = 0.5):

| quantity | old (t6c) | s6A | s6B | s6A, doubled time steps | needed |
|---|---|---|---|---|---|
| (K3), w₀ = 0.1 | 0.083 | 0.080 | 0.080 | 0.079 | < 1 |
| (K2), w₀ = 0.1 | 0.15 | 0.140 | 0.145 | 0.072 | < 1 |
| rate from (K4), w₀ = 0.1 | 3.30 | 3.289 | 3.290 | 3.290 | > 1 |
| growth of the width | 1.1 | 1.02 | 1.02 | 1.00 | finite |
| K_χρ, K_χη, K_ηρ | 0.93, 0.26, 0.92 | 0.920, 0.255, 0.913 | 0.920, 0.255, 0.913 | 0.922, 0.274, 0.907 | – |
| minimum of m\*/m\*(t,1) on x ≥ x_i | 0.11 | 0.113 | 0.113 | 0.114 | > 0 |
| (K3); (K2); rate at w₀ = 0.3 | closes | 0.083; 0.078; 3.03 | 0.083; 0.080; 3.03 | – | as above |
| w₀ = 0.4; w₀ = 0.1 with δ = 0 | no; no | no; no | no; no | – | – |

- The margins for solution 6 did not change in a relevant way. For solutions 3 to 6 at w₀ = 0.1: (K3) is 0.090, 0.064 (old), 0.063, 0.080, so it falls and then rises. The rate is 3.02, 3.15 (old), 3.23, 3.29, so it rises. K_χρ and K_ηρ fall.
- (K2) is mostly the return defect of the comparison function (0.105 of 0.140). It falls to 0.038 with doubled time steps, so it is a time step error.
- **Cone K̂** of CONE_LONG_PERIOD (shift 1.0): invariant on both grids. Image 0.987; 1.425, 1.429; −0.178; 3.077, against the bounds 0; 2.2; −1; 4. Rate ≥ 2.817. **Cone K\***: not invariant on both grids, lower core value of the image −3.90 against −3.5. Both statements agree with the earlier ones from the unconverged state.

## 5. Solution 7 (approximate)

Two states were used. (a) b7: extrapolated central field and march, **prescribed** P = 26.08, residual 1.1·10⁻⁵ and 1.4·10⁻⁵. It satisfies the residual 10⁻⁴ of the task, but by Result 4 this does not show convergence. (b) s7A: 16 Newton steps from b7. The steps stay between 10⁻³ and 10⁻² and P moves between 26.11 and 26.13; residual 3.2·10⁻⁴. The iteration for (h,β) at P = 26.116 also did not converge.

| quantity | (a) b7 | (b) s7A | old (y7) |
|---|---|---|---|
| outer product | 0.121 | 0.131 | 0.135 |
| exact flow, outer; core | 0.0007; 0.0014 | 0.0007; 0.0014 | – |
| core kernel, ℓ | 0.618 | 0.625 | 0.613 |
| Δ of K̂ | 0.067 | 0.060 | 0.059 |
| (K3); (K2); rate, w₀ = 0.1 | 0.15; 0.31; 3.33 | 0.16; 0.31; 3.33 | 0.16; 0.32; 3.33 |
| leading rate | 3.371 | 3.370 | 3.37 |

The three states give a product between 0.12 and 0.135. So the rise from solution 6 to 7 by more than a factor 2 does not depend on which approximate state is used.

*What is needed for convergence:* a better start (the first step from b7 is 0.028, against 0.006 for the start of s6A), from an extrapolation that uses s6A, s5D, s4E, and s3D with a scan of the prescribed period, or damping along the one nearly singular direction that changes P.

## 6. Consequences for earlier files (not changed)
1. CONE_LONG_PERIOD, Section 1 and Section 6: P for solutions 4, 5, 6 should be 15.01152, 18.68817, and 22.392. The difference between two grids there underestimates the error, because both grids had the same weak resolution near C.
2. CONE_LONG_PERIOD, item 3 of Section 6: the check of solution 5 from the center, as done there, cannot separate s5B from a field with an error of 1 %.
3. CENTER_TOOLS, Section 9, item 5 (the rise rests on approximate backgrounds): answered for solution 6. The product rises.

## 7. Limits
- Four converged solutions (3 to 6) and one approximate solution. The rise of the product rests on two steps, 5→6 and 6→7. No law for its growth is claimed.
- The difference of 8·10⁻⁴ in P between s6B and the other grids is larger than for solutions 3 to 5.
- The margin programs use double precision and the same rule as before. This rule was chosen with solutions 6 and 7 known, as CENTER_TOOLS states.
- **Process rules.** Some processes exceeded 3 GB: the first start field with the copied old march (9.9 GB, one run of 4 minutes; I did not measure before it), one Newton run (3.9 GB, stopped; I then reduced the memory of the program), and short peaks of 3.1 GB for s6A and s6C. Processes were stopped only by numeric id. During the run the folder was larger than 20 MB; now it is 16 MB.

## 8. Files (`solution_6/`; run with `../.venv/bin/python`)
- `dd.c` (compile command in line 1), `ddsolve.py` (Newton step), `newton6.py` (meshes with short elements near C; saves after every step and resumes), `solver.py` and `cont.py`, `homo.py`, `damped.py`, `seed.py`, `centerx.py` (copies, `seed.py` with less memory).
- `march.py` (order 8), `seed8.py` (start fields), `marchcheck.py`, `nonsm.py` (Section 3), `bands.py` (Section 2), `betaH.py` (Section 3), `tstep.py` (test of the new step), `look.py`, `tails.py`.
- Copies from `center_tools/`: `state.py` (new entries), `base.py`, `resp.py`, `kern.py`, `margins.py`, `quotker.py`, `close.py`, `two.py`, `attack.py`, `attack2.py`, `phases.py`, `hilbert.py`, `outer.py`, `cone.py`, `quot.py`, `core.py`. Drivers: `ana.sh`, `ana2.sh`, `chk.sh`.
- `st/`: s5C, s6A, s6B (converged; high parts of the numbers only, so a restart needs one or two Newton steps), b7 (approximate). The states s3D, s4D, s4E, s5D, s6C, s7A were deleted for the size limit; `chk.sh` and the commands in the logs rebuild them. The start fields come from `../cone_long_period/st/`, which must be copied to `st/` first.
- `logs/`: all numbers of the tables. The cache `data/` was deleted.
