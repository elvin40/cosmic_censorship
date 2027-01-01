# The passage of the zero of θ through the core as one operator, and quadratic cones for long periods (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_QUADRATIC_CHAIN.md`. The proofs hold, with added hypotheses in two theorems; the numbers are reproduced, also on the converged solution 6. The evidence for long periods is weaker than stated here: the passage is nearly of rank one; the closed cycle with the adjoint-solution axis is an overlap statement; the entry weight X^-10 is expected to fail for longer periods unless a small tail is added; a time-deformed background that does not solve the field equation also passes, so closing is not evidence for a mechanism of the field equation. No uniform statement follows.

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model everything is reduced to (H1), a strictly invariant cone field for the linearized flow through the passage of the zero of θ. A quadratic cone with an axis given by the background is the first cone type that is not obstructed by rotation. One background inequality over the core passage remained. This run treats the half period in parts.

**Result. The inequality for long periods is not proved. The passage is not the obstacle: its matrix inequality between two prescribed cones holds, and its margin levels off. The first failing line for long periods is the join at the entry of the passage, on the side of the rest of the half period.**
1. **The passage as one operator** (times −1 to 0.75 around the arrival of the zero of θ at ρ_c). Entry and exit cones have the axis h_x and fixed weights and constants; no spectral data of the map enter. The inequality PᵀQ_xP−μQ_e ≥ m holds for solutions 2 to 7. Its smallest eigenvalue, in units of μγ_e, is 0.81, 0.77, 0.74, 0.72, 0.71, 0.72 (needed > 0) [NUMERICAL]. The operators themselves converge more slowly: the distance to solution 6 is 0.95, 0.79, 0.42 for solutions 3, 4, 5.
2. **The rest of the half period does not fit for long periods.** The entry cone needs a constant γ_e above a threshold that levels off at 0.04. The rest delivers at most 0.50, 0.35, 0.26, 0.20, 0.16, 0.14. Both conditions hold up to solution 7, and the trend is unfavorable. An entry axis from the plateau analysis turns this around: then the arriving data fit better (cos² = 0.86, constant), and the threshold rises to 0.80. Of the prescribed axes tested, none has both limits under control.
3. **The plateau.** A cone that is constant in time cannot be strictly invariant there (Proposition 1, PROVED HERE). With the moving weight L/R (R, L = a positive solution and a positive adjoint solution) the cone around R contracts for the plateau limit operator, by an exact identity (Theorem 2, PROVED HERE). The contraction over a half period grows like 2.3·H^{1/3} [NUMERICAL].
4. **Instant form (3.3) of QUADRATIC_CONES.** With the axis h_x and 110 free weight parameters it closes for solutions 2 and 3 (smallest slack at dense samples +0.05 and +0.02), is undecided for 4, and does not close for 5. With the exact left functional as axis, a multiplication weight exists for solutions 2 to 6 with the margins 0.96, 0.71, 0.58, 0.47, 0.40. So the weight is not the obstacle and the axis h_x is. The second axis uses the spectrum.
5. **Uniform theorem** (Theorem 4, PROVED HERE as an implication): three inequalities with constants independent of the period give a growing mode for all long periods. None of the three is proved for the exact solutions.

**Implication:** the core passage can be treated as one operator with a margin that does not decay in the computed range. This does not yet give a uniform statement, because the cone that the plateau delivers and the cone that the passage needs move apart as the period grows. The missing object is an entry cone given by the background that is good on both sides.
**Verdict: good for the passage and the plateau as separate parts; bad for the join between them with the axis h_x at long periods; neutral for WCC and SCC (no case is proved).**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `quadratic_passage/`. [QC] QUADRATIC_CONES, [FS] FAMILY_STRUCTURE, [CU] CONE_UNIFORM, [CC] CENTER_TOOLS, [RD] REVIEW_DOMINATION. [RQ] REVIEW_QUADRATIC_CONES appeared during the run and was read before the conclusion; Sections 0, 1.3, 3, and 4 use it. `SOLUTION_6.md` did not exist.

**Backgrounds.** Solutions 2 to 5 as in [QC]. Solution 6: two states of the running computation in `solution_6/st/`, s6B (P = 22.392) and s6C. The quantities compared on both, those of Sections 1 and 4, agree in 2 to 3 digits. Solution 7 is approximate (y7). p = ∂_xδh, label of the center, modulo V_x; X = x/ρ_c; H = half period; τ = time after the zero of θ reaches x = ρ_c. Time unit: −log r_C.

---

