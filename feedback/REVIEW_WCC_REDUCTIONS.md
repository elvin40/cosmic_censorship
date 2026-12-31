# Referee report on FULL_WCC_REDUCTION.md (A) and LOCAL_DENSITY.md (B) (2026-12-30)

One referee (AI). Sources read: both reports in full; astra/REPORT_8.md, ROUND8_BRANCH.md, ROUND8_SETUP.md; C99Q pp. A23–A28; Shlapentokh-Rothman, C. R. Mécanique, doi 10.5802/crmeca.284, pp. 382–384 (Definition 1.2). Script: `review_wcc_reductions/dust_continuum.py`, `.log`.
The definitions of X, (X1)–(X3), ℓ_B, Λ_R, Λ, u*, W(u₁), 𝓘 are those of A.

## 0. Summary

| no. | item | verdict |
|---|---|---|
| 0.1 | A, Lemma 2.1 (openness) | holds after a stated repair (2.2). The property is proved, not assumed. No stability near null infinity is needed |
| 0.2 | A, Theorem A | holds after small repairs (2.3, 2.4), **for Christodoulou's 1999 formulation only** |
| 0.3 | A, Theorem A read as a statement on Shlapentokh-Rothman's Definition 1.2 | not proved. The abstract analog is false (Section 1) |
| 0.4 | A, Corollary 2.2 | holds as written. The gain δ is measured from Λ(x), not from u*(x) |
| 0.5 | A, example X_R | holds after a repair (2.4): fix a finite-dimensional family of Kerr slices |
| 0.6 | A, Lemma 3.1, Proposition 3.2, Corollary 3.3 | hold after a repair of notation (3.1). The causal argument is correct without predictability |
| 0.7 | A, dust example 3.4 | the existence of the crossing holds, also for one smooth profile (checked here). The claim "the development has Christodoulou's property" has a gap for past sets that are not spherically symmetric (3.3) |
| 0.8 | A, Lemma 4.1 | holds as written |
| 0.9 | A, Lemma 4.2 | (i), (ii) hold. (iii) fails as written at "strictly smaller than P"; it needs a causality hypothesis on the extension (4.2) |
| 0.10 | A, Theorem B | holds as written, as an implication from S1 and S\*. S2 and S3 are not used |
| 0.11 | A, 8.1 | holds after a repair (5.2) |
| 0.12 | A, 8.2–8.4 | not checked |
| 0.13 | B, Theorem 1 (i) | holds, by Proposition 3.2 of A |
| 0.14 | B, Theorem 1 (ii), Corollary 1.1 | the proof fails at step 1, "or one moves c a little". Holds after a stated added hypothesis (6.1) |
| 0.15 | B, Proposition 1.2 | holds as a conditional statement. Table row 0.2 must say CONDITIONAL |
| 0.16 | B, Proposition 2.1 | not proved at C³×C². Holds after the repair C⁴×C³, j ≥ 4 (6.2) |
| 0.17 | B, Theorem 2, Corollary 3.1 | hold as written |
| 0.18 | B, Theorem 3, Corollaries 3.2, 3.3 | hold as written for every Hilbert class with (X1), (X2). The use for vacuum data of high Sobolev order is conditional (6.4) |
| 0.19 | B, Propositions 3.4, 3.5 | hold as written |
| 0.20 | B, Proposition 1.3, Section 2.2 | not checked (sketch and heuristic by their own label) |

**Main answer.** There is no contradiction between A and the independent group. They use different published definitions. Both statements are correct for their own definition. Neither statement can be transferred to the other definition without an additional theorem on single solutions, which I state in 1.5.

---

## 1. Density versus genericity: the exact resolution

### 1.1 The two definitions

**Christodoulou (C99Q p. A26, verbatim):** "for any positive real number A we can find a domain B on H, containing B₀, such that the boundary C⁻ of the domain of dependence of B … has the property that each of its null geodesic generators has an affine length, measured from C⁻∩C₀⁺, of at least A."
Quantifiers: for all A **there is one** B such that for all generators, length ≥ A.

**Shlapentokh-Rothman (Definition 1.2):** on one outgoing cone C with a transversal null field L̲, "for every p ∈ C, lim_{s→∞} A(p(s)) = ∞", with A the maximal affine length.
Quantifiers: for all generators ω of C, for all T, there is S such that **for all** s ≥ S, A(s,ω) > T.

