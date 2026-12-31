# Convexity of √(1−λ) in the amplitude (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Bondi form. Data s·h. Notation of LOCALV.md and RAYMEAN.md: λ(y,v;s) = ∂_v r = e^{−K}, w = 1 − λ, κ = s∂_sK, D = s∂_s, σ = s². s* = first amplitude at which a ray of the domain is singular.
Labels: PROVED (argument given here or in a cited section), FORMAL (a step is not justified), NUMERICAL (double precision, not certified), REFUTED, OPEN. One author, no second reader. Files: `lineconvex/`.

The inequalities, at a label (y,v):
- **(R)** √w is convex in s. This is the statement of the task.
- **(L)** log w is a convex function of log s. Equivalent: **κ/(e^K−1) is nondecreasing in s**, because D log w = κ/(e^K−1). New here.
- **(E)** κ ≥ 2(e^K−1). This is the amplitude ordering that the three conditional theorems need.
- **(P)** all Taylor coefficients of w in σ are ≥ 0 (ANALYTIC.md 3.3, there at arrival).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **(R) for all data at all labels is neither proved nor refuted.** | OPEN |
| 1.2 | No violation of (R) in 120 searches at interior labels and 48 searches for rays far outside the data. | NUMERICAL |
| 1.3 | **(P) ⇒ (L) ⇒ (R) ⇒ λ is concave in s² ⇒ (E).** Here (L), (R), and (E) are statements on a segment [0,s₁]. | PROVED (2) |
| 1.4 | **Theorem 1.** On the first cone (y → 0), (P) and (L) hold at any strength. The proof is one line. It contains Theorem 2 of LOCALV.md. | PROVED (3.1) |
| 1.5 | **Theorem 2.** For each nonconstant h ∈ C¹ and each s₁ < s*, there is y₀ > 0 such that (L), (R), and strict (E) hold for all 0 < y < y₀, 0 < s ≤ s₁. So the statement holds at labels y > 0 and at any strength, not only in the limit. y₀ depends on h and s₁. | PROVED (3.2), given ANALYTIC.md Theorem 1 |
| 1.6 | Null dust: (P), (L), and (R) hold at all labels and any strength. | PROVED (3.3) |
| 1.7 | (L) passed all tests in which (R) passed, and its own search (75 searches). (P) at interior labels: no violation that survives refinement. | NUMERICAL (4) |
| 1.8 | (R) has no uniform margin. The weak-field quantity 3W₄/W₂² has values down to 0.142, and a formal argument gives infimum 0. In the four smallest cases it changes by at most 2 % from weak field to 0.999 of threshold. | value NUMERICAL, infimum FORMAL (4.3) |
| 1.9 | Among the candidates, **(E) is the weakest one that is sufficient**. (E) implies (G) on every ray with e^K−1−K ≥ log(1+a₀). In general neither of (E) and (G) follows from the other by the known identities. | PROVED (5) |

1.10 **Plain meaning.** The convexity statement is still open. But it is a consequence of a simpler statement: the ratio of the logarithmic growth rate of the blueshift to its size increases with the amplitude. That property survives sums and products, so it has a very short proof near the center and for dust. The first step that fails for the field is also clear: the slowing of the central clock enters as a decreasing factor.

## 2. Equivalent forms and implications [PROVED]

2.1 Let q = D log w − 2 = κ/(e^K−1) − 2. K is even in s, and w = W₂s² + O(s⁴) with W₂ > 0 (h not constant on [0,v], y > 0). So q → 0 as s → 0. With a dot for D, direct differentiation gives

| inequality | form in q |
|---|---|
| (L) | q̇ ≥ 0 |
| (R) | q̇ + q + ½q² ≥ 0 |
| w convex in s² (λ concave in s²) | q̇ + 2q + q² ≥ 0 |
| (E) | q ≥ 0 |

*Proof.* Dw = (2+q)w and D²w = [(2+q)²+q̇]w. (R) is 2ww_ss ≥ w_s² with w_s ≥ 0, that is 2(D²w−Dw)w ≥ (Dw)². Convexity in s² is D²w − 2Dw ≥ 0. ∎

