# A counterexample search for weak cosmic censorship through the Penrose inequality (2026-12-30)

Labels: [R] = I read the source text. [A] = abstract or a tool summary only. [N] = my numerical result. [H] = my heuristic argument, not a proof.

## 1. Result

1.1 I found no violation.

1.2 The standard inequality M >= sqrt(A_min/16 pi) now has public proof claims for general data that satisfy the dominant energy condition. The claims are AI preprints without referee reports. A search against the standard form therefore has low value.

1.3 Weak censorship implies a stronger statement for axisymmetric vacuum data, because angular momentum J cannot radiate in axisymmetry:

    M^2 >= A/(16 pi) + 4 pi J^2/A,   A = max(A_min, 8 pi |J|).

For two or more horizons and A_min > 8 pi |J|, I found no proof claim and no published numerical search. I searched this case.

1.4 The smallest margins are in Section 5. Every slightly negative value disappeared on a finer grid.

## 2. Status of the inequality

| Statement | Status | Source |
|---|---|---|
| Spherical symmetry, dominant energy condition | Proved. Skipped here. | Malec-O Murchadha 1994, Hayward 1996, cited in arXiv:2609.22418 [R] |
| Time-symmetric data | Proved | Huisken-Ilmanen, Bray |
| Area of the outermost apparent horizon in place of A_min | False | Ben-Dov, gr-qc/0408066 (dust) [A]. Tanaka 2026, GitHub tomato414941/truth-mines, pull request 922 (vacuum, two ends, area excess above 5 percent) [R, pull request text]. Neither contradicts the A_min form |
| Generalized apparent horizons | False | Carrasco-Mars, arXiv:0911.0883 [A] |
| General data, A_min, dimension n >= 3 | Claimed by an AI preprint, no referee | OpenAI, 2026-09-27 (LIT.md, Section 2.1) |
| Dimension 3, connected data, horizons of mixed type | Claimed, partly AI-assisted | Zenodo 24322453 [A]; Lean repository Ghuffy1/spacetime-penrose-lean (LIT.md, Section 8) |
| Data in a "maximally parameterized" form | Human preprint. It calls the general existence problem open | Bray, Dolmen, Khuri, Schmidt, arXiv:2610.20559 [A] |
| M^2 >= abs(J), any number of horizons, maximal axisymmetric data | Human preprint (version 3 of 2026-09-19) | Han, Khuri, Weinstein, Xiong, arXiv:2501.15093 [R, abstract and introduction] |
| Rotating form, connected and outer-minimizing horizon, A >= 8 pi abs(J), zero momentum | Claimed by an AI preprint | OpenAI, "The Kerr-Newman Penrose Inequality for Axisymmetric Electrovacuum Exteriors", 2026-10-05, Theorem 2.2 [R] |
| Rotating form with the bare J and slowly decaying electromagnetic fields | Counterexample claimed. It uses a J that is not conserved, so it does not test censorship | OpenAI, "Electromagnetic tails and the Kerr-Newman Penrose inequality", 2026-10-05 [R, introduction] |
| Rotating form with a small universal constant | Human preprint | Ng, arXiv:2609.22418 [R, abstract and introduction] |
| Rotating form with the total J at infinity, matter allowed | False. Matter can carry J | Kulczycki-Malec, arXiv:2010.15715 [R] |
| **Rotating form, sharp constant, two or more horizons, A_min > 8 pi abs(J)** | **No proof claim found** | arXiv:2512.06918 lists an additive multi-horizon form as a conjecture (Section 10.5) [R] |

## 3. Earlier numerical tests

