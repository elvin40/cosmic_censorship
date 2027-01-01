# Referee report on PLATEAU_ASYMPTOTICS.md (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, PLATEAU_ASYMPTOTICS.md claims that for long zero-drift periods the piecewise quadratic cone chain closes with axis and weight given by formulas in the background (no solutions of the linear flow), on solutions 3 to 6 and the approximate 7. This review decides whether this may be cited and built on.

**Overall result.**
1. **The main claim holds numerically.** My own implementation from the text closes the chain for solutions 3, 4, 5C, 6A, 6B, and the approximate 7b, with both axes. The wall position δ(g), the clock (4.1), and the formula errors are reproduced.
2. **The published constants of the steps are too small.** The cone test of the earlier review searches the multiplier on a grid that is too coarse. With an exact test the constant at τ = −2 is 0.61, 0.72, 0.74, 0.75, 0.73 (axis L₀) and 0.80, 0.91, 0.96, 0.97, 0.97 (axis R₀). No step falls below 0.40. Weak point 7 of the report is refuted.
3. **The content is a statement about approximation, and it is a tolerant one.** The sine of the angle between the formula axis and the true leading vector is at most 0.25 (L₀) and 0.21 (R₀) on the nodes checked; the cone allows 0.77. The chain also closes with g shifted by ±0.1. So closing does not test the asymptotic formulas sharply. The window of the cycle contains only two overlaps.
4. **All three unexplained items are decided.** The lost row of the finer grid is a division by a rounding-size weight at the node x = 1. The loss with extra data near C comes from data that the element grid does not resolve. The fall of the conversion from the axis h_x is **real**, but it is no error of the formulas.
5. **Free choices:** 45 variants, 4 converged solutions, 2 axes: every chain closes. Without the average of dg/ds, solution 7 is lost (confirmed).
6. **Two corrections of substance.** Solutions 5 to 7 already enter g < 0.150 while the front is still outside X = 3.2. And hypothesis (ii) of Theorem 2, computed here for the first time, **fails** at the computed periods for the simplest model step, by a factor 1.4 to 18 before the front matters.

**Implication:** later work may use the formulas as axis and weight for solutions 3 to 6. It may not use Theorem 2 as if its hypotheses were nearly verified. The step from "closes numerically" to a proof for long periods needs existence, and a model step better than the frozen core with momentary g.
**Verdict: good** for the numerical claim and for the explanation of the Bessel failure; **neutral** for the chain as a test of the asymptotic theory; **bad** for the present error budget of Theorem 2; **neutral** for WCC and SCC (no case is proved).

One referee (AI). Marks: [read] = checked by hand, [derived] = argument given here, [num] = own computation in double precision without error bounds, [not checked]. Scripts and logs: `review_plateau_asymptotics/`. [PA] = the report, [RC] = REVIEW_QUADRATIC_CHAIN, [FS] = FAMILY_STRUCTURE.

---

## 1. Derivations and proofs

| item of [PA] | verdict |
|---|---|
| (1.1), (1.3), edge λ_e, z_e, λ″ | **holds** [read] |
| (1.2), flat-wave form W_UV = ¾W | adjoint exponent X^{−z} holds [read]; the formula (1.2) itself [not checked] |
| (1.4), frozen core; s = 1+g | **holds** [read]. That every regular solution tends to the plateau is numerical |
| (1.5), wall position | **holds with correction** (remark 1) |
| table of δ(g) | **holds** [num]: own ODE system, nine values agree in all printed digits |
| (1.6), (1.7), Airy equation with Robin condition | **holds as a formal leading order, with correction for the adjoint** (remark 2) |
| "first number 1.11 to 1.21, not 2.338" | **holds for equation (1.7); the exact frozen operator gives 0.79 to 1.15** (remark 3) |
| agreement with the expansions of the Bessel zeros | algebra of ½λ″κ² [not checked]; DLMF [not checked] |
| averaging kernel "derived, not fitted" | **holds with correction** (remark 4) |
| (1.9), end factor | interpolation, as the author says; one variant without it closes too |
| Proposition 1, clock (4.1) | **holds** (remark 5) |
| Theorem 2 | **holds with correction** as an implication (remark 6) |