## 0. What a half-period test can show, and which criterion is used
- [RQ] Lemma A (read there): a cone with axis u and constant c² can be invariant under a half-period map only if 1−cos²∠(u,β) < c² < cos²∠(u,v), v = leading mode, β = leading left functional. If the gap is large this is also sufficient. So invariance over one half period of one orbit contains only "the multiplier is real, simple, dominant" and an overlap. **I do not use the growth of a half-period margin as evidence.** This concerns Section 4 below.
- A strict inclusion for the *passage* between two prescribed cones is not of this type: it is a statement about a map from one space to another.
- *Criterion.* {Q ≥ 0} in weighted L² has empty interior in the sup norm of δh, so it never satisfies (H1) directly ([RQ] 4.2). For one periodic orbit I use: [QC] Theorem 1 in the weighted space W modulo V_x, then L5 and equality of the spectra outside the essential radius ([RQ] 4.1), then a narrow cone in the norm of (H1) ([RD] 2.3). For a limit set that is not one orbit nothing is claimed.
- *Essential rate in W.* For a factor (1−x)^b it is κ+½(b−1)(1−κ) ([RQ] 4.1). The cones of Sections 1 and 4 have b = 1, so it is κ < 1. The weights of Section 3 have b ≤ 2.5, so it is at most 0.95 there.

---

## 1. The passage operator

P_n = the propagator from τ_e = −1 to τ_x = 0.75 in the variable X. By [CC] Proposition 1 the core problem does not contain ρ_c.

### 1.1 Convergence [NUMERICAL] (`conv.py`, `conv_a.log` to `conv_c.log`)
Data with support in X < 8, output for X < 30, both modulo V_x, reference solution 6.

| quantity | 3 | 4 | 5 (two grids) | 6, second state | 7 (approx.) |
|---|---|---|---|---|---|
| θ at τ_e, largest difference for X < 4 | 0.54 | 0.18 | 0.022 | 0.0001 | 0.07 |
| θ at τ_x | 0.071 | 0.025 | 0.007 | 0.0001 | 0.05 |
| B/ρ_c at τ_e, relative | 0.57 | 0.39 | 0.17 | 0.0001 | 0.07 |
| ‖P_n−P_6‖/‖P_6‖ | 0.95 | 0.79 | 0.42 | 0.004 | 0.37 |
| the same with τ_e = −0.75, X < 6 | 1.00 | 0.71 | 0.27 | – | 0.25 |
| 1−cos² between the arriving data v_n and v_6, X < 8 | 0.77 | 0.21 | 0.015 | 0.0000 | 0.007 |
| cos² of h_x and P_nv_n at the exit | 0.920 | 0.909 | 0.902 | 0.898 | 0.891 |

- The differences fall in each step from 3 to 5. **Convergence to one limit operator is supported and not shown.** The values for solution 7 contain the error of its background.
- The error is mainly a factor: P_5 = e^{−0.29}P_6 in the best fit at τ_e = −1, e^{−0.06} at τ_e = −0.75. ‖P_6‖ = 3·10⁴, so a small error of the rates changes P much. Cones do not see a common factor. After its removal the distance is 0.44 (solution 5), so this is not the full explanation.
- The last row fits 0.875+0.25/H for solutions 3 to 6 within 0.001 [HEURISTIC].

### 1.2 The matrix inequality [NUMERICAL] (`pineq.py`)
Q(p) = ⟨u,p⟩²−γ⟨p,p⟩, u = h_x normalized. Exit weight w_x = X^{−2}(X²/(1+X²))²(1−x), which is the weight of [QC]. Entry weight w_e = w_x·(1/(1+X²)+1/100). γ_e = 0.15, γ_x = 0.4.

| solution | 2 | 3 | 4 | 5 | 6 (two states) | 7 |
|---|---|---|---|---|---|---|
| smallest eigenvalue of PᵀQ_xP−μQ_e, divided by μγ_e, best μ (needed > 0) | 0.81 | 0.774 | 0.737 | 0.717 | 0.709, 0.709 | 0.715 |
| logarithmic width of the interval of μ | 3.2 | 3.7 | 3.9 | 4.1 | 4.2 | 4.2 |
| threshold for γ_e | 0.015 | 0.025 | 0.033 | 0.037 | 0.038 | 0.037 |
| ceiling for γ_e | 0.63 | 0.42 | 0.30 | 0.22 | 0.17 | 0.15 |

> **Proposition 0 [PROVED HERE].** *Let u_e, u_x be the unit axes, L the map of the rest of the half period. (i) If P maps {Q_e ≥ 0}∖0 into {Q_x > 0} for some γ_x > 0, then γ_e > sin²∠(u_e,Pᵀu_x) ("threshold"). (ii) If L maps a cone that contains u_x into {Q_e ≥ 0}, then γ_e ≤ cos²∠(u_e,Lu_x) ("ceiling").*
> *Proof.* (i) Let p be the projection of u_e on the kernel of ⟨u_x,P·⟩. cos²∠(u_e,p) = sin²∠(u_e,Pᵀu_x). If γ_e is not larger, Q_e(p) ≥ 0 and Q_x(Pp) ≤ 0. (ii) is the definition. ∎

