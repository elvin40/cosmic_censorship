# Smooth interior and naked singular point: conditions on the cone data (2026-12-28)

Citation note (2026-12-29, from `papers/CHRISTODOULOU_1994.md`): for 1.3 and 3.5.2, the constant-data case with k² < 1/2 follows from Christodoulou 1994, Theorem 3.1 and Proposition 3.1. The periodic theorem is not in that paper.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `smooth_naked/`.
Labels: PROVED (complete argument in this file), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY, REFUTED.

## 1. Results

1.1 **Notation.** C is the past cone of O. t = −log r on C, s = log(r/r_C) on each outgoing cone, a = μ/(1−μ), κ = 1 + a (κ is not k²/(1−k²) here), P = period in t, ⟨·⟩ = average over t. Subscript 0 means "on C". θ₀ is the periodic solution of θ₀′ = a₀θ₀ + ζ₀. ε = ⟨a₀⟩/(1−⟨a₀⟩). "Smooth exterior" means the periodic exterior that is C¹ in (θ, s) up to C.
"Not naked" means: every ingoing ray near C on the outside either meets a trapped sphere or has r → 0 as u → u*. Then O has no future light cone with r > 0 next to C.

| no. | statement | label |
|---|---|---|
| 1.2 | Smoothness at C is not one real condition for periodic data. The non-smooth term is abs(x)^ε c(log abs(x)) with c a periodic **function**. Smoothness is c ≡ 0, one real condition per Fourier coefficient. In the k-family c is constant, so there it is one condition. | PROVED for C¹ and ⟨a₀⟩ < 1/2 (2.1); FORMAL for C^∞ |
| 1.3 | **The conflict "k² ≥ 1/3 against k² < 1/3" is not the relevant one.** With constant cone data, the smooth exterior alone is not naked, for every 0 < k² < 1/2. The interior is not needed. | PROVED (3.2) |
| 1.4 | If θ₀ ≥ 1 on all of C, θ₀′ ≤ κ₀θ₀(θ₀²−1), and ⟨a₀⟩ < 1/2, then the smooth exterior is not naked. The same holds for −ζ₀, −θ₀. | PROVED (3.2) |
| 1.5 | For small oscillating cone data the threshold is abs⟨ζ₀⟩ = ⟨ζ₀²⟩. | "above: not naked" PROVED (3.3); "below: naked" FORMAL and NUMERICAL |
| 1.6 | At finite amplitude the exact inequality abs⟨ζ₀⟩ < ⟨ζ₀²⟩ is not necessary. A naked case has ratio 1.036. | REFUTED, numerically (3.4) |
| 1.7 | In all scans, smooth and naked data have abs⟨ζ₀⟩ ≤ 1.04⟨ζ₀²⟩ and abs⟨ζ₀⟩ ≤ 0.48. | NUMERICAL ONLY |
| 1.8 | k² < 1/3 is the condition for the existence of a **rough** naked exterior. For weakly modulated data it stays a condition on the mean ⟨ζ₀⟩², not on ⟨a₀⟩. | NUMERICAL ONLY (3.5) |
| 1.9 | Smooth and naked together do not imply a growing direction by any of the arguments (i), (ii), (iii). | (i), (ii) REFUTED as stated; (iii) no link found. The question stays OPEN |
| 1.10 | A smooth perturbation inside C never switches on the non-smooth coefficient. | PROVED (4.1) |
| 1.11 | The threshold solution plus a smooth interior perturbation, with the growing mode tuned out, stays smooth at C and returns to the threshold solution. | NUMERICAL ONLY (Section 5) |

## 2. Q1: the smoothness condition

2.0 **Equations.** On an ingoing ray, with w = exp ∫₀ˢ(a−1)ds′:
 ds/dt = 1 − w, dθ/dt = w(aθ + ζ).
On an outgoing cone:
 (log κ)_s = θ² − a, ζ_s = −aζ − θ.
On C: κ₀′ = κ₀(κ₀ − 1 − ζ₀²), θ₀′ = a₀θ₀ + ζ₀. So ⟨a₀⟩ = ⟨ζ₀²⟩ and ⟨a₀θ₀⟩ = −⟨ζ₀⟩.

