# Tests of delay, direction, and the center line (2026-12-28)

Labels: [M] measured, with a control; [D] derived here by one author, no second reader; [G] guess.
Scripts and logs: `delay_direction/`. One code family, double precision. The refutation criteria were written by the author of the tests, not registered in advance.

## 0. Result in short

| hypothesis | verdict |
|---|---|
| 1. Delay | Refuted in the stated form (growth in bursts, once per loop through the center). The growth rate does vary by a factor 2 to 3 within a half echo. |
| 2. Direction | Refuted as a sufficient cause: one-way radiation on the fixed geometry does not give the growth. Undecided as a contributing cause: the split into inflow and outflow depends on the chosen surface. |
| 3. Center line | The center amplifies the field. The excitation of the growing perturbation does not follow this amplification. All three predicted exponents are refuted; the measured exponent tends to l^+1. |

## 1. Method and controls

1.1 Background. A snapshot of the saved p* run at T = 2 was restarted on a smaller domain (1.4 to 2.2 cone radii) and tuned again to the threshold (1 part in 1e16). It gives 6 half echoes with spacing 1.7227 +- 0.0001 [M: N = 96 against 128, and the second family].

1.2 Linear evolution. The perturbation is delta h at fixed central proper time u and fixed r. I evolve the exact linearization of `evo.py`.
- 1.2.1 Control: it agrees with differences of full nonlinear runs to 2e-6 for bump amplitudes 1e-6 and 5e-7. The second-order part halves when the amplitude halves (`linear.log`).

1.3 Map over one half echo, inside the past cone (`spectrum.py`). Rates per unit T [M, 48, 64, and 96 nodes, two families]:

| perturbation | expected | measured |
|---|---|---|
| growing perturbation | 2.667 to 2.674 | 2.669 to 2.673 |
| shift of u* (coordinate freedom) | 1 | 0.997 to 1.012 |
| constant shift of the field | 0 | 0.0000 |
| change of scale | 0 | 0.00 to 0.01 at 96 nodes, except -0.015 at T = 6 in the second family |

- 1.3.1 A further complex pair has rate 0.32 to 0.37. It changes with the number of nodes, so it is not resolved. It may be a perturbation that is not smooth at the cone; the known limit for those is 0.388 [G].
- 1.3.2 The left eigenvector gives the excitation of any injected bump. Direct runs agree with it to about 1% (3.1).

1.4 Phase. Phase 0 is the peak of mu. One half echo is one unit of phase. "Mode" below means the growing perturbation.

## 2. Test set 1: delay

### 2.1 Growth rate within the half echo [M]

| norm inside the cone | min | max | time needed for 90% of the growth | phase of the maximum |
|---|---|---|---|---|
| max abs(delta mu) | 1.2 to 1.3 | 4.01 | 0.84 | 0.04 |
| L2 of delta h | 1.93 | 3.95 | 0.87 | 0.97 |
| L2 of delta theta | 1.52 | 4.81 | 0.83 | 0.99 |
| L2 of delta mu | 1.93 | 3.44 | 0.87 | 0.20 |
| L2 of r delta h | 1.82 | 3.90 | 0.86 | 0.02 |

- 2.1.1 The mean is 2.673 to 2.674 in every norm. Uniform growth needs 0.90 of the time for 90% of the growth.
- 2.1.2 Control: 64 against 96 nodes and the second family agree to 0.01, except for the minimum of max abs(delta mu), where the maximum jumps between two radii (1.23 to 1.31).
- 2.1.3 The rate never goes below 1.2. Growth is modulated, not concentrated in bursts.
- 2.1.4 Four norms have their fastest growth within 0.04 of the mu peak. The L2 norm of delta mu has it at phase 0.20. The instantaneous rate depends on the norm; only the mean does not.
- 2.1.5 Near the maximum (phase 0), max abs(delta mu) is at r/r_cone = 0.36, where mu = 0.513. Max abs(delta h) is at 0.34, where mu = 0.500. Peak mu is 0.533 at 0.42.
- 2.1.6 Refutation criterion: no quiet interval between bursts. It occurred.