- So threshold < ceiling is necessary. In a scan of 12 entry weights on solutions 3 to 7 at three entry times it also decided the test nearly always (`entry_scan.log`).
- **The passage side levels off. The ceiling falls like H^{−1.3}.** This is the first failing line for the axis h_x: the join at the entry, on the side of the rest. Extrapolated, threshold and ceiling meet near H = 35 [HEURISTIC]. For other weights they meet earlier (H = 16 for the weight of [QC] at τ_e = −1.5). This agrees with the angle sums 62° to 87° of [RQ] 2.2.
- *Reason* [HEURISTIC]. For long periods the mode at the entry extends to log X of order H^{1/3}, and h_x ~ 1/X stays in the core.

### 1.3 The chain with prescribed axes [NUMERICAL] (`profiles.py`)
The axis may change through the passage. Entry axes: h_x; and Rθ, where R is the plateau solution of Theorem 2, p_R = x^{−2}q^{−ν}J_ν(q), Z = 2.08H, log x replaced by log x−1, times X²/(1+X²). The factor θ gives the change of sign at the front. Exit axes: h_x; (1+X)^{−2}. All depend on ρ_c, H, and θ at one time. The chain: exit cone γ_x = 0.4 → largest γ_e that the rest delivers → largest γ_x that the passage then delivers (needed > 0.4).

| solution | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| **τ_e = −1, entry h_x:** threshold < ceiling | 0.02 < 0.63 | 0.03 < 0.42 | 0.03 < 0.30 | 0.04 < 0.22 | 0.04 < 0.17 | 0.04 < 0.15 |
| chain, exit h_x: γ_e; γ_x | 0.50; 0.93 | 0.35; 0.91 | 0.26; 0.89 | 0.20; 0.88 | 0.16; 0.87 | 0.14; 0.86 |
| chain, exit (1+X)^{−2}: γ_x | 0.88 | 0.91 | 0.91 | 0.90 | 0.89 | 0.87 |
| **τ_e = −1.5, entry Rθ:** threshold < ceiling | 0.28 < 0.75 | 0.46 < 0.81 | 0.62 < 0.84 | 0.71 < 0.86 | 0.77 < 0.87 | 0.80 < 0.86 |
| chain, exit h_x: γ_e; γ_x | 0.52; 0.88 | 0.72; 0.88 | 0.79; 0.87 | 0.82; 0.85 | 0.84; 0.83 | 0.84; 0.79 |
| τ_e = −1, entry Rθ: threshold, ceiling | 0.32, 0.52 | 0.49, 0.57 | 0.62, 0.63 | **0.68, 0.66** | **0.71, 0.67** | **0.72, 0.65** |

- Both chains close at solutions 2 to 7 (Rθ at τ_e = −1.5). The two axes have opposite limits: **h_x follows the left functional of the passage (threshold constant), Rθ follows the arriving mode (ceiling constant).** The distance threshold to ceiling decreases in both cases: 0.61 to 0.11 and 0.47 to 0.06.
- The constant ceiling 0.86 of Rθ supports the plateau analysis: the direction of the arriving data is given by the explicit Bessel solution with no fit to a mode.
- So in the weight w_e the arriving direction and the functional Pᵀu_x become more orthogonal as H grows (their cos² falls from 0.44 to 0.12 at a₁ = −4 between solutions 3 and 7, `entry_scan.log`). No axis can repair this in one fixed weight; the weight must change too. With the weight x³L/R of Theorem 2 at the entry (power 1 and ½, τ_e = −1, −1.5, −2; `profiles_expl.log`) the axis Rθ has thresholds above 0.86 and no chain closes with it.
- *Selection.* γ_x = 0.4, the entry weight, the shift by 1 in log x, and the two times were chosen with the computed maps in view. The axes are formulas.

---

## 2. The plateau

> **Proposition 1 [PROVED HERE; uses [QC] Theorem 1].** *On an exact plateau x₀ < x ≤ 1 (a = 1, θ = ±1, B = x, data supported there), no bounded Lorentz form that is constant in time is strictly invariant with a uniform relative margin, in any weight bounded above and below.*
> *Proof.* The generator is A = 1+3J, Jp = x^{−2}∫_{x₀}^x y p dy ([QC] 3.1). J is a Volterra operator with a bounded kernel, so its spectrum is {0}, and e^{tA} has the spectrum {e^t}. By [QC] Theorem 1 strict invariance gives a simple eigenvalue z₁ and a spectral radius < |z₁| on a complement of codimension one. This contradicts the spectrum. ∎

