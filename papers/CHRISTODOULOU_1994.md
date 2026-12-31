# Christodoulou 1994 compared with our results

Date: 2026-12-29. One reader. All 47 journal pages (607–653) were read as page images.
Paper: D. Christodoulou, "Examples of naked singularity formation in the gravitational collapse of a scalar field", Ann. of Math. 140 (1994) 607–653.
Labels: [Q] = statement of the paper, with page. [D] = my derivation from the paper. [S] = checked with sympy. [N] = checked in floating point. The check scripts were temporary and are not stored.
Not every step of our own proofs was checked again. This report compares statements.

## 1. Contradictions

1.1 **None.** No passage contradicts one of our results. The classification of exteriors (Theorem 3.1, pp. 637–638) agrees with SS_EXTERIOR.md 1.3 and with REVIEW_SMOOTH_CASE.md 8.2 and 8.3.

1.2 Passages that look like a contradiction and are not one:
- p. 608: the paper constructs "solutions corresponding to regular asymptotically flat initial data". The regularity that is stated later is φ of class C¹ away from O (p. 646). The naked examples have ∂φ only Hölder continuous at the past cone (Section 5.3). The paper does not say this in words.
- p. 609: "the solutions do not converge in the limit k → 0". Our regular limit in THEOREM.md 4.7 uses rescaled variables (θ·k and similar). The two statements are compatible.
- p. 648: the self-similar extension beyond u = 0 "is the only one which preserves self-similarity but there may exist other, non-self-similar extensions". This concerns the future of O. It does not concern exteriors of the past cone.

1.3 Two attributions in our files need a correction:
- **Sharp regularity at the cone.** Our files quote Singh–Zheng Proposition 2.1, which credits this paper, for φ̊″ ~ abs(z)^{−1+κ}, that is c ≠ 0. The paper does not prove c ≠ 0 or the sign of c for 0 < k² < 1/3. It has only the exponent (p. 623) and c = 0 at k² = 1/3 (p. 624).
- **"For 1/3 ≤ k² < 1 the future light-cone of O collapses to a line"** (from arXiv:1008.4238). In the paper this is true only for the one exceptional exterior (p. 647). All other exteriors with k² ≥ 1/3 have an apparent horizon (pp. 638, 643–644).

## 2. Structure and main statements

| Section | Pages | Content |
|---|---|---|
| Introduction | 607–613 | Equations, self-similar ansatz, reduction to a planar autonomous system |
| 1. Interior solutions | 613–619 | Unique interior from the regular center; it reaches a past cone exactly for k² < 1 |
| 2. The singular point | 619–625 | Expansion at the past cone; one-parameter family of exteriors; closed form at k² = 1/3 |
| 3. Exterior solutions | 625–642 | Phase plane; Theorem 3.1; behavior at the apparent horizon |
| 4. The examples | 642–653 | Naked solutions, null singular boundary, truncation to asymptotically flat data, causal structure |

2.1 **Ansatz** (p. 609, (0.2a)). "Scale covariant of type k": a²g = f_a\*g, ar = f_a\*r, φ − k log a = f_a\*φ. In Bondi coordinates (p. 612, (0.16)): ν = ν(x), λ = λ(x), φ = χ(x) − k log(−u), with x = −r/u.

2.2 **System** (p. 613). s = log x, β = 1 − e^{ν−λ}/(2x), θ = r φ_r:
- (0.27a) dβ/ds = 1 − k² − [(θ+k)² + 1 − k²]β
- (0.27b) dθ/ds = (k/β)(kθ − 1) + [(θ+k)² − (1+k²)]θ
- (0.26) e^{2λ} = 1 + k² + β(θ+k)²/(1−β), where e^{−2λ} = 1 − 2m/r.
- With α = 1/β the system is polynomial (p. 613, (1.1a), (1.1b)).