1. *Wall.* The expansion needs A ≠ 0. A vanishes at g = 0.150, where δ is infinite. The sign is right: δ < 0 gives an increasing φ at the wall and a number a close to the zero of Ai′. This also follows from the second check, the eigenvalues of the full operator.
2. *Adjoint [num; HEURISTIC reason].* The adjoint solution does not have the same wall. I measured δ_adjoint − δ = 0.49, 0.60, 0.68, 0.75 at g = 0.2, 0.3, 0.4, 0.5 (`scatL.py`). This is close to 2/(1+z_e) = 2√(g/3) = 0.52, 0.63, 0.73, 0.82. Reason: an integral of X^{z}(log X − δ) moves the wall by about 1/(1+z), and the direct and the adjoint solution differ by two integrations. The shift times κ is a correction of relative order H^{−1/3}. So "the same Airy factor" is correct only to leading order. L₀ uses the exact eigenfunctional and is not affected.
3. *Airy number [num]* (`airyno.py`). At the coefficients of solutions 3 to 7, (1.7) gives 1.11 to 1.18 at five points of each plateau. The number realized by the operator (1.8) is 0.79 to 0.84 near 20 % of the plateau and 1.10 to 1.15 near 80 %. The error of (1.7) in the eigenvalue is 0.00 to 0.10. So the statement "not 2.338" is firm, and the two digits of 1.15 are not.
4. *Kernel.* The gap uses a₂−a₁ = 1.75, the value for the Dirichlet condition. [PA] itself shows that the condition is nearly of Neumann type; then a₂−a₁ ≈ 2.23. The same holds for (1.9). The contraction rate quoted in [PA] Section 3 is therefore too small by about a quarter. The chain does not depend on this: memory times 0.5 to 4 all close.
5. *Clock: second proof [derived, symbolic]* (`clock.py`). Put θ = −(√3z+1)/(√3+z), a = (1+z²)/(3−z²), z_y = 2k₀(1−z²)/(1+k₀z), y = log x. Then [log(1+a)]_y = θ²−a and [log(1−k₀z)]_y = a−1 hold identically, and the field equation is solved. So B/x ∝ 1−k₀z on a cone. With B = 1 at C, the value at the old plateau z = −1 is (1+k₀)/(1−k₀z). The metric is not needed. On the stored solutions the largest relative error is 2.1 to 2.5 % [num].
6. *Theorem 2.* The estimate is correct [read]. Add: (a) S_k⁰ must act on the quotient. It does not map V_x(t_k) to a multiple of V_x(t_{k+1}). One must fix a representative, or add a bound of S_k⁰V_x. (b) ℓ and the weights must return up to sign: the last cone of a half period is followed by the first cone of the next. (c) √γ_{k+1}+μ_k ≤ 1 is necessary. (d) The lower bound of the growth in (iii) is the conclusion on the rate; it is not derived from (i) and (ii).

**An undocumented choice.** The code replaces dg/ds by at most −0.15/H. This is not in Section 8 of [PA]. It acts at the start of the plateau for solution 6, before the first cone.

---

## 2. Is the chain real content or automatic?

**2.1 Angles to the true leading vectors** [num] (`main.py`). "True" = leading direct and adjoint vectors of the half-period map, transported by the flow to each node. Norm: the formula weight. Entries: range of the sine over the nodes of the chain (every third node).

