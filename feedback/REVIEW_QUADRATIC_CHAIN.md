# Referee report on QUADRATIC_PASSAGE.md and QUADRATIC_JOIN.md (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, two reports claim that for long zero-drift periods a piecewise quadratic cone field (plateau, front, passage of the zero of θ through the core) closes numerically with margins that do not decay with the period. This review decides whether later work may build on this, and whether the claims are more than overlap statements.

**Overall result.**
1. **Proofs.** The propositions hold. Theorem 4 of QUADRATIC_PASSAGE needs one missing hypothesis, and Theorem 5 of QUADRATIC_JOIN needs one normalization. Both theorems are implications. They prove no mode.
2. **The numbers are reproduced** with an independent flow and with all grid functions, also on the converged solutions 5 (s5C) and 6 (s6A, s6B). Passage margins 0.773, 0.717, 0.708 and thresholds 0.247, 0.159, 0.138 for solutions 3, 5, 6.
3. **Triviality test.**
   - *(P1)* is a true inclusion between prescribed cones, but its margin is 92 to 95 % of the bound given by one overlap, because the passage is nearly of rank one (second singular value 4 to 7 % of the first). At solution 7 the rest no longer delivers γ_e = 0.15.
   - *(J2)* has one non-trivial number, the threshold of the passage.
   - *(J3)* as a closed cycle is an overlap statement: its axis equals the leading left eigenvector to 10⁻⁶. The step-by-step form is **not** automatic. It fails for most random systems with a spectral gap. Its content is a bound of the accumulated loss in a multiplication weight.
4. **Trend.** P1 levels off near 0.65 to 0.70, with or without solution 7. **The thresholds of J2 do not tend to 0, and the weight X^{−10} must fail for longer periods:** data near the past cone are amplified without bound relative to it. A small change of the tail repairs this. "Falling" is a property of the exponent 10, which was chosen with solutions 3 to 7 in view. With a selection on solutions 2 to 4 only, the exponent is 8, and the threshold rises (0.13 to 0.21).
5. **The disagreement 0.76 / 0.81 for solution 5 is explained.** It is discretization noise in the axis of the first cone. The state file is the same in both runs, so the wrong period of s5B is not the reason. The correct value is 0.85. All five published return values are too low.
6. **Controls.** For long periods the quotient by the shift is not needed. The construction also closes for a background that is not a solution. This is correct behavior, because the statement concerns a linear operator. So closing is no evidence for a mechanism of the field equation.

**Implication:** the piecewise method is consistent and not refuted for the computed solutions 3 to 6. What is established beyond "the multiplier is real, simple, and dominant" is small: two passage inequalities between prescribed cones, and a moderate step-by-step loss in multiplication weights. Work on asymptotic formulas may proceed under the conditions of Section 7.
**Verdict: good** for the proofs and for the reproducibility; **neutral** for the chain as evidence for long periods; **bad** for the J2 weight as it stands; **neutral** for WCC and SCC (no case is proved).

One referee (AI). Marks: [read] = checked by hand, [derived] = proof here, [num] = own computation in double precision without error bounds, [not checked]. Scripts and logs: `review_quadratic_chain/`. [QP], [QJ] = the two reports, [RQ] = REVIEW_QUADRATIC_CONES.

---

## 1. Proofs

| item | verdict |
|---|---|
| [QP] Proposition 0 (threshold, ceiling) | **holds** [read] |
| [QP] Proposition 1 (no time-independent cone on an exact plateau) | **holds** [read]; remark 1 |
| [QP] Proposition 2 (power weights) | **holds** [read] |
| [QP] Theorem 2, identity (2.1), cone, Bessel formulas | **hold** [read] |
| [QP] Theorem 2, g·U constant and > 0 | **holds** [read]; remark 2 |
| [QP] Section 3, large α on ker β | **holds**, with the argument of [RQ] 1.3 for the unbounded multiplication operator at the center [read] |
| [QP] Theorem 3 | **holds** [read]; the passage to a uniform form needs the S-lemma and the lower bound of the growth, both available |
| [QP] Theorem 4, first part | **holds** [read] |
| [QP] Theorem 4, second part, (5.1) | **holds with correction** (remark 3) |
| [QJ] Proposition 1 | **holds** [read]; remark 4 |
| [QJ] Proposition 2 | **holds**; the open point of the author is closed in remark 5 |
| [QJ] Proposition 3 | **holds** [read]; remark 6 |
| [QJ] Proposition 4 | **holds** [read], given (1.2) of BACKREACTION_SIGN and the traces of PERIODIC_INDEX 2.1 [not checked again]; remark 7 |
| [QJ] Theorem 5 | **holds with correction** (remark 8) |