So the contraction asked for in the task is not possible with one fixed weight for all times. The weight must move.

> **Proposition 2 (power weights) [PROVED HERE].** *Let the core radius grow with the constant rate g > 0. In X = x/ρ_c, on a plateau of infinite logarithmic length, the generator acts on X^{z−1} as 1+3/(1+z)+g(z−1). In L²(X^{a₁}dX), a₁ < 3, the largest value of its symmetric part is 1−2g+3/(1+ζ)+g(1+ζ), ζ = (1−a₁)/2. The minimum over a₁ is 1−2g+2√(3g), at a₁ = 3−2√(3/g).*
> *Proof.* The operator is a convolution plus a translation in log X, so it is normal in this space, with the symbol on the line Re z = ζ. Re 1/(1+z) is largest at Im z = 0. Minimize over ζ. ∎

The minimum is the edge of the continuous spectrum of the momentary core in [FS] (3.1): with g = (k−1)/(k+1) and dt = ½(k+1)dT_c the terms agree, except −2g, which comes from the variable p and integrates to the change of log ρ_c. So power weights give no contraction beyond this edge.

**The moving weight.** For the plateau limit operator of [FS] 3.2, y_U = ¾∫_{V_c(U)}^V y dV′, V_c ≤ V ≤ 0, U = 2t, V = 2 log x, p = e^{t}x^{−2}y up to a constant.

> **Theorem 2 [PROVED HERE].** *Let V_c be continuous and nondecreasing. Let R > 0 solve the equation, and let L > 0 solve −L_U = ¾∫_V^0L dV′, L(U,V_c(U)) = 0. Put ρ = y/R, dm = LR dV, normalized by ∫dm = 1. Then*
> (2.1) ∫ρ dm is constant, d/dU ∫ρ²dm = **−¾∬_{V′<V}L(V)R(V′)(ρ(V)−ρ(V′))²dV dV′**.
> *So for each A > 1 the cone {∫(L/R)y²dV ≤ A(∫Ly dV)²} is invariant, its axis is y = R, and A−1 decays like exp(−2∫g dU), g = ½inf(right side)/Var.*
> *For the core curve U|V_c| = Z²/3, with ζ = −UV and q = √(3ζ): R = U^νq^{−ν}J_ν(q), L = U^{1−ν}q^{ν−1}J_{ν−1}(q), where ν−1 is the largest zero of μ ↦ J_μ(Z). Then g·U is a positive constant.*
> *Proof.* ρ_U(V) = ¾∫_{V′<V}(R′/R)(ρ′−ρ)dV′ and (LR)_U = ¾L∫_{V′<V}R′−¾R∫_{V′>V}L′. Insert, and exchange the names V, V′ in the last term. The integrand is LR′[2ρρ′−ρ²−ρ′²]. The boundary term at V_c has the factor L = 0. The same computation with ρ gives 0. The Bessel formulas: put y = U^νF(ζ); then ζF″+(1+ν)F′+¾F = 0 with (ζ^νF)′ = 0 at ζ_c, that is, J_{ν−1}(Z) = 0. L is analogous. U-independence follows from the scaling. Positivity of g: the form is multiplication by a function d(ζ) ≥ d₀ > 0 minus a kernel; divided by √(d d′) this kernel is square integrable, so below the essential spectrum there are only eigenvalues. The value 0 belongs to ρ = const only. ∎

(2.1) is the relative entropy identity for positive integral equations with direct and dual solutions, for the square function. CITED for the method: Dębiec, Doumic, Gwiazda, Wiedemann, arXiv:1804.03538 (introduction and model section opened; its inequality (3.8) not read); it is usually attributed to Michel, Mischler, and Perthame, J. Math. Pures Appl. 84 (2005) (**not opened**). No novelty is claimed.

**Explicit weight:** w = x³L/R in the variable p, which depends on ρ_c(t) and Z only.

**Gain** (`limitgap.py`, Z = 2.08H) [NUMERICAL], in units of log(angle) per half period:

| H | 5.66 | 7.51 | 9.34 | 11.2 | 13.0 | 20 | 40 | 80 | 160 |
|---|---|---|---|---|---|---|---|---|---|
| contraction by Theorem 2 | 2.96 | 3.46 | 3.88 | 4.24 | 4.55 | 5.52 | 7.33 | 9.54 | 12.3 |
| upper bound (λ₁−λ₂)H for any cone | 4.02 | 4.44 | 4.80 | 5.11 | 5.38 | 6.25 | 7.91 | 10.0 | 12.6 |