| solution | 3 | 4 | 5C | 6A, 6B | 7b (approx.) |
|---|---|---|---|---|---|
| L₀, leading adjoint | 0.22–0.24 | 0.18–0.25 | 0.15–0.22 | 0.14–0.23 | 0.10–0.22 |
| R₀, leading direct | 0.07–0.14 | 0.04–0.17 | 0.04–0.18 | 0.04–0.21 | 0.03–0.20 |
| R₀, leading **adjoint** | 0.18–0.32 | 0.15–0.36 | 0.12–0.39 | 0.11–0.42 | 0.10–0.44 |

The cone with constant 0.40 contains the directions with sine up to √0.6 = 0.77. So the formula axes lie well inside.

**2.2 The window contains two overlaps only** [num] (`overlap.py`). Its second singular value is 2 to 3 % of the first. The threshold equals sin² of the angle between the axis and the leading adjoint vector: 0.048 against 0.044 (6A, L₀), 0.200 against 0.191 (6A, R₀). The returned constant equals cos² of the angle between the first axis and the leading direct vector: 0.936 against 0.944, and 0.956 against 0.958. The other solutions agree within 0.01. So the threshold of R₀ rises (0.12 to 0.23) because R₀ is a worse approximation of the adjoint vector.

**2.3 The steps are not automatic.** Lemma B of [RC] does not apply, because the axis is not transported. Tests (`controls.py`):

| axis and weight | result |
|---|---|
| exact adjoint as axis, formula weight | 0.61, 0.64, 0.67, 0.66, 0.63 at τ = −2. **Not better than L₀** |
| axis tilted by a smooth direction that is fixed in time, sine 0.15 and 0.25 | closes, 4 of 4 directions (3, 5C, 6A) |
| the same, sine 0.35; 0.50; 0.70 | 3 to 4 of 4; 1 to 3 of 4; **0 of 4** |
| axis tilted by an independent direction **at each node**, sine 0.15 | **lost, 0 of 4** |
| formulas with g replaced by g ± 0.05, g ± 0.1 (3, 5C, 6A) | closes; 0.52 to 0.76 (L₀), 0.72 to 0.97 (R₀) |
| g replaced by a straight line from 0.60 to 0.15 | closes |
| dg/ds times 3, or dg/ds = −0.15/H | closes |
| constant g = 0.35 | solution 3 closes; 5C falls to 0.22 and 0.15; 6A falls to 0.09 (L₀), **lost** (R₀) |

- **Correct form of the claim:** *the formulas approximate the leading vectors to within the cone width, their error changes slowly in time, and the contraction of the flow in the formula weight absorbs the change.* This is a statement about approximation quality, with real content: it fails for a constant g and for errors that are not coherent in time.
- **It is tolerant.** An error of 0.1 in g is allowed, while the true g runs from 0.6 to 0.2. So closing does not confirm the fine structure (Robin condition, averaged dg/ds, end factor).
- The constant is limited by the weight and not by the axis, since the exact adjoint is not better.

**2.4 Changed backgrounds** [num]. The formulas are recomputed from the changed background.

| background | sine: axis L₀, leading adjoint | chain |
|---|---|---|
| 5C, time deformed by 0.1; 0.3; 0.6 | 0.17; 0.18; 0.19 (largest) | **closes**, with and without the quotient (0.72 to 0.77 for L₀) |
| 6A, time deformed by 0.3 | 0.16 | closes |
| 3, time deformed by 0.3 | 0.66 to 0.86 | steps close, **window fails** |
| 5C, amplitude 0.97 | up to 0.80 | **lost** |
| 5C, amplitude 0.9; 0.8 | 0.5 to 1.0 | **lost** |
| 5C, amplitude 1.03; 1.1; 1.25 | – | g becomes negative, **the formulas are not defined** |
| 5C, kernel changed by 0.5 | 0.37 | closes (the formulas do not know the change) |

