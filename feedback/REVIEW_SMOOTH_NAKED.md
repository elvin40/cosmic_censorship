# Referee report on SMOOTH_NAKED.md (2026-12-28)

One referee. Labels: PROVED (argument written here or checked here), NUMERICAL ONLY, FORMAL, REFUTED. My proofs in 2.3, 2.4, and 6 have no second reader. Scripts and logs: `review_smooth_naked/`.
Notation is that of the file. m = abs⟨ζ₀⟩, A₀ = ⟨a₀⟩ = ⟨ζ₀²⟩, ratio = m/A₀, P₀ = 3.4454, Λ = 1 − A₀. "Smooth" means the smooth exterior. (H) is θ₀ ≥ 1 and B₀ ≥ 0 on C, up to a common sign.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| (T) Theorem 2 | CORRECT AFTER REPAIR. Step 3.2.4 has a gap: no uniform bound is given for the infinitely many rays near C. I closed it (2.3). No step is false. |
| (T), stronger form | PROVED here, one reader (2.4): trapped spheres form in every neighborhood of O. The case "r → 0 without a trapped sphere" does not occur. This closes item 7.3 of the file. |
| (S) small amplitude, "not naked" half | CORRECT |
| (S) exact bound abs⟨ζ₀⟩ < ⟨ζ₀²⟩ at finite amplitude | REFUTED, confirmed. Largest naked ratio is now 1.082. |
| (Q1) periodic coefficient, Lipschitz if and only if c ≡ 0 | CORRECT. One line is missing for "C¹" (4.2). That every c occurs is FORMAL. |
| (P) smooth perturbations do not switch on the coefficient | CORRECT, but it does not bound the growth of derivatives (5.2). |
| 3.4.3, "the amplitude itself traps", critical ⟨ζ₀²⟩ = 0.56 at P₀ | WRONG. It is an error of the march in `ext.py` (3.3). |
| 3.7.2, conjecture abs⟨ζ₀⟩ < 1/2 for smooth and naked | REFUTED numerically, by data with A₀ > 1/2 (7.4). It is consistent with all data with A₀ < 1/2. |

## 2. Theorem (T)

2.1 **Identities.** I derived the system in 2.0 again from r_uv = a r_u r_v/r, the wave equation, and the two mass equations. The identities in 3.2.1 and 3.2.5 hold exactly (`verify.py`, symbolic). I checked by hand:
- a₀ ≥ 0, because a₀ = ζ₀² where a₀′ = 0;
- w ≥ 1/e.

2.2 **Hypotheses.** They are consistent with the field equations: constant data with 0 < k² < 1/2 satisfy them, and so do small periodic changes of these data. In the scan 793 data sets with 2, 3, or 5 harmonics satisfy them. Each hypothesis is used:
- ⟨a₀⟩ < 1/2 gives q₀ ≥ 0;
- smoothness removes the homogeneous part of q;
- θ₀ ≥ 1 gives the signs of the couplings and w ≥ 1/e;
- B₀ ≥ 0 starts the sign argument.

2.3 **Step 3.2.4.** For each x the region contains all rays 0 < x′ ≤ x and all times down to t = −∞. The text gives no bound that is uniform over this set, so convergence of the iteration is not proved. No contraction is needed. The repair uses a strict sign near C. PROVED:
- 2.3.1 B₀ is not identically zero. If it were, θ₀′ = κ₀θ₀(θ₀²−1) ≥ 0, so θ₀ would be constant and equal to 1. Then ζ₀ = −a₀, so a₀ = 1, against ⟨a₀⟩ < 1/2.
- 2.3.2 So the periodic solution of q₀′ = (2a₀−1)q₀ + B₀ is strictly positive for all t. By periodicity and C¹ regularity, q ≥ c₀ > 0 on 0 ≤ s ≤ s₁ for all t. This is the uniform estimate that was missing.
- 2.3.3 Fix a time T. Near C, s = x e^F(1 + O(s)). So the rays with x near X lie in s ≤ s₁ for all t ≤ t₁, with one t₁. Let X be the supremum of the x for which q > 0 on all earlier rays for t ≤ T.
- 2.3.4 On earlier rays q > 0, so θ ≥ θ₀ ≥ 1. Then B_s + aB ≥ 0, and B ≥ 0 up to and including the ray X. On that ray q starts positive and dq/dt = w[(2a−1)q + B], so q > 0 up to T. On the compact interval [t₁, T] this stays true for x slightly above X. So X is not maximal, and q > 0 on every ray that starts at C, up to its first marginally trapped sphere. ∎