Report A uses the first (Λ = ∞ implies it). The independent group uses the second. Other differences: in the first the length ends when a generator leaves the boundary of the domain of dependence (focal or crossing point); in the second the whole affine lifetime counts.

### 1.2 Which sets are countable intersections of open sets

Input for both: a lifetime condition on a compact regular piece of the solution is open in the data. So {x : ℓ_B(x) > A} is open, and {(x,s,ω) : A_x(s,ω) > T} is open.

Let S² be the set of directions. Consider four versions for a lower semicontinuous A.

| no. | "good" means | good set | density of good data implies generic? |
|---|---|---|---|
| 1.2.1 | for all n there is B ⊃ B₀ with ℓ_B > n (Christodoulou), or with B ⊃ B_n (report A) | ∩_n ∪_B open = G_δ | **yes** |
| 1.2.2 | for all n there is s ≥ n with inf_ω A(s,ω) > n | G_δ | **yes** |
| 1.2.3 | for every ω: limsup_{s→∞} A(s,ω) = ∞ | G_δ | **yes** |
| 1.2.4 | for every ω: lim_{s→∞} A(s,ω) = ∞ (Shlapentokh-Rothman) | complement of an analytic set; in general not G_δ | **no** (abstract counterexample) |

*Proof for 1.2.3.* V_n = {(x,ω) : there is s ≥ n with A_x(s,ω) > n} is a projection of an open set, so it is open. S² is compact. So U_n = {x : {x}×S² ⊂ V_n} is open. The good set is ∩_nU_n. ∎
*For 1.2.2:* inf over the compact S² of a lower semicontinuous function is lower semicontinuous. *For 1.2.4:* the bad set is the union over T of the projections of the closed sets {(x,ω,(s_i)) : s_i ≥ i, A_x(s_i,ω) ≤ T for all i} along a complete separable space.

**So the family of directions is not the cause of the difference.** Compactness of S² removes it. The cause is the quantifier on the launch radius: "one arbitrarily late sphere is good" against "all late spheres are good".

### 1.3 The example of ROUND8_BRANCH 79.2 is correct, and it does not concern report A

I checked the example. The bad set of tests is closed, since the bands are closed, locally finite in O_n, and the integers b_{nk} are distinct. So A is lower semicontinuous. A rational datum meets finitely many tests and an irrational datum meets infinitely many. So version 1.2.4 is true exactly for the rational data: dense and meagre. A does not depend on the direction in this example. This confirms that the directions play no role.
In the *same* example A = ∞ for every datum at each s that is not one of the integers b_{nk}. So versions 1.2.2 and 1.2.3 hold for **every** datum. The example is therefore not a counterexample to Theorem A of report A.

### 1.4 Correct statements

- **Correct:** "In Christodoulou's 1999 formulation, generic completeness is equivalent to density of complete data." (Report A, after the repairs of Section 2.)
- **Correct:** "In Shlapentokh-Rothman's Definition 1.2, density does not imply genericity by semicontinuity alone." (REPORT_8 8.1.2.) The sentence must keep its restriction to this definition. The example is abstract. It does not show that the implication is false for vacuum.
- **Not correct:** report A 0.1 and its "Plain meaning", if "complete null infinity" is read as Definition 1.2 of Shlapentokh-Rothman. The report cites his survey but does not state that the definitions differ in this point.
- **What density gives in his definition:** if good data in the sense 1.2.4 are dense, then 1.2.3 holds on a residual set, since 1.2.4 implies 1.2.3. So generically each direction has a *sequence* of launch radii with lifetimes → ∞.

### 1.5 The missing link between the formulations

**(P)** *For the datum x: for each ω, limsup_{s→∞}A_x(s,ω) = ∞ implies lim_{s→∞}A_x(s,ω) = ∞.*

**Proposition.** Assume the early cones are given continuously, as in ROUND8_SETUP 77.2. Completeness in the sense 1.2.4 is generic if and only if (a) data with 1.2.3 are dense, and (b) (P) holds on a residual set.
*Proof.* 1.2.4 is the intersection of 1.2.3 and (P). If it is residual, both are residual. Conversely (a) and 1.2.2–1.2.3 give residual 1.2.3; intersect with (b). ∎