- **The failures are informative in one sense.** In each failure on a background where the formulas are defined, the largest sine for L₀ is above 0.7. In each success it is below 0.4. So the chain measures approximation, as stated in 2.3.
- A change of the amplitude by 3 % destroys the plateau values θ = 1, a = 1 on which the formulas rest. The flow-based chain of [RC] is lost there too (`j3_amp.log`), so this is no special selectivity of the formulas.
- **A time-deformed background passes.** Its core still moves slowly through frozen cores, and its ρ_c, g, and dg/ds are the changed ones. So closing is no evidence for the field equation. This confirms the remark of the author.
- The author's control lost the chain; he drew no conclusion, and that is right. His change acts on h near C and alters the plateau.
- *Control loops of half period 1.72:* they have no plateau of the core with a front at X > 3.2. The formulas need an intrinsic length above 0.8 and a last time of −2. Not defined, by inspection; I did not run them.

---

## 3. Independent reproduction

**Method.** Own: ODE of the frozen core, linear operator in the area-radius frame, eigenfunctions, slow variables, weights, axes, and the cone test. Shared: the flow of the first referee (finite differences), the frames of [RC]. The cone test (`fast.py`) uses the inertia of a diagonal matrix plus rank two, and a fine grid of multipliers. All grid functions are admitted.

### 3.1 The cone test of the earlier review is too coarse
The admissible multipliers of one short step form an interval of length 0.02 to 0.03 in log μ. The routine `maxexit` of [RC] starts with a spacing of 1 and refines around the best point only three times. It misses the interval and returns a smaller constant: 0.406 in place of 0.427 for one step (solution 4, τ = −5.19). I confirmed the larger value with a dense eigenvalue test at 400 multipliers (`muscan.py`) and with the trust-region method for the exact adjoint axis (`cross.py`, agreement 2·10⁻³ over the whole chain). The error is on the safe side, and it accumulates over 15 to 34 steps. Thresholds are not affected.

With the coarse routine I get the published numbers: 0.335, 0.433, 0.578, 0.663, 0.663, 0.682 (L₀) and 0.401, 0.592, 0.865, 0.921, 0.921, 0.943 (R₀) for 3, 4, 5C, 6A, 6B, 7b, within 0.02 of [PA] (`logs/first_routine/`).

### 3.2 Correct constants
Start 0.40, steps H/48.

| solution (grid points) | 3 (300; 440) | 4 (360) | 5C (400; 560) | 6A (440; 620) | 6B (440) | 7b (480, approx.) |
|---|---|---|---|---|---|---|
| **L₀:** at τ = −2 | 0.612; 0.609 | 0.717 | 0.740; 0.737 | 0.751; 0.748 | 0.751 | 0.725 |
| smallest on the way | 0.400 | 0.400 | 0.400 | 0.400 | 0.400 | 0.400 |
| threshold of the window | 0.059 | 0.061 | 0.048 | 0.048 | 0.048 | 0.043 |
| back in the first cone | 0.962 | 0.953 | 0.950 | 0.936 | 0.936 | 0.934 |
| **R₀:** at τ = −2 | 0.797; 0.797 | 0.905 | 0.955; 0.954 | 0.966; 0.966 | 0.966 | 0.972 |
| threshold of the window | 0.120 | 0.160 | 0.177 | 0.200 | 0.200 | 0.228 |
| back in the first cone | 0.977 | 0.970 | 0.966 | 0.956 | 0.956 | 0.958 |

- **Trend.** L₀ at τ = −2 rises and then levels off; 7b is lower than 6. For solutions 5 to 7 it has a maximum (0.79, 0.83, 0.85) and then falls while the front enters. The returned constant falls slowly.
- This also explains the remark of [PA] that "spline values are higher". The spline code was nearer to the truth: with the exact test it gives 0.70 for 5C and 6A, with 50, 70, and 90 splines.

### 3.3 Errors of the formulas (`errors.py`)

