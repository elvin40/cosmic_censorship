# Must the central blueshift of a smooth naked point decrease again and again? (2026-12-30)

> **Note (2026-12-30, NODUST.md, unrefereed).** NODUST.md claims that no null dust (ingoing or outgoing) appears in any rescaled limit on or inside the past cone of a first singular point, with strong L² convergence in every window and no blueshift hypothesis. If it stands: the hypotheses of Proposition 3 (no ingoing null dust) are not needed.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `reflect/`.
Labels: PROVED (argument here, given the listed inputs), CONDITIONAL, NUMERICAL (double precision, not certified), FORMAL, FAILS, OPEN, CITED.
Notation: labels (y,v). K = −log λ, λ = ∂_vr, K_c(y) = K(y,y), ν = −∂_yr, θ = r∂_rφ on cones, μ = 2m/r, a = μ/(1−μ), ζ = rφ_y/ν up to sign as in (2.2), V = first singular label, x = −log(V−y), γ = ∫a on the past cone C. φ_c = field at the center, U = −log(proper time to the singular point).

## 1. Verdict

1.1 **The question is not decided.** There is no proof for smooth naked points, and no smooth counterexample. Three stronger or simpler versions of the statement are false.

| no. | statement | label |
|---|---|---|
| 1.2 | **Exact rate formula.** dK_c/dy at the label V is a positively weighted integral of θ² − 2μ along the ray V. A cone contributes positively exactly if θ² > 2μ at the ray. | PROVED (Section 2); checked numerically |
| 1.3 | **Weak field, exact kernel.** dK₂/dV = ½∬h′(w)h′(w′)·abs(w−w′)/(V−min(w,w′))² dw dw′. The kernel is ≥ 0 and it vanishes on the diagonal. So K₂ rises if h is monotone. Equal steps with alternating sign make K₂ fall at every label between the steps. | PROVED (Section 3) |
| 1.4 | **Reflection does not force a decrease.** For φ_c = A cos ωx in the weak field, K₂ rises at all times if ω < ω\* = 2.1063, and it decreases twice per period if ω > ω\*. | NUMERICAL value; formula for the mean rate PROVED |
| 1.5 | **"Every naked point has a non-monotone K_c": FAILS for rough data**, also for echoing solutions with a bounded, alternating field. These examples are not self-similar. | CONDITIONAL on one numerical integral for small amplitude (4.3); NUMERICAL for amplitude 1 |
| 1.6 | **"For smooth data, K_c decreases in every window of a universal length L": FAILS.** Smooth data at threshold have a window without decrease of length about log(1/w), w = smoothing width. The largest length found is 8.7 to 9.1. | NUMERICAL (Section 5) |
| 1.7 | **"Smooth first singular point ⇒ K_c decreases": FAILS.** Homogeneous collapse (K = 1/3) is smooth and has K_c = ½log 1/(V−y) + const. It is trapped. So a proof must use smoothness **and** nakedness. | PROVED |
| 1.8 | If K_c is nondecreasing and stays within a bounded distance of γ, at least once in each window of length L, then rescaled limits contain no ingoing null dust on rays that reach the center. | PROVED (Section 6) |
| 1.9 | Smooth naked point ⇒ K_c decreases at late times. | OPEN. First failing step: 7.1 |

1.10 **Plain meaning.** The blueshift at the center falls when the wave is mostly mass and not much local change of the field. Fast oscillation gives this at every half wave. Slow oscillation does not. So the reflection at the center is not sufficient as a reason. The known smooth threshold solution oscillates fast enough, and I have no argument that every smooth naked solution must do this.

## 2. The exact rate

2.1 **Proposition 1 [PROVED].** For smooth data with K = 0 on the first cone, at each regular label V,
 (2.1) K_c′(V) = ∫₀^V [θ² − 2μ]/(1−μ) · λν/r² dy = 2∫₀^V [φ_yφ_v − aνλ/r²]dy − (θ²/r)(0,V).