2.1 **Theorem 1.** Let the solution be periodic, with θ and a bounded near C on one side, 1 − μ bounded below, and ⟨a₀⟩ < 1/2. Put γ = ∫a₀dt, F = t − γ, and let x label ingoing rays by s = x e^F(1 + O(s)). Then
 θ(t,s) = θ₀(t) + e^{γ(t)} abs(x)^ε c(log abs(x)) + O(s),
where c has period (1−⟨a₀⟩)P. θ is Lipschitz in s at C if and only if c ≡ 0.
Proof.
- 2.1.1 Put δ = θ − θ₀ on a ray. The s-equations give a − a₀, ζ − ζ₀, w − 1 = O(s). So d(e^{−γ}δ)/dt = e^{−γ}O(s).
- 2.1.2 Backward in t, s = O(e^{(1−⟨a₀⟩)t}) on the ray. The right side is O(e^{(1−2⟨a₀⟩)t}), which is integrable at t = −∞. So e^{−γ}δ has a limit ψ(x), and δ = e^γψ(x) + O(s).
- 2.1.3 A shift t → t + P maps x to e^{−(1−⟨a₀⟩)P}x and multiplies e^γ by e^{⟨a₀⟩P}. Periodicity gives ψ(e^{−(1−⟨a₀⟩)P}x) = e^{−⟨a₀⟩P}ψ(x). So ψ = abs(x)^ε c(log abs(x)).
- 2.1.4 If c ≡ 0, δ = O(s). If δ = O(s), then e^γabs(x)^ε c = O(s) for all t. Since ε < 1, c ≡ 0. ∎

2.2 **Higher derivatives [FORMAL].** The j-th s-derivative obeys a linear equation on C with average rate ⟨a₀⟩ − j(1−⟨a₀⟩) < 0. So it has one periodic solution. No new condition appears for j ≥ 1.

2.3 **Exponents.** The powers are ε + 2πi n/((1−⟨a₀⟩)P). For the threshold solution φ → −φ after P/2, so only odd n occur. The leading term is y^{0.629} times a sine or cosine of 2.971 log y. No power is an integer.

2.4 **Count.** The interior has one free periodic function (φ on the center), and smoothness is one functional equation c ≡ 0. So smooth interiors are expected to be isolated, and P is fixed together with them [FORMAL].

2.5 **Numerical checks.**
- 2.5.1 k-family (`kfit.py`): coefficient of abs(y)^{k²/(1−k²)} in 1 − kθ on the inner side, fit against ODE limit.

| k² | 0.1 | 0.2 | 0.3 | 0.33 | 1/3 | 0.4 |
|---|---|---|---|---|---|---|
| ODE limit | 1.0804 | 1.0416 | 0.5071 | 0.0647 | 0.0000 | −2.653 |
| fit, degree 10 | 1.0818 | 1.0422 | 0.5039 | 0.0619 | −0.0026 | −2.628 |

- 2.5.2 Threshold solution (`cone_fit.py`), two data families: fitted coefficient of the leading term at most 9e−5, on both sides of C. This is the noise level of the saved runs (tolerance 1e−6). Newer runs with tolerance 1e−8 give at most 5e−7. An added term of size 1e−3 is recovered to 0.1 % in the newer runs.
- 2.5.3 The value 0 is not a surprise. The run starts from smooth data, so 4.1 forces it. The fit tests the code, not the theorem.
- 2.5.4 Rough exteriors with the threshold cone data exist for a constant c and for a c with one harmonic. The results do not change when the start of the march moves from s = 1e−6 to 1e−8. This confirms that c is a free function (`checks.log`).

## 3. Q2 and Q3: the nakedness condition

3.1 **Codes and controls.**
- 3.1.1 `ext.py` marches the periodic exterior in log s, with Fourier modes in t.
- 3.1.2 Constant data: the window of the rough coefficient agrees with `smooth_case/css_exterior.log` to 4 to 5 digits (k² = 0.05 to 0.4). It is open below 1/3 and closed at 0.34 and 0.4.
- 3.1.3 Threshold solution: input is only the published past-cone table. The code gives a naked exterior with ⟨a⟩ = 1.409e−6 on the future cone. The published value from the separate table for that cone is 1.471e−6. The difference is 4 %. I think that it comes from the five-term table; I did not test this.
- 3.1.4 The largest μ of that exterior is on C itself (0.332). θ₀ stays within ±0.460.
- 3.1.5 `tevo.py` is a second code. It evolves in t from smooth data. It is needed when w reaches 1, where the march in s stops. "w ≥ 1" at one point does not show that a solution is not naked.