| | 3 | 4 | 5C | 6A, 6B | 7b |
|---|---|---|---|---|---|
| R₀ against the image of h_x at 50 %; 80 % | 0.089; 0.102 | 0.052; 0.074 | 0.040; 0.076 | 0.035; 0.091 | 0.035; 0.109 |
| R₀ against the leading direct at 10 %; 50 % | 0.27; 0.071 | 0.20; 0.041 | 0.18; 0.035 | 0.19; 0.035 | 0.20; 0.038 |
| L₀ against the leading adjoint at 50 %; 80 % | 0.240; 0.213 | 0.253; 0.198 | 0.225; 0.176 | 0.229; 0.173 | 0.225; 0.166 |
| per unit s at 50 %, times H: R₀; L₀ | 0.6; 1.3 | 0.5; 1.3 | 0.4; 1.1 | 0.4; 1.1 | 0.5; 1.1 |
| gap/error at 50 %: R₀; L₀ | 3.4; 1.6 | 6.2; 2.3 | 8.4; 2.8 | 8.1; 3.0 | 8.1; 3.3 |

- **Claim (8) is confirmed.** L₀ at 80 % is 0.17 to 0.21 here, slightly smaller than in [PA].
- **Trend.** R₀ at 80 % *rises* from solution 4 on. L₀ falls slowly at 80 % and is level at 50 %. No column shows a limit 0.
- At 80 % the error of L₀ per unit time is larger, and gap/error is only 1.5, 2.1, 2.3, 2.9, 3.1. This is the weakest place of the range.
- The error per unit time is of order 1/H and not o(1/H). Condition (3) of [RC] allows this if the contraction absorbs it. It does at the computed periods.

### 3.4 Rates (claim 6)
My window constant μ−E is 9.12, 9.28, 9.37, 9.41, 9.41, 9.45 for 3, 4, 5C, 6A, 6B, 7b. It still rises. With the constant of solution 5 the errors are +0.044, +0.011, −0.004, −0.007 (3, 4, 6, 7). With the constant of solution 3 they are −0.022 to −0.026. **So 0.01 to 0.04 is a fair summary.** It is a consistency check of the plateau part and no prediction at order 1/H. A two-parameter law A+B/H in [FS] 3.3, without any theory, has errors of the same size for solutions 6 and 7. The value c = 2.08 is measured, as stated.

### 3.5 The three unexplained items
1. **Finer grid of solution 6, axis L₀ lost: numerical artifact, cause found** (`diag6D.py`). On this grid the last node is x = 1+2·10⁻¹⁶. The weight there is 9·10⁻²¹ and not 0. The axis is the functional divided by the square root of the weight, so its entry at this node dominates: the normalized axis has the entry 1.000 there. With this entry set to 0, the same code gives 0.266 for the conversion and 0.40 → 0.701 → 0.889. The coarser grid gives 0.267 and 0.40 → 0.702 → 0.893. The axis R₀ multiplies by the weight and is not affected.
2. **Extra splines near C: numerical artifact** (`spline.py`, `nearC.py`). The last nodes of the element grid have 1−x = 0.061, 0.037, 0.017, 0.004, 0. The added splines have widths down to 0.002. The grid norm of the last splines is 0 to 2 times the true norm. Data with grid norm near 0 are divided by it, and after one step they are visible on the grid. The propagator itself is correct: on resolved data near C it agrees with the finite-difference flow to 0.3 to 3 % (median), and the value at C follows the local law p_t = (2a_C−1)p. With only those splines of width 0.01 whose grid norm is correct within 5 %, solution 5C gives 0.40 → 0.393, smallest 0.393. For width 0.002 the same selection still loses the chain, so the grid norm at the start is not a sufficient criterion. The finite-difference grid resolves 1−x to 3·10⁻⁴ and closes with all grid functions on two grids.
3. **Conversion from the axis h_x: a real loss** (`convert.py`). At intrinsic time 0.8 I find 0.586, 0.463, 0.375, 0.271, 0.196 (L₀), equal on two grids. The **exact adjoint** as axis shows the same fall: 0.648, 0.555, 0.472, 0.355, 0.236. So it is no error of the formula. The start is at a fixed time, and the relaxation needs a time that grows with H. At the time 0.3H the values are 0.87, 0.81, 0.78, 0.74, 0.70 (L₀) and 0.83, 0.82, 0.83, 0.81, 0.77 (exact adjoint). *Does the cycle hide it?* The cycle is a complete argument without the cone around h_x. But the formula chain **cannot be joined** to the exit cone {h_x, 0.40} of the earlier reports at a fixed time for longer periods. Any later work that uses that exit cone must start the formula chain at a time proportional to H.