2.2 **Chain.**
- (P) ⇒ (L) at 0 ≤ σ < radius of convergence: for w = Σc_nσ^n with c_n ≥ 0, Cauchy–Schwarz gives (Σnc_nσ^n)² ≤ (Σc_nσ^n)(Σn²c_nσ^n).
- (L) on (0,s₁] ⇒ q ≥ 0, since q(0+) = 0 and q̇ ≥ 0. So (R).
- (R) ⇒ (E): √w is convex and is 0 at s = 0. So w/s² is nondecreasing.
- (R) and q ≥ 0 give q̇ + 2q + q² ≥ 0.
- The last implication: w is convex in σ and is 0 at σ = 0, so w/σ is nondecreasing. ∎

2.3 **Geometric form of (R).** Where w_s > 0, the tangent to √w at s meets the axis at s − 2(e^K−1)/K_s. (E) says that this point is ≥ 0. (R) says that it is nondecreasing in s.

2.4 **Closure.** Functions that satisfy (L) are closed under sums, integrals with positive weights, products, and limits. The class of (R) is not closed under products in general. This is why (L) is the better induction hypothesis.

2.5 The converse implications fail for general functions. For p = w/s² nondecreasing with a sudden flat part, (E) holds and (R) fails. No solution with this behavior is known.

## 3. Proofs

3.1 **Theorem 1 [PROVED].** Let L(v) = ∫₀^vθ₀²dr/r for h. For the data s·h, K_y(0,v) = (g−ḡ)/v with g = e^{σL}, and K = 0 at y = 0. Hence

 (3.1) w_y(0,v;σ) = v^{−2}∫₀^v(e^{σL(v)} − e^{σL(t)})dt = Σ_{n≥1}σ^n b_n, b_n = (v²n!)^{−1}∫₀^v(L(v)^n − L(t)^n)dt.

L is nondecreasing, so b_n ≥ 0. If h is not constant on [0,v], then L(v) > 0 = L(0), and all b_n > 0. Use 2.2. ∎
- *Check* (`lemma_check.py`): the code gives w/y → (3.1) for three data at 0.3, 0.9, and 0.99 of threshold, L up to 2.5.

3.2 **Theorem 2 [PROVED].** Fix h ∈ C¹([0,V]) and s₁ < s*, and let 0 < v₁ < V with h not constant on [0,v₁]. There is y₀ > 0 such that D²log w > 0 for 0 < y < y₀, v₁ ≤ v ≤ V, 0 < s ≤ s₁.
- *Proof.* By ANALYTIC.md Theorem 1 the solution is holomorphic in the data near s·h, 0 ≤ s ≤ s₁. K depends on σ only. So w and w_y are holomorphic in σ on a fixed complex neighborhood U of [0,σ₁], and w_y is continuous in (y,v), uniformly in σ on compact subsets of U.
 - w = 0 at y = 0. So w/y → B(σ) := w_y(0,v;σ) uniformly. Both sides vanish at σ = 0. By the maximum principle p_y := w/(yσ) → p₀ := B/σ uniformly. By Cauchy's formula the same holds for all σ-derivatives on [0,σ₁].
 - p₀ = Σ_{n≥0}b_{n+1}σ^n > 0. Put E[p] := (log p)′ + σ(log p)″, prime = d/dσ. Then (σd/dσ)²log w = σE[p_y].
 - E[p₀] > 0 on [0,σ₁]: at σ = 0 it is b₂/b₁ > 0. For σ > 0 equality in Cauchy–Schwarz would require only one nonzero coefficient, but all b_n > 0.
 - E[p₀] is continuous and positive on the compact set [v₁,V]×[0,σ₁]. So E[p_y] > 0 there for small y. ∎
- *What it does not give.* No lower bound of y₀. As s₁ → s* or as v₁ → 0, y₀ can tend to 0.

3.3 **Null dust [PROVED].** S_v = w = σA/(r̄−S), A ≥ 0, S = 0 at the start. The right side is a series in (σ,S) with coefficients ≥ 0. By recursion all coefficients of S and w are ≥ 0 (this is ANALYTIC.md 4.4, at every label). So (L) and (R) hold by 2.2. ∎