- The ratio tends to 1. So the explicit weight is nearly the best one for long periods.
- The expansion of the zeros of J_μ(Z) in μ gives (λ₁−λ₂)H → 2.33H^{1/3}. **So the contraction per half period is unbounded, and per unit of time it tends to 0 like H^{−2/3}.** A loss in the passage that is bounded in H is then compensated.
- *Checks* (`check.py`): R and L solve their equations to 10⁻⁹; both sides of (2.1) agree in nine digits.

**The explicit weight on the computed solutions** (`piece.py`, `budget.log`) [NUMERICAL]. Regularization: log x is replaced by log x−1, a factor 1−x, and a core factor (X²/(1+X²))^{−1/2}. Budget with the exact left functional β as axis (times near −1 and 0.75):

| solution | rest: ∫(top of the symmetric part on ker β) | passage: log norm on ker β | sum | λ₁H | margin |
|---|---|---|---|---|---|
| 3 | 7.91 | 8.56 | 16.47 | 17.51 | +1.04 |
| 4 | 12.25 | 8.63 | 20.87 | 24.11 | +3.24 |
| 5 | 16.93 | 9.29 | 26.22 | 30.73 | +4.51 |
| 6 | 23.34 | 9.52 | 32.86 | 37.37 | +4.50 |

So with the plateau weight the plateau part closes instant by instant and the passage costs 8.6 to 9.5 in the exponent, nearly independent of H. *The axis β uses the spectrum.* **Negative result:** the same weight with a background axis (one adjoint solution that ends as h_x in the middle of the plateau, five positions of the join, solutions 3 and 4 complete) does not close. At the join cos²∠(h_x, axis) is only 0.37 to 0.63 (`piece.log`, run for solution 5 stopped).

---

## 3. The instant inequality (3.3) for solutions 4 and 5

**Method** (`axis.py`, `opt.py`). log w = a power weight (3 parameters) + a periodic spline in t and asinh X (110 parameters). y = log γ is a periodic function with 24 parameters. (3.3) is y′ ≤ M(t,y)−δ, M = the minimum of d/dt log cos²(p,h_x) over cos²(p,h_x) = e^y. The smallest slack is maximized with exact gradients. cvxpy is installed (1.10), but with the axis ⟨h_x,·⟩_w the problem is not convex in w, so I used the direct optimizer.

| solution | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| axis h_x, [QC] (4 parameters) | +0.13 | +0.04 | −0.16 | −0.31 | – |
| [RQ], second-order step | +0.11 | −0.002: undecided | – | – | – |
| **axis h_x, this run**, at the optimization times | +0.21 | +0.09 | −0.06 | −0.14 | – |
| **the same solution at 3 to 8 times more times, finer x grid: smallest slack** | **+0.05** | **+0.02** | −0.08 | −0.12 | – |
| mean slack over the half period there | +0.25 | +0.14 | 0.00 | −0.08 | – |
| λ₁−mean top on ker β, free weight | +0.96 | +0.71 | +0.58 | +0.47 | +0.40 |
| bound λ₁−λ₂ | 1.12 | 0.90 | 0.77 | 0.68 | 0.61 |

(For solution 1 the row with ker β is 1.64, the bound 1.67.)
- *Meaning of the row with ker β.* If d/dt N ≤ 2κ(t)N on ker β and ⟨κ⟩ < s < λ₁, then Q = αβ²−N with large α satisfies dQ/dt ≥ 2sQ+δN after a periodic change of the scale of N. [PROVED HERE: scale β so that it has the exact rate λ₁, and scale N so that κ is constant; write p = β(p)v₀+w; the cross terms in β(p) and w do not contain α, so large α is sufficient.] So **an instant form with a multiplication weight exists for solutions 2 to 6**. The statement of [QC] that the angle must open faster than the rest can close it is an effect of the axis h_x, in the family searched.
- *Time step and closing test.* [RQ] 3.4 found that the values of [QC] came from a first-order step and a weak closing test. Here there is no time stepping: y(t) is an explicit periodic spline, and the inequality is tested at each sample (`axcheck.py`). So for solution 3 a family is found that closes at all 720 samples; the weights are more general than those of [QC] and [RQ]. The slack 0.02 is small and has no error bound.
- *Can the h_x form close for long periods?* Not supported: the values fall with the period. For solution 4 the mean slack is 0, so the sign is undecided. The optimizer is local. **Not excluded: OPEN.** Any uniform margin per unit time is excluded by λ₁−λ₂ → 0 ([QC] Proposition 5).
- *What the piecewise form gains:* it replaces a margin per unit time by a margin per half period.
- *Grids.* The row with ker β on finer grids in t and x: solution 3 +0.707 (before +0.705), solution 5 +0.475 (before +0.474). The statement on Q = αβ²−N uses [QC] Theorem 3 with the repair of [RQ] 1.3.