3.2 **Theorem 2.** Let the periodic exterior be smooth, ⟨a₀⟩ < 1/2, and for all t
 (H) θ₀ ≥ 1 and B₀ := κ₀θ₀(θ₀²−1) − θ₀′ ≥ 0.
Then it is not naked. On every ingoing ray d(log r)/dt ≤ −1/e as long as no trapped sphere is met.
Proof. Put q = θ_s, Y = aθ + ζ, B = κθ(θ²−1) − Y.
- 3.2.1 Direct computation from 2.0 gives, on ingoing rays, dq/dt = w[(2a−1)q + B]. On outgoing cones, B_s + aB = κθ(θ²−1)² + (κ(3θ²−1) − a)q.
- 3.2.2 On C, Y₀ = θ₀′, so B = B₀ ≥ 0. Smoothness and ⟨2a₀−1⟩ < 0 give a bounded q₀, which is the unique periodic solution. It is ≥ 0.
- 3.2.3 On each ray from C, q is bounded as t → −∞, and the factor exp∫w(2a−1) from −∞ is zero. So q(t) = ∫_{−∞}^t (positive factor)·wB dt′.
- 3.2.4 While θ ≥ 0 and θ² > 2/3, all coefficients that couple q and B are ≥ 0, because κ(3θ²−1) − a > κ − a = 1. So the coupled integral equations have a solution q ≥ 0, B ≥ 0, by iteration in x. Then θ ≥ θ₀ ≥ 1, so the condition θ² > 2/3 cannot fail first. By continuation in x, q ≥ 0 and θ ≥ 1 on all rays that start from C.
- 3.2.5 (1−a)_s = κ(a − θ²) ≤ −κ(1−a). So the positive part of 1 − a is at most e^{−s}, and ∫(1−a)ds ≤ 1. Hence w ≥ 1/e.
- 3.2.6 d(log r)/dt = −w ≤ −1/e on each ray. As t → ∞, r → 0. If the rays from C cover only s < s₁(t), the boundary ray also has r → 0. ∎
- 3.2.7 Constant data ζ₀ = −k: θ₀ = 1/k, θ₀′ = 0. (H) holds for 0 < k < 1. So 1.3 follows for k² < 1/2. For k² ≥ 1/2, q₀ < 0 and the proof does not apply. Numerically the smooth exterior is trapped for all sampled k from 0.02 to 0.98.
- 3.2.8 The proof also works without periodicity, if q ≥ 0 on an initial outgoing cone and (H) holds for all later t.
- 3.2.9 Test on 3000 random data sets with two harmonics: 1754 satisfy the hypotheses, and none of them is naked. The smallest w is 0.60, above 1/e. In a sample of 340 of them, at two resolutions, θ increases in s at every step while the march is resolved. The two identities in 3.2.1 hold to 1e−14 at random values.

3.3 **Corollary (small amplitude).** Fix P and δ > 0. If sup abs(ζ₀) is small enough and abs⟨ζ₀⟩ ≥ (1+δ)⟨ζ₀²⟩, the smooth exterior is not naked. PROVED.
- 3.3.1 Proof: ⟨a₀θ₀⟩ = −⟨ζ₀⟩ and ⟨a₀⟩ = ⟨ζ₀²⟩. So abs(θ₀) takes a value ≥ 1 + δ. θ₀′ = a₀θ₀ + ζ₀ is small relative to θ₀, so θ₀ ≥ 1 + δ/2 everywhere, up to the sign. Then B₀ ≥ 0. Use 3.2. ∎
- 3.3.2 The other side [FORMAL]: as the amplitude goes to 0, the exterior tends to the solution with zero flux through C and constant θ₀. For it X′ = X(1−X−Xθ²), θ′ = Xθ(θ²−1), X = 1 − w. If abs(θ₀) < 1, θ decreases and the exterior is naked. If θ₀ > 1, it is trapped. The continuity step for abs(θ₀) < 1 is not written.
- 3.3.3 This agrees with the exteriors of Cicortas and Kehle, which have ⟨ζ₀⟩ = 0.