2.4 **Trapped spheres form.** PROVED, under the hypotheses of (T). Let J = ∂s/∂x at fixed t. J > 0 before trapping.
- 2.4.1 *Rays stay in s ≤ S₁.* By 2.3, θ² ≥ 1 + 2δ for s ≥ δ₀. From κ_s = κ(1 + θ² − κ), a ≥ 1 + δ for s ≥ S₀. Then w ≥ e^{−1+δ(s−S₀)} > 1 for s > S₁ = S₀ + 1/δ. There ds/dt < 0, so no ray from C passes S₁.
- 2.4.2 *Large κ gives trapping in finite time.* ζ_s = −aζ − θ and θ² = (log κ)_s + a give, by the Cauchy inequality with the weight exp(−∫a),
 ζ² ≤ 2 max ζ₀² + 2S₁(1/2 + log κ).
 On a ray (log κ)′ = w(a − ζ²) with w ≥ 1/e. So there is κ* such that κ ≥ κ* at one time gives κ → ∞ at a finite later time. There r = r_C e^s > 0, because s ≥ 0.
- 2.4.3 *κ < κ\* everywhere is impossible.* J′ = w(1−a)J and dq/dt give the exact inequality
 (qJ²)′ = w qJ² + wBJ² ≥ qJ²/e.
 Let Iₙ be the interval of s at one fixed time between the rays x = e^{nΛP} and e^{(n+1)ΛP}, with length ℓₙ. By 2.4.1 the sum of ℓₙ is finite. By periodicity and the Cauchy inequality, θ increases over Iₙ by at least c e^{nP/e}/ℓₙ. If κ < κ*, then ℓₙ₊₁/ℓₙ ≥ e^{−κ*P}, because ∫w dt ≤ P over one period. So ∫θ²ds over Iₙ₊₁ tends to infinity. But ∫θ²ds = log(κ/κ₀) + ∫a ds ≤ log κ* + κ*S₁. This is a contradiction.
- 2.4.4 So some ray reaches κ = ∞ at r > 0 in finite time. By the standard extension result the solution is regular there, and r_uv < 0 gives a trapped sphere immediately after. Discrete scaling moves this sphere to all rays x e^{−nΛP}. Larger x at the same u are then trapped also. So every ray near C is trapped, and trapped spheres exist in every neighborhood of O. ∎
- 2.4.5 The conclusion matters. With "r → 0 without a trapped sphere" the original statement did not exclude a singular point with a collapsed outgoing cone.

2.5 **Numerical test.** All 793 scan data that satisfy (T) are trapped. None is naked, and none stays undecided. The control in `validate.py` shows that the code does find naked exteriors.

2.6 **B₀ ≥ 0 may not be necessary** [NUMERICAL ONLY]. 147 further data have θ₀ ≥ 1, B₀ < 0 somewhere, and A₀ < 1/2. All are trapped. Also, all 1188 data with q₀ ≥ 0 everywhere and A₀ < 1/2 are trapped. This set overlaps the other two. I have no proof.

## 3. Claims (S) and the finite-amplitude numbers

3.1 **Proved half.** θ₀ has the weighted mean −⟨ζ₀⟩/⟨ζ₀²⟩ with weight a₀ ≥ 0, so abs(θ₀) ≥ 1 + δ at one point. With η = sup abs(ζ₀), a₀ ≤ η² and the change of θ₀ over a period is at most P(η² sup abs(θ₀) + η). So θ₀ ≥ 1 + δ/2 for small η, and B₀ ≥ θ₀(δ − η²) − η ≥ 0. PROVED. The bound on η depends on δ and P. It goes to 0 as δ → 0, so the theorem says nothing about the critical value itself.

3.2 **Refutation at finite amplitude.** I confirm the naked case with ratio 1.036 (naked at mean 0.2126, trapped at 0.2134). The scan gives larger ratios: 1.0824 (three harmonics, 2P₀), 1.0751 (five, 2P₀), 1.0732 (five, P₀). All stay naked in three repeats at finer resolution. The third is also confirmed by the march in s. For the first two w exceeds 1 at a point, so only the ray code decides.

