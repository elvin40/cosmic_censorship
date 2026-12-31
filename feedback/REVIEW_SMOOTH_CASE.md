# Referee report on SMOOTH_CASE.md (2026-12-28)

Citation note (2026-12-29, from `papers/CHRISTODOULOU_1994.md`): the statements in 8.2 and 8.3 are in Christodoulou 1994 (Theorem 3.1, Proposition 3.2, pp. 637–647); the convergence to the saddle point, marked numerical here, is proved there.

One referee. Labels: [P] proved here by hand; [S] checked symbolically with my own script; [N] numerical; [Q] quoted from a source that I opened. My proofs in 4.4, 5.2, and 8.2 have no second reader. Scripts and logs: `review_smooth_case/`.

Notation: L(T) = 1 + T. Rates are per unit T = −log(u* − u). a = μ/(1−μ) on the past cone of O. κ = k²/(1−k²), q = 1 − k².

## 1. Verdicts

| Claim | Verdict |
|---|---|
| 1. Homogeneous collapse satisfies the hypotheses | CORRECT |
| 2. No growth for smooth perturbations, except symmetries | CORRECT. Two gaps in the text; I closed both (4.2, 4.4). |
| 3. O lies in a black hole for every C² continuation | CORRECT. I give a direct proof that does not use Theorem A or its repair (5.2). It does not extend to C^{1/2} data (5.4). |
| 4. "A correct argument must use that O is naked" | WRONG as worded. CORRECT AFTER REPAIR (6.3). |
| 5. Collapsing runs tend to this interior | CORRECT as a numerical statement about the center |
| 6. Smooth interiors need k² ≥ 1/3; exteriors without trapped spheres need k² < 1/3 | First part CORRECT. Second part WRONG as worded, CORRECT AFTER REPAIR, and now proved for 1/3 ≤ k² < 1 (8.2). |
| 7. Lemma: one sign change of ∂_u h implies a rate above 1 | GAP: no proof. No counterexample. A new case supports it. The related count rule 1.11 is REFUTED [N]. |
| 8. A stable naked point needs two other threshold data on each path | CORRECT AFTER REPAIR (10.2) |

1.1 The counterexample stands. The statement under attack is false as worded: a smooth interior alone does not give growth.

1.2 I looked for an error in the counterexample itself and found none.

## 2. Errors by severity