---

## 4. The entry cone carried by the flow

*By Section 0 this is a half-period test: the entry axis is the image of h_x under the flow. It gives explicit constants for Theorem 4. It is no independent evidence for a mechanism, and the fall of q with the period reflects the gap.*

**Rule.** Exit cone at τ_x = 0.75: {⟨u_x,p⟩² ≥ γ_x⟨p,p⟩}, u_x = h_x normalized, weight w_x, γ_x = 0.4. Entry cone at τ_e = −1: {p = c(v+r) : ‖r‖_e ≤ q‖v‖_e}, v = L_nu_x, weight w_e. This is again a quadratic cone. Its axis v is the image of h_x under the linearized flow of the background over the time H−1.75. No spectrum is used, but the flow is.

> **Theorem 3 [PROVED HERE].** *Let L p = l(p)(v+r) with l > 0, ‖r‖_e ≤ q‖v‖_e on {⟨u_x,p⟩ = 1} ∩ exit cone. Let α = ∠(u_x,Pv), K = ‖P‖‖v‖/‖Pv‖, and qK < 1. If*
> (4.1) **α+arcsin(qK) < arccos √γ_x**,
> *then T = PL maps the exit cone strictly into itself, into the cone with γ′ = cos²(α+arcsin qK) > γ_x. If in addition ⟨u_x,Tp⟩ ≥ e^{(1+ε)H}⟨u_x,p⟩, which follows from min l·‖Pv‖(cos α−qK) ≥ e^{(1+ε)H}, then a real simple growing mode modulo V of rate ≥ 1+ε exists, and (H1) holds on the orbit as in [QC] Section 1.*
> *Proof.* ∠(Pv,P(v+r)) ≤ arcsin(‖Pr‖/‖Pv‖). Add the angles. ⟨u_x,Tp⟩ ≥ l(‖Pv‖cos α−‖P‖‖r‖). The rest is the proof of [QC] Theorem 1. ∎

**Values** (`two.py`, `two.log`) [NUMERICAL]. All numbers are operator norms on 40 to 70 smooth splines, modulo V_x.

| solution | q | K | qK | α + arcsin qK (needed < 50.8°) | rate ≥ | λ₁ |
|---|---|---|---|---|---|---|
| 2 | 0.373 | 1.23 | 0.460 | 13.5+27.4 | 2.60 | 2.88 |
| 3 (two grids) | 0.176 | 1.52 | **0.267** | 16.3+15.5 | 2.97 | 3.09 |
| 4 (two grids) | 0.107 | 1.84 | **0.198** | 17.5+11.4 | 3.13 | 3.21 |
| 5 (three grids) | 0.075 | 2.18 | **0.164** | 18.2+9.4 | 3.23 | 3.29 |
| 6 (two states) | 0.054 | 2.57 | **0.139** | 18.6+8.0 | 3.29 | 3.34 |
| 7 (approx.) | 0.042 | 2.86 | **0.120** | 19.3+6.9 | 3.32 | 3.37 |
| *held out:* (2,1) | 0.073 | 1.87 | 0.136 | 16.7+7.8 | 2.44 | 2.56 |
| (3,1), (4,1) | 0.051, 0.064 | 1.68 | 0.085, 0.107 | 12.5+4.9, 11.2+6.2 | 2.35, 2.28 | 2.45, 2.37 |
| (5,1), (6,1) | 0.072, 0.077 | 1.71, 1.77 | 0.124, 0.136 | 10.6+7.1, 10.2+7.8 | 2.23, 2.19 | 2.32, 2.27 |
| (3,2) | 0.003 | 1.40 | 0.004 | 22.3+0.2 | 2.51 | 2.56 |

- For drift solutions the "half period" is the full period.
- qK falls and the rate bound rises along solutions 2 to 7. K grows linearly, by about 0.18 per unit of H. q falls like H^{−1.7}. The product falls nearly like 1/H [fits on five numbers, HEURISTIC].
- With γ_x = 0.25 (the value of [QC]; needed < 60°) solutions 3 to 7 pass (qK = 0.46, 0.34, 0.28, 0.24, 0.22) and solution 2 fails (67.4°).
- *Other times* (solutions 3, 5, 7): (−1.5,0.75), (−1,1), and (−0.75,0.75) pass; for (−1,0.5) solution 3 fails (56.5°), 5 and 7 pass.
- *Solution 1:* not covered. Its half period is 1.72, shorter than the window. With the window −0.5 to 0.5 it fails.