The integrands are taken on the ray V.
*Proof.*
- K_y = e^{−K_c(y)}r^{−2}∫_y^vθ²gλdw vanishes to second order in r at the center. So K_c′(V) = K_v(V,V) = ∫₀^VK_{yv}dy.
- Differentiate: K_{yv} = e^{−K_c}λr^{−3}[rθ²g − 2∫θ²gλdw]. This is the formula of the task. It is correct.
- With ḡ = r^{−1}∫gλ: ∫θ²gλ = r(g−ḡ), ν = e^{−K_c}ḡ, g/ḡ = 1/(1−μ) = 1+a, K_y = aν/r. So K_{yv} = (λν/r²)[(1+a)θ² − 2a] = (λν/r²)(θ²−2μ)/(1−μ). This is the first form.
- *Second form.* Put τ = −log r on the ray and ζ = −rφ_y/ν. Then
  (2.2) θ_τ = aθ + ζ, (λ/r)_τ = (1−a)λ/r, φ_yφ_v = −ζθνλ/r².
  So −2ζθ = 2aθ² − (θ²)_τ. Integrate −∫(θ²)_τ(λ/r)dτ by parts. The end value at the center is 0, and at the first cone it is θ²/r. ∎

2.2 *Meaning.* φ_yφ_v > 0 says that the gradient of φ is timelike. So K_c can rise only if the gradient is timelike with a sufficient margin, in the mean along the ray. If θ² < 2μ on the whole ray V, or in the weighted mean, then K_c decreases at V.
- On a self-similar past cone a = K, θ² = 1/K, and 2μ = 2K/(1+K). So θ² > 2μ for every K < 1, and C contributes positively.
- Near the center θ² − 2μ = φ_c′²r²/(12λ²)·(1+…) ≥ 0. So the last part of the ray always helps the rise, unless φ_c′ = 0. The sign of dK_c/dy is not decided at the center alone.

2.3 **Numerical check** (`ident.py`, pair of pulses, 1e−3 below threshold). Direct derivative against the first form of (2.1):

| V | direct | formula, 401 rays | formula, 801 rays | negative part of the integral |
|---|---|---|---|---|
| 1.30 | 0.9047 | 0.9632 | 0.9357 | −0.221 |
| 2.60 | 0.9457 | 1.0205 | 0.9831 | −0.762 |
| 3.25 | −0.9300 | −0.8843 | −0.9081 | −1.241 |
| 3.90 | −1.4012 | −1.4011 | −1.4012 | −1.402 |

 The error halves with the grid. It comes from the first-order quadrature at the end of the ray. The second form is checked by algebra only.

## 3. Weak field

3.1 **Proposition 2 [PROVED].** Let h be constant before some label, h in C¹. Let K₂ be the second-order blueshift for data on (−∞,V]. Then
 (3.1) K₂′(V) = ∫φ_c′(y)∂_rφ(y,V)dy = ½∬h′(w)h′(w′)·abs(w−w′)/(V−min(w,w′))² dw dw′.
*Proof.* In flat space φ_c = h, ν = 1, r = V−y, θ_y = −φ_y, φ_y = (φ−φ_c)/r. Put E = ∫_y^Vθ²dw. Then E_y = −r²φ_y², and K_{yv} = θ²/r² − 2E/r³. A direct calculation gives
 K_{yv} = ∂_y[θ²/r − E/r² + θφ_y] + φ_c′θ/r.
The bracket vanishes at the center and at −∞. Last, (V−w)θ(w,V) = ∫_w^Vh′(w′)(w′−w)dw′. ∎
- *Data on [0,V] only:* K₂ is the value above for the extension by h(0), minus the mean of (h−h(0))² over [0,V], plus ½(h̄−h(0))². This changes K₂ by a bounded amount. Checked by quadrature: 7.46209 against 7.46210 (`root.py`).

3.2 **Consequences [PROVED].**
- 3.2.1 *Monotone h:* K₂ is nondecreasing. In logarithmic time, if h = f(x) and f′ ≥ c ≥ 0, then dK₂/dx ≥ c². (The kernel is positive, and f = x has rate 1.)
- 3.2.2 *A decrease needs h′ of both signs.* So a monotone h with a quiet zone does not give a decrease. A flat part of the data is not by itself sufficient.
- 3.2.3 *Alternating equal steps.* Let h jump by +1, −1, +1, … at distances b₀ < b₁ < … before V. Then K₂′(V) = Σ_jS_j/b_j², S_j = Σ_{i<j}(−1)^{j−i}(b_j−b_i). Here S_{2m} = −S_{2m−1} > 0. So K₂′(V) = −Σ_mS_{2m}(b_{2m−1}^{−2} − b_{2m}^{−2}) < 0. (If the number of steps is even, there is one more negative term.) So K₂ falls at **every** label between the steps. The full rise takes place at the steps.
- 3.2.4 The quadratic form has zero diagonal. So no sign holds for all h, and no weak-field proof of the desired statement can use positivity only.

