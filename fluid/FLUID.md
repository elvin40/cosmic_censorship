# Test of the candidate inequality on the perfect fluid threshold solutions

Labels: [P] = read in the paper source (arXiv LaTeX), [P2] = read in a second paper that quotes it, [C] = computed here, [I] = inferred.
All X values mean X = mu/(1 − mu), with mu = 2m/r.

## 1. Verdict

1.1 The fluid family does not refute lambda ≥ c × sup X inside the past light cone. One constant c > 0 works for all computed w and for the scalar data. [C]

1.2 The largest admissible c is 1.682. The minimum of the ratio is 1.6822 at w = 0.856. [C] The scalar data supplied in the task have larger ratios (2.34, 2.0 to 2.1, and 1.85), so they do not lower c. This is a minimum over the computed data, not a proof.

1.3 The value c = 2 is refuted as a universal constant if fluids are included. The ratio is below 2 for all computed w from 0.6 to 1. The scalar solution (iii), ratio 1.85, already excludes c = 2.

1.4 The test is weak. In this family lambda > 1 for every w, and sup X < 0.979 for every w. These two facts alone give the inequality with c = 1.02. For w → 0 the inequality holds because sup X → 0 while lambda stays near 9.46. It gives no information there.

1.5 Lambda is not a function of sup X. At w = 0.2, X = 0.710 and lambda = 3.83. At w ≈ 0.90, X is also near 0.71 and lambda ≈ 1.2. No equality or upper bound of this type can hold with a universal constant. [C]

## 2. Published exponents

2.1 Sources.

| Source | Content | Read? |
|---|---|---|
| Koike, Hara, Adachi 1999, gr-qc/9607010 | kappa to about 8 digits, w = 1e-5 to 0.889 | [P] |
| Koike, Hara, Adachi 1995, gr-qc/9503007 | gamma = 0.3558019 at w = 1/3 | [P] |
| Maison 1996, gr-qc/9504008 | gamma, 20 values, w = 0.01 to 0.888 | [P] |
| Neilsen, Choptuik 2000, gr-qc/9812053 | gamma from full simulations, w = 0.05 to 1 | [P] |
| Evans, Coleman 1994, gr-qc/9402041 | gamma ≈ 0.36 from simulations, w = 1/3 | [P] |
| Brady, Choptuik, Gundlach, Neilsen 2002, gr-qc/0207096 | stiff fluid, w = 1 | [P] |
| Harada, Maeda 2001, gr-qc/0101064 | w = 0.001, 0.008, 0.01, 0.03: rate 9.39, 8.88, 8.75, 7.62 (their "GRHA" rows) | [P] |
| Gundlach, Martín-García review | not read | no |

2.2 Values.

| w | gamma, Maison [P] | kappa, Koike et al. [P] | gamma, Neilsen–Choptuik simulations [P] |
|---|---|---|---|
| 1e-5 | | 9.4629170 | |
| 0.001 | | 9.38660322 | |
| 0.01 | 0.1143 | 8.74868715 | |
| 0.05 | 0.1478 | 6.76491004 | 0.15 |
| 0.1 | 0.1875 | 5.33435815 | 0.19 |
| 0.2 | 0.2614 | 3.82545008 | 0.26 |
| 0.3 | 0.3322 | 3.00990875 | 0.33 |
| 1/3 | 0.3558 | 2.81055255 | 0.36 |
| 0.4 | 0.4035 | 2.47850858 | 0.40 |
| 0.5 | 0.4774 | 2.09467339 | 0.48 |
| 0.6 | 0.5556 | 1.79989076 | 0.56 |
| 0.7 | 0.6392 | 1.56444628 | 0.64 |
| 0.8 | 0.7294 | 1.37097467 | 0.73 |
| 0.888 | 0.8157 | 1.2259859 | 0.82 |
| 0.9, 0.92, 0.95 | | | 0.83, 0.86, 0.9 |
| 0.99, 1 | | | 1, 1 |