3.3 **Error in 3.4.3.** `ext.py` starts at s = 10⁻⁵ with the first-order term only. An error e at the start excites the non-smooth solution with amplitude e·s₀^{−ε}, ε = A₀/(1−A₀). This is large for A₀ above about 1/2.
- 3.3.1 Zero mean, ⟨ζ₀²⟩ = 0.6, period P₀. With the default start the author's code gives "trapped". With s₀ = 10⁻², or 96 points and s₀ = 10⁻³, the same code gives "naked". My march and my ray code give "naked", with the same maximal μ (0.4238).
- 3.3.2 With zero mean and one harmonic the smooth exterior stays naked up to ⟨ζ₀²⟩ of about 0.95 for periods up to 2P₀. For 4P₀ the critical value is 0.506, not 0.36. Values above 0.88 are uncertain (8.2).
- 3.3.3 Constant data: `ext.py` puts the trapped sphere at s = 0.069 for k² = 0.7. The correct value is 0.096. The outcome "trapped" does not change. For k² ≤ 0.6 the error is below 1 %. At k² = 0.8 = 4/5 the smooth exterior needs a condition of the type in 6.4, and at 0.9 my series is too short (8.2). I draw no conclusion from these two rows.

## 4. Claim (Q1)

4.1 The proof in 2.1 is right. I checked the ray equation, the integrability exponent 1 − 2A₀, the scaling of ψ, and the period ΛP of c. The labels need s = x e^F(1 + O(s)), which holds for every A₀ < 1.

4.2 **Missing line for C¹.** c ≡ 0 gives δ = O(s). Then a, ζ, w have first-order expansions with periodic coefficients, so δ = s q₀(t) + o(s). The equation for q gives q = q₀ + e^{2γ−t}χ(x) + o(1), and ∫q ds = q₀s + o(s) forces χ = 0. So q is continuous up to C.

4.3 The theorem says that each periodic exterior has one function c. It does not prove that each c has an exterior. So "one real condition per Fourier coefficient" is PROVED as a necessary and sufficient condition for smoothness, and FORMAL as a count of solutions.

## 5. Claim (P)

5.1 CORRECT. Points of C before O are in the regular region, so θ is Lipschitz there at each finite time. This holds also for the shifted cone of the perturbed solution.

5.2 **Limit of the claim.** The coefficient is zero at each time, but this gives no bound that is uniform as t → ∞. On C, exactly, q′ = (2a₀−1)q + B₀.
- If the averages of a₀ stay below 1/2 and B₀ stays bounded, q stays bounded. PROVED.
- If ⟨a₀⟩ > 1/2, the difference of two smooth solutions with equal cone data grows like e^{(2⟨a₀⟩−1)t} in this derivative. PROVED on C. So "no coefficient" does not mean "no growth" there. The threshold solution has ⟨a₀⟩ = 0.386, so this case does not concern it.

## 6. The value 1/2

6.1 **Why the proofs need A₀ < 1/2.** The j-th coefficient in θ = Σθ_j(t)s^j obeys θ_j′ = [a₀ − j(1−a₀)]θ_j + S_j. Its mean rate is A₀ − j(1−A₀). For j = 1 this is 2A₀ − 1, which changes sign at 1/2. Equivalently, the non-smooth exponent ε crosses 1. Three facts change at 1/2:
- 6.1.1 The rate of θ along C (blueshift, a₀) then exceeds the rate at which rays leave C (1 − a₀). So a bounded q no longer forces c = 0.
- 6.1.2 The non-smooth term becomes C¹, so "Lipschitz θ" selects nothing.
- 6.1.3 q₀ changes sign. For A₀ > 1/2, (H) gives q₀ < 0: a positive periodic q₀ with B₀ ≥ 0 has ⟨(log q₀)′⟩ ≥ 2A₀ − 1 > 0, which is impossible.

6.2 **1/2 < A₀ < 2/3.** PROVED:
- 6.2.1 Every periodic exterior with bounded θ is Lipschitz at C. The equation (e^{−γ}δ)′ = e^{−γ}O(s) gives δ = O(abs(x)^ε) + O(s), and ε > 1.
- 6.2.2 θ = θ₀ + q₀s + e^γ abs(x)^ε c(log abs(x)) + O(s²). Here δ/s − q₀, multiplied by e^{t−2γ}, has derivative O(e^{(2−3A₀)t}), which is integrable at −∞ exactly for A₀ < 2/3.
- 6.2.3 So c ≡ 0 if and only if θ_s is Lipschitz at C, that is, θ is C^{1,1}.

6.3 **General rule** [same argument at each order; written here only for n = 1]. For n/(n+1) < A₀ < (n+1)/(n+2) replace "Lipschitz θ" by "the n-th s-derivative of θ is Lipschitz at C".