### 2.2 Impulse response (bump in h, width 0.06 cone radii, 9 radii, 8 phases) [M]

- 2.2.1 Excitation, rms over phase, at r/r_cone = 0.1 to 0.9: 0.177, 0.111, 0.151, 0.124, 0.048, 0.018, 0.009, 0.002, 0.000. By phase it varies from 0.068 (phase 0.375) to 0.133 (phase 0.875). The largest single value is 0.30, at radius 0.1 and phase 0.875.
- 2.2.2 Near the cone the excitation goes to zero. Outside the cone it is zero (4.1.5).
- 2.2.3 Lag. Definition: last time at which the response differs from the pure mode by more than 10%. The shift of u* and the other coordinate perturbations are removed. In 52 usable cases the lag correlates with the light travel time to the center (0.94), but the slope is 0.7, not 1.
- 2.2.4 The lag is shorter than the travel time to the center in 41 of 52 cases (max abs(delta mu); median difference -0.36) and in 42 of 52 (L2 of delta h). Clean growth therefore starts before the bump reaches the center.
- 2.2.5 If the coordinate perturbations are kept, the lag is longer: median 2.06 instead of 1.29. This extra time comes from the choice of u*, not from physics.
- 2.2.6 I did not compute the travel time from each bump to the location of peak mu.
- 2.2.7 Control: 64 nodes and the second family give the same counts within 2 of 52.
- 2.2.8 Refutation criterion: clean growth before the passage through the center. It occurred.

### 2.3 Travel time [M]

- 2.3.1 In the time u, an outgoing ray takes zero time, because u is constant along it. The loop time is the ingoing part only. This follows from the coordinates.
- 2.3.2 Ingoing ray from the peak of mu to the center: 1.797, 1.797, 1.798, 1.798. Second family: 1.796 to 1.798. The half period is 1.7227. The outgoing ray then crosses the peak radius 0.075 later than the next peak of mu.
- 2.3.3 The mismatch is 4.3%. The scatter is about 0.002. An exact loop through the mu peak is refuted.
- 2.3.4 The near agreement needs caution. A start at 0.40 instead of 0.42 cone radii gives 1.702. The travel time grows from 0.33 (radius 0.1) to 6.7 (radius 0.95), so some radius always matches. I assign no meaning to it.

### 2.4 Verdict

2.4.1 Refuted in the stated form. A loop that is spread over many radii, with no sharp travel time, is not excluded.
2.4.2 After one half echo only one physical perturbation is large (factor 100). A pure delay line would keep the shape of the input and would have many equal factors [D].

## 3. Test set 2: direction

Mass changes along a surface as dm = (1-mu)/2 (zeta^2 dr_in + theta^2 dr_out) [D]. The zeta part is outgoing radiation, the theta part ingoing. Control: the mass balance closes to 3e-5 or better.

### 3.1 Background, one half echo [M]

Units: mass inside the surface at the start.

| surface r = c (u*-u) | in | out | left outward / (start + in) | carried on |
|---|---|---|---|---|
| past cone | 0 | 0.821 | 0.821 | 0.179 |
| c = 0.8 | 0.069 | 0.890 | 0.833 | 0.167 |
| c = 0.6 | 0.233 | 1.054 | 0.855 | 0.145 |
| c = 0.45 | 0.631 | 1.452 | 0.891 | 0.110 |
| c = 0.3 | 1.649 | 2.470 | 0.933 | 0.067 |

- 3.1.1 The carried fraction on the cone is exp(-Delta/2) = 0.179. It follows from the repetition alone [D], so it is not evidence about the mechanism.
- 3.1.2 Control: 64 nodes change the entries by at most 0.3%, except the end mass (up to 1.1%). The second family agrees to 0.1%.

### 3.2 Growing perturbation [M]