2.3 **Interior** (α < 0).
- Existence and uniqueness from the center: p. 615. The center is a saddle point of the α-system.
- Proposition 1.1 (p. 616): "Either s\* = ∞, or s\* is finite and β(s) → 0 as s → s\*."
- Proposition 1.2 (p. 617): "If k² < 1 then s\* is finite and if k² ≥ 1 then s\* = ∞."
- Proposition 1.3 (p. 618): "Let k² < 1. Then θ(s) → 1/k as s → s\*."
- For k² < 1, s\* < log(1/(2(1−k²))) (p. 617).

2.4 **Past cone** (pp. 620–624). It is the critical point β = 0, θ = 1/k, with eigenvalues k² and 1 − k². The exteriors are the orbits with β > 0 that leave it.
- p. 623: "the interior solution bifurcates at the singular point to a 1-parameter family, so a new parameter, in addition to k, is required". The second parameter is a₁ for k² < 1/2 and a₂ for k² ≥ 1/2. It is the coefficient of the non-smooth term.
- k² < 1/2 (p. 623, (2.13b)): θ − 1/k − (1+k²)β/(k³(1−2k²)) = a₁(−λ₂(s−s\*)/a₂)^{λ₁/λ₂} + …, with λ₁/λ₂ = k²/(1−k²).
- 1/2 < k² < 1, ratio λ₂/λ₁ = k²/(1−k²) not an integer (p. 623, (2.14c)): a polynomial in s − s\* plus a₂ times the power k²/(1−k²).
- Ratio = n ≥ 2 (p. 624, (2.15c)): a term (s−s\*)ⁿ log(s−s\*) with coefficient C′₂,ₙ. The paper does not say that this coefficient is nonzero.
- k² = 1/2 (p. 624, (2.16c)): a term (s−s\*)log(s−s\*) with the nonzero coefficient 3√2.
- k² = 1/3 (pp. 624–625): "the interior solution corresponds to a₁ = 0 … This solution, extended by the corresponding exterior solution, is analytic". Closed form: θ = √3(1−y²)/(3y²−1), β = 1 − (1+y²)/(6y²(1−y²)), (3/2)y(1−y²) = e^s, y in (1/√3, 1], cone at y = 1/√2. Metric −dτ² + τ^{2/3}(dx)², φ = −(1/√3) log τ. I checked that it solves the system [S].

2.5 **Exteriors** (α > 0). For k > 0 the critical points are (p. 626)
- P₁: α = 2/(1−k), θ = 1, a saddle point;
- P₀: α = 1, θ = −k, a stable node;
- P₋₁: α = 2/(1+k), θ = −1, a saddle point.

S₁⁺ and S₋₁⁺ are the branches of the stable curves of P₁ and P₋₁ that come from the past cone. R₂⁺ is a region with θ > 1, and R₇⁺ is a region with θ < −1. Both are attracting (p. 629).

**Theorem 3.1** (pp. 637–638), main sentences:
- k² < 1/3: "Every exterior solution to the right of S₁⁺ enters region R₂⁺ and reaches arbitrarily large positive values of α and θ. Every exterior solution between S₁⁺ and S₋₁⁺ enters region R₅ and runs into P₀. Every exterior solution to the left of S₋₁⁺ enters region R₇⁺ and reaches arbitrarily large positive values of α and negative values of θ. The curves S₁⁺ and S₋₁⁺ themselves represent exterior solutions running into P₁ and P₋₁".
- k² > 1/3: "Every exterior solution to the right of S₁⁺ enters region R₂⁺ … while every exterior solution to the left of S₁⁺ enters region R₇⁺ … The curve S₁⁺ itself represents an exterior solution running into P₁."
- k² = 1/3: S₋₁⁺ and the unstable branch U₁⁻ of P₁ "coincide with the straight line joining P₋₁ and P₁. The behaviour of the exterior solutions is as in the case k² > 1/3."

**Proposition 3.2** (p. 640): solutions in R₂⁺ and R₇⁺ blow up at a finite s∞, with θ√(s∞−s) → ±1/√2.