2.3 Normalization. These papers use perturbations ~ exp(kappa s), s = −log(−t), and gamma = 1/kappa. With the lapse perturbation set to zero at the center, the time translation mode has kappa = 1 (Koike et al. 1999, section on the gauge mode [P]). This is the convention of the task. My spectra contain this mode at 1 to 6e-12 for every w. [C] The gauge choice moves only the gauge mode, not the physical mode.

2.4 The stiff fluid. The recollection in the task is correct. Brady et al. state that the scalar solution with 4 pi kappa² ≈ 0.577 is the critical solution of the stiff fluid inside and slightly beyond the past light cone. They give lambda = 1.0654 ± 0.0005 (gamma = 0.9386) by shooting, 1.055 ± 0.01 (0.95) by a matrix method, and gamma ≲ 0.96 from simulations. [P] They also state that this solution is not a threshold solution of the scalar field model: its scalar continuation has an apparent horizon after t = 0. [P] The older table of Neilsen and Choptuik gives 1 at w = 1, with low precision. [P]

2.5 My fluid equations at w = 1 give X = 0.576132 on the cone and lambda = 1.063957. [C] This agrees with item (iii) of the task (0.57613 and 1.064). The published 1.0654 is 0.0014 higher, about three of its stated error bars.

## 3. Method and validation

3.1 Equations: Koike, Hara, Adachi 1999. The solution is regular at the center and analytic at the sonic point. I solve on a Chebyshev grid from the center to the sonic point with Newton iteration, start at w = 1/3, and continue in w. The sonic position is an unknown. Then I integrate the ODEs outward from 0.2 percent beyond the sonic point.

3.2 Modes: the linearized equations on the same grid give a matrix eigenvalue problem. Polynomials enforce analyticity at the sonic point. All eigenvalues with real part above 0.5 and modulus below 30 are listed in the logs. For every w there are exactly two: lambda and the gauge mode at 1.

3.3 Because A = 1/(1 − mu), X = A − 1. The past light cone is N = 1, with N = alpha/(a e^x). N decreases strictly because A < 2 in the solutions, so the cone is unique.

3.4 Validation.

| Quantity | Published [P] | Here [C] |
|---|---|---|
| kappa at 20 values of w | Koike et al. 1999 | largest difference 5e-8 |
| 4 pi × central density × (proper time)², w = 0.001 | 1.675e3 (Harada, Maeda) | 1675.3 |
| same, w = 0.01 | 1.265e3 | 1265.1 |
| same, w = 0.03 | 7.204e2 | 720.42 |
| sonic velocity at w = 0.88962441699 | −0.18696 (Neilsen, Choptuik) | −0.186961 |
| its derivative there | 1.7385 | 1.73858 |
| m/r at large r, w = 1/3 | 0.0596 (Evans, Coleman) | 0.05945 |
| lapse slope at the sonic point, w = 1/3 | 0.35699 (Koike et al. 1999) | 0.35570 |
| X on the cone, w = 1 | 4 pi kappa² ≈ 0.577 (Brady et al.) | 0.57613 |

The lapse slope differs by 0.4 percent. I did not find the cause. The other published numbers agree, and my value satisfies the closed sonic point formulas of the same paper.

3.5 Numerical error. Grids with 64 and 80 intervals agree to 2e-11 in lambda and 2e-12 in X. (I left w = 0.995 and w = 1 out of this maximum; their printed digits agree.) The unused algebraic identity holds to 1e-9 or better in the outward runs. At w = 0.995 the outward run stops after the cone, so only its large-radius value is invalid. At w = 1 the exterior is not computed.

3.6 The Friedmann solution was also recovered from another start (central density parameter 0.375 at w = 1/3, the exact value).

## 4. Results

4.1 Table. All entries are [C]. "Sup in sonic" is the supremum inside the sonic point. "Sup in cone" is the supremum inside the past light cone.