3.4 **Fourth order.** SQRTS.md Theorem 1 gives W₄(y,v) > 0. So q̇ = 4(W₄/W₂)s² + O(s⁴) > 0, and (L) holds for 0 < s < s₀(h,y,v) at every label. PROVED, given that theorem.

## 4. Attack [NUMERICAL]

4.1 **Set-up** (`radv.py`). Free data with 13 coefficients, five families: slow core over about 23 e-folds with four later pulses of free sign (the class that refuted the other candidate), steps on all logarithmic scales, logarithmic scales at the last ray, cosines, and a core pulse with outer pulses. Amplitudes 0.6, 0.97, and 0.999 of the threshold. All labels with w > 1e−6 or w > 0.1. The objective is the larger value of two grids, so the search cannot follow the error of one grid. Final values: 181, 361, and 721 rays. Rays are clustered at the last ray where the data need it (last cell below 1e−4; the last two rays are not used).
- Measure: Gs = [1 − w′²/(2ww″)]/w. (R) ⇔ w″ ≥ 0 and Gs ≥ 0. Weak-field limit 3W₄/W₂².

| family | smallest Gs, 361 / 721 rays | second code `ref.py`, 721 rays |
|---|---|---|
| scales at the last ray | 0.1420 / **0.1419** | **0.1419** |
| core and outer pulses | 0.6241 / 0.6244 | 0.6245 |
| cosines | 0.6766 / 0.6782 | 0.6782 |
| steps on log scales | 0.9514 / 0.9509 | 0.9509 |
| slow core and four pulses | −2.2055 / 0.8118 | 0.9334 |

- 118 of the 120 final runs are regular on the finest grid. All 118 values are positive. In the last family the coarser grids give negative values, and the two codes differ by up to 15 %. These values are positive on the finest grid in both codes, but they are not converged.
- The two programs share the labels and the equations, but no code.

4.2 **Rays far outside the data** (`far.py`). There v²w tends to F(y;s) = ∫₀^yC∫₀^∞gθ²dr dy′. The total mass on the first cone, ∫(1−e^{−s²(L(∞)−L)})dr, does **not** have a convex square root in general, so this limit is a natural place for a violation. 48 searches, quantity G/L₀ with G = Gs·w and L₀ the first-cone strength of s·h. Smallest value 0.0208 at 0.6 of threshold, and 0.085 at 0.97 and 0.999. All positive, on three grids. For fixed y the time integral of the mass has the sign, although the mass itself does not.

4.3 **The smallest margin is a weak-field value** (`look.py`). For the minimizer 0.1419 at (y,v) = (0.958, 0.9993), Gs at that label is 0.1429 at 0.02 of threshold and 0.1419 at 0.999. For the four smallest cases the change is at most 2 %. The data are a thin shell (width ε) next to the last ray, and the label has y at an intermediate distance R, ε ≪ R ≪ 1.
- FORMAL: for ε/R → 0 and R → 0, w = (energy)·s²/R + smaller terms, and W₄/W₂² = O(R + ε/R) → 0. So no inequality Gs ≥ c > 0 can hold. In this limit the higher orders are also smaller than the fourth order, so the limit gives no violation.

4.4 **Response to a nearly critical core** (`cr.py`, `cropt.py`). This is a sharper test of (E) and (R).
- FORMAL reason. When a core at the center comes close to its threshold, the time integral J of its mass contains a term of order (s*−s)^{2γ}, 2γ ≈ 0.75, with a log-periodic factor. Then J_s and J_ss diverge. For rays outside, K_s and K_ss are dominated by (∂K/∂J)J_s and (∂K/∂J)J_ss. So one later configuration with ∂K/∂J < 0 would refute (E), (R), and also monotonicity of K in the amplitude, if J_s > 0.
- Test. ∂K/∂J is the response to an instantaneous extra mass at the center (jump data from ORDER2.md 3.2). 36 searches over the later data, four families, 0.4 to 0.99 of threshold, all labels. **The response is never below its value in flat space**, up to 4e−9 relative, on 641 rays. (Four of the 36 searches followed a grid error at 161 rays; their values at 321 and 641 rays are above 1 or equal to 1.) For later data near their own threshold it is 100 times larger.
- So this mechanism works in favor of (R).