(P) is a property of single solutions: a short incoming ray at one late sphere must force short rays at all later spheres. Reason to expect it (heuristic): a *visible* loss at one sphere lies in the past of all later incoming cones, so it also ends them at about the same retarded time. A proof must compare affine lengths of different incoming cones. ROUND8_ACTION proves a comparison of this type under a logarithmic moment hypothesis, and REPORT_8 8.3 then also obtains a criterion with one late sphere on a dense set. So the independent group already uses the mechanism of Theorem A where a comparison is available. Without (P), the tree condition W1 is the correct exact reduction for their definition. I read the proof of W1 in 79.1 and found no error; I did not make a full review of it.

**No implication is proved between 1.2.4 and Christodoulou's condition in either direction.** 1.2.4 is pointwise in ω, so the infimum over ω can stay bounded along directions that move with s. Christodoulou's condition concerns one sequence of domains, and it counts only up to the first focal or crossing point.

**Implication:** the group can use the density theorem if it fixes Christodoulou's definition. This is a legitimate choice, since it is the published formulation of the conjecture. **Verdict: good.** Each result must name the definition.

---

## 2. Theorem A

### 2.1 Is "complete up to retarded time u" open? What is needed near infinity
Report A does not claim that {u* > u} is open. That would need stability of the whole region up to null infinity, which is not available for large data. Theorem A uses only {Λ_R > A} = ∪_{B⊃B_R}{ℓ_B > A}. For *one* B the part of C_B⁻ of length A after C₀⁺ is compact, and its causal past in J⁺(H) is compact. So ordinary Cauchy stability is sufficient. This is the reason why the theorem is short, and it is correct. It depends completely on "there is one B" (Section 1).

### 2.2 Lemma 2.1: a step to complete
The proof infers "no crossing" for nearby data from openness of injectivity on ∂B×[0,A′]. This does not exclude that γ_z(s), s ≤ A″, meets another generator γ_{z′}(s′) with s′ > A′, since affine parameters of different generators are not comparable.
*Repair.* Suppose x_k → x₀, and γ_{z_k}^k leaves C_B⁻ at s_k ≤ A″. The endpoint q_k is a focal point or lies on a second null normal from ∂B. The points q_k converge to q = γ_z(s), s ≤ A″ < A′. The second normals lie in J⁻(q_k)∩J⁺(H), which stays in a compact set, so their affine lengths are bounded and a subsequence converges to a null normal through q. If the limit is different from γ_z, q is a crossing point of x₀. If it is the same, the normal exponential map is not locally injective at q, so q is focal. Both contradict ℓ_B(x₀) > A′. ∎
The diffeomorphism in (X2) must be close to the identity on H. This is standard and should be written.

### 2.3 Proof of Theorem A
- (iv)⇒(iii): the remark "restrict F to large R′" does not repair the proof as F is defined. Direct repair: arctan Λ_{R′} is lower semicontinuous for every integer R′, with value π/2 allowed. All these functions have a common residual set of continuity. So the chosen x lies in F as defined.
- The other steps hold. Baire's property is used correctly. (X3) has only the function of making C₀⁺ meaningful with one B₀ near each datum.

### 2.4 The data space
- **B₀ cannot be fixed on all of X_R.** In X_R the Kerr mass is free. If it is large compared with R, the outgoing cone of B_R lies inside a black hole. *Repair:* use a local B₀(x₀) that serves a neighborhood of x₀. Density and residuality are local properties, so the theorem survives. One must add that Λ = ∞ does not depend on the choice of B₀; it holds if the affine distance between two such early cones along late C_B⁻ is bounded, which is clear in the exact Kerr region.
- **X_R is not obviously completely metrizable as described.** "Agrees with a slice of *some* Kerr metric" is not a closed condition without a choice of slices and a topology at infinity (boost parameters can diverge). *Repair:* fix a finite-dimensional parameter manifold 𝒫 of Kerr slices. Let X_R be the closed subset of 𝒫×C^∞(B̄_R) given by the constraints and by smooth matching, with positivity of g as an open condition. This is completely metrizable.
- Residual in X_R does not imply residual in a larger class. Corvino–Schoen gives density of such data only. The union over R has no Baire property that follows from the parts.
- For the all-orders weighted space of ROUND8_SETUP 77.0 the Baire property is proved there. With (X2) and a local B₀, Theorem A holds for it too.

### 2.5 Corollary 2.2
Correct. Note for users: the perturbed datum must reach Λ(x)+δ. Only Λ ≥ u* is proved. So "survives a time δ longer than the first singularity at u*(x)" is not sufficient unless Λ(x) = u*(x) is shown for that x. S4 is stated correctly with Λ(x).