| w | lambda | gamma | X sonic | X sup in sonic | X cone | X sup in cone | lambda / sup in cone | lambda / cone | lambda / sonic | mu sonic | mu cone | mu sup in cone |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1e-05 | 9.46292 | 0.1057 | 0.00004 | 0.00005 | 0.00002 | 0.00005 | 1.881e+05 | 3.939e+05 | 2.366e+05 | 0.0000 | 0.0000 | 0.0001 |
| 0.0001 | 9.45592 | 0.1058 | 0.00040 | 0.00050 | 0.00024 | 0.00050 | 1.88e+04 | 3.918e+04 | 2.364e+04 | 0.0004 | 0.0002 | 0.0005 |
| 0.001 | 9.38660 | 0.1065 | 0.00399 | 0.00502 | 0.00244 | 0.00502 | 1869 | 3849 | 2350 | 0.0040 | 0.0024 | 0.0050 |
| 0.003 | 9.23636 | 0.1083 | 0.01195 | 0.01502 | 0.00734 | 0.01502 | 614.8 | 1258 | 772.9 | 0.0118 | 0.0073 | 0.0148 |
| 0.01 | 8.74869 | 0.1143 | 0.03945 | 0.04955 | 0.02421 | 0.04955 | 176.6 | 361.3 | 221.8 | 0.0380 | 0.0236 | 0.0472 |
| 0.02 | 8.14070 | 0.1228 | 0.07784 | 0.09755 | 0.04702 | 0.09755 | 83.45 | 173.1 | 104.6 | 0.0722 | 0.0449 | 0.0889 |
| 0.03 | 7.61774 | 0.1313 | 0.11524 | 0.14401 | 0.06819 | 0.14401 | 52.9 | 111.7 | 66.1 | 0.1033 | 0.0638 | 0.1259 |
| 0.05 | 6.76491 | 0.1478 | 0.18725 | 0.23228 | 0.10597 | 0.23228 | 29.12 | 63.84 | 36.13 | 0.1577 | 0.0958 | 0.1885 |
| 0.07 | 6.09905 | 0.1640 | 0.25576 | 0.31440 | 0.13843 | 0.31440 | 19.4 | 44.06 | 23.85 | 0.2037 | 0.1216 | 0.2392 |
| 0.1 | 5.33436 | 0.1875 | 0.35235 | 0.42630 | 0.17913 | 0.42630 | 12.51 | 29.78 | 15.14 | 0.2605 | 0.1519 | 0.2989 |
| 0.15 | 4.44235 | 0.2251 | 0.49756 | 0.58437 | 0.23178 | 0.58437 | 7.602 | 19.17 | 8.928 | 0.3322 | 0.1882 | 0.3688 |
| 0.2 | 3.82545 | 0.2614 | 0.62322 | 0.70998 | 0.27268 | 0.70998 | 5.388 | 14.03 | 6.138 | 0.3839 | 0.2143 | 0.4152 |
| 0.25 | 3.36750 | 0.2970 | 0.72914 | 0.80688 | 0.30730 | 0.80688 | 4.174 | 10.96 | 4.618 | 0.4217 | 0.2351 | 0.4466 |
| 0.3 | 3.00991 | 0.3322 | 0.81513 | 0.87871 | 0.33909 | 0.87871 | 3.425 | 8.876 | 3.693 | 0.4491 | 0.2532 | 0.4677 |
| 1/3 | 2.81055 | 0.3558 | 0.86143 | 0.91435 | 0.35979 | 0.91435 | 3.074 | 7.812 | 3.263 | 0.4628 | 0.2646 | 0.4776 |
| 0.36 | 2.66838 | 0.3748 | 0.89222 | 0.93654 | 0.37643 | 0.93654 | 2.849 | 7.089 | 2.991 | 0.4715 | 0.2735 | 0.4836 |
| 0.4 | 2.47851 | 0.4035 | 0.92828 | 0.96035 | 0.40192 | 0.96035 | 2.581 | 6.167 | 2.67 | 0.4814 | 0.2867 | 0.4899 |
| 0.45 | 2.27279 | 0.4400 | 0.95707 | 0.97595 | 0.43520 | 0.97595 | 2.329 | 5.222 | 2.375 | 0.4890 | 0.3032 | 0.4939 |
| 0.5 | 2.09467 | 0.4774 | 0.96910 | 0.97808 | 0.47062 | 0.97808 | 2.142 | 4.451 | 2.161 | 0.4922 | 0.3200 | 0.4945 |
| 0.55 | 1.93842 | 0.5159 | 0.96614 | 0.96890 | 0.50849 | 0.96890 | 2.001 | 3.812 | 2.006 | 0.4914 | 0.3371 | 0.4921 |
| 0.6 | 1.79989 | 0.5556 | 0.95013 | 0.95027 | 0.54892 | 0.95027 | 1.894 | 3.279 | 1.894 | 0.4872 | 0.3544 | 0.4873 |
| 0.65 | 1.67602 | 0.5967 | 0.92312 | 0.92312 | 0.59158 | 0.92383 | 1.814 | 2.833 | 1.816 | 0.4800 | 0.3717 | 0.4802 |
| 0.7 | 1.56445 | 0.6392 | 0.88712 | 0.88712 | 0.63538 | 0.89098 | 1.756 | 2.462 | 1.764 | 0.4701 | 0.3885 | 0.4712 |
| 0.75 | 1.46328 | 0.6834 | 0.84408 | 0.84408 | 0.67765 | 0.85288 | 1.716 | 2.159 | 1.734 | 0.4577 | 0.4039 | 0.4603 |
| 0.8 | 1.37097 | 0.7294 | 0.79574 | 0.79574 | 0.71251 | 0.81049 | 1.692 | 1.924 | 1.723 | 0.4431 | 0.4161 | 0.4477 |
| 0.84 | 1.30260 | 0.7677 | 0.75431 | 0.75431 | 0.72780 | 0.77397 | 1.683 | 1.79 | 1.727 | 0.4300 | 0.4212 | 0.4363 |
| 0.87 | 1.25408 | 0.7974 | 0.72208 | 0.72208 | 0.72697 | 0.74524 | 1.683 | 1.725 | 1.737 | 0.4193 | 0.4210 | 0.4270 |
| 0.888 | 1.22599 | 0.8157 | 0.70238 | 0.70238 | 0.72005 | 0.72748 | 1.685 | 1.703 | 1.745 | 0.4126 | 0.4186 | 0.4211 |
| 0.92 | 1.17770 | 0.8491 | 0.66685 | 0.66685 | 0.69494 | 0.69494 | 1.695 | 1.695 | 1.766 | 0.4001 | 0.4100 | 0.4100 |
| 0.95 | 1.13408 | 0.8818 | 0.63310 | 0.63310 | 0.65772 | 0.65772 | 1.724 | 1.724 | 1.791 | 0.3877 | 0.3968 | 0.3968 |
| 0.97 | 1.10573 | 0.9044 | 0.61041 | 0.61041 | 0.62721 | 0.62721 | 1.763 | 1.763 | 1.811 | 0.3790 | 0.3855 | 0.3855 |
| 0.98 | 1.09172 | 0.9160 | 0.59902 | 0.59902 | 0.61073 | 0.61073 | 1.788 | 1.788 | 1.823 | 0.3746 | 0.3792 | 0.3792 |
| 0.99 | 1.07780 | 0.9278 | 0.58760 | 0.58760 | 0.59365 | 0.59365 | 1.816 | 1.816 | 1.834 | 0.3701 | 0.3725 | 0.3725 |
| 0.995 | 1.07087 | 0.9338 | 0.58187 | 0.58187 | 0.58494 | 0.58494 | 1.831 | 1.831 | 1.84 | 0.3678 | 0.3691 | 0.3691 |
| 1 | 1.06396 | 0.9399 | 0.57613 | 0.57613 | 0.57613 | 0.57613 | 1.847 | 1.847 | 1.847 | 0.3655 | 0.3655 | 0.3655 |