---

## 4. Free choices and overfitting

**Count.** Chosen numbers in the chain: start constant, step, tail exponent, size of the tail, averaging window, end offset, entry time, smoothing width, last time, tolerance of the spline for g, and the undocumented bound of dg/ds. That is 11. **Independent data: four converged solutions** (6A and 6B are one solution on two grids) and one approximate solution. The two axes are not independent. There is no held-out solution. So no statistical statement is possible. Only robustness can be tested.

**Variation** [num] (`choices.py`, `choices_table.log`). One choice at a time, 35 variants; then 10 random combinations, equal for all solutions.

| choice | values | smallest returned constant, solutions 3 to 6 |
|---|---|---|
| start constant | 0.1 to 0.7 | 0.93 |
| step | H/48, H/24, H/12, H/6 | 0.94 |
| tail exponent | 2, 3, 4, 6, 8 | 0.94 |
| size of the tail | 10⁻⁴, 10⁻³, 10⁻² | 0.94 |
| averaging window | none; 0.5, 1, 2, 4 times | 0.93 |
| end factor | none; offset 0.5, 1, 2, 3 | 0.94 |
| entry time | 0.4, 0.8, 1.2, 1.8, 2.5 | 0.86 (at 0.4) |
| smoothing width | 0.08, 0.15, 0.30 | 0.93 |
| last time | −1.3, −1.6, −2, −2.5 | 0.92 |
| g smoothed by a polynomial or other tolerances | 3 variants | 0.91 |
| random combinations | 10 | 0.88 |

- **Every chain closes for solutions 3 to 6, both axes.** For 7b every variant closes except one: **without the average of dg/ds it is lost.** This confirms the history given by the author.
- Without the average the smallest constant on the way for solution 6 is 0.19. So the trend toward loss was visible at solution 6. The reason is noise of dg/ds. 7b is approximate, and its dg/ds is irregular, so the failure may belong to the state and not to the formula.
- Sensitive choice: the smoothing width. With 0.30 the axis L₀ gives 0.34, 0.34, 0.32, 0.31, 0.27 at τ = −2, below the start, and it falls. With 0.08 it gives 0.75 to 0.93 and rises. **The trend of the constant with L₀ depends on this choice.** The closing does not.
- **Overfitting risk: low for the closing of the chain on solutions 3 to 6, not excluded for the trend, and not testable for longer periods.**

---

## 5. The range g < 0.150

**The discrete rate is confirmed** with my own operator (`discrete.py`): 1.9908 at g = 0.13, 1.9113 at 0.10, 1.8577 at 0.08, equal to [PA]. Further values above the edge: +0.0046 at 0.12, +0.055 at 0.07, +0.104 at 0.05.

**The stored solutions already enter this range** (`gend.py`). g at fixed positions of the next front:

| front at | 3 | 4 | 5C | 6A | 7b |
|---|---|---|---|---|---|
| X = 10 | – | 0.257 | 0.216 | 0.187 | 0.166 |
| X = 5 | 0.239 | 0.184 | 0.158 | **0.140** | **0.127** |
| X = 3.2 | 0.188 | 0.155 | **0.135** | **0.119** | **0.109** |