1. *Time-independent cones.* One map e^{TA}, T > 0, is sufficient for the contradiction, so the statement also holds for a plateau of finite duration. It concerns forms that are Lorentz forms on the subspace of data supported in [x₀,1]. The quotient plays no role there: V = 2θ is constant on an exact plateau.
2. *Gap.* The kernel divided by √(dd′) is square integrable also at the core curve. There L vanishes linearly, d grows like 1/(V−V_c), and the quotient stays bounded. The infimum of d is positive, because d → ∞ at V_c and the first term of d is positive at V = 0.
3. *Missing hypothesis.* (a) to (d) do not contain the convergence of the exit axis u_x and of V_x in the exit norm. Both occur in (5.1). They must be added. The author notes that (b) is not supported in his norm, so this part has no application now.
4. *Proposition 1.* Λ(t,0) = 0 holds for the functional b that is used: rays leave through x = 0, so the adjoint solution enters there with the value 0, and the end weight vanishes like X². The identity needs no sign. **The cone needs ΛR ≥ 0 and ΛKR ≥ 0, and this is not satisfied by the pair used** ([QJ] 3.1 says so). So (P2) for the true operator is an identity without a contraction statement. Invariance in Proposition 1 is not strict.
5. *Bounded weights [derived].* Take b bounded, z = v−c_*V_x, and w_ε = (|b|+ε)/(|z|+ε). Then b²/w_ε ≤ |b|(|z|+ε) and w_εz² ≤ (|b|+ε)|z|. Both integrals tend to ∫|bz|, also if z = 0 on a set of positive measure. The w_ε are bounded above and below. Since min_c ∫w_ε(v−cV_x)² ≤ ∫w_εz², cos_{w_ε} → C. ∎
6. *Proposition 3.* If β(W) = 0 is assumed, the pairing vanishes at once; the limit is needed only for solutions of lower rate. It applies exactly to β. For the b of the report it applies up to the defect of b, which is small.
7. *Proposition 4* excludes combinations of three known solutions in one pairing. It does not show that no explicit adjoint solution exists. The report says "not available in the forms tried". This is the correct wording.
8. *Theorem 5.* (a) ℓ₀ must have norm 1 in the dual of w₀. Otherwise the projective diameter depends on γ/‖ℓ₀‖² and not on γ_*, γ^* only. (b) The uniform constants are not used for the conclusion "each Z_n has a mode": γ^*_n > γ_{*,n} for each n is sufficient. They give only the uniform cone margin. (c) Hypothesis (iii) is independent of (i) and (ii). I computed it: for the first cone of (J3) with the constant 0.40 the exponent is 3.092, 3.213, 3.288, 3.337, 3.338 for solutions 3, 4, 5C, 6A, 6B (`extra.py`) [num]. This equals the rate of the mode, since ℓ₀ is the leading left vector (Section 2.3).

---

## 2. Triviality test

### 2.1 (P1)
**From the background at one time:** axes, weights, constants. **From the flow:** nothing. So the inclusion is a genuine statement about a map. Limits of its content [num] (`passage.py`):

| | 2 | 3 | 4 | 5C | 6A, 6B | 7, b7 (approx.) |
|---|---|---|---|---|---|---|
| margin at γ_e = 0.15, γ_x = 0.4 | 0.806 | 0.773 | 0.736 | 0.717 | 0.708, 0.708 | 0.713, 0.708 |
| upper bound from one overlap, 1−sin²∠(u_e,Pᵀu_x)/γ_e | 0.899 | 0.835 | 0.781 | 0.756 | 0.745 | 0.751, 0.746 |
| threshold | 0.029 | 0.034 | 0.040 | 0.042 | 0.044 | 0.043, 0.044 |
| second/first singular value of P | 0.090 | 0.065 | 0.053 | 0.047 | 0.045 | 0.044 |
| delivered by the rest | 0.497 | 0.353 | 0.262 | 0.203 | 0.162 | 0.143, 0.136 |