2.6 **Geometric meaning** (Section 4).
- R₂⁺ and R₇⁺ (pp. 643–644): 2m/r = 1 on the curve r = −e^{s∞}u. It "is an apparent horizon, the past boundary of a trapped region". The curve is reached before u = 0, with r > 0.
- P₀ (pp. 644–647): u = 0 is a regular future cone of O with e^{2λ} = 1+k², θ = −k, ζ = 1/k. A time-reversed copy of the interior is attached there. The result is "a space-time manifold containing an isolated naked singularity" (p. 647). This needs k² < 1/3.
- P₁ and P₋₁ (pp. 647–648): e^{2λ} → 2, so 2m/r → 1/2. r → 0 as u → 0 on every incoming ray outside the past cone: r ~ (−u)^{(1+k)/2} for P₁ and r ~ (−u)^{(1−k)/2} for P₋₁ (p. 643). u = 0 is a "future null singular boundary". Each of its points is one point and not a sphere (p. 653).

2.7 **Regularity** (p. 646). In double-null coordinates the conformal factor is C¹, r is C², and φ is C¹ away from O. The paper contains no Hölder class for φ, no statement that the naked examples are not smooth, and no discussion of smoothness across the past cone, except the word "analytic" at k² = 1/3.

2.8 **Asymptotically flat examples** (pp. 648–649). Cut the data on u = u₀ beyond some r₀ > r\*, "in a smooth, but otherwise arbitrary manner". The domain of dependence of the cut contains O. For k² < 1/3 and the P₀ exteriors this gives "an asymptotically flat space-time manifold containing an isolated naked singularity at O".

## 3. Dictionary

3.1 **Convention.** The same as ours: Ric = 2 dφ dφ. Evidence: (0.12b) gives m_r = ½r²(1−μ)φ_r², and the closed form at k² = 1/3 has φ = −(1/√3) log τ. The sign of k is also the same: φ = χ − k log(−u) against φ = φ̊ + ks with s = −log(−u).

| Paper | Ours |
|---|---|
| k, k² | k, K; κ = K/(1−K) = ratio of the eigenvalues at the cone |
| θ, ζ (p. 611, (0.8)) | θ = H, ζ; the same definitions |
| s = log(−r/u), t = −log(−u) | our s is his s − s\*; our t is his t + constant |
| β, α = 1/β | 1 − W = qρ, 1/(qρ), with q = 1 − K |
| e^{2λ} − 1 | a = μ/(1−μ) |
| cone: β = 0, θ = 1/k, ζ = −k, e^{2λ} = 1+k² (p. 644) | a = K, θ₀ = 1/k, ζ₀ = −k |
| P₁, P₋₁, P₀ | S₋, S₊, regular outgoing cone (1/q, −k/q) |
| α → ∞ with θ → ±∞ | ρ = 0, X ≠ 0 (marginally trapped sphere) |
| (4.10) ζ = −(θ+kα)/(α−1) | the ζ-equation ζ_s = −aζ − θ holds with it |

3.2 The change of variables transforms his system exactly into SS_EXTERIOR.md 2.1. His formulas also satisfy our equations for a and ζ [S, all differences 0].

3.3 Our line ℓ = 0 is the line α = 2(1+kθ)/q through P₁ and P₋₁. The paper uses two tangent lines, at P₁ and at P₋₁ (Lemmas 3.1 and 3.2, pp. 631 and 635). Both coincide with our line at k² = 1/3 only. So our barrier is a different and shorter proof of the same theorem.

## 4. SS_EXTERIOR.md

| Result | Verdict | Reason |
|---|---|---|
| 1.1 Classification for 1/3 < K < 1 (its item 1.3) | **KNOWN** | Theorem 3.1, p. 638; Proposition 3.2, p. 640; 2m/r = 1, p. 644; μ = 1/2 at P₁, (4.16), p. 647 |
| 1.2 Exceptional exterior not smooth (its item 1.4) | 1/3 ≤ K ≤ 1/2: **COROLLARY**. 1/2 < K < 1: **NOT IN THE PAPER** | 4.1 and 4.2 |
| 1.3 Exteriors that are not self-similar (its item 1.5) | **NOT IN THE PAPER** | Only cut data that equal the self-similar data up to r₀ occur (p. 648). For those the conclusion is immediate from the domain of dependence |
| 1.4 K = 1/3 trapped, closed form | **KNOWN**; the position 1.088662 is a **COROLLARY** | 4.3 |
| Sign rule at the trapped sphere (its item 1.8) | The two signs are KNOWN. The rule for n = 0 is a **COROLLARY** (4.1). n ≥ 1 is **NOT IN THE PAPER** | R₂⁺ has θ → +∞, R₇⁺ has θ → −∞ |
| System (3.2), Lemma 3.2 (all derivative signs) | **NOT IN THE PAPER** | Order 0 follows from Proposition 3.1 (4.4) |
| Final theorem (T1) | **PARTLY KNOWN** | 4.5 |