| Source | Data | Formulation | Smallest margin reported |
|---|---|---|---|
| Karkowski, Koc, Swierczynski, gr-qc/9312003 [R] | Axisymmetric Brill waves, time-symmetric, 6 rows | Apparent horizon = minimal surface | m - sqrt(S/16 pi) = 0.0006 at m = 14.0 |
| Karkowski, Malec, gr-qc/0412100 [R] | One and two boosted punctures (momenta on the axis, no spin); Dain-Friedrich data (2 profiles); spheroidal matter | Three forms: minimal enclosure, union of past and future horizons, each horizon separately | Vacuum: 0.0005 at m = 10.0. Violations only when matter breaks the energy condition |
| Karkowski, gr-qc/0606135 [R in part] | One boosted Kerr hole | Standard form and a rotating form | Values in plots only |
| Dain, Lousto, Takahashi, gr-qc/0201062 [R in part] | One spinning hole, conformally flat and Kerr-like metrics | Rotating form, motivation only. The two-hole extension is described; I found no two-hole test in the text | - |
| Jaramillo, Vasset, Ansorg, arXiv:0712.1741 [R] | One-parameter deformation of Kerr | Rotating form, outermost surface | Tends to 0 at large deformation. The inner horizon violates the bound; the outer one does not. The paper promises the binary case "elsewhere". I found no such paper |
| Dain, Ortiz, arXiv:0905.0708 [A] | Two or more extreme rotating holes | M^2 >= abs(J) only, no area | - |
| Pook-Kolb et al., arXiv:1903.05626 [R in part] | Head-on merger without spin | Standard form | Not searched |
| Kopinski, Tafel, arXiv:1912.01301 and 1912.12890 [A] | Perturbations of Schwarzschild, maximal and nonmaximal | Standard form, analytic | Satisfied |
| Kulczycki, Malec, arXiv:2010.15715 [R] | Kerr-like hole with a rotating torus | Standard and rotating forms | Horizon form satisfied |
| arXiv:2512.06918, Appendix A [R] | "199 configurations in 15 families" | Rotating form | Bowen-York margin of 0.3 percent, from a series and not from a constraint solution. The paper itself asks for a systematic survey |

I searched arXiv (title, abstract, and full-text queries), GitHub (repositories, code, pull requests), Zenodo, OpenAlex, INSPIRE, and Semantic Scholar citation lists of the older numerical papers. The INSPIRE lookups and the Semantic Scholar list for Mars's review failed (wrong records and rate limits), so the citation search of that review is incomplete. I found no search that used machine learning or an optimizer on this inequality.

## 4. Method

4.1 *Data.* Maximal vacuum data on R^3 with two punctures on the axis. The metric is psi^4 [e^{2q}(d rho^2 + dz^2) + rho^2 d phi^2].

- Class A: K comes from a twist potential omega. Both q and omega are superposed Kerr functions plus 12 free coefficients each. With the two Kerr masses and two spins this gives 28 parameters at fixed puncture masses. In this class every axisymmetric surface has tr_S K = 0. So future horizons, past horizons, and minimal surfaces coincide, and the outermost minimal surface has area A_min.
- Class B: q = 0, two Bowen-York spins and two axial momenta (6 parameters). Horizons are true marginal surfaces. Their area is an upper bound for A_min, so the margin printed is a lower bound.

4.2 *Solver.* Prolate spheroidal coordinates with the punctures at the foci, Chebyshev collocation, and Newton iteration. The mass comes from the 1/r term at infinity. Horizons come from an inward flow that starts outside, followed by spectral Newton iteration. The search looks for one common surface first, then for one surface per puncture.

4.3 *Margin.* 1 - bound(A,J)/M^2, with M^2 = E^2 - P^2. Negative means violation.

4.4 *Checks [N].*

| Check | Result |
|---|---|
| Schwarzschild | margin -4e-16 |
| Kerr a = 0.5, exact margin 0 | -5.9e-7, 5.3e-9, -1.1e-11 on 20, 28, 40 points per direction |
| Kerr a = 0.9 | -5.1e-4, -1.4e-5, 1.0e-6 on the same grids |
| Boosted puncture (m1 = 4, P = 2), second independent code (Legendre modes in r) | m = 4.122754 and 4.122753 |
| Shift of the marginal surface for m = 8, P = 2; hand calculation P^2/(256 m) = 0.00195 | solver 0.00189 |

Karkowski and Malec print m = 4.122407 and horizon mass 4.110938 for the third case (their value from a 200 x 5000 grid with bilinear interpolation). My two codes disagree with that table at the 1e-4 level in m. My horizon mass is 4.113470. The inequality holds with either set.

## 5. Results [N]

5.1 *Class B, 3000 random samples.* Spins reach abs(J)/M^2 = 0.92 and momenta reach P/M = 4.0. Three samples had an unresolved common horizon, and I excluded them.