3.4 **Critical mean** for ζ₀ = −(m + √2 A cos(2πt/P)), P = 3.4454 (`phase.log`, `tevo.log`).

| A | 0.05 | 0.1 | 0.2 | 0.3 | 0.4 |
|---|---|---|---|---|---|
| critical m/⟨ζ₀²⟩ | 1.0000 | 1.0007 | 1.0047 | 1.0146 | 1.036 |

- 3.4.1 `tevo.py` gives 0.995 to 1.017 at A = 0.2 and 1.029 to 1.040 at A = 0.4. For half the period and A = 0.3 it gives 1.000 to 1.016, against 1.006.
- 3.4.2 The value 1.036 is the same for 48, 96, and 160 points in t. For twice the period the ratio is 0.89 to 0.98.
- 3.4.3 For A ≥ 0.5 a second limit appears: the amplitude itself traps. With zero mean the critical ⟨ζ₀²⟩ is 0.70, 0.64, 0.56, 0.43, 0.36 for periods P/4, P/2, P, 2P, 4P. For the threshold profile multiplied by a constant it is 0.577. The threshold solution has 0.386.
- 3.4.4 With the threshold profile at its real amplitude, an added mean of 0.153 traps the exterior.
- 3.4.5 The largest mean with a smooth naked exterior is 0.48, at A = 0.5 and short period. It is below 1/√3 = 0.577. The scan uses one harmonic only. At A = 0.5 and period P, `ext.py` stops at w = 1 near m = 0.3, and `tevo.py` finds naked cases up to 0.40; one of its two initial profiles traps in the transient region there.

3.5 **What k² < 1/3 means.**
- 3.5.1 The mean M = ⟨wζ + (1−w)θ⟩ does not depend on s [PROVED: it is the change of φ over one period]. So ⟨θ⟩ on the future cone equals ⟨ζ₀⟩ on C. The average ⟨a₀⟩ is not transported in this way.
- 3.5.2 In the k-family the window of rough naked exteriors is bounded by the stable curves of two saddle points of the planar system. They are θ = 1, ζ = −1 and θ = −1, ζ = 1, both with μ = 1/2. The determinant of the linear part (in units of 1/(1−k²)) is −(1−k²) and the traces are ±k [PROVED, short algebra].
- 3.5.3 With modulation (constant c only), period P/8: at m² = 0.33 the window is open, with width 4.6e−4, 3.8e−4, 2.2e−4, 1.0e−4 for A = 0, 0.1, 0.2, 0.3. At m² = 0.34 it is closed for all four, although the critical c changes from 2.30 to 3.68. ⟨a₀⟩ goes up to 0.42 in the open cases.
- 3.5.4 For longer periods modulation closes the window earlier: at m² = 0.30, A = 0.2, period P it is already closed. I found no case where modulation opens it above 1/3. I tested constant c only.
- 3.5.5 First failing step for a proof: the two saddles are unstable to modulated perturbations also. Perturbations e^{αx+βy} satisfy (α+1)(β+1) = −3 [FORMAL], and every Fourier mode has one growing solution. So the reduction to the planar system is not automatic.

3.6 **Identities for periodic naked exteriors** (E[f] = (1/P)∫∫ f w dt ds) [PROVED by integration of total derivatives, for a regular future cone; checked numerically to 1e−5]:
 E[1−a] = 1, E[θ+ζ] = ⟨ζ₀⟩, 2E[a+θζ] = ⟨a⟩ on C + ⟨a⟩ on the future cone, 2E[a] = E[κ(θ²+ζ²) + 2θζ].
They do not give an upper bound for abs⟨ζ₀⟩. First failing step: E[a] has no a priori upper bound.