6.4 **Values n/(n+1).** The equation for θ_n has mean rate 0. A periodic θ_n exists only if one weighted mean of S_n vanishes. Otherwise a term s^n log s appears.
- 6.4.1 PROVED for n = 1: at A₀ = 1/2 a Lipschitz periodic exterior needs ∫e^{t−2γ}B₀dt = 0 over one period. Proof: p = δ/s obeys (e^{t−2γ}p)′ = e^{t−2γ}B₀ + O(s), and p would grow linearly in t. Under (H) the integral is positive. So no Lipschitz exterior exists. Example: k² = 1/2, where B₀ = 3/√2 and θ ≈ √2 + βs log s.
- 6.4.2 If φ → −φ after half a period, S_n has the odd symmetry and the condition holds automatically [PROVED for n = 1; the same symmetry holds at every order]. Then only odd Fourier modes occur, and no coefficient is singular at A₀ = n/(n+1).

6.5 **Does (T) extend?** The proof does not, by 6.1.3: θ decreases from C at first. The condition q₀ > 0 cannot replace the assumption, because it contradicts (H) for A₀ > 1/2. NUMERICAL ONLY: the conclusion still holds in all 125 scan data with θ₀ ≥ 1 and 1/2 ≤ A₀ ≤ 0.82. Of these, 108 satisfy (H). For constant data with k² ≥ 1/2, REVIEW_SMOOTH_CASE.md 8.2 already proves that no exterior reaches a regular outgoing cone. That proof does not show that a trapped sphere forms.

6.6 **Naked smooth exteriors with A₀ ≥ 1/2 exist** [NUMERICAL ONLY]. Zero mean, one harmonic, A₀ from 0.5 to 0.8, periods P₀/4 to 2P₀: all are naked in 8 runs each (Taylor order 8 and 12, three resolutions, two starts). The march in s agrees wherever max a₀ is clearly below 1. In the scan 686 data with A₀ ≥ 1/2 are naked. I repeated 150 of them with A₀ < 0.88 at three settings, and none changed.

## 7. Harmonics scan

7.1 **Codes** (`core.py`), written by me:
- Taylor series at C to order 8 or 12.
- A march in s.
- A ray code that evolves in t. It has no transient, because every ray comes from the Taylor zone, and it does not stop at w = 1.

7.2 **Controls** (`validate.log`).