| Subset | Surfaces | Smallest margin at 28, 40, 52 points |
|---|---|---|
| Two separate horizons | 3963 | 1.01471e-2, 1.01474e-2, 1.01474e-2 (mass-parameter ratio 0.043, abs(J)/M^2 = 0.42) |
| Two separate horizons, mass-parameter ratio above 0.2 | 1715 | 4.7939e-2 on all three grids |
| Two punctures, common horizon | 761 | 5.35274e-5, 5.35243e-5, 5.35239e-5 (abs(J)/M^2 = 0.013, close to Schwarzschild) |
| Two punctures, abs(J)/M^2 above 0.8 | 287 | 1.3665e-2 on all three grids |
| One puncture | 1154 | tends to 0 at Schwarzschild |

Sixteen one-puncture samples were negative at 28 points (at most 8.3e-5 below zero). They are one physical family on a badly scaled grid. A single puncture is scale-invariant. After I set the mass to 1, all sixteen are positive, and five digits agree on 40, 52, and 64 points (`rescale.txt`). An example: J/m^2 = 0.313 changes from -8.3e-5 to +1.0161e-4. The margin of a slowly spinning Bowen-York hole is about 0.012 (J/m^2)^4.

5.2 *Class A, second variation at Kerr.* I fixed J and varied the puncture mass and all 24 free coefficients (one puncture, 25 parameters). All 25 eigenvalues are positive for a/M = 0.3, 0.6, and 0.8, on 32 and 40 points, for steps 0.04 and 0.02. The lowest eigenvalue at step 0.02 is 3.2e-5, 3.6e-5, and 3.8e-5, and the two grids agree to 5e-9. The largest eigenvalue is about 0.25 to 0.29. The gradient vanishes like the square of the step, as it must at a minimum. So Kerr is a strict local minimum in this 25-parameter family.

5.3 *Class A, two separate horizons at fixed puncture masses.* Eleven optimizer runs with random starts, 28 parameters each.

| Puncture masses (separation 2) | Smallest margin at 24, 36, 48 points | Spread over random starts |
|---|---|---|
| 0.1, 0.1 | 0.15672, 0.15511, 0.15468 (0.15461 at 56) | 6 runs within 7e-5 |
| 0.3, 0.3 | 0.18519, 0.18428, 0.18425 | 5 runs within 5e-5 |

The optimizer lowers the margin only by enlarging one hole relative to the other. The spin and size limits that I imposed stop it. These numbers are therefore minima of a bounded search box, not of the full class.

5.4 *Small second hole.* The margin must tend to 0 when the second hole disappears. The useful number is R = margin / beta, where beta is the area fraction of the smaller hole. A positive lower limit of R excludes a violation in that limit too.

- At a fixed distance from the large horizon, the margin decreases like the square root of beta, so R grows (`near.txt`). The smallest R in that table is 1.74 (large spin a/M = 0.5, small spin 0.7), for the small hole just before a common horizon forms. The sign of the small spin changes R by less than 1 percent.
- *Optimizer over all 30 parameters (puncture masses, Kerr masses, spins, and 24 coefficients).* The lowest value that agrees on three grids is R = 0.3375 (32, 44, 56 points), with margin 0.1282 and beta = 0.380. The runs stop at the point where a common horizon first forms. The label changes there, so the function is discontinuous and most runs ended on a time limit. This value is not a converged minimum.
- *Direct scan at that point (`merger.txt`).* I used superposed Kerr-type holes, four mass ratios, and six spin pairs, and I bisected the scale to the first common horizon. The lowest R is 0.247, for equal holes without spin, where the inequality is proved. Every spinning equal-mass pair has a larger R (0.251 to 0.456). The critical separation without spin is 1.536 bare masses, in agreement with the known Brill-Lindquist value (about 1.53).
- *After the common horizon forms, the margin drops by a factor of about 5 to 15 because the common surface is larger.* It is 0.0092 for equal holes with a/M = 0.9 each, and 0.0015 to 0.0038 at mass ratio 0.1. It decreases further as the punctures move closer together (0.0053 for the same equal holes at mu = 1.2), because the exterior approaches one hole. All values are positive. I repeated the lowest cases on 28, 40, and 52 points (`merger_check.txt`): 0.006545 on all grids (mass ratio 0.3, a/M = 0.9 each) and 0.001487 on all grids (mass ratio 0.1, a/M = 0.9 and 0).