3.7 **Answer to Q3.** Smoothness at C fixes θ₀ through ⟨a₀θ₀⟩ = −⟨ζ₀⟩. Nakedness needs θ₀ to be not too large. Constant data give θ₀ = 1/k > 1, and this traps. Oscillation increases ⟨a₀⟩ = ⟨ζ₀²⟩ and does not increase ⟨ζ₀⟩, so it makes θ₀ small. For the threshold solution ⟨ζ₀⟩ = 0 and abs(θ₀) ≤ 0.46.
- 3.7.1 Sharpest proved statement: smooth, periodic, ⟨a₀⟩ < 1/2, and naked imply that (H) fails for both signs. In particular ζ₀ is not constant.
- 3.7.2 Conjecture [NUMERICAL ONLY]: smooth and naked imply abs⟨ζ₀⟩ < 1/2.
- 3.7.3 The interior condition k² ≥ 1/3 is not needed for the conflict. I found no analog ⟨a₀⟩ ≥ 1/3 for periodic interiors, and no counterexample.

## 4. Q4: link to a growing direction

4.1 **(i) The non-smooth coefficient.**
- 4.1.1 [PROVED] Every point of C before O is in the regular region u < u*. Smooth data stay smooth there. So a smooth perturbation of smooth data has coefficient zero at C at every time before O. The proposed mechanism "a smooth perturbation switches on the coefficient" is REFUTED.
- 4.1.2 Numerically: fitted coefficient at most 5e−7 after perturbations of 0.1 % to 3 % (Section 5).
- 4.1.3 "The smooth class has codimension one" is REFUTED for periodic data: c is a function, so the codimension among periodic interiors is infinite (2.1). This count concerns self-similar solutions with rough cones. It says nothing about the evolution of smooth data.
- 4.1.4 The part that remains is known: rough **exterior** perturbations below the exponent trap, for both signs (REVIEW_A.md). It is not sign-dependent, and it is not a smooth instability.

4.2 **(ii) Sign changes of ∂_u h.**
- 4.2.1 Lemma [PROVED]: the parity of the number of simple sign changes in (0, r_C) changes when ∂_u h vanishes at the center or on C. For a solution that is odd under a half period, both zeros occur. If they are not simultaneous, the number is not constant.
- 4.2.2 Threshold solution (`signs_time.py`): zero on C at T = 6.246, and at the center at T = 6.483. The number is 2 in between, and 1 for the rest. It is 2 for 10 to 13 % of the sampled times. The second data family agrees. This answers 6.7 of SMOOTH_CASE.md: the count 2 is real.
- 4.2.3 So "number of growing modes = number of sign changes" is REFUTED as a pointwise rule for periodic solutions. The minimum over a period is 1, which is still consistent with one growing mode.

4.3 **(iii) Exterior quantities.** Causality blocks this: the growth rate does not depend on the exterior, and the exterior depends on the interior only through the data on C. The identities 3.6 contain no growth rate. I found no identity.

| smooth interior | abs⟨ζ₀⟩/⟨ζ₀²⟩ | smooth exterior | rate above 1 |
|---|---|---|---|
| k² = 1/3 | 1.73 | trapped (PROVED) | none |
| k² = 0.57613 | 1.32 | trapped (numerical) | 1.064 |
| threshold solution | 0 | naked | 2.67 |

- 4.3.1 The second line shows that a growing mode does not need nakedness. No line shows a naked interior without a growing mode. Three examples are not evidence for an implication.

4.4 **Answer.** I found no argument that smooth and naked imply a growing direction. Nakedness now has a usable form for the interior problem: the periodic data on C must violate (H). Homogeneous collapse satisfies (H), with θ₀ = √3. So (H) separates it from the threshold solution, as section 1.12 of SMOOTH_CASE.md requires.

## 5. Q5: smooth perturbation inside C

5.1 **Setup** (`perturb.py`). Threshold solution at T = 4. Add ε_p·(b₁ + αb₂)·(range of h). b₁ and b₂ are bumps (1−z²)^{10} with support in (0.35, 0.9)r_C and (0.15, 0.6)r_C. They are C⁹, not C^∞, because C^∞ bumps are not resolved at these node numbers.

5.2 **Linear prediction.** The left eigenvector of the growing mode gives α = −0.03500. The full evolution, tuned by bisection, gives α*:

| ε_p | 0.001 | 0.003 | 0.01 | 0.03 | −0.003 | −0.01 |
|---|---|---|---|---|---|---|
| α* (160 nodes) | −0.03631 | −0.04013 | −0.05397 | −0.09744 | −0.02885 | −0.01641 |
| α* (200 nodes) | −0.03631 | −0.04014 | −0.05385 | −0.09740 | −0.02933 | −0.01652 |