| test | result |
|---|---|
| threshold table in, future cone out | naked; ⟨a⟩ = 1.40912e−6 (author 1.4091e−6, published 1.471e−6) |
| constant data, smooth, 12 values of k² from 0.05 to 0.9 | all trapped in all codes, except that the march in s stops at w = 1 for k² = 0.8 |
| rough window, own ODE, k² = 0.1, 0.2, 0.3, 0.32, 0.33 | widths 0.517, 0.395, 0.0445, 7.47e−3, 4.63e−4 (equal to the author's) |
| rough window, k² = 0.34, 0.4 | closed |
| march against ray code, 8025 data | opposite outcomes in 9. A finer march agrees with the ray code in 7 and stops at w = 1 in 2. |

The 4 % difference in the first row is the same in both codes. So it comes from the published five-term table or from the published value, not from the author's code.

7.3 **Data.** 9000 seeds with 2, 3, or 5 harmonics, and periods P₀/4 to 4P₀. One quarter has the sign symmetry (then up to 4 odd harmonics). 975 seeds have A₀ > 0.93 and are excluded. Of the 8025 used, 4919 have A₀ < 1/2 and 4654 have max abs(ζ₀) > 1. Of 300 random repeats at two finer resolutions, the outcome never changed. With Taylor order 8 one case changed, at A₀ = 0.92.

7.4 **Results.**

| | A₀ < 1/2 | A₀ ≥ 1/2 |
|---|---|---|
| data with (H) / naked among them | 793 / 0 | 108 / 0 |
| naked data | 2837 | 686 |
| largest ratio, naked | 1.082 | 0.753 |
| largest mean, naked | 0.480 | 0.517 |
| largest value of max abs(θ₀), naked | 1.39 | 1.19 |
| largest value of min abs(θ₀), naked (θ₀ of one sign) | 0.976 | 0.68 |

- 7.4.1 The mean 0.517 is at A₀ = 0.686, period P₀/4, three harmonics. Both codes give naked. With periods P₀/16 and P₀/64 and one harmonic, m = 0.53 at A₀ = 0.8113 is naked in both codes.
- 7.4.2 The number of harmonics has little effect: largest ratios 1.060, 1.082, 1.075 for 2, 3, 5.

7.5 **Shape of the boundary in the plane (m, A₀).**
- 7.5.1 For A₀ < 0.4 and P ≤ P₀ the boundary is ratio ≈ 1. The cut 1.004 misclassifies 0.7 % of the data.
- 7.5.2 For P > P₀ the ratio fails. The best cut misclassifies 12.5 %. Trapped cases occur at ratio 0.
- 7.5.3 For data without the sign symmetry the naked set shrinks to m = 0 as A₀ → 1/2 from both sides. In the scan none of 166 such data with 0.49 < A₀ < 0.51 is naked. Cause: q₀ is of order B₀/(1−2A₀), which diverges unless the condition in 6.4.1 holds. The same happens at 2/3, 3/4, 4/5.
- 7.5.4 Data with the sign symmetry are naked in every case for P ≤ 2P₀ (1800 data, of which 1012 have 0.2 ≤ A₀ < 0.9). For 4P₀ many are trapped.

7.6 **Short-period limit.** As P → 0 the exterior depends only on (m, A₀), through an autonomous system in s [FORMAL, by averaging]. It has the exact solution θ ≡ 1, ζ = −a, a_s = 1 − a² [PROVED, by substitution]. So ratio = 1 is an exact special curve there. On a grid with step 0.01 in m, every naked point has ratio < 1, for all A₀ from 0.41 to 0.90. Besides the main region there are narrow separate naked regions close to ratio 1 for A₀ just below 1/2, and isolated ones above 1/2. They contain the largest means. They are absent at P₀/4 in the seven points that I tested.

7.7 **A better invariant?** I found none that separates the two sets for all periods.

| quantity (A₀ < 0.4) | error, P ≤ P₀ | error, P > P₀ |
|---|---|---|
| ratio | 0.7 % | 12.5 % |
| mean of abs(θ₀) | 0.7 % | 13.9 % |
| max abs(θ₀) | 3.7 % | 8.7 % |
| min of θ₀ with the sign of its mean | 4.6 % | 21.4 % |

- 7.7.1 The exponent of the cone equation is A₀ itself. So this part of its monodromy adds nothing new to the pair (m, A₀). What matters near A₀ = 1/2 is the solvability integral in 6.4.1.
- 7.7.2 The mean of q₀ is close to 0 at the critical mean for P ≤ P₀ and A ≤ 0.4 (−0.002 to 0.07). For 4P₀ it varies from −0.22 to 0.15, so it is not exact.
- 7.7.3 One-sided statements that hold in all data: min abs(θ₀) ≥ 1 with one sign implies trapped, for every A₀ in the sample (up to 0.82). q₀ ≥ 0 everywhere implies trapped for A₀ < 1/2. For A₀ > 1/2 the second fails (124 naked data).

7.8 **Period.** For A₀ < 1/2 the largest naked ratios at P/P₀ = 1/4, 1/2, 1, 2, 4 are 1.005, 1.015, 1.073, 1.082, 0.965. The largest naked means are 0.427, 0.480, 0.448, 0.440, 0.266. For one harmonic with A = 0.3 the critical ratio is 1.000 at P₀/8, 1.006 at P₀/2, 1.014 at P₀, 0.893 at 2P₀, and 0.398 at 4P₀.

## 8. Not checked

- 8.1 No second reader for 2.3, 2.4, and 6. The step 2.4.4 cites the extension result for r > 0. I did not reprove it.
- 8.2 For A₀ > 8/9 a Taylor series of order 8 does not fix the smooth solution. Scan results there are not reliable. (T) and all statements with A₀ < 0.88 are not affected.
- 8.3 Where w exceeds 1 at a point, "naked" depends on my ray code alone (464 of 3523 naked data at the first resolution).
- 8.4 The ray code reports trapping at κ = 200, not at a trapped sphere.
- 8.5 (T) without B₀ ≥ 0, (T) for A₀ ≥ 1/2, and the half "below: naked" of (S): no proof.
- 8.6 The averaging limit in 7.6 is not proved. The shapes of the separate naked regions were sampled on one grid.
- 8.7 Sections 3.5, 3.6, 4.2, and 5 of the file were outside this task. I did not check whether the error in 3.3 affects the numbers in 3.5.3 with ⟨a₀⟩ up to 0.42.
- 8.8 Whether smooth interiors exist for any of the naked data. The scan treats exteriors only.
- 8.9 No literature search.

## 9. Scripts (`review_smooth_naked/`)

core.py (codes), validate.py, scan.py (output scan.csv, resumes), analyze.py, limit.py (short-period system, zero-mean limit), half.py (A₀ ≥ 1/2), crit.py (invariants at the critical mean, start-error test), verify.py (symbolic identities, repeats). Each log has the name of its script. In limit.log the zero-mean search ends at its upper bound 0.97 for P ≤ P₀. In crit.log the rows with A = 0.5 and P ≤ P₀ end at the upper bound of the search and are not critical values.