3.3 **One frequency.** f = A cos ωx. Then dK₂/dx = ½A²[c₀ + Re(c₂e^{2iωx})].
- c₀ = ω²/(1+ω²) [PROVED]: the mean rate is the mean of a on C, and in second order a is the variance of h over [y,V], with mean ½A²(1 − abs(1−iω)^{−2}).
- c₂ by quadrature (`weakrate.py`, `root.py`):

| ω | 0.1 | 0.5 | 1 | 1.824 | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|---|---|---|
| (smallest rate)/(mean rate) | 0.013 | 0.168 | 0.231 | 0.080 | 0.031 | −0.290 | −1.010 | −2.14 |

- The sign changes at **ω\* = 2.1063**. For large ω the size of c₂ grows like 0.39ω, and c₀ → 1. So fast oscillation always gives a decrease.
- This answers question (2) of the task: **no**. The negative contributions do not dominate in every long stretch. It depends on the frequency per unit of −log(V−y).

3.4 **Where the smooth threshold solution is.** Its frequency in U is 2π/3.4455 = 1.824. But dU = (1+β)dx in the mean, and β = 0.63. So its frequency in x is about 2.97, which is above ω\*. This fits the observed decrease. The comparison is only a heuristic, because the amplitude is not small [FORMAL].

## 4. Rough naked points with a rising K_c

4.1 **Interiors with drift [PROVED, input UNIFORM.md 2.3, DRIFT.md Proposition 1].** Let φ_c = −εf(U), f′ bounded in C², f′ ≥ c > 0, with any oscillation, periodic or not. For small ε the interior exists and dK_c/dx ≥ ½c²ε² at late times. So rising histories are **not** only straight lines.
 *Proof.* In (2.1) the weight λ/r grows like e^{(1−O(ε²))τ}. So the part of the ray at distance τ in log r before the center has the weight e^{−(1−Cε²)τ}. By H1 and H2 of UNIFORM.md, the fields differ from the linear ones by O(ε³(1+τ)), with the factor r near the center. So the rate is ε²(second-order rate) + O(ε⁴). Use 3.2.1, and dU/dx = 1+O(ε²). ∎

4.2 Nakedness of the interiors in 4.1 is not proved (as in DRIFT.md 1.7).

4.3 **Alternating interiors that are naked.** Take φ_c = ε cos ωU with ω < ω\*, for example ω = 1. The interior exists for small ε. A naked exterior exists (REVIEW_THREE.md 4.3, input arXiv:2412.09540). By the proof of 4.1, dK_c/dx > 0 at all late times, if abs(c₂(1)) < c₀(1). The computed quotient is 0.769. So this is PROVED apart from one integral, which is NUMERICAL.
- So there are rough echoing naked solutions, with bounded φ and φ → −φ after half a period, whose K_c never decreases.

4.4 **Stronger amplitude [NUMERICAL]** (`tone.py`, `tone2.py`; two grids agree to 2e−4 in the rates below).

| A | ω in U | rate dK_c/dU: min, mean, max | mean of a_C |
|---|---|---|---|
| 1.0 | 0.456 | 0.0129, 0.0852, 0.157 | 0.085 |
| 1.2 | 0.6 | 0.0344, 0.1845, 0.334 | 0.185 |
| 1.0 | 1.0 | 0.0425, 0.2307, 0.419 | 0.231 |
| 1.0 | 1.4 | 0.0137, 0.2784, 0.543 | 0.278 |
| 0.6 | 1.824 | 0.0005, 0.127, – | 0.127 |
| 0.6 | 2.2 | −0.020, 0.132, – | 0.132 |

- The first row is an interior for which ECHOING.md 4.3.1 finds a naked exterior numerically.
- The critical frequency in U falls with the amplitude: about 2.1 at A → 0, about 1.83 at A = 0.6, and above 1.4 at A = 1.