4.1 **Corollary for K < 1/2 [D].** Proposition 3.1 (p. 630) puts S₁⁺ in a region with dθ/ds < 0. The orbit starts at θ = 1/k, so θ < 1/k on it. The smooth exterior has a₁ = 0. By (2.13b), θ − 1/k = (1+k²)β/(k³(1−2k²)) + O(β²) > 0 near the cone. So S₁⁺ has a₁ ≠ 0. More exactly a₁ < 0, and θ has only the Hölder exponent κ < 1 at the cone. Orbits do not cross, so the smooth exterior is to the right of S₁⁺. Theorem 3.1 then gives θ → +∞ and an apparent horizon. ∎
- The argument uses only K < 1/2, so it also covers 0 < K < 1/3. Integration at K = 0.1, 0.3, 1/3, 0.4, 0.49 agrees [N].
- At K = 1/2 every exterior contains (s−s\*)log(s−s\*) with coefficient 3√2 (p. 624). So no exterior is smooth.

4.2 **Why this stops at K = 1/2 [D].** For K > 1/2 the factor 1 − 2k² is negative. Then the smooth exterior also starts with θ < 1/k, and the comparison gives nothing. All smooth interiors except K = 1/3 have K > 1/2. So our derivative-sign argument is necessary exactly in the range where it is new.

4.3 **K = 1/3 [D].** p. 625 gives e^s = (3/2)y(1−y²), the cone at y = 1/√2, and the end y = 1/√3, where θ → ∞. The ratio of the two values of e^s is 1.088662. This is our r\*/r_C.

4.4 **Order 0 of Lemma 3.2 [D, S].** With C, B, ρ, H of SS_EXTERIOR.md 3.1: C/B = −H′/H + k(H−1)/(qH), ′ = d/dL. Proposition 3.1 gives H′ < 0 and H > 1 on the exceptional orbit. So C > 0 at once. This can replace step 3.2.3 and does not use the integral formula for D.

4.5 **Final theorem, part by part.**
- Self-similar exteriors with K ≥ 1/3 have no regular future cone of O: KNOWN.
- "K ≥ 1 does not occur" (its item 5.1.1): KNOWN, Proposition 1.2, p. 617, and the remark on p. 619.
- "The interior is not smooth for K < 1/3": NOT IN THE PAPER.
- "The smooth exterior is trapped": COROLLARY for K < 1/2, new for K > 1/2.
- Exteriors that are not self-similar: new.
- The theorem as one statement: not in the paper. Smoothness at the cone is not a topic of the paper.
- Consequence [D]: every regular naked exterior of the family is to the left of S₁⁺, so it has a₁ < 0. So every self-similar naked exterior is rough at the past cone, without use of the interior.

## 5. The other results