4.5 **(L)** (`ladv.py`, `cand.py`). Measure Lg = D²log w/w, weak-field limit 4W₄/W₂².
- On all stored minimizers, at 0.6, 0.97, and 0.999: at least 0.1907 (361 and 721 rays).
- Own search, w > 0.1 or w > 0.3: 75 searches. Smallest values 0.276 (w > 0.1) and 0.636 (w > 0.3), confirmed with `ref.py`. (15 further searches at 0.6 of threshold had no label with w > 0.3 and are not counted.)

4.6 **(P) at interior labels** (`ptest3.py`). Orders 3, 5, and 8 on 21 stored data, grids of 241, 481, and 961 rays. At orders 3 and 5 all values are ≥ 0 at 961 rays. At order 8 the remaining negative values are at most 1.1e−12 of the leading coefficient and fall by a factor of 19 or more per refinement. The slow family has too much rounding error for this test.

## 5. Relations among the candidates

(G): ½κ ≥ K + T. (GT): ½κ ≥ e^K − 1 + T. (I): the single-cone inequality of ALLORDER.md 6.1. (G), (GT), and (I) are statements at arrival (y = v = V). (R), (L), and (E) make sense at every label.

5.1 **Implications [PROVED].**
- (GT) ⇒ (E), because T ≥ 0. (GT) ⇒ (G), because e^K−1 ≥ K.
- (L) ⇒ (R) ⇒ (E) (2.2).
- (E) ⇒ (G) on every ray with e^K − 1 − K ≥ log(1+a₀), because T ≤ log(1+a₀) (RAYMEAN.md 11.1). So near the threshold, where K → ∞ and a₀ is bounded, (E) is stronger than (G).
- On each ray, (E) ⇒ (GT) up to the additive constant log(1+a₀).
- (I) for all cones ⇒ 1 − λ ≥ K₂ + S (ALLORDER.md 6.2). This is (E) integrated from amplitude 0. It does not give (E) (ALLORDER.md 6.5).

5.2 **Fourth order [PROVED].** The s⁴ parts at arrival are

| candidate | condition |
|---|---|
| (E), (R), (L) | W₄ ≥ 0 |
| (GT), and also the consequence 1−λ ≥ K₂+S of (I) | W₄ ≥ S |
| (I) on each cone | Φ ≥ 0, which implies W₄ ≥ S by W4_PROOF.md (3.4) |
| (G) | W₄ ≥ S − ½K₂² |

- So at this order (I) is the strongest, then (GT), then (E) = (R) = (L).
- (E) and (G) are not comparable as inequalities. For h = v, S = 0.80·½K₂², so (G) is the weaker one. For h = −(1−v)^n, S/(½K₂²) = 4n²/(4n+1): 0.80, 1.78, 5.76, 11.8 for n = 1, 2, 6, 12. So for n ≥ 2 (G) is the stronger one.
- At this order all of them are true for all data.

5.3 **No implication found.** (GT) ⇒ (R): (GT) bounds the first derivative in s, and (R) is a bound of the second derivative. (R) ⇒ (GT): q ≥ 0 does not control T. These are logical statements on the inequalities. They do not say that one is true and the other false for the field.

5.4 **Answer.** For the three conditional theorems (E) itself is the weakest sufficient statement. (R) and (GT) are two separate strengthenings of (E). (L) is the strongest amplitude statement in this list that survived, and it has the simplest proofs where a proof exists. If only κ ≥ 2K is needed, (G) is enough.

## 6. Attempts at y > 0, and the first line that fails