5.5 *Why a violation is unlikely in this limit [H].* A hole of mass d at redshift factor alpha raises M by about alpha d. The bound rises by about 2 kappa d^2, with kappa the surface gravity of the large hole. A violation needs a proper distance below about 2 d from the large horizon. At that distance the two horizons have already merged. The numbers in 5.4 agree with this estimate.

5.6 *Common horizon, class A.* One finished run (puncture masses 2 and 0.5) drove the margin to 5.0e-5 at 48 points. The coarse grid gave -7.4e-4 and the middle grid gave -3.9e-5 for the same data. The optimizer had exploited the coarse-grid error. The limit is Kerr, with margin 0, so this case has no positive gap to report.

## 6. Limits

6.1 The free functions have 12 coefficients each. Sharp structures are not covered.

6.2 *A detection error that I found and corrected.* The first version used 32 to 40 angular modes for the common surface. A small hole near the rim of that surface makes a narrow bump, and the search then missed common horizons that had just formed. In two test cases the margin was wrong by large factors (0.134 in place of 0.0197, and 0.0058 in place of 0.00075). Both correct values are positive. The final version uses at least 72 modes. I reran all samples: 1 label of about 4000 changed (sample 238: the wrong value was 6.8e-3, and the correct common-horizon value is 5.0e-3). I rechecked all saved optima (`recheck.txt`).

6.3 The horizon search assumes a star-shaped surface and one component per puncture. A missed outer surface would hide a violation. It would not create a false one unless its area is smaller than the inner area.

6.4 This search tests a necessary condition of censorship. A negative result gives no proof.

6.5 The status table depends on unrefereed preprints. I did not check their proofs.

## 7. Is a larger run worthwhile?

7.1 *Standard form:* no.

7.2 *Rotating form with two horizons:* a larger run of the same kind has low value. Margins of comparable separate holes in the unoptimized scans are 0.046 or larger (mass ratio above 0.2), and the degenerate limits agree with a simple estimate.

7.3 *Untested classes that remain:* (a) two spinning holes with nonzero trace of K; (b) curved conformal metric together with axial momentum; (c) horizons that are neither star-shaped nor one per puncture, for example strong waves around a rotating hole. Class (a) is the best of these, because the multi-horizon theorem with J that I found assumes a maximal slice. It needs a coupled momentum-constraint solve. I would expect the same answer.

7.4 *A better use of the gap:* a proof. The combination of Han-Khuri-Weinstein-Xiong (several horizons, no area) with a connected-horizon area bound is a precise open statement, and the data here support it.

## 8. Files

`penrose/solver.py` (solver and self-checks), `check_boost.py` (independent check), `momentum.py` with `momentum.jsonl` and `summary_momentum.txt` (class B), `rescale.py` and `rescale.txt`, `search.py` with `runs/tw_*.json` (class A), `ratio.py` with `runs/ratio_*.json` and `show.py`, `near.py` and `near.txt`, `merger.py` and `merger.txt` and `merger_check.txt`, `recheck.py` and `recheck.txt`, `check_common.py` with `runs_v1/` (the detection error), `hessian.py` with `hess.log`, `requirements.txt`. All searches skip finished configurations.

Sources: https://arxiv.org/abs/gr-qc/0412100, https://arxiv.org/abs/gr-qc/9312003, https://arxiv.org/abs/gr-qc/0606135, https://arxiv.org/abs/gr-qc/0201062, https://arxiv.org/abs/gr-qc/0408066, https://arxiv.org/abs/0712.1741, https://arxiv.org/abs/0905.0708, https://arxiv.org/abs/0911.0883, https://arxiv.org/abs/1903.05626, https://arxiv.org/abs/1912.12890, https://arxiv.org/abs/2010.15715, https://arxiv.org/abs/2501.15093, https://arxiv.org/abs/2512.06918, https://arxiv.org/abs/2609.22418, https://arxiv.org/abs/2610.20559, https://github.com/openai/math, https://github.com/tomato414941/truth-mines/pull/922, https://zenodo.org/records/24322453