| Result | Verdict |
|---|---|
| COUNTING 1.7: K = 1/3 has a smooth interior | **KNOWN** (p. 624) |
| COUNTING 1.7: K = 1/3 is the only one with K ≤ 1/2; one in each interval κ in (n, n+1) | **NOT IN THE PAPER**. The coefficient a₂ of the interior is defined (p. 623), and its zeros are not discussed |
| COUNTING 2.6: interior exists for 0 < K < 1 and is unique | **KNOWN** (Propositions 1.1–1.3) |
| COUNTING 1.1–1.6, 1.8; AMPLITUDE_CONE 1.3–1.6: perturbations, counts, energy identity, rate in (1, 2) | **NOT IN THE PAPER**. It contains no perturbation theory |
| SMOOTH_CASE 1.1: homogeneous solution, smooth interior | **KNOWN** (pp. 624–625). "Inside a black hole": 2m/r = 1 is reached (Theorem 3.1 and p. 644). The values μ = 1/4 and a = 1/3 on the cone follow from e^{2λ} = 1+k² |
| SMOOTH_CASE 1.2: linear stability, rates 1, 0, −4/3 | **NOT IN THE PAPER** |
| SMOOTH_CASE 1.7: smooth interiors need K ≥ 1/3 | **NOT IN THE PAPER** |
| REVIEW_SMOOTH_CASE 8.2, 8.3: no regular outgoing cone for K ≥ 1/3; exceptional orbit | **KNOWN**. The convergence to S₋, marked numerical in our 8.3, is proved here |
| SMOOTH_NAKED 1.3: constant data, 0 < K < 1/2, smooth exterior not naked | **COROLLARY** (4.1), with a trapped sphere |
| SMOOTH_NAKED 3.5.2: window bounded by the stable curves of two saddle points | **KNOWN** (Theorem 3.1). Our widths are not in the paper |
| SMOOTH_NAKED Theorems 1 and 2; REVIEW_SMOOTH_NAKED 2.4: periodic cone data, ⟨a⟩ < 1/2 | **NOT IN THE PAPER** beyond constant data |
| REVIEW_SMOOTH_NAKED 6.4: logarithm at A₀ = n/(n+1) | For constant data the form is **KNOWN** (p. 624). A nonzero coefficient is KNOWN at k² = 1/2 only |
| k-family: exponent 1+κ of φ | **KNOWN**: θ has the exponent κ (p. 623), so φ has 1+κ. The value θ = 1/k gives the coefficient −λ₀/k |
| k-family: c ≠ 0 and c > 0 for K < 1/3 | **NOT IN THE PAPER**. c = 0 at K = 1/3 is KNOWN. In his notation the interior has a₁ proportional to −c with a positive factor [D] |
| THEOREM.md Lemma L4, part (i): the resonance 1 = nκ gives no logarithm | **KNOWN** (p. 622, (2.11a)), with the same reason: the special form of the nonlinear part |
| k-family: growing mode | **NOT IN THE PAPER** |

5.1 **Instability.** The paper has one announcement and no proof (Section 6.3).

5.2 **PRIOR_WORK_2.md.** The report of Zhang–An ("naked singularities only exist when κ² < 1/3") is a correct summary for the self-similar family. The report of Singh ("the whole set of possible extensions") is correct. Items 2, 3, and 5 can now be closed for this paper as in the table.

5.3 **Regularity of the naked examples [D].** The interior is Hölder at the cone with exponent κ because c ≠ 0 (our result). The exterior has the same exponent because a₁ < 0 (4.5). The paper contains the expansion and does not draw this conclusion.

## 6. Unused facts and remarks

6.1 **Facts that can help us.**
- 6.1.1 **Pointwise mass bound in the interior** (p. 617, first display in the proof of Proposition 1.2): e^{2λ} − 1 < k²/(1−β) with β < 0. In our notation **aW < K, so a < K and μ < K/(1+K) in the whole interior, for every 0 < K < 1**. The supremum of μ is the value on the cone. SECOND_READ.md 4.1 has only a ≤ 1/K. A grep of `feedback/` and `k_selfsimilar/` found no use of the stronger bound. Checked at seven values of K [N].
- 6.1.2 **Positivity of a in one line** (p. 616): e^{2λ(s)} = e^s g(s)/∫e^{s′}g(s′)ds′ with g = exp∫θ², from the equation 2λ_s = θ² − (e^{2λ}−1). g is nondecreasing, so e^{2λ} ≥ 1. This replaces the argument for g > 0 in SECOND_READ.md 4.1. The equation holds on every outgoing cone, not only for self-similar solutions.
- 6.1.3 **Monotonicity on the exceptional exterior** (Proposition 3.1, p. 630): α and θ both decrease along the whole orbit, θ from 1/k to 1. It gives 4.4, and with (2.13b) the short proof 4.1.
- 6.1.4 **Exchange symmetry of the two cones** (pp. 644–645): the values on the future cone equal those on the past cone with the two null directions exchanged. So a time-reversed interior can be attached, and the solution is regular except at O. For periodic solutions this suggests a test: when do the future-cone data admit a regular interior to the future of O? The paper does not treat this.
- 6.1.5 **Explicit bound for the cone**: r_C/(u\*−u) = e^{s\*} < 1/(2(1−K)) (p. 617), with u the proper time at the center.
- 6.1.6 **Behavior at the apparent horizon** (p. 640): θ²(s∞−s) → 1/2, and α/θ is monotone in R₂⁺ (p. 641). It can serve as a numerical test near trapped spheres.
- 6.1.7 **Null geodesics that are not radial** (pp. 649–653): the scaling field is conformal Killing, which gives a conserved quantity. In the saddle-point solutions these geodesics approach logarithmic spirals.