**What was chosen when.** The weight w_x is from [QC]; it was chosen there on solutions 1 to 5 and three drift solutions, and it was applied here as it was. τ_x = 0.75 is the last of the three times in [QC], but counted from another event. The far exponent of w_e, the cutoff 10, γ_x = 0.4, and τ_e = −1 were chosen here after scans on solutions 3 to 7, which used the computed flow. The drift solutions and the second grids were not used for any choice made here. Solutions 2 to 7 are no independent test. The value 2.08 in Z = 2.08H is from the background. β, λ₁, λ₂ use the computed spectrum and occur only as references (Section 2 budget, Section 3, row with ker β).

---

## 5. The uniform statement

> **Theorem 4 [PROVED HERE as an implication].** *Let Z_n be zero-drift echoing solutions with H_n → ∞, with P_n, L_n, v_n, q_n, K_n, α_n as in Section 4. Assume constants independent of n:*
> *(i) passage: α_n ≤ α₀ and K_n ≤ K̄_n;*
> *(ii) rest: q_n ≤ q̄_n, with q̄_nK̄_n ≤ sin β₀ and α₀+β₀ < arccos √γ_x;*
> *(iii) growth: min l_n·‖P_nv_n‖(cos α₀−sin β₀) ≥ e^{(1+ε)H_n}.*
> *Then for every n the half-period map sends the exit cone into the cone with γ′ = cos²(α₀+β₀) > γ_x, with the same relative margin for all n, and Z_n has a real simple growing mode modulo V of rate ≥ 1+ε.*
> *Sufficient for (i) and for the angle in (ii): (a) P_n → P_∞ on data with support in X < A for each A, up to a scalar factor; (b) v_n/‖v_n‖_e → v_∞ in the entry norm; (c) sup‖P_n‖ < ∞ in the same normalization; (d) limsup q_n ≤ q; and the single inequality*
> (5.1) ∠(u_x,P_∞v_∞)+arcsin(q sup‖P_n‖/‖P_∞v_∞‖) < arccos √γ_x, ‖v_∞‖ = 1.
> *Proof.* The first part is Theorem 3 for each n. For the second part cut v_∞ at a large A. The tail is small in the entry norm by (b), and its image by (c). So P_nv_n → P_∞v_∞. The strict inequality (5.1) then holds for P_n, v_n, q_n with a smaller margin for large n. ∎

The condition (iii) needs the growth only as a lower bound of the exponent: the available value is about 3.3H and the needed one is H. By Theorem A of [FS] the limit operator supplies it up to e^{o(H)}; to use this for L_n one still needs positivity or an error bound.

| hypothesis | status |
|---|---|
| passage inequality between prescribed cones for each of solutions 2 to 7 (Section 1.2), smallest eigenvalue about 0.71μγ_e | NUMERICAL, levels off |
| the rest delivers a cone inside the prescribed entry cone, for all long periods | holds up to solution 7 [NUMERICAL]; **the trend is against it** for both axes of Section 1.3 |
| (a) convergence of the passage operator | OPEN; NUMERICAL support on solutions 3 to 6 |
| (b) convergence of v_n in the entry norm | **not supported in this norm**: convergence on X < 8 is seen, but K_n grows, so the far part of v_n grows too |
| (c) uniform bound of ‖P_n‖ | OPEN; on data in X > 8 the norm is 2.4, 3.6, 4.1, 4.1 for solutions 4 to 7 |
| (i) α_n ≤ α₀ | NUMERICAL: 16.3° to 19.3°, extrapolated 20.7° |
| (ii) q_nK_n bounded by 0.27 for n ≥ 3 | NUMERICAL, decreasing |
| contraction on the plateau | PROVED HERE for the limit operator (Theorem 2); for the exact solutions OPEN |
| (iii) growth | NUMERICAL: exponents 2.97H to 3.32H |
| existence of the solutions for H → ∞; convergence of the core background; rate of convergence | OPEN |
| implication to a growing mode | PROVED HERE |

**So a computer-assisted proof for one limit operator alone would not be sufficient.** Because (b) is not supported, (5.1) cannot replace (i) and (ii) in the present norm. One needs in addition a bound of q_nK_n that uses the contraction of the rest. This is the first open line for all long periods.

---

## 6. Controls [NUMERICAL]

| control | outcome | correct? |
|---|---|---|
| **K = 1/3**, modulo the shift | (4.1) fails: q = 2.0 to 3.5, qK = 12 to 21 | yes, the leading multipliers are a complex pair ([QC]) |
| loop with both labels below 1 | fails, l changes sign on the cone | yes |
| 0.8·(solution 1), 0.5·(solution 1) | fail, l changes sign | yes |
| loop3 of DOMINATION (rates 2.58, 1.26) | fails (qK > 90) | informative: a gap is not sufficient |
| solution 1, same window as the loops | fails (qK = 2.3) | **so the loop controls do not separate the field equation from a short period** |
| narrow perturbations, `narrow.py`, solutions 3 to 6 | 180 peaks of the largest size allowed by the exit cone (widths 0.3, 0.1, 0.03 in log x): smallest cos² after one half period 0.919, 0.908, 0.902, 0.898, needed > 0.4 | the cone survives |
| the same, limit of width 0 along rays | contribution to q: 8·10⁻³, 6·10⁻⁴, 4·10⁻⁵, 3·10⁻⁶; passage factor at most e^{5.3}, below ‖P‖ | rough data do not decide q or K |
| 28 systems of dimension 4 | not applicable: no radial variable, no passage. Growth fails for every cone ([QC] Section 6) | – |