4.2 Global supremum for t < 0. It equals the supremum inside the cone for w ≤ 0.92. For larger w it lies slightly outside the cone: 0.66327 (w = 0.95), 0.64147 (0.97), 0.63034 (0.98), 0.61903 (0.99), 0.61331 (0.995). The supremum is where the fluid velocity relative to constant r changes sign. For w ≤ 0.6 this place is inside the sonic point. For w from 0.65 to 0.92 it is between the sonic point and the cone (at w = 0.92 it almost coincides with the cone).

4.3 Shape of the ratio lambda / sup in cone. It is not monotone. It decreases from infinity at w → 0 to 1.6822 at w = 0.856, then increases to 1.847 at w = 1.

4.4 Other single measures. The minimum ratio is 1.6927 (at w = 0.910) for the cone value and 1.7228 (at w = 0.805) for the sonic value. None of the measures gives a constant ratio. All ratios diverge as w → 0. The cone value is the worst: its ratio is 7.8 at w = 1/3.

4.5 Limit w → 0. Lambda → 9.4637 (linear extrapolation from the two smallest w, [I]), gamma → 0.10567. The solution becomes weak-field: sup X ≈ 5.03 w. The ratio grows as 1.88/w. The rate is set by the balance of gravity and pressure, and that balance does not need large mu.