---

## 3. Trapped surfaces

### 3.1 Lemma 3.1 and Proposition 3.2
I checked each step.
- *Lemma 3.1.* Entry into W(u₁) only through T: correct, from the signs of du, dv and the list of boundary parts. Compactness of J⁻(T)∩J⁺(H): correct. Energy bound: correct, since u has bounded variation and r ≥ cv. (R3) is consistent with the Bondi orders, also for the terms ∂_u m du² and ∂_ug_{uA}du dx^A, which I estimated.
- *Proposition 3.2, step 1.* The generator of T_c stays in the compact set {v ≤ c}∩W and must end on H. J⁺(Ω)∩H ⊂ Ω since H is acausal and Ω ⊂ J⁺(H). Correct.
- *Step 2.* A generator of ∂J⁺(Ω) starts on the edge S, orthogonal, on the outgoing side, and has no focal point before q_c. Correct. Ω compact in a Cauchy hypersurface is used here.
- *Steps 3, 4.* If the limit geodesic had length > lim inf of the parameters, the points q_c would converge in M; W(u₁) is closed in M, so v would be finite there. Correct. The limit geodesic stays in W∪(J⁻(T)∩J⁺(H)), and Lemma 3.1 applies to it. Correct.

No predictability is assumed, and nothing after u₁ is used. **The proposition holds.** Its real hypothesis is (R1)–(R4) for a segment, that is, regular null infinity up to u₁ with a uniform chart.

*Repairs of notation.* The functions u, v and the set W(u₁) are not unique, and different u₁ can have unrelated charts. Define 𝓘(x) as the union of I⁻(W) over **all** regular segments W. The proof treats one segment at a time, so nothing changes. State that W(u₁) is closed in M.

### 3.2 Scope
The hypothesis is an outer trapped surface that bounds a compact region of a Cauchy hypersurface. Immersed surfaces, or surfaces that lie in no such hypersurface, are not covered. Report A 10.8 mentions only the bounding condition.

### 3.3 The dust example
- *Existence with a smooth profile.* Report A used two test layers and says so (10.6). In a continuum the first crossing is earlier and at another label. I integrated one Lemaître–Tolman–Bondi solution with a smooth monotone density (homogeneous core, positive thin halo) and a smooth velocity. Result: core trapped at t ≈ 34; first crossing at t ≈ 3007, areal radius 1197, 2m/R = 0.0020; no crossing at inner labels before trapping. The past of the crossing contains the ball of radius ≥ 1700 of H, by an elementary travel-time estimate. So the crossing is visible, and the smooth maximal development has incomplete null infinity. This is a numerical check of ordinary differential equations with large margins, not an interval proof. The numbers 5039 and 987 of the report should be replaced.
- *Gap.* "All TIPs that end at the inner singularity have trapped spheres near them" is not proved. For past sets of the central point and of points of the homogeneous core it is true: with conformal time η and singularity at η = 2π, the past set of the point at angle χ_p contains the concentric trapped spheres with χ_p < χ < 2π−χ_p−η and η > 2π−2χ. For a point of r = 0 in the vacuum region shortly after the surface has collapsed, the concentric trapped spheres need not lie in the domain of dependence, because the past set does not reach the opposite side early enough. One needs non-concentric trapped surfaces there, or an argument that is not given.
- *Repair.* State the example for spherically symmetric past sets (points of the boundary of the quotient), which is the setting in which C99 proves the property. Then it holds with the homogeneous core.
- *"Stable under small changes".* The crossing is stable. The statement for the core needs one more line: a small smooth change of the core density can make the central singular point locally naked (Christodoulou 1984). The property then still holds, since the past set of this point contains a trapped sphere of a fixed size, by continuity from the homogeneous core. This applies to the core points; near the surface the previous gap remains.
- *Conclusion of A on C99Q.* The logical gap in the implication is real: a trapped surface in the domain of dependence of D ⊃ K need not enclose any point of P. This observation does not depend on the example. The added clause Ω∩P ≠ ∅ is sufficient by Proposition 3.2.

---

## 4. Minimal past sets

### 4.1 Lemma 4.1
Holds. The measure argument, the reduction to a decreasing sequence, and the limit curve argument are correct. Compact trace is used to keep the starting points in a compact set.