---

## 7. Answer to task 5: the first failing line
1. *Instant form with the axis h_x:* does not close for solution 5 and is undecided for 4; by the axis.
2. *Piecewise form with h_x at the entry:* closes for solutions 2 to 7. **The join at the entry fails in the extrapolation to long periods**, because the ceiling falls (0.63 to 0.15) and the threshold does not (0.02 to 0.04).
3. *Piecewise form with the plateau axis Rθ at the entry:* closes for solutions 2 to 7 at τ_e = −1.5. Here the same join fails in the trend on the other side, because the threshold of the passage rises.
4. *Entry axis carried by the flow:* no failure in the computed range, but this is a half-period test (Section 0). Unproved: an upper bound of q_nK_n for the exact rest of the half period.

**Next steps.** (1) Find an entry weight, given by the plateau analysis and the front, in which the arriving direction and Pᵀu_x stay at a bounded angle. Theorem 2 gives it before the front (there both directions coincide); the change of this weight through the front between C and the core is missing. (2) Replace L_n on the plateau by the limit operator of Theorem 2 with an error term, and bound q_n by the contraction e^{−2.3H^{1/3}} times the norm of the change between the weight x³L/R and the weights w_x, w_e. Theorem 2 makes the first factor explicit. The second factor is not estimated here. The measured q_n falls more slowly than this contraction alone.

---

## 8. Weak points
1. No second reader. Check first: the boundary term in Theorem 2, the compactness argument for g > 0 (near ζ_c, where L vanishes), and the sentence on large α in Section 3.
2. Theorem 2 concerns the limit operator with total reflection at the core. The link to the field equations is formal ([FS] Section 8, item 2). The front is not in it.
3. The far part of w_e, the cutoff, γ_x, and the times were chosen after scans. Only the drift solutions are held out, and they have no long plateau.
4. The passage inequality is computed for each solution, on 50 smooth splines and one grid (two states for solution 6). That narrow data satisfy it was not checked separately; their factor through the passage is at most e^{5.3}. That its margin levels off rests on solutions 4 to 6 and the approximate 7. The entry cone is useful only as long as the rest delivers γ_e above the threshold.
5. The entry axis v_n uses the linear flow over the time H−1.75. So the entry cone is a functional of the background, not a formula.
6. Spline data that are finer than the x grid near the center give false large norms. Seen for (2,1), (3,1), (5,1), (6,1), and second grid A of solution 3 with 60 to 110 splines; with 40 and 50 splines, or on finer grids, the values agree to 2 %. The same effect may contribute to the values of q above 10⁸ for the loops.
7. In the sign test of 0.5·(solution 1) and other loops the numbers are not converged; only the failure is used.
8. The front *outside* the core is not treated as a separate part. In Section 4 it is inside L_n (before τ_e) and P_n.
9. Errors found and corrected during the run: the gradient for (3.3) first omitted the motion of the constraint; a first budget normalized the weight at each time and gave a margin above the bound (λ₁−λ₂)H, which is impossible. The logs of these versions were deleted.
10. Memory and time limits were observed. A cache of propagators was kept outside the repository and deleted.
11. *Search for prior work:* two web searches and one arXiv text. Nothing was found on the use of the relative entropy identity for the stability of self-similar collapse. The search is small, and no statement on novelty is made.

## 9. Files (`quadratic_passage/`; run inside with `../.venv/bin/python`)
`state.py`, `forms.py`, `cone.py` (copies from `quadratic_cones/`), `qp.py` (backgrounds and propagators; cache directory from the variable CACHE), `quad.py` (largest exit γ for a given entry γ), `entry.py` (scan of entry weights), `conv.py` (Section 1.1), `pineq.py` (1.2), `profiles.py` (1.3), `limitgap.py` (Section 2), `piece.py` (explicit weight, budget), `opt.py`, `axis.py`, `axcheck.py` (Section 3), `look.py` (shape of the best weight and angles over time), `two.py`, `run_two.sh` (Section 4, controls), `narrow.py`, `check.py`. `logs/`: same names; `*.npy`: optimized weights.