- **P is nearly of rank one in these norms.** So the inequality is close to the two overlaps ∠(u_e,Pᵀu_x) and ∠(u_x, leading image). The remaining content is the small second singular value. This is a bound that is not contained in Lemma A of [RQ].
- **The prescribed cone (γ_e = 0.15) is not entered at solution 7:** the rest delivers 0.143 or 0.136. So the inequality with its published constants closes a chain only up to solution 6.
- *Data classes that were not checked before.* Limit of width 0 along rays: at most 0.05 of the allowed value. Data in X < 0.3: smallest eigenvalue 1.000 in units of μγ_e, since such data leave through the center. Data in X > 5: 0.998. **P1 holds for narrow and for core data.** My test uses all grid functions and not splines.
- *Selection on solutions 2 to 4 only* (`selection.py`, 12 weights; rule: maximum of delivered/threshold). Selected: far exponent 3, cutoff 30, γ_e = 0.126. **It holds on 5C, 6A, 6B, 7, b7** (margin 0.62 to 0.64). On the drift solutions it fails for (2,1) and (3,1), and holds for (4,1), (5,1), (6,1), (3,2).
- *Published constants on the drift solutions* (not reported in [QP] 1.2): thresholds 0.306, 0.153, 0.100, 0.091, 0.092, 0.027 for (2,1), (3,1), (4,1), (5,1), (6,1), (3,2). **So (2,1) and (3,1) fail at γ_e = 0.15** (margins −1.04, −0.02). The constants are not universal.

### 2.2 (J2)
"Delivered" 0.965 to 0.990 is an overlap, as the author says: it is within 0.03 of cos² between the axis and the arriving image. The non-trivial content is the threshold of the passage for a cone with a formula for the axis. Here the rank-one bound is 0.156, 0.113, 0.095, 0.082, 0.076 and the threshold is 0.247 to 0.124. The second singular value is 29 to 12 % of the first. So about 40 % of the threshold comes from the complement. This is more content than in (P1).
- *Selection on solutions 2 to 4 only* (15 pairs of exponent and time): **A = 8, τ_e = −2**, γ_e = 0.325. It holds on 5C to b7. But its threshold **rises**: 0.127, 0.139, 0.160, 0.187, 0.208, 0.216. It fails on all six drift solutions.

### 2.3 (J3): is the step-by-step test automatic?
**Ingredients from the flow:** axis b (exact adjoint solution), v in the weight (exact direct solution). Compared with the leading left eigenvector of the half-period map, the axis of the first cone has cos² = 0.999999 (solution 3) and 1.000000 (4, 5C, 6A, 6B). The sentence "No eigenvector is used; the linear flow is" ([QJ] 3.3) is correct in form and not in substance.

> **Lemma B [derived].** *Let S_k be bounded, b_{k+1}∘S_k = b_k, N_k quadratic norms, C_k(A) = {N_k(p) ≤ A b_k(p)²}.*
> *(i) For each A_k < ∞ there is A_{k+1} < ∞ with S_kC_k(A_k) ⊂ C_{k+1}(A_{k+1}). So a chain whose constants are computed along the way is never lost, for any system and any weight.*
> *(ii) Let the system be periodic with a simple dominant multiplier and b, v its leading vectors. The image of C₀(A₀) under n periods, as one map, lies in C₀(A₀) for all large n if 1/(A₀‖b‖²) < cos²∠(b,v) in N₀.*
> *(iii) For each such system there are quadratic norms N_k for which each single step is strict.*
> *Proof.* (i) On b_k(p) = 1, N_k(p) ≤ A_k bounds p, hence N_{k+1}(S_kp). (ii) On C₀ the normalized image tends to v uniformly. (iii) Write p = b(p)v+w, b(w) = 0. Divide by the growth of v. On ker b the spectral radius is < 1, so there is an adapted norm M_k that decreases in each step. Take N_k = b²+M_k. ∎