### 4.2 Lemma 4.2 (iii)
The proof says that for q ≠ p on the past generator of the horizon, I⁻(q)∩M is strictly smaller than I⁻(p)∩M. This is false without a causality condition on M̂. In the Misner and Taub–NUT extensions the horizon has closed null generators, and all points of one closed generator have the same chronological past in M. In flat Misner space times a flat 2-torus this past is {|y−y₀| < 2√t} for all values of the periodic coordinate, a minimal TIP that is the past of regular points of the extension. These examples have compact Cauchy surfaces, so they do not refute the lemma for asymptotically flat H with compact trace. They refute the step.
*Repair.* Assume that M̂ is strongly causal near p (or that distinct points of the horizon have distinct chronological pasts). Otherwise a theorem of Hawking's type against compactly generated horizons is needed.
Theorem B does not use (iii). Section 6.1 of A uses it: "extends is a contradiction" must carry this hypothesis.

---

## 5. Theorem B and Section 8

### 5.1 Theorem B
The deduction is correct: S1 for x and x′_k, S\*, Proposition 3.2, and Corollary 2.2. S2 and S3 occur only as a route to S4. Report A says this in 10.5; the title "four statements" and row 0.5 should say that the exact list is S1 and S\*. "Given S1, S\* is equivalent to generic censorship" is correct, and it means that S\* carries the full difficulty.
Theorem B inherits the restriction of Section 1: the conclusion is completeness in Christodoulou's formulation. Since u*(x′_k) controls a full regular segment, this route also gives information on all late cones up to Λ(x)+δ, but at the limit only Λ is controlled.

### 5.2 Section 8.1
T_c = {v = c, u < u*} is not defined if V(u₁) → ∞ as u₁ → u*. *Repair:* put T_c := C_B⁻∩𝓘(x). 𝓘 is a past set, and the proof (limit generator, I⁻(γ_ϑ) ⊂ 𝓘, trace in the closure of B) then works without change.
Lemma Z and (8.4) are declared unproved in the report. I did not check them.

---

## 6. Report B

### 6.1 Theorem 1
Steps 2, 3, 4 are correct. In particular the comparison has the correct side: 𝒩 lies in u ≥ u(q), so it is inside, and its expansion is at least that of the cone.
**Failure in step 1:** "q ∉ Ω for c large, or one moves c a little". In part (ii) c is fixed before the neighborhood, and Ω′ is arbitrary. If Ω′ crosses T_c in a set where u has its minimum at q ∈ Ω′, the point q is not on a generator from S, and no small change of c helps. The region beyond T_c at u > u₀ is not controlled by (X2). So a large enclosure whose boundary lies beyond T_c is not excluded.
*Repair:* add the hypothesis Ω∩T_c∩{u ≤ u₁} = ∅ (for example Ω ⊂ D⁺(B) for the B of T_c). Corollary 1.1 then concerns enclosures Ω_k that stay inside a fixed T_c. This is sufficient for the use against S3, where the enclosures are near the end of P. Row 0.1 needs the same restriction.
Part (i) follows at once from Proposition 3.2 of A, since J⁻(T_c∩{u < u₁}) ⊂ 𝓘(x).

### 6.2 Proposition 2.1
The proof uses that the development of data close in C³×C² is C²-close to Minkowski space. The standard theory with L²-type norms gives H³×H² here, hence a metric in C^{1,1/2}, not C². For quasilinear wave equations in 3+1 dimensions one derivative is lost in pointwise norms. *Repair:* use C⁴×C³ (so H⁴×H³ on balls), and j ≥ 4 in (2.2). Then the proof holds: Ω is separated from T = {t+r = 0.9}, the minimum has r ≥ 0.2, and the scaling and the integration from the boundary are correct. The conclusion of Section 2 of B does not change.

### 6.3 Theorem 2 and Corollary 3.1
Ekeland's principle is applied to Λ_R itself, with excess n and distance parameter ρ/2. This gives slope 2n/ρ. On the bad open set 0 ≤ Λ_R ≤ n, so the hypotheses hold. The sign is correct: the principle limits the *decrease* of Λ_R near y, that is, an *earlier* loss. Density of the points y follows by a free choice of x₀ and small ρ. The version with −Λ_R^* is also correct: Λ_R^* is upper semicontinuous and ≤ n on 𝒪.
One detail: d must be a complete metric of X as a space of data (with positivity of g), not only of the surrounding linear space.