- The sentence of [PA] "the stored solutions reach g ≈ 0.15 only when the front is at X ≈ 3" is **wrong for solutions 6 and 7**. At X = 3.2 the plateau defect is already 0.4 to 0.5, so those values of g are rough. At X = 5 it is 0.06 to 0.13. The chain up to τ = −2 uses only g ≥ 0.22.
- **Limit curve.** On the hyperbola g = Z²/(3U²) with Z/H = 2.08, g = 0.150 is at U/H = 3.10. The table of [FS] 3.1 has U/H = 1.35+1.79 = 3.14 at 0.9 of the half period. So about the last tenth of the limit curve has g < 0.150 [HEURISTIC near the end, where Z/H is not settled]. At fixed X the values fall with H, and for X = 10 the range is entered at about solution 8 or 9. **So longer solutions do enter it.**

**What changes.**
1. *Rate.* The limit of the leading rate would exceed the value of Theorem A by at most 0.0003, 0.002, 0.008, 0.05 if the curve ends at g = 0.12, 0.10, 0.08, 0.05. For the end values that the hyperbola suggests (0.10 to 0.12) this is negligible. Theorem A concerns the operator with total reflection and is not contradicted.
2. *Equation (1.7).* δ changes sign through infinity. The first number continues below 1.0188. The Airy layer is replaced by a function bound to the core with a length of order δ.
3. *Cone.* The formulas (1.8) use the full operator and stay defined. The distance to the next rate no longer tends to 0 like H^{−2/3} where the discrete rate is separated from the edge. This helps the contraction. But a proof with (1.6) must treat g > 0.150, a neighborhood of 0.150, and g < 0.150 separately.

---

## 6. Theorem 2 at computed periods [num]
[PA] did not compute hypotheses (i) and (ii). I did, for the simplest model step: exponential of the frozen operator at the momentary g, data on 50 splines, representative orthogonal to V_x, γ_{k+1} = 0.40 (`theorem2.py`). The exact transition is **not** in my model, so only times before the front matters are meaningful.

| state, τ | constant delivered from 0.40: model; true flow | largest η on the cone | η allowed |
|---|---|---|---|
| 4, −5.50 | 0.422; 0.423 | 0.195 | 0.011 |
| 5C, −7.23 | 0.434; 0.433 | 0.075 | 0.016 |
| 5C, −5.67 | 0.419; 0.426 | 0.177 | 0.009 |
| 6A, −9.05 | 0.438; 0.437 | 0.054 | 0.018 |
| 6A, −6.95 | 0.427; 0.427 | 0.075 | 0.013 |
| 7b, −10.93 | 0.443; 0.443 | 0.029 | 0.020 |
| 7b, −8.21 | 0.431; 0.430 | 0.049 | 0.015 |

- **Hypothesis (i) holds for the model in these rows.** Model and flow deliver the same constant within 0.001, except 5C at −5.67 (0.007). This supports the frozen-core picture early on the plateau of solutions 4 to 7.
- For solution 3, and at later times of 4 and 5C, the model step alone does not keep the constant 0.40 (`theorem2.log`). For 6A at −4.61 and 7b at −5.23 it does (η = 0.17 and 0.12).
- **Hypothesis (ii) fails in every row.** The operator bound on the cone is much larger than the change of the constant. Near the start of the plateau η falls with the period (0.195, 0.075, 0.054, 0.029), and the allowed value does not (0.011 to 0.020). So (ii) may hold for longer periods, or with a model that includes the first correction and the transition. At later times my model without the front fails, as expected.
- Consequence: for one solution one should enclose the *true* steps and not compare them with the model.

---

## 7. Overall verdict

**May be said.**
- "On the computed solutions 3 to 6, without error bounds, the quadratic cone chain closes over a half period when axis and weight are computed from the background only: the core radius ρ_c, the clock λ, g, a smoothed dg/ds, and the leading eigenfunctions of the frozen core, which are computed from an ODE and an eigenvalue problem. The constant rises from 0.40 to 0.61–0.75 (axis L₀) or 0.80–0.97 (axis R₀)."
- "The formulas approximate the leading direct and adjoint vectors to within the cone width. Their error does not visibly tend to 0."
- "The earlier Bessel formula failed because it used total reflection at the core."
- "Between core and front only the clock changes, by (4.1)."