2.1 **Material: 1.0 and 1.12, "a proof must use it [O naked]".** This does not follow, and an example contradicts it. The smooth interior at k² = 0.57613 has a growing perturbation with rate 1.064. Its smooth continuation has an apparent horizon, so O is not naked there ([Q] gr-qc/0207096; the file's own 3.4 agrees). So growth can be shown for a smooth interior without nakedness.

2.2 **Material: 1.12 overstates what homogeneous collapse satisfies.** The text says that it has "a periodic (constant) rescaled orbit". Only ∂h is constant. φ = −(1/√3)log(u*−u) + … is unbounded. Bounded or periodic φ is a property of the threshold solution that homogeneous collapse does not have. Arguments that use it are not excluded.

2.3 **Material: 1.11 is refuted [N].** There is a smooth self-similar interior at k² = 0.76559 where ∂_u h changes sign twice, and only one rate exceeds 1 (9.2).

2.4 **Moderate: 1.8 is false as worded.** For k² ≥ 1/3 there is one exterior amplitude without a trapped sphere at u < u*. At k² = 1/3 it is C = 2.17733. The orbit tends to a fixed point with μ = 1/2. There r → 0 on the outgoing cone of O, so O has no regular outgoing cone (8.3).

2.5 **Moderate: novelty.** The absence of growing perturbations at k² = 1/3 and the attractor property are in gr-qc/0207096 in stronger words than 1.14 reports (11.1).

2.6 **Minor.**
- 1.9 says "two other threshold data". The proof gives two parameter values. The two data can coincide if the path returns to the same datum (10.1).
- 6.5 asks if other smooth interiors exist for k² in (1/3, 1). They do (9.1).
- 2.4 quotes the action and the constraint. Both are right (4.1).

## 3. Claim 1

3.1 **Field equations [S].** For ds² = abs(η)(−dη² + dr² + r²dΩ), φ = −(√3/2)log abs(η), all components of Ric − 2dφdφ vanish. μ = r²/(4η²). On the past cone r = abs(η) this is 1/4, and it is the supremum inside. The central proper time gives φ = −(1/√3)log t, so k² = 1/3.

3.2 **First singular point.** The interior is J⁻(O) without O, which is {η < 0, r ≤ abs(η)}. The solution is real-analytic there. Every center point before O is regular. By causality no choice outside the cone changes this. In the full homogeneous solution the whole surface η = 0 is singular, but its other points are not in J⁻(O).

3.3 **Sense of smoothness.**
- g and φ extend analytically across the cone, away from O.
- On each cone u < u*, h is an analytic function of the area radius R on [0, R_c(u)], and slightly beyond.
- In x = R/R_c the profile h − kT does not depend on u, so all derivatives in x are bounded uniformly up to O.
- At O itself nothing is smooth. The limits depend on the direction.
- h_R and h_RR agree with 2.8 [S]. At the cone they are (√3/2)·36√2 and (√3/2)·2288 for abs(η) = 1 at the center. The only pole is at R = maximum, the trapped sphere r = 2abs(η).

3.4 **Membership in the family [S].** On a slice, with s = r and abs(η) = 1 − s: w = kH = s/(2 − 3s) and p = (1−2s)(2−3s)/(4s(1−s)). This pair solves the planar system of FEEDBACK.md 3.2.1 at k² = 1/3 and lies on the curve I = 0. The center-regular orbit is unique for each k, so this is the member k² = 1/3. The non-smooth term t^{1+κ}, κ = 1/2, has coefficient zero: c = 1e−14 [N].

## 4. Claim 2

4.1 **Equations derived independently [S]** (`sym.py`). I put g = abs(η)[−(1+2n)dη² + 2b dη dr + (1+2𝓡)(dr² + r²dΩ)], δφ = 0, and linearized Ric − 2dφdφ.
- The (η, r) equation is ∂_r(n − 2η𝓡_η) = 0. This is the quoted constraint, with H = 1/(2η).
- The Hamiltonian constraint gives b_r + 2b/r = 3𝓡_η − 2η(𝓡_rr + 2𝓡_r/r).
- The (η, η) equation is then 3 × (2.4). The other two equations are (ηb)_η = −2η²𝓡_ηr − η𝓡_r. They are consistent with the constraint.
- So 2.4 is right. The local formula for E in 2.3 is right as an exact identity.

4.2 **Gap 6.1 is closed** by 4.1.

4.3 **Decay of δE: CORRECT.** The domain statement in 2.5.1 holds: the data cone meets the past cone at abs(η) = abs(η₀)/2. In 2.5.2 the coefficients have at most a logarithm at κ = 0, which is integrable against κ⁴dκ. The constant uses finitely many derivatives of the data. A bound by the sup norm of the data alone is false (4.6.3). The argument also covers complex λ.

4.4 **Gap 6.2 is closed [P].** Claim: every smooth perturbation satisfies, at fixed (T, x), x ≤ 1,
 δh = c₁ × (time translation) + c₀ + O((1+T)e^{−4T/3}).
- 4.4.1 The Fourier argument also bounds (η∂_η)^j(η∂_r)^m S by C(1 + abs(log abs(η))) for all j, m.
- 4.4.2 At r = 0, (2.4) is (η𝓡_η)_η = 3ηS. So 𝓡(η,0) = c′ + c log abs(η) + O(η²log). With ∂_r𝓡 = rS, the same holds for all r ≤ abs(η). The formulas in 4.1 give n = 2c + O(η²log) and b = cr/η + O(η²log).
- 4.4.3 The part with c, c′ is homogeneous and flat. It is a symmetry (scaling plus field shift; c′ is a change of coordinates).
- 4.4.4 The remainder has size O(η²log) with all scale-invariant derivatives. The central proper time of a slice changes by ∫abs(η)^{1/2}n dη, which is a constant plus (u*−u)·O(η²log). The constant is the time translation. The outgoing null cone, the area radius, and h follow from integrals over a region of size abs(η), with relative error O(η²log). η² ~ e^{−4T/3}. ∎
- So no smooth perturbation grows after removal of the symmetries. This includes perturbations supported inside the cone and all sums of modes. No completeness of modes is needed.

4.5 **2.6 and 2.7: CORRECT.** The function in 2.7 solves (2.4) (residual 2e−32), and its connection coefficient is nonzero for 0 < s < 1/2. Because n contains 𝓡_η, δh has exponent 1/2 − s.

4.6 **Numerical test** (`growth_test.py`).
- 4.6.1 Nonlinear: `evo.py`, difference of runs with ±ε, at fixed (u, R), least-squares removal of translation and shift. The column is residual × e^{4T/3}/(1+T).

| perturbation | total at T = 5 | residual at T = 0, 5 | scaled residual, T = 1 to 5 |
|---|---|---|---|
| bump at x = 0.4 | 155 | 0.68, 1.9e−4 | 0.27, 0.013, 0.018, 0.022, 0.025 |
| cos 9x | 64 | 1.13, 8.8e−3 | 1.69, 2.35, 1.85, 1.43, 1.16 |
| x³ | 239 | 0.48, 4.0e−3 | 0.56, 0.56, 0.55, 0.54, 0.53 |
| bump at x = 0.85 | 127 | 0.81, 5.2e−3 | 1.29, 2.47, 2.20, 1.21, 0.68 |

- 4.6.2 Controls: N = 64 and 96 agree to 3 digits in every entry. ε = 1e−5 and 1e−6 agree to T = 4. At T = 5 the first row changes from 1.9e−4 to 2.4e−4, as expected for an error of order ε²e^{2T}.
- 4.6.3 Positive control with my own linear operator: δh = (1−x)^α. Predicted rate (1−2α)/3. For α = 0.10 and N = 160 the local rates are 0.36, 0.30, 0.27, 0.25, 0.24, 0.22 (predicted 0.267). For α = 0.25: 0.75, 0.37, 0.25, 0.19, 0.17, 0.14 (predicted 0.167). For α = 0.75 the residual decays. The rates fall below the prediction when the singular layer is no longer resolved; this happens later at N = 160 than at N = 96. So the test can detect growth.

## 5. Claim 3

5.1 **The homogeneous continuation.** Trapped spheres are at r > 2abs(η). On the cone with tip abs(η) = e they start at r = 2e/3, before O, at R = 1.0887 R_c. They accumulate at O.

5.2 **Direct proof for general continuations [P].** Let h on one cone u₀ < u* equal h_F (homogeneous) for R ≤ R_c, and abs(h − h_F) ≤ C(R−R_c)^α for R slightly above R_c, with α > 1/2. Then every neighborhood of O contains trapped spheres on cones u < u*.
- 5.2.1 Put y = R/R_c(u), t = −log R_c(u). Along ingoing rays dh/dt = (ĝ − ĝ_b)(h − φ)/y and dy/dt = y − ĝ_b, with ĝ, ĝ_b = g, ḡ divided by ḡ at the cone. At the cone dh/dt = a(h−φ) and d(y−1)/dt = (1−a)(y−1), with a = 1/3 exactly.
- 5.2.2 Let W(t) = sup over 1 < y ≤ 1+δ of abs(h−h_F)/(y−1)^α, at equal (u, y). The differences of φ, g, ḡ are integrals from the cone, so they are ≤ C W(y−1)^{1+α}. Rays move outward in y, so the region is closed under backward tracing. The amplification rate along a ray is 1/3 + O(δ), and (y−1)^α grows at rate 2α/3 + O(δ). So
 dW/dt ≤ −(2α/3 − 1/3 − Cδ)W, as long as W ≤ 2W(0).
 For small δ the bound closes, and W → 0 exponentially.
- 5.2.3 So on 1 ≤ y ≤ 1+δ the data converge uniformly to the homogeneous data. In the homogeneous solution the ray that starts at y = 1+δ becomes trapped after a finite t, and the solution is regular up to a trapped sphere on it. By scale invariance this is one fixed characteristic problem. Continuous dependence away from the center gives a trapped sphere in the perturbed solution, for every late starting time. ∎
- 5.2.4 For a C² continuation, h − h_F = o((R−R_c)²), because the interior fixes both derivatives at R_c. So α = 2 is allowed.

5.3 **What is proved.**
- Every C² continuation has trapped spheres before O in every neighborhood of O. The outgoing cone of O starts in the trapped region. So O is not visible from outside. This holds also for Hölder continuations with α > 1/2.
- Completeness of null infinity needs Dafermos, Theorem 1, and its hypotheses (finite mass, nonempty null infinity). I did not check them again.
- The original route is also right given the repaired Theorem A: h_R and h_RR are strictly positive at the cone. I did not referee Lemmas R1 and R3 of `../ordering/REVIEW.md`. Claim 3 no longer needs them.

5.4 **The exponent 1/2 is sharp.** At α = 1/2 there is a self-similar continuation without trapped spheres for u < u* (8.3). So "O is never naked" in table row 1.5 must keep the regularity assumption. The special continuation has r = 0 on the outgoing cone of O, so it does not make O naked in the usual sense. Rough continuations that are not self-similar are open.

5.5 **Numerical test** (`cont.py`, own exterior code, interior exact). Radius y where μ first exceeds 0.9 (homogeneous value 1.0882), at t = 4, 6, 8, 10, with 1200 rays:

| continuation, h − h_F | y |
|---|---|
| 0 (control) | 1.0883, 1.0882, 1.0881, 1.0882 |
| +3000(y−1)³ | 1.0880, 1.0881, 1.0881, 1.0882 |
| −30000(y−1)³ | 1.0894, 1.0882, 1.0881, 1.0882 |
| −20(y−1) | 1.1186, 1.1010, 1.0941, 1.0912 |
| −5(y−1)^0.6 | 1.1838, 1.1787, 1.1578, 1.1415 |

600 rays give the same values within 3e−4. The runs stop at μ = 0.9 and do not reach the trapped sphere itself.

## 6. Claim 4: the logic

6.1 **What is excluded.** Let P be a list of properties of the interior, and suppose an argument derives "a growing smooth perturbation exists that no symmetry generates" from P alone. If homogeneous collapse satisfies P, the argument is wrong. It satisfies: smoothness up to the cone; μ ≥ ε₀ at every scale; the exact identities; scale invariance of ∂h; positive flux; mass quadratic in the field; linear blueshift, ⟨a⟩ = 1/3. The conclusion of the author on directions (a) to (d) is right in this sense.

6.2 **What is not excluded.** Arguments that use at least one of these:
- bounded or periodic φ along the center (discrete self-similarity without drift);
- a sign change of ∂_u h, or failure of convexity of h;
- ⟨a⟩ ≠ 1/3, or sup μ > 1/4 by a fixed amount;
- perturbations with δh of Hölder exponent below 1/2;
- exterior perturbations, or nonlinear arguments with a different conclusion, for example codimension of the data set.
None of these mentions nakedness. The case k² = 0.57613 shows that growth without nakedness occurs.

6.3 **Correct formulation.** Growth of perturbations supported inside the cone depends only on the interior, by causality. So a correct argument must use a property Q of the interior that homogeneous collapse does not have. "O is naked" is not needed as a hypothesis. It is one possible source of Q.
- For a given regularity class, define N(interior): "some continuation in the class makes O naked". This is a property of the interior.
- N is false for homogeneous collapse in the C² class, by 5.2. So the target "N implies growth" is not refuted.
- 5.2 explains why N is an interior property in a strong sense. For a self-similar interior with κ < α, all C^α continuations converge to the analytic one near O. So nakedness is then decided by the analytic continuation. I proved this for k² = 1/3. For other smooth interiors the same rate count applies, a − α(1−a) < 0, but I did not write the proof.
- A proof of the target has two steps: N implies Q, and Q implies growth. The case in 2.1 shows that Q can be weaker than N.

6.4 Replace 1.0, last sentence, by: "So the hypothesis of a smooth interior is not sufficient. A proof must use an interior property that homogeneous collapse does not have. Nakedness of O for smooth continuations is one such property."

## 7. Claim 5

7.1 I repeated two runs and added one new datum (two shells of opposite sign), with N = 96 and 128 and two time steps (`rerun5.py`). k_eff when abs(∂_uφ) at the center reaches 10², 10³, 10⁴, 10⁵, 10⁶:

| datum | k_eff (N = 128) | final, range over 3 runs |
|---|---|---|
| Gaussian, p/p* = 1.01 | 0.7229, 0.5871, 0.5780, 0.5774, 0.57735 | 0.57734 to 0.57737 |
| Gaussian, p/p* = 1.5 | 0.6034, 0.5792, 0.57745, 0.57735, 0.57733 | 0.57734 to 0.57738 |
| two shells | 0.5870, 0.5781, 0.5774, 0.5774, 0.57733 | 0.57734 to 0.57736 |

7.2 Limits. The author's test uses only the center value φ_c(u). It does not compare profiles. The cone values μ = 0.255 and θ = 1.753 in `../ordering/REVIEW.md` 5.5 are independent support. Claim 2 with 4.4 explains the attraction near the solution, at the linear level only.

## 8. Claim 6

8.1 **Smooth interiors need k² ≥ 1/3: CORRECT.** I checked the identity I′ = −κ(1−2κ)(1−w)(1+2w)/(1+w)² on I = 0 again [S]. Then c > 0 for 0 < k² < 1/3, and t^{1+κ} with 0 < κ < 1/2 is not smooth. On the cone a = k², so ⟨a⟩ ≥ 1/3. The case k = 0 is excluded in the statement, correctly.

8.2 **Exteriors: a proof [P, identities S].** In ρ and X = ρH the exterior system is polynomial. The origin is the past cone, and orbits leave it with H → 1/k. A regular outgoing cone with r > 0 is the point (1/q, −k/q). ρ = 0 with X ≠ 0 is a marginally trapped sphere. There are two saddle points: S₋ with ρ = X = 1/(2(1+k)), H = 1, and S₊ with ρ = −X = 1/(2(1−k)), H = −1.

**Statement.** For 1/3 ≤ k² < 1 no exterior orbit reaches a regular outgoing cone.
- 8.2.1 Put ℓ = ρ + kX − 1/2. It is −1/2 at the origin, 0 at both saddle points, and +1/2 at the target. On ℓ = 0 (`line.py`):
 ℓ′ = −(3k²−1)(1 + 2(1−k)X)(1 − 2(1+k)X)/(4(1−k²)).
 At k² = 1/3 the line is invariant. This is why the interval closes exactly there. For k² > 1/3, ℓ′ < 0 on ℓ = 0 when abs(H) < 1, and ℓ′ > 0 when abs(H) > 1.
- 8.2.2 Exact relations: ρ′/ρ = 1 − ρ(1 + 2kH + H²); H′ = k(2ρ − 1/(1+k)) on H = 1; H′ = k(2ρ − 1/(1−k)) on H = −1.
- 8.2.3 The region {H > 1, ℓ > 0} is forward invariant, by 8.2.1 and 8.2.2. The target has H = −k, so it is not in this region.
- 8.2.4 An orbit with ℓ < 0 enters H < −1 only with ρ < 1/(2(1−k)). The region {H < −1, ρ < 1/(2(1−k))} is forward invariant, and ℓ < 0 in it.
- 8.2.5 So an orbit from the origin either stays in ℓ < 0 or enters the region of 8.2.3. In both cases it does not reach the target. ∎
This closes item 6.6 of the file.

8.3 **The statement on trapped spheres must be changed.** For k² ≥ 1/3 the amplitudes with H → +∞ and those with H → −∞ are two disjoint open sets, and both are nonempty. So an amplitude between them exists that reaches no trapped sphere. Numerically its orbit tends to S₋, where μ/(1−μ) = (1+k)/2 + (1−k)/2 = 1. At k² = 1/3: C = 2.17733, μ = 0.49997 at closest approach, maximal μ 0.5000. C ± 0.001 gives a trapped sphere on both sides (`sminus.py`). There r ~ abs(u)^{(1+k)/2} → 0 along each ingoing ray, so the outgoing cone of O has r = 0. Correct wording: "Self-similar exteriors with a regular outgoing cone of O exist only for k² < 1/3."

8.4 **Rerun of the interval** (`ext.py`, own system):

| k² | 0.1 | 0.3 | 0.32 | 0.33 | 1/3 | 0.34 | 0.36 |
|---|---|---|---|---|---|---|---|
| width | 0.517 | 0.0445 | 7.47e−3 | 4.63e−4 | 0 | 0 | 0 |

The end points differ from the author's by about 3e−5, from the starting distance. The widths agree. The lower and upper end orbits approach S₋ and S₊ for k² < 1/3.

## 9. Claim 7

9.1 **More smooth interiors [N].** I computed the amplitude of the non-smooth term with 50 digits for k² up to 0.865 (`cscan2.py`). Besides 1/3 and 0.57613 it vanishes at k² = 0.69688, 0.76559, 0.80935, and 0.83951. At k² = 1/2, 2/3, 3/4, … (κ an integer) it has poles, not zeros. More zeros probably follow. I solved for the fixed points and computed spectra with my own linearization (`zoo.py`), N = 48 to 128.

9.2

| k² | sign changes of ∂_u h inside the cone (position) | rates above 0, translation at 1 omitted |
|---|---|---|
| 1/3 | 0 | none |
| 0.57613 | 1 (0.9725) | 1.0640 |
| 0.69688 | 1 (0.9405) | 1.2421, 0.669 |
| 0.76559 | 2 (0.913, 0.982) | 1.3391, 0.814, 0.495 |
| 0.8093 | 2 (0.889, 0.956) | 1.399, 0.907, 0.624, 0.394 |

The first four rows agree in N to 3 or 4 digits. The last row is less exact (k² changes in the fourth digit). The case 0.8395 did not converge at every N; at N = 96 it has two sign changes and one rate above 1, 1.44.

9.3 **Consequences.**
- The lemma holds in all cases with one sign change: 0.57613, 0.69688, and the threshold solution at 11 of 12 sampled times. I found no counterexample.
- The rule "number of rates above 1 = number of sign changes" (1.11) is refuted by rows 4 and 5.
- A better conjecture from these data: every smooth self-similar interior with k² > 1/3 has exactly one rate above 1. The number of sign changes appears not to be the cause.

9.4 **The reduction to F′(0) < 0.** It is correct if F is defined on [0, ∞) and F > 0 for large σ. It is sufficient, not necessary. Positivity at infinity is proved only for k² < 1/3. In this range smooth interiors do not exist, so the reduction is not yet proved for any case of the lemma. The author says this in 5.2.3.

9.5 For k² < 1/3 the lemma says nothing, because the interior is not smooth.

## 10. Claim 8

10.1 The proof uses only that 𝒟, 𝓑, and N are open and pairwise disjoint. The first exit s₁ from 𝒟 is not in 𝒟, 𝓑, or N. The last entry s₂ into 𝓑 is the same. s₁ < s* < s₂ because a neighborhood of s* maps into N. CORRECT.

10.2 Repair. The two parameters differ, but h_{s₁} = h_{s₂} is possible: a path can leave 𝒟 at a datum, enter N, and return to the same datum. For injective paths, the statement "two other data" holds. In general say "two other parameter values".

10.3 The result does not exclude a stable naked point. Openness of 𝓑 (trapped sphere) follows from Cauchy stability. Openness of 𝒟 depends on the topology of the data space, and the text must name it.

## 11. Literature

11.1 **gr-qc/0207096 (Brady, Choptuik, Gundlach, Neilsen) [Q].**
- On the solution: it is "a spatially flat Friedmann solution driven by an homogeneous scalar field. It has no growing perturbations and is therefore a global attractor."
- On the method: they "searched for unstable modes of the CSS solution with 4πκ² = 1/3, but found only the two gauge modes as expected." This is a numerical search. There is no decay rate and no proof.
- On the end state: "In general, we expect this solution to be the final attractor inside the black hole as the central singularity is approached." So claims 2 and 5 were stated there as an expectation.
- On 0.577: one growing mode, λ = 1.0654 ± 0.0005, and an apparent horizon.

11.2 **gr-qc/0311014 (Harada, Maeda) [Q].** For perturbations with a discontinuity in the second derivative of φ, the flat Friedmann solution "is stable for early times (collapsing phase) but unstable for late times". This agrees with 2.7 at α = 1. Their criterion (unstable for k² > 1/2) agrees with a − α(1−a) at α = 1.

11.3 **Nonlinear stability without symmetry.** Beyer and Oliynyk, arXiv:2112.07730, Theorem 11.1 [Q statement]: localized nonlinear stability of the Friedmann scalar-field solution on truncated cone domains, up to the singularity, in n ≥ 3 spacetime dimensions. Perturbed solutions are "asymptotically pointwise Kasner". Rodnianski and Speck, arXiv:1407.6298 (abstract only), prove stability on the torus. This covers item 6.3 of the file near this solution. I infer that at a spherically symmetric center the limiting Kasner exponents must be equal, which gives the homogeneous solution again. I did not find this statement in the paper.

11.4 Warren Li, arXiv:2304.04802 (abstract only), gives Kasner-type asymptotics at spacelike singularities with r = 0 in this model.

11.5 I found no explicit statement of the rate −4/3, of the counterexample in this form, or of 5.2. The search was short. Christodoulou 1994, which contains the k² = 1/3 solution and the range k² < 1/3, was not opened. It can contain 8.2.

## 12. Not checked

- 12.1 Christodoulou 1994, 1993, 1991. Any novelty claim for 8.2 needs the 1994 paper.
- 12.2 Lemmas R1 and R3 in `../ordering/REVIEW.md`.
- 12.3 Convergence of the special orbit in 8.3 to S₋ is numerical.
- 12.4 A nonlinear stability proof for the interior in spherical symmetry; 11.3 is by citation.
- 12.5 The threshold-solution rows of 3.3, the pair of values in 4.3.2, the Krein–Rutman statement 4.4.1, and Section 2.9.
- 12.6 The sampled count 2 for the threshold solution.
- 12.7 A second reading of my arguments in 4.4, 5.2, and 8.2.
- 12.8 The other 18 runs of claim 5.

## 13. Scripts (`review_smooth_case/`, each with a .log)

sym.py (3, 4.1), localcheck.py (E formula, 2.7), growth_test.py (4.6), cont.py (5.5), rerun5.py (7), ext.py, hetero.py, line.py, sminus.py (8), cscan2.py, zoo.py (9).