- 3.2.1 Outgoing share, integral of (1-mu) zeta^2 over the integral of (1-mu)(zeta^2 + theta^2), mean over the half echo: background 0.48, mode 0.39. For r below half the cone radius: 0.42 and 0.18. The mode share varies between 0.27 and 0.46. The mode is a mixture that varies with phase, mostly ingoing in the inner half.
- 3.2.2 The mass perturbation grows at rate 1.667. The split into "more inflow" and "less outflow" is:

| surface | more inflow | less outflow |
|---|---|---|
| c = 0.8 | 0.95 | 0.72 |
| c = 0.6 | 1.17 | 0.51 |
| c = 0.45 | 1.67 | 0.01 |
| c = 0.3 | 3.24 | -1.57 |
| c = 0.2 | 5.92 | -4.24 |

- 3.2.3 The sign of the outflow term changes with the surface. So "less outflow drives the growth" has no meaning that is independent of the surface.
- 3.2.4 On the cone the mass perturbation changes sign during the half echo, so I do not use the split there (0.78 and 0.88).
- 3.2.5 Backscatter source along ingoing rays, (d_r gb) theta/2. It is strongest at phase 0.02, r/r_cone = 0.380 (background), and at phase 0.97, r/r_cone = 0.375 (mode, relative to max abs(delta h)). Peak mu is at phase 0, r/r_cone = 0.425. The times agree within 0.03 of a half echo. The radii differ by 0.05. The source contains mu/(1-mu) as a factor, so part of this agreement is automatic.

### 3.3 Switch tests [M]

Each term of the linear equation is multiplied by a factor:

| term | factor 0 | factor 0.5 | factor 1 | d rate / d factor at 1 |
|---|---|---|---|---|
| backscatter of the perturbation by the background | 2.095 | 2.389 | 2.673 | 0.55 |
| perturbed ray speed acting on the background | 2.434 | 2.538 | 2.673 | 0.30 |
| background field scattered by the perturbed geometry | 0.862 | 1.331 | 2.673 | 2.07 |

- 3.3.1 Pure transport cannot give growth: delta h is constant along ingoing rays, so its maximum cannot rise [D]. Measured rate: 0.
- 3.3.2 Test field on the fixed background geometry. This case is a consistent physical problem. The resolved rates are 0 (the background field itself and a constant). The unresolved pair of 1.3.1 stays below 0.36. So the rate 2.67 needs the response of the geometry.
- 3.3.3 Without backscatter of the perturbation, 78% of the rate remains.
- 3.3.4 Caution: apart from the test-field case, a modified equation is not the linearization of a covariant theory. The numbers are sensitivities in this choice of variables. The derivatives sum to 2.92, not to 2.67, so they are not shares.
- 3.3.5 Control: 64 against 96 nodes agree to 0.001 for the leading rates. The rate at factor 0.5 for the last term may belong to a different eigenvalue than the rate at 1.

### 3.4 Verdict

- 3.4.1 Criterion A: a field on the fixed geometry, with one-way loss included, shows no comparable growth. It occurred. Asymmetry of the radiation alone is refuted as the cause.
- 3.4.2 Criterion B: the outflow contribution has no fixed sign. It occurred. The mass budget cannot support the hypothesis.
- 3.4.3 Undecided: whether the asymmetry is a necessary ingredient. No test here removes it while it keeps the geometry response.

## 4. Test set 3: center line

Bump: delta phi = a exp(-((r-r0)/l)^2) plus its mirror image. l and r0 are in cone radii. C is the mode amplitude per unit a, in max abs(delta mu), referred to the injection time. C > 0 means that the next mu peak is raised.

### 4.1 Width scaling [M]

Injection at phase 0.375. Direct runs cover l = 0.0125 to 0.45 (factor 36).

| l | C, r0 = 0.3 | C, r0 = 0.4 | C, r0 = 0.6 |
|---|---|---|---|
| 0.45 | 0.073 | 0.084 | 0.023 |
| 0.20 | 0.374 | 0.429 | -0.204 |
| 0.10 | 0.567 | 0.586 | -0.296 |
| 0.05 | 0.559 | 0.309 | -0.175 |
| 0.025 | 0.387 | 0.126 | -0.091 |
| 0.0125 | 0.217 | 0.058 | -0.046 |