6.2 **Monotone quantities.** The paper has no monotone functional for general solutions. The method is planar: signs of dα/ds and dθ/ds in seven regions, and tangent lines as barriers.

6.3 **Remarks on future work.** I found two, and no named conjecture or list of open questions.
- p. 608: "In a subsequent paper we shall investigate the stability of all singularities of this type. We shall show that in the space of initial conditions the subset of initial conditions leading to the formation of naked singularities has, in a certain sense, codimension at least 1; consequently the occurrence of naked singularities is an unstable phenomenon in the context of the spherical self-gravitating scalar field model."
- p. 648: "No uniqueness can be claimed for the extension of the solution to the interior of the causal future of O; the extension which we have constructed is the only one which preserves self-similarity but there may exist other, non-self-similar extensions."

6.4 **Misprints that matter if a formula is copied [D, S where computed].**
- p. 623: "s → s\* as t → ∞" must be t → −∞. In the error term of (2.13b), abs(s) must be abs(s−s\*).
- p. 627, (3.13): x₂ = θ − 1 must be θ + k.
- p. 640, Case 2: the vertical line "through P₁" must be through P₋₁.
- p. 643: α → 2/(2∓k) must be 2/(1∓k). The results (4.6a) and (4.6b) are correct.
- p. 648: for solutions that tend to P₁, φ + log r has a finite limit, because ζ → −1. For P₋₁ it is φ − log r. The paper has the two signs exchanged.
- None of them changes a theorem.

## 7. Proposed changes in our files (not made)

- 7.1 SS_EXTERIOR.md: cite Theorem 3.1 for item 1.3 and keep Section 2 as a shorter proof. Cite Proposition 1.2 for K ≥ 1. State the new part as: smoothness for K > 1/2, all derivative signs, the sign rule for n ≥ 1, and exteriors that are not self-similar.
- 7.2 REVIEW_SMOOTH_CASE.md 8.2 and 8.3, SMOOTH_NAKED.md 1.3 and 3.5.2: add the citation.
- 7.3 THEOREM.md B1 and NOTES.md: credit c ≠ 0 to our REVIEW_K.md, not to this paper.
- 7.4 "Not in the paper" does not mean new. Later papers must still be searched.

## 8. Reading quality and limits

- 8.1 All pages and all displayed formulas were legible. The small labels in Figures 1 to 6 are partly blurred. I used the text for the regions and curves.
- 8.2 I checked the change of variables, the three critical points, their linear parts, the signs of p₁ and p₋₁ (at seven values of k), and the closed form. I did not check every step of Lemmas 3.1 and 3.2, the coefficients in (2.10) to (2.16), or the geodesic computation on pp. 650–652.
- 8.3 My arguments 4.1 and 4.4 have no second reader.
- 8.4 From our files I read SS_EXTERIOR, COUNTING, AMPLITUDE_CONE, REVIEW_AMPLITUDE, SMOOTH_CASE, SMOOTH_NAKED, REVIEW_SMOOTH_NAKED, and SECOND_READ in full. I read THEOREM.md Sections 1 to 8 (not the rest), and PRIOR_WORK_2.md items 2 to 4 and the start of item 5.