So the statement "each step is tested" has no content by itself. The content is: (1) the value of cos²(b,v), (2) the accumulated loss when the norms are *multiplication weights*. Is (2) automatic? **No** [num] (`auto.py`, 24 systems per row (8 in the last Gaussian row), dimension 40, same rule for axis and weight, start 0.40):

| random periodic systems with a simple dominant multiplier | log ratio of the two leading multipliers | cycle closes step by step | rest as one map |
|---|---|---|---|
| Gaussian matrices | 3 to 14 | 0 | 0 |
| Volterra kernel with transport, kernel of both signs | 3–4; 5–7; 7–10; 10–14 | 0; 0.04; 0; 0 | 0.04; 0.17; 0.42; 0.42 |
| the same, **positive** kernel | 3–4; 5–7; 7–10; 10–14 | 0.04; 0.12; 0.29; 0.46 | 0.08; 0.17; 0.38; 0.46 |

- The same test on the control loops (`loops3.py`, code of the report): the logarithm of the contraction over the rest is −0.8 for solution 1, and **+15 (loop3), +11 (loopb), +4 (0.8·solution 1)**. loop3 has the real simple multipliers 2.58 and 1.26 and fails also without the quotient (+8). *Limit:* on these coarse grids the cone constant is lost at the first node also for solutions 1 and 2, so only the contraction can be compared. For 0.5·(solution 1) the code stopped with a singular matrix.
- **Conclusion.** (J3) is not satisfied by every system with a gap, so the concern "carries no information" is refuted. The passing is favored by a kernel with the sign structure of (3.1) of [QJ]. So the information is: *between b and v the true kernel is close enough to a positive one that the relative-entropy contraction survives in a multiplication weight.* It is a quantitative statement on the computed flow and not a certificate with prescribed cones.

---

## 3. Independent numerical check
**Method.** The flow is the one of [RQ] (finite differences on a moving grid, fourth-order Runge–Kutta), written by the first referee and not by the author. I verified its generator with a complex-step derivative of my own right side: agreement 3·10⁻⁶ to 4·10⁻⁴ modulo V_x (`gencheck.py`). My own parts: arrival time, cones, tests by eigenvalues on all grid functions, exact trust-region value for (J3). All times are treated with order four, that is, above the order two that was asked for.

**Passage of (J2)**, threshold < delivered, A = 10, τ_e = −2:

| solution (grid points) | here | report |
|---|---|---|
| 3 (300; 440) | 0.247 < 0.965; 0.247 < 0.965 | 0.247 < 0.965 |
| 4 (360) | 0.187 < 0.985 | 0.187 < 0.986 |
| 5: s5B (400; 560); **s5C** (400) | 0.159 < 0.990 in all three | 0.159 < 0.991 |
| 6: **s6A, s6B** (440); s6C (440; 620) | 0.138 < 0.990 in all four | 0.138 < 0.991 |
| 7: y7, b7, s7A (480), approximate | 0.124, 0.125, 0.125 < 0.990 | 0.124, 0.125 < 0.991 |

The log of the report gives **0.138** for s7A, and not the 0.125 in its table. My value is 0.125. The difference is a coarse grid or an earlier state of the file; I could not decide, because s7A was removed.
*Note:* the reviewed reports used s6B and s6C for solution 6. s6B is converged and s6C nearly (last step 7·10⁻¹¹). So their rows for solution 6 were not from an approximate state. Solution 7 is approximate in all of them.

**(J1)** C at τ = −2: 0.980, 0.978, 0.980, 0.981, 0.981 for 3, 4, 5C, 6A, b7. Confirmed. At τ = −1 it falls: 0.945, 0.933, 0.924, 0.910, 0.895. Two remarks. C is itself computed from two flow solutions; it is a diagnosis and not a certificate. And the repair changed the weight **and** the time: at the old time −1 the steep weight does not close for solutions 5 to 7. "The failure was due to the weight" is right at τ = −2 and incomplete for the chain of [QP].

**(J3)**, start 0.40, weight II:

| solution | 3 | 4 | 5C | 6A, 6B | 7, b7 |
|---|---|---|---|---|---|
| at τ_e, here | 0.657 | 0.707 | 0.689 | 0.685, 0.685 | 0.647, 0.630 |
| at τ_e, report | 0.660 | 0.688 | 0.674 | 0.664 | 0.652 |
| **after the passage, here** | **0.869** | **0.861** | **0.851** | **0.844, 0.844** | 0.829, 0.836 |
| after the passage, report | 0.854 | 0.833 | 0.758; 0.811 | 0.778; 0.793 | 0.750; 0.740 |

Second grids: 0.871 (3), 0.850 (s5B, 560), 0.843 (6A, 620).

**Reason for 0.76 against 0.81** (`grid5.py`, code of the report):
1. Both runs load **the same file s5B**. So the error of its period cannot be the reason. s5B and s5C give 0.851 and 0.851 in my test. The suggested explanation is refuted.
2. The number of splines (50, 70) has no effect: 0.758, 0.758; 0.811, 0.811.
3. Exchange of the first weight between the grids changes the value by 0.01 to 0.02. Not sufficient.
4. **The axis of the first cone uses the nodal values of the adjoint solution, and these have noise at the element ends** (9 to 10 % in L² against a spline fit). The weight was smoothed, the axis was not. cos² between the nodal and the smoothed axis is 0.89 on one grid and 0.95 on the other. With the smoothed axis (60 or 90 splines) the two grids give **0.851 and 0.856**.

So the published return values are lower than the correct ones, and their irregular fall is a grid effect. The conclusion of [QJ] improves. The conversion of the exit cone 0.80 into the first cone is affected in the same way: here 0.647, 0.663, 0.625, 0.533, 0.533 (3, 4, 5C, 6A, 6B) against 0.64, 0.59, 0.56, 0.48. The fall from solution 5 to 6 remains.

---

## 4. Trend

**(P1), (J3).** Limits for H → ∞ from fits c+a/H and c+a/H² (`trend.py`) [num, heuristic]:

| quantity | solutions 3–6 | 4–6 | 3–7 | 4–7 |
|---|---|---|---|---|
| margin of P1 | 0.64, 0.69 | 0.65, 0.69 | 0.65, 0.69 | 0.67, 0.70 |
| delivered for P1 | −0.03, 0.11 | −0.04, 0.08 | −0.03, 0.10 | −0.03, 0.08 |
| J3 after the passage | 0.82, 0.84 | 0.81, 0.83 | 0.81, 0.83 | 0.79, 0.82 |
| J3 at τ_e | 0.72, 0.71 | 0.64, 0.67 | 0.67, 0.68 | 0.59, 0.64 |
| threshold of J2 | 0.03, 0.10 | 0.04, 0.10 | 0.03, 0.10 | 0.04, 0.10 |

- The margin of P1 and the values of J3 level off, and solution 7 does not decide this. The rest side of P1 falls below the prescribed 0.15 already at solution 7.
- **Threshold of J2: the fits do not decide between 0.03 and 0.10. Two other tests show that the limit is not 0.**

**Test 1: the axis at longer periods.** I kept the passage of solution 6A and evaluated the axis formula for other periods. The threshold is 0.134, 0.126, 0.129, 0.138, 0.148 at H of solutions 3 to 7, and 0.156, 0.164, 0.167, 0.168, 0.171 for extrapolated longer periods (log 1/ρ_c extrapolated by hand, up to H = 40). So with a limit passage operator near that of solution 6 the threshold **rises again to about 0.17**. The observed fall comes from the change of the passage operator between solutions 3 and 7. This limit would still be favorable (0.17 < 0.99), but it is not 0.

**Test 2: data near C.** Necessary condition [derived]: with r = γ_xf²/((1−γ_x)‖Pu_e‖²), f² = squared amplification of narrow data, the threshold is at least r/(1+r). (*Proof:* the S-lemma gives μ. Narrow data give γ_xf² ≤ μγ_e. The unit vector u_e gives μ(1−γ_e) ≤ (1−γ_x)‖Pu_e‖².) Near C the two weights give f² ~ ρ_c(τ_x)²/ρ_c(τ_e)^{A}, and ρ_c(τ_e) falls with the period (1/ρ_c(−2) = 7.5, 11.4, 18, 30, 52). Values of f²/‖Pu_e‖², A = 10 (`far.py`) [num]:

| τ_e | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| −1 | 1.1 | 9.2 | 1.1·10³ | 1.7·10⁶ | 5.7·10⁹ |
| −1.5 | – | – | 0.049 | 0.83 | 230 |
| **−2** | 6.6·10⁻³ | 1.4·10⁻³ | 5.4·10⁻⁴ | 4.8·10⁻⁴ | **1.6·10⁻³ to 1.8·10⁻³** |

- **At τ_e = −2 the quantity has passed its minimum and rises by a factor 3.4 to 3.8 from solution 6 to 7.** At −1 and −1.5 the rise accelerates until the cone is lost. The value 1 is passed near solution 3 for −1 and solution 6 for −1.5. Extrapolated: between solutions 9 and 13 for −2 [HEURISTIC]. **So "closes with a margin that does not decay" is not supported for fixed A = 10 and τ_e = −2.** The observed range ends before the failure.
- At −1.5 the splines of the report miss this: 0.43 and 0.70 for solutions 6 and 7, against 0.50 and *no admissible constant* with all grid functions. At −2 both agree.
- **Repair [num]** (`weightfix.py`): w = w₁₀+εw₄, both normalized at X = 1, ε = 0.003. Thresholds 0.230, 0.175, 0.150, 0.133, 0.124 and delivered 0.964, 0.984, 0.989, 0.989, 0.988 (3, 4, 5C, 6A, b7). The amplification from x > ½ falls to 5·10⁻⁸ and below for 6A and b7, and keeps falling. This ε was chosen with all solutions in view. Later work should use such a tail.

---

## 5. Controls and the shift
**Is the quotient needed?** No, for long periods. On true solutions *without* the quotient [num]: (J3) gives 0.862, 0.855, 0.842, 0.833, 0.824 after the passage (3, 4, 5C, 6A, b7). (J2) closes: 0.431 < 0.706 (3), 0.305 < 0.733 (5C), 0.269 < 0.744 (6A). (P1) closes barely: 0.112 < 0.116 (6A). Reason: from solution 2 on, the second rate (1.76 and above) exceeds the rate 1 of the shift. The author's own statement, that without the quotient solution 1 fails too, is specific to solution 1.

**Backgrounds that do not solve the field equation** (`j3.py`, `modpass.py`; solutions 3 and 5 changed):

| change | defect of the field equation (median) | leading rates | P1, J2, J3 |
|---|---|---|---|
| factor 0.8, 0.9, 1.1, 1.25 on h | 0.4 to 1.2 | no common pattern | **fail, with and without the quotient**, also for 0.9·(solution 5) with a gap (3.45; 2.91) |
| time deformed, solution 3 | 0.2 to 0.4 | 2.56; 2.53 and 2.63; 1.97 | fail |
| **time deformed, solution 5** | 0.14 | 3.52; 2.72 | **J2 and J3 close, with and without the quotient** (J2 without: 0.652 < 0.727; J3: 0.88 and 0.76); P1 fails |
| time deformed more, solution 5 | 0.26 | 3.76; 2.71 | J3 closes in both forms; J2 closes only with the formal quotient |
| memory kernel changed by a random smooth factor of relative size 0.5 | operator not the linearization | 3.67 to 3.86; 2.6 to 3.1 | J2 and J3 close, with and without the quotient |
| the same, size 1 and 2 | – | various | solution 3, size 1: J3 closes; solution 5 and size 2: J2 fails, J3 fails or is marginal (0.435) |

**Decisions.**
1. "Loops fail only at the quotient by the shift" is **not correct as a general statement.** Backgrounds with a changed amplitude fail without the quotient too, and true solutions with long periods pass without it. For the loops of half period 1.72 the quotient decided only because V_x is not transported there.
2. The construction sees the background (amplitude, plateau value of θ, time dependence). It does not see *whether the background solves the field equation*. A non-solution passes, with and without the quotient.
3. **This is acceptable, and it is no error.** The chain is a statement on a linear non-autonomous operator. Where it closes, that operator has a dominant mode, and the computed spectra confirm this. Growth is not "proved" wrongly. The field equation enters through (a) the existence and the shape of the background, (b) the identification of V_x and E_tr as coordinate modes. For a formal quotient on a non-solution, the conclusion concerns the product of the *projected* maps and not the flow. So a quotient may be used only if V_x is transported exactly.
4. Consequence for interpretation: closing of the chain supports no mechanism that is specific to the field equation. A proof must obtain the needed properties of the background from the field equation, in the asymptotic step.