- 4.1.1 There is no single power over the whole range. abs(C) is largest at l of about 0.07 to 0.15.
- 4.1.2 Fit for l between 0.0125 and 0.07: 0.59, 1.21, 0.94. Projection for l between 0.02 and 0.001: 0.97, 1.02, 1.00. The limit is l^+1.
- 4.1.3 Reason [D]: C is an integral of delta phi against a smooth weight. A narrow bump contributes its area, which is proportional to a l.
- 4.1.4 The center does amplify. The central peak at arrival for r0 = 0.3 is 23.5 a, 28.1 a, and 35.3 a at l = 0.025, 0.0175, and 0.0125. The increments fit 0.27/l to 0.32/l, close to r0/l. The rest is the growing perturbation. The amplified pulse lasts a time of order l and changes sign, so its net effect on the mode is small.
- 4.1.5 Outside the cone. Bumps with compact support at r0 = 1.1, 1.5, and 2.5 give C = -2e-7, 1e-9, and -1e-11 at N = 256, and up to 7e-6 at N = 160. Inside, the same shape gives 0.07 and 0.51. The outside value is numerical error. Exact zero follows from causality [D]. A Gaussian outside acts only through its tail inside the cone: r0 = 1.1 gives 3.3e-2 at l = 0.4 and 1.5e-7 at l = 0.05.
- 4.1.6 Controls: N = 160 and 256 agree to 5 digits, except r0 = 0.6, l = 0.0125 (0.0463 and 0.0418; the projection gives 0.0464). Direct runs and projection agree to about 1% for r0 = 0.4 and 0.6 and to 2% for r0 = 0.3. The second family agrees to 1.3%, and to 2% at l = 0.45. Halving a changes the linear part by less than 1e-4.
- 4.1.7 Resolution limit: about l = 0.0125 in direct runs.

### 4.2 Second-order effect: the center and narrow bumps [M]

This result was not predicted. The part of the response proportional to a^2, for r0 = 0.3:

| l | linear part / a | quadratic part / a^2 |
|---|---|---|
| 0.05 | 0.558 | 15.3 |
| 0.025 | 0.387 | 13.9 |
| 0.0125 | 0.217 | 20.8 |
| 0.00625 | 0.11 to 0.12 | 36 to 39 |

- 4.2.1 The quadratic part grows toward l^-1 at small l. This is the scaling of the bump energy, a^2/l. It raises mu for both signs of a.
- 4.2.2 At l = 0.0125 the two parts are equal at a = 0.010. For narrower bumps the energy effect wins at smaller a.
- 4.2.3 Consequence [D, extrapolated from second order]: at fixed small amplitude a, the excitation is not bounded as l goes to 0. If the first derivative stays bounded (a proportional to l), the effect goes to zero like l. So the center gives no instability route for data that are small in C^1. It gives one only for data that are small in amplitude and have large derivatives.
- 4.2.4 Control: N = 200 and 256 agree to 0.2% for l = 0.0125 and above. At l = 0.00625 they differ by 9%.

### 4.3 Timing [M]

- 4.3.1 Scale invariance holds. The same l and r0 in cone radii, injected one half echo later, give the same abs(C) with opposite sign, because the background field changes sign. Median difference 0.8%, largest 3.4% (second family 1.0% and 7.0%). At fixed final time, each half echo of delay lowers the effect by a factor 100.
- 4.3.2 Arrival-phase scan (projection only). Injection is 1.2 before arrival. r0 a and l are fixed in units of the time left at arrival (l = s times the time left).

| s | most effective arrival phase | strongest C | weakest abs(C), and its phase |
|---|---|---|---|
| 0.05 | 0.17 | 5.3 | 0.42, at 0.96 |
| 0.1 | 0.17 | 9.7 | 0.57, at 0.96 |
| 0.2 | 0.21 | 15.6 | crosses zero at 0.957 |
| 0.4 | 0.29 | 18.2 | crosses zero at 0.924 |