| no. | attempt | first failing line | label |
|---|---|---|---|
| 6.1 | (a) Restart at the cone y. w_y = λ(y,v)·C(y)·(g−ḡ)/r with C = e^{−K(y,y)}. By 2.4 it is enough that w_y satisfies (L) at each label. | The factors C and λ decrease in s. Already the weaker condition w_y″ − ρw_y′ + ½ρ²w_y ≥ 0 at ρ = w′/w fails: relative size −0.59, −0.97, and −0.999 at 0.6, 0.97, and 0.999 of threshold (`cand.py`; the y-derivative is a finite difference, two grids). | REFUTED as a pointwise step |
| 6.2 | (a) Theorem 2 of LOCALV.md at the cone y: compare states t < v on the cone | It needs L(y,t;s) = s²L(t). At y > 0 the exponent is not a pure power, the average over t uses radii that depend on s, and C(y) appears in front. | OPEN |
| 6.3 | (b) Companion inequality: r(1−λ) = A, √A convex in s on lines through zero. With S convex, r is concave, and (R) follows. | A″ ≥ 0 is false. Example: "steps", 0.97 of threshold, label (0.227, 0.814), w = 0.27, 361 and 721 rays. It also fails at 0.6. | REFUTED, NUMERICAL |
| 6.4 | (b) Dust recursion: a system in which all right sides have coefficients ≥ 0 | For the field ν = Cḡ contains C = e^{−K(y,y)}. Its coefficients start with −K₂(y,y). In dust before arrival C = 1. | the step fails, PROVED (sign of the first coefficient) |
| 6.5 | (c) Arrival: w = 1 − (1+a₀)e^{−A(V)} | (R) becomes a lower bound of D²A(V) by (DA(V) − D log(1+a₀))². No formula for D²A(V) without the interior response is known. The first derivative is already the open term of RAYMEAN.md (11.2). | OPEN |
| 6.6 | (c) Gauge with fixed radius on the ray, which removes the clock: w = ∫λa dr/r, √(λa) convex at each fixed r | On the first cone 1+a = e^{L(v)}/mean e^{L}. If L is constant on the outer part of the cone, a stays bounded as s → ∞, so √a is not convex for strong data. | REFUTED (this formula) |
| 6.7 | (d) Single pulse | Theorem 2 applies, but only for y < y₀. For cones y ≤ V₁ before the pulse arrives, C = 1 and the clock is absent. The remaining obstruction is the change h_y = K_yθ of the pulse. No sign was found. | OPEN |

6.8 **What 6.1 and 6.4 show.** The sign is lost pointwise and comes back only after integration over y. It is the same cancellation of the central clock as in ORDER2.md 3.3. A proof must first remove C exactly, and then use a class that is closed under sums and products. The class (L) has this closure property. The reduced system (3.1), (3.2) of ORDER2.md has no C. Its b-term is the only part without a sign.

## 7. Next steps

- 7.1 Replace (R) by (L) as the target. Test it as an induction hypothesis in the reduced system of ORDER2.md: write the amplitude derivative of the event form (ORDER2.md 4.2) and look for a sum of terms of class (L).
- 7.2 The class y ≤ V₁ of 6.7, where C = 1, is the smallest open case at any strength with y not small.
- 7.3 Prove that the response in 4.4 is at least its flat value. At second order in h this is Q_ρ(h) ≥ 0 for ρ → 0 (ORDER2.md 4.4, numerical there).

## 8. Not checked

- 8.1 No second reader. Read first: 2.1, 2.2, 3.1, and 3.2.
- 8.2 Theorem 2 uses ANALYTIC.md Theorem 1 as stated, for labels up to s₁ < s*.
- 8.3 The searches are local (160 to 250 steps). The slow family is not converged. The earlier candidate (V) passed similar searches before it was refuted.
- 8.4 The argument in 4.4 is formal. That J_s and J_ss are positive near the threshold was not tested separately.
- 8.5 No literature search was made. No novelty is claimed.

## 9. Files (`lineconvex/`, 2 MB, run inside after `. ./env.sh` with `$PY`)

s4k.py (code of review_four/s4.py with an initial K, generated by cr.py), cr.py, cropt.py (4.4), radv.py, look.py, second.py (4.1, 4.3), far.py (4.2), cand.py (4.5, 6.1, 6.3), ladv.py (4.5), ptest.py, ptest2.py (first versions, dominated by grid error), ptest3.py (4.6), lemma_check.py (3.1), *.jsonl (stored data), *.log.