4.5 **Consequence for NOLIMIT.md 6.4.1 (M).** The first alternative of (M), "a nondecreasing limit history comes from a self-similar solution", is false for rough interiors. The second one, trapped exterior, is also false for 4.3. So (M) needs smoothness in an essential way, and not only at the last step. The same correction applies to MINIMAL.md 7.1.2.

## 5. Smooth data: no universal window

5.1 *Test* (`logw.py`). h = −½s·log(((v−1.6)²+w²)/1.6²) times a smooth cutoff. s is tuned to the threshold (distance 1e−12). Constraint error ≤ 1.5e−3. L = −log(1−y/V).

| w | threshold s | longest interval without decrease (401, 1001 rays) | rise of K_c there | smallest slope later |
|---|---|---|---|---|
| 1e−3 | 0.30359 | 4.35, 3.68 | 3.65 | −0.13, −0.53 |
| 1e−4 | 0.25280 | 6.56, 6.46 | 3.9 | −0.14, −0.30 |
| 1e−5 | 0.22099 | 9.10, 8.67 | 4.1 | −0.16, −0.33 |

- The length grows by about 2.2 to 2.8 per factor 10 in w (log 10 = 2.30). So no universal L exists. After the window K_c decreases, as for the other threshold data.
- In the window K_c first rises slowly (to 0.28 at L = 7 for w = 1e−5), and then by about 3.4 within two units of L.
- DRIFT.md Section 5 found at most 1.82, because its smoothing width was 0.1.
- The end of the window depends on the grid. The slope later is not converged, but its sign is the same. Runs with w = 0.1 and 0.01 have V near the end of the data and are not used.
- LIMITS.md 5.2 proves the matching bound for smooth data near a fixed rough interior: at most (1/(1−K)+ε)log(1/w) + C.

5.2 So the correct statement must say "for every L there is no window of length L **after a time that depends on the data**", or only "infinitely many decreases".

5.3 *Smooth and monotone forever:* homogeneous collapse, K = 1/3. K_c = ½log 1/(V−y) + const, smooth at C. Its exterior from smooth data is trapped (LIMITS.md Theorem 3). By SMOOTHNOISE.md Proposition 1 the interior of smooth data fixes the exterior near C. So the target statement is equivalent, near C, to this one: *a smooth interior with K_c nondecreasing at late times has trapped spheres next to C, or in its later exterior.*

## 6. What a nondecreasing K_c gives

6.1 **Proposition 3 [PROVED; input: the 1991 criterion through NOLIMIT.md 3.4].** Let O be a first singular point with K_c nondecreasing near V. Let v(t) be the label that reaches the center when the cone has −log r_C = t. Assume that there are L and Q such that each window [t,t+L] at late times contains a time t′ with K_c(v(t′)) ≤ γ(t′) + Q. Then no rescaled limit of the interior has ingoing null dust (F of NOLIMIT.md (3.6)) on rays that reach the center.
*Proof.*
- Suppose that F has positive density at a label v₀ of the limit. For y close to v₀, m(y,v₀) ≥ ½∫_y^{v₀}(1−μ)λ^{−1}F dv ≥ c(v₀−y), because 1−μ ≥ g_* and λ is nonincreasing in y, so λ^{−1} is bounded below. Also r(y,v₀) ≤ C(v₀−y). So a ≥ μ ≥ c′ > 0 on the ray v₀ near the center, and ∫K_ydy = ∫a d(−log r) = ∞ in the limit.
- The convergence is locally uniform for r > 0. So K_c(v₀) − γ(t_n) → ∞ along the sequence. K_c is nondecreasing, so the same holds for all later labels.
- Take t′ in the next window after the arrival of v₀. γ(t′) ≤ γ(t_n) + C, because a_C is bounded. So K_c(v(t′)) − γ(t′) → ∞. Contradiction. ∎
- *Use.* It removes the case "fine oscillation" (DRIFT.md 6.1.4) for ingoing waves, if K_c stays close to γ. It says nothing about outgoing dust.
- *First failing line without the distance condition:* K_c − γ can tend to infinity. In the weak field 3.3 excludes this for one frequency by the decrease at each half wave. I have no proof for general fast oscillation.

## 7. Smooth naked points