4.6 A measure that includes the sound speed stays bounded. The product lambda × w / (sup X in cone) lies between 1.02 (near w = 1/3) and 1.89 (w → 0), and it is 1.85 at w = 1. I found this after I saw the data. It is a description, not a tested prediction.

## 5. Is the fluid a fair test?

5.1 For w < 1 the matter signals travel on sound cones. In spherical symmetry gravity has no waves. The eigenvalue problem closes inside the sonic point, so lambda does not depend on the region between the sonic point and the light cone. A bound that uses the light cone region is then not causal. The natural fluid version uses the supremum inside the sonic point. Its largest admissible c is 1.7228 (at w = 0.805). [C]

5.2 For w = 1 the sound cone is the light cone and the matter is locally the scalar field with a timelike gradient. Only this member tests the scalar mechanism directly. It is the same solution as item (iii) of the task, so it is not an independent data point.

5.3 A proof that uses blueshift along the past light cone is a statement about waves that move at light speed. It does not transfer to w < 1. The fluid results neither support nor refute such a proof. They test only whether the inequality is independent of the matter model.

5.4 Smoothness. The fluid modes here are analytic at the sonic point. The campaign notes for the k-self-similar family use modes of lower regularity at the cone, and there lambda < 1 occurs. The two function spaces differ. A larger space for fluids can admit more modes. I did not test this.

5.5 Naked singularity. For t ≤ 0 all solutions have mu < 1, so there is no trapped surface. I continued ten of them (w = 0.01 to 0.888) through t = 0 to the future light cone of the singular point. They reach it with mu < 1 in every case. [C] So the singular point is visible at least locally for these w. I did not continue the solutions with w > 0.888 past t = 0, and for w = 1 the scalar continuation has an apparent horizon (2.4). These are threshold solutions of the fluid model for all w, by the simulations of Neilsen and Choptuik (w = 0.05 to 1). [P]

## 6. Not checked

- No interval or computer-assisted proof bounds. All [C] values are floating point.
- The k-self-similar and Choptuik values in the task were used as given.
- Nonspherical modes were not considered.
- Modes that are not analytic at the sonic point were not considered.
- The Gundlach and Martín-García review was not read.

## 7. Files

`fluid.py` (solver), `sweep.py` (all w; argument = grid size), `extra.py` (published comparison, minima, continuation past t = 0), `nc_check.py` (sonic point data), `gen.py` (table), and the matching `.log` and `.json` files. To rerun: `uv venv && uv pip install numpy scipy`, then `sweep.py 64`, `sweep.py 80`, `extra.py`. The virtual environment and the downloaded papers were deleted.