- 5.2.1 α* − α = −1.9ε_p approximately. The limit ε_p → 0 agrees with the left eigenvector.
- 5.2.2 So orthogonality to first order is not enough. At α = −0.0350 the second-order term excites the growing mode, with the collapsing sign for both signs of ε_p. Example: ε_p = 0.003 collapses, and the run stops at −log R = 8.3.

5.3 **Tuned solutions.**

| quantity | perturbed runs, windows that start below t = 11 | threshold solution |
|---|---|---|
| ⟨a⟩ on C | 0.375 to 0.397 | 0.386 |
| range of abs(θ₀) | up to 0.455 to 0.469 | 0.460 |
| max μ inside | 0.5325 to 0.5333 | 0.533 |
| max μ outside C, in the domain | 0.329 to 0.337 | 0.332 |
| non-smooth coefficient at C | ≤ 5.1e−7 | ≤ 9e−5 (coarser runs) |

- 5.3.1 The solution stays smooth at C and returns to the threshold solution, with a shifted u*. No trapped sphere forms in the domain, which extends to 1.45 to 4.8 cone radii.
- 5.3.2 Full cone averages exist for ε_p = 0.001, 0.003, 0.03 and −0.003, −0.01. The run at ε_p = 0.01 has too few oscillations for this analysis. At ε_p = −0.03 the values of α* do not agree between resolutions, and I do not use it.
- 5.3.3 Later windows drift (⟨a⟩ up to 0.42), as in the unperturbed runs. The growing mode has then returned from rounding.
- 5.3.4 Nakedness beyond the domain is indirect: the cone data return to the threshold data, whose smooth exterior is naked (3.1.3). That exterior stays naked for a constant rough coefficient between −2.30 and 2.30, so it is not close to the limit.

5.4 **Result.** The three outcomes are: tuned, it stays smooth, with no trapped sphere in the domain; not tuned, it collapses or disperses through the one growing mode; loss of smoothness at C does not occur.

## 6. Next lemma

6.1 **Most promising:** a smooth interior with a regular center and periodic data that violate (H) has a growing direction. The first case to try is an interior whose data on C have ⟨ζ₀⟩ = 0.
6.2 Easier, for the exterior: complete 3.3.2, that is, abs(θ₀) ≤ 1 − δ and small ζ₀ imply naked. Then the small-amplitude threshold is a theorem on both sides.
6.3 Extend Theorem 2 to data where θ₀ is above 1 only on average. The numbers in 3.4 show that ⟨a₀θ₀⟩/⟨a₀⟩ is the correct quantity to second order.

## 7. Not checked

- 7.1 No second reader. The weakest steps are 3.2.4 (iteration in x, uniform as t → −∞) and 2.2.
- 7.2 Theorem 2 for ⟨a₀⟩ ≥ 1/2. The solution at k² = 0.57613 is covered numerically only.
- 7.3 "Not naked" in Theorem 2 allows r → 0 without a trapped sphere. I did not prove that a trapped sphere forms. In the constant and random cases tested, most runs end at μ → 1.
- 7.4 The scans use one harmonic, or the threshold profile. The bounds 1.04 and 0.48 can change for other profiles.
- 7.5 Rough windows with a nonconstant c near m² = 1/3.
- 7.6 Other smooth periodic interiors. Only the threshold solution is known to me.
- 7.7 Perturbed exteriors beyond about 5 cone radii, and C^∞ perturbations.
- 7.8 Literature: no search, by instruction. Christodoulou's 1994 exterior analysis may contain 1.3 for the k-family.

## 8. Files in `smooth_naked/`

ext.py (march in s), validate.py, phase.py, drift.py, maxmean.py, ratio_check.py, tevo.py (evolution in t), checks.py, sign_check.py, kfit.py, cone_fit.py, signs_time.py (log: signs.log), perturb.py, run_*.npz. Each log has the name of its script, except cone_fit_threshold.log, cone_fit_perturbed.log, and perturb_160.log, perturb_200.log. Run with `../.venv/bin/python` inside the folder.