---

## 6. Corrections required in the reports
1. [QJ] result 2 and Section 2: add that A = 10 fails for longer periods by data near C, and use a tail as in Section 4. Delete "a margin that does not decay". Correct the s7A entry (0.138 in the log).
2. [QJ] result 4 and 3.3: the axis is the leading left vector to 10⁻⁶. The cycle is an overlap statement. Replace the return values by those of Section 3.
3. [QJ] Section 4: the quotient is not needed for solutions 3 and later.
4. [QJ] Theorem 5: normalization of ℓ₀. (iii) has been computed.
5. [QP] 1.2: add the rank-one remark, the failure of γ_e = 0.15 at the rest for solution 7, and the failure for (2,1) and (3,1).
6. [QP] Theorem 4: add the convergence of u_x and V_x.

## 7. Decision
**Established.** (a) The propositions of Section 1, among them the plateau contraction for the limit operator. (b) Numerically, without error bounds, for solutions 3 to 6 including two converged states of solution 6: the two passage inequalities between prescribed cones; the delivery of the explicit cone by the rest as one map; the step-by-step chain with the flow solutions b and v.

**May be said:** "For solutions 3 to 6, a piecewise quadratic cone closes numerically over a half period. The passage maps one explicit cone into another, with a threshold 0.25 to 0.14. In the rest, the loss step by step in multiplication weights is moderate if the axis and the weight are taken from the leading direct and adjoint solutions."
**May not be said:** that the chain is a certificate independent of the mode; that the margins are uniform in the period; that the J2 thresholds tend to 0; that the J2 weight works for all long periods; that the controls show a role of the field equation.

**Should later work proceed to the asymptotic formulas? Yes, with these conditions.**
1. Use the exact plateau pair (R,L) of [QP] Theorem 2, where positivity is proved, as the starting point. The pair (b,v) with weight II has no formula: the Bessel formula for b has cos² ≤ 0.02 with b.
2. Use an entry weight with a tail of power −4 or flatter, and a time τ_e that is tested against data near C.
3. The error budget is finite: from 0.685 at τ_e to the threshold of about 0.09 there is a factor e^{1.5} in the tangent of the angle [derived from the published threshold]. An error of the formulas that acts per unit of time must therefore be o(1/H) on average, unless the plateau contraction is used to absorb it.
4. First test, before any proof: the relative error of a formula for b in the front region for solutions 4, 5, 6 (converged states). If it does not fall with the period, the first open line cannot be closed in this form.

## 8. Not checked
Cited papers; existence of the backgrounds; the instant inequality with 110 parameters ([QP] Section 3); Theorem 3 numbers of [QP] Section 4; weight I and the rows with axes h_x, L, Rθ, T of (J3); the sign shares of [QJ] 3.1; the contraction values of `limitgap.py`; convergence of the passage operator ([QP] 1.1); K = 1/3; the law (1.2) itself. Solution 7 is approximate in every row. The extrapolations of Section 4 are heuristic. The random systems are three families, and the fractions depend on them.

## 9. Files (`review_quadratic_chain/`, run inside with `../.venv/bin/python`; propagators are cached in the directory of the variable CACHE, outside the repository)
`lib.py` (cones, tests), `gencheck.py` (generator), `passage.py`, `far.py`, `weightfix.py`, `selection.py`, `trend.py`, `overlap.py` (P1, J1, J2), `j3.py`, `extra.py`, `grid5.py` (J3), `auto.py`, `loops3.py`, `modpass.py` (controls), `runj3.sh`, `run2.sh`, `logs/`. Logs with `_6_` and `_7A_` used the states s6C and s7A, which were removed from `solution_6/st/` during this review; the other rows can be repeated. In the logs of `modpass.py`, `far.py` the value 9 means that no admissible constant was found.