7.1 **First failing step.** By (2.1), "K_c nondecreasing" says: for every late label the weighted mean of (θ²−2μ)/(1−μ) on the ray is ≥ 0. Smoothness at C says that the singular part of θ at C vanishes. This is a condition for one function of one variable, given by the whole future of φ_c (ECHOING.md 4.1.2, UNIFORM.md 4.1). I found no identity between the two. The first line that I cannot write is an upper bound for the weighted mean of θ² − 2μ from bounded jets at C.
- The jets on C do not see the sign: 4.3 and the threshold solution both have ⟨ζ_C⟩ = 0 and bounded alternating θ_C.
- Virial identities: (2.2) and (log(1+a))_τ = a − ζ² hold on each ray. They only change the first form of (2.1) into the second form. They give no sign.
- Zero counting of θ: a zero of θ on the ray gives a negative contribution. But one zero per cone is present in 4.3 also.

7.2 **Where smoothness can enter.** Small amplitude is excluded for smooth singular points (LIMITS.md Theorem 6). Slow variation is excluded (DRIFT.md Theorem 4). So the rising examples 4.1 and 4.3 with small ε are not available for smooth data. What remains is amplitude of order one, with frequency in x below a critical value (about 2 for one weak tone), or a drift of φ_c.

7.3 **Candidate counterexample [FORMAL].** A smooth echoing interior, or an echoing interior with φ → φ + const per period, whose central history is slow: the weighted mean in (2.1) is positive at all times. "Rate > 0" is an open condition, and it holds on an open set of rough interiors with amplitude of order one (4.4). Smoothness at C gives one periodic functional equation for one periodic function and the period. So solutions are expected to be isolated. Nothing says that they avoid the open set. No such smooth solution is known. I did not search for one.

7.4 **The three known smooth echoing solutions do not give a candidate** (data of REVIEW_SIX.md 2.3).

| solution | mean rate dK_c/dx | smallest rate | largest decrease of K_c |
|---|---|---|---|
| 1 | 0.63 | −1.04 | 0.244 |
| 2 | 1.95 | −1.22 | 0.196 |
| 3 | 3.30 | −1.25 to −1.29 | 0.122 |

 The decrease becomes smaller along the list, but the smallest rate does not tend to 0. Three values are not a trend.

## 8. What remains of the open class

- 8.1 Smooth naked points with nondecreasing K_c at all late times. After this file they are still possible only with cone data that vary by a fixed amount at every scale, or in cases 6.1.2 to 6.1.4 of DRIFT.md. For 6.1.4, ingoing fine oscillation is excluded under the distance condition of 6.1.
- 8.2 In every late cone history of this class, the weighted mean of θ² on every late ray is at least that of 2μ. This is a usable, local criterion for a computer search.
- 8.3 *Most useful next test:* Newton search for a smooth echoing interior with a drift of φ_c or with a longer period, start values from 4.4, unknowns = Fourier coefficients of φ_c and the period, equations = singular part at C equal to 0. If one is found with positive rate, test its exterior for trapped spheres. If it is naked, the desired statement is false.
- 8.4 A proof of the desired statement would need a new link between smoothness at C and the frequency of the central field. No approach is known to me.

## 9. Probabilities (my judgment)

| statement | probability |
|---|---|
| Propositions 1 and 2 correct | 97 % |
| 4.1, 4.3 survive a second reader | 88 % |
| Proposition 3 survives | 88 % |
| Every smooth naked point has infinitely many decreases of K_c | 55 % |
| This is proved in two years | 2 % |

## 10. Not checked

- 10.1 No second reader. Read first: 2.1 (second form), 4.1 (error terms), 6.1.
- 10.2 No literature search was made. The identities (2.1) and (3.1) can be known. I claim no novelty.
- 10.3 c₂ is not certified. ω\* is from quadrature with a lower cutoff 1e−6.
- 10.4 Inputs used and not proved again: UNIFORM.md 2.3, REVIEW_THREE.md Section 4, NOLIMIT.md 3.4, SMOOTHNOISE.md Proposition 1.
- 10.5 In Section 5 "naked" means only "tuned to the threshold".

## 11. Files (`reflect/`, below 1 MB; run inside after `. ./env.sh`)

With `$PY`: ident.py (2.3), logw.py N (Section 5), tone.py and tone2.py (4.4). With `../.venv/bin/python`: weakrate.py, root.py (Section 3). Logs have the same names. ../REFLECT.md uses no other new files.