- 4.3.3 The most effective passage is 0.17 to 0.29 of a half echo after the mu peak. The least effective passage is just before the mu peak. The correlation of abs(C) with the current maximum of mu is weak (-0.22 to 0.33). The second family gives the same phases.

### 4.4 Wave trains

Distance to the cone 0.45 rho^n, width 0.12 rho^n, amplitude q^n, rho = exp(-0.612 Delta/2) = 0.348. With this ratio, one bump leaves the neighborhood of the cone per half echo.

- 4.4.1 Train outside the cone. The growing perturbation is not excited: at most 3.4e-6 for single bumps, with no stable sign between N = 160 and 256 [M]. By linearity no train adds up. Causality gives exact zero for every q [D].
- 4.4.2 Train inside the cone. Single bumps in direct runs give 0.501, 0.0044, -0.00046, 0.000028 [M, N = 160 and 256]. Signs alternate or vary, and the later ratios (0.10, 0.06) approach the predicted 0.057 = exp(-1.673 Delta/2) [D].
- 4.4.3 For q up to 5 the sum exceeds the largest single bump by at most 6%. One direct run of a 4-bump train with q = 5 gives 0.5150, equal to the sum of the single runs. Only the first bump matters.
- 4.4.4 The contributions stop falling only for q above about 17.8, that is, if the bumps grow by this factor toward the cone. Such a train has unbounded amplitude, so it is not admissible data.
- 4.4.5 Projection values for the bumps n = 3 and later are at the noise level (about 1e-5). I do not use the q = 17.8 and q = 40 lines of the logs beyond the third bump.
- 4.4.6 Exterior response. A bump outside at distance d_n appears on 1 < r/r_cone < 2 one half echo later than the bump before it. Largest abs(delta theta) per unit a: 12.4, 41.4, 184, 931 [M, N = 160 and 256 agree to 0.3%]. The ratios 3.3, 4.4, 5.1 rise toward the predicted 5.6 = exp(Delta/2) [D].
- 4.4.7 So the exterior response of a train stays level if q = 0.179. That means a_n proportional to d_n^1.63, a function with limited smoothness at the cone. If the train is smooth at the cone, q^n falls faster than any power and the response decays. This agrees with the exponent 0.63 in FEEDBACK.md 5.5: structure at many scales replaces the kink only if it is equally rough. The train was not evolved as a whole outside; I used single bumps and linearity.

### 4.5 Criteria and verdict

- 4.5.1 Width: the hypothesis needs C to grow as l^-1. Measured limit l^+1. Refuted. l^0 and l^+1/2 are refuted too.
- 4.5.2 Timing: scale invariance is confirmed. It follows from the symmetry of the equations and does not support the hypothesis by itself.
- 4.5.3 Trains: the hypothesis needs coherent growth with the number of bumps. This did not occur for bounded amplitudes.

## 5. Not checked

- 5.1 The size and width at which the second-order effect of 4.2 leads to trapping. Only the quadratic coefficient was measured.
- 5.2 Bumps in the direct runs narrower than 0.00625 cone radii.
- 5.3 A travel-time comparison between each bump and the location of peak mu (2.2.6).
- 5.4 A test that removes the ingoing/outgoing asymmetry and keeps the response of the geometry.
- 5.5 The origin of the unresolved pair with rate 0.32 to 0.37.
- 5.6 Late exterior collapse caused by bumps outside the cone. The tests here measure only the growing perturbation inside the cone and the linear response up to 2 cone radii.
- 5.7 An independent code. All results use the discretization of `evo.py`.

## 6. Files

`lib.py` (background and linear evolution), `spectrum.py`, `delay.py`, `linear.py`, `direction.py`, `center.py`, `center2.py`, `phase.py`, `quad.py`, `evo_local.py`. Logs carry the suffixes a and b (family 0.35 and 0.6) and the number of nodes. Run `lib.py` first. In `center2_*.log` the entry "three bumps in one run q=5" is mislabeled: it is a single bump. The next line has the real train.
No existing script was changed. I ran `returnmap.py` as instructed; it rewrote its own output `returnmap_200_0.35_3.0.json`.