**May not be said.**
- That the field is given by closed formulas. It needs numerical eigenfunctions with two parameters and four conventions.
- That closing confirms the asymptotic theory in detail, or a mechanism of the field equation.
- That the rates are predicted without a constant from the flow.
- That Theorem 2 applies, or nearly applies, at computed periods.
- Anything uniform in the period.

**"The cone field is given by formulas in the background": supported for solutions 3 to 6**, in the sense of the first item above.

**From here to a theorem for one solution.** (1) An exact solution near the stored one, with a bound of the distance. This is not available for solutions 2 and higher. (2) Enclosures of the 28 steps and the window in the weighted norms, for all data and not for a grid; the data near C and the center need separate estimates. (3) The margins are favorable: a step gains 0.01 to 0.04 in the constant, and the window has 0.05 to 0.20 against 0.6 to 0.97. The formulas need no enclosure of their own: any smooth axis and weight close to them can be fixed once. So for *one* solution the formulas give no advantage over the numerical vectors b and v. Their value is for the limit.

**From here to all long periods.** (1) Existence of the solutions for H → ∞: no argument. (2) Convergence of the background, with dg/ds and V_x, at a rate better than H^{−2/3} per unit time. (3) A remainder estimate for (1.6), with the Robin condition, the shift of the adjoint wall, and the range g ≤ 0.150. (4) Both ends of the plateau, over a time of order H^{2/3}. (5) Convergence of the window, and of its two overlaps. (6) The last time must move with the front.

## 8. Corrections required in PLATEAU_ASYMPTOTICS.md
1. Replace the constants of Section 5 and result 5 by 3.2, or state that they are lower bounds. Delete weak point 7.
2. Section 3 and 5: state the claim in the form of 2.3. Add that the window is two overlaps.
3. Section 1.2: solutions 5 to 7 enter g < 0.150.
4. Section 1.3: shift of the adjoint wall; the exact operator gives 0.79 to 1.15.
5. Section 1.4: the gap constant 1.75 belongs to the Dirichlet condition.
6. Section 8: add the bound −0.15/H of dg/ds, and the fixed point of the average.
7. Section 9, item 6, and the variant table: causes as in 3.5.
8. Theorem 2: additions of remark 6. Status of (ii): computed, fails.
9. REVIEW_QUADRATIC_CHAIN.md: its routine `maxexit` gives lower bounds for short steps.

## 9. Not checked
DLMF and arXiv texts; the existence of the backgrounds; the identity of the adjoint (1.2) with the pairing; the expansions of Bessel zeros; the variants with weight I; the direct comparison of E in `rates_*.log`; the table of D in Section 2; the control loops; the background error 0.35/H (read in the log only). Solution 7 is approximate in every row. The flow and the frames are shared with the two earlier reviews, so an error there would not be seen; the spline code of the author is a second flow, and it agrees within 0.05 in the constants.

## 10. Files (`review_plateau_asymptotics/`; propagators are cached in the directory of the variable CACHE, outside the repository; commands in `run2.sh`)
`myforms.py` (core, operator, δ), `exactop.py` (long grids), `clock.py`, `scatL.py`, `airyno.py`, `discrete.py`, `gend.py` (Sections 1, 5); `chainlib.py`, `fast.py`, `cross.py`, `muscan.py`, `main.py`, `errors.py`, `overlap.py` (Sections 2, 3); `controls.py`, `j3amp.sh` (2.3, 2.4); `spline.py`, `diag6D.py`, `nearC.py`, `convert.py` (3.5); `choices.py`, `table.py` (4); `theorem2.py` (6). `logs/first_routine/`: runs with the coarse cone test of the earlier review.