### 6.4 Theorem 3 and Corollaries 3.2, 3.3
- *Principle.* The statement used is: a proper lower semicontinuous function on a Hilbert space has a nonempty proximal subdifferential on a dense subset of its domain. This is the standard density theorem (Borwein–Preiss 1987; Clarke and others). I quote it from knowledge and did not open the source. Boundedness of the loss time is not needed here; finiteness on 𝒪 and lower semicontinuity are sufficient.
- *Sign.* The proximal inequality is a quadratic **lower** support. This is (3.3). It excludes that opposite perturbations lose null infinity earlier on average by more than Cε². (3.6) is its exact negation along one curve. Correct.
- *Charts.* The form of (3.3) is preserved under C² changes of chart. The curve must be C² in X; then ψ(γ(ε))+ψ(γ(−ε)) = O(ε²). Correct. The constant C′ depends on y and on the curve, which is permitted since (3.6) tends to −∞.
- *Differentiability of Λ_R* is not assumed anywhere. Correct.
- *What remains conditional.* The abstract theorem is proved. For vacuum data one needs a Hilbert manifold of high Sobolev order with (X2). Bartnik's theorem is at order H²×H¹, below the regularity of (X2) as used here. Report B says that the higher-order statement is an assumption. So the table entry 0.5 should read "PROVED in the abstract Hilbert class; CONDITIONAL on the higher-order manifold structure for vacuum". The same holds for "Strongest theorem" in Section 5.
- *(3.6) is needed at every point of a nonempty open part of each bad open set.* The task text "at every bad datum" is stronger and also sufficient. By Proposition 3.4, "at each bad continuity point" is not sufficient.
- The result concerns Λ, so it is again Christodoulou's formulation. For Definition 1.2 of Shlapentokh-Rothman, it gives nothing without (P) of 1.5.

### 6.5 Propositions 3.4 and 3.5, scaling
- 3.4: correct. E_j is closed and nowhere dense, −1_{E_j} is lower semicontinuous, Λ is discontinuous exactly on ∪E_j, and the quotient condition passes to points outside ∪E_j by continuity of f. Lower bound 2−1 = 1 > 0. The script tests only one ingredient and is not needed.
- 3.5: correct arithmetic under the assumed law.
- 3.5 of Section 3 (scaling): the statement on Λ is correct if Λ does not depend on B₀. "F is invariant under scaling" is not exact, since F is defined with integer R′; it is not used.

### 6.6 Value of the reduction
(E) is true without content if censorship is true, as B says in 7.6. The table in Section 4 shows that the theorem is consistent with stable naked examples: (3.6) must then fail for them. So the reduction contains no information that is special to vacuum. This is stated correctly in B.

---

## 7. Required changes, in order of importance

1. A 0.1, 1.2, Theorem A, Theorem B, "Plain meaning", and B Theorem 3: name the formulation (Christodoulou 1999, one sufficiently long incoming cone for each length). Add that the result is not proved for Shlapentokh-Rothman's Definition 1.2, and add (P).
2. A Lemma 2.1: insert the limit argument of 2.2. A 2.4: local B₀ and the parameter manifold for X_R. A (iv)⇒(iii): use arctan Λ_{R′}.
3. B Theorem 1 (ii) and Corollary 1.1: add Ω∩T_c∩{u ≤ u₁} = ∅.
4. A Lemma 4.2 (iii): add the causality hypothesis on M̂.
5. A 3.4: use the smooth profile, and restrict the example to spherically symmetric past sets.
6. B Proposition 2.1: C⁴×C³ and j ≥ 4.
7. B 0.5 and Section 5: mark the vacuum Hilbert class as conditional.

## 8. Limits of this review
Not checked: Lemma Z and (8.4); Proposition 1.3 and Section 2.2 of B; the statements quoted from NOSYM_INSTABILITY.md and EPS_REGULARITY.md; the published papers cited in Section 6 of A; the literature searches. The proof of the tree condition W1 was read, not refereed. The heuristic reason for (P) in 1.5 is not a proof.

**Implication:** the genericity step and the hiding step are sound bases for further work in Christodoulou's formulation. The choice of definition decides whether density is sufficient.
**Verdict: good**, with seven repairs. None of them changes the logic of Theorem A, Proposition 3.2, Theorem B, or Theorem 3 in the correct formulation.
