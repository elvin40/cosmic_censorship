# Referee report on WCC_NEAR.md (2026-12-30)

One referee, one session. The reviewed file was not changed. The referee is the same kind of author as the writer. Agreement between us is weaker evidence than agreement with a human specialist.

"The report" = WCC_NEAR.md. "PROVED" below means: follows from the cited theorems by an argument that I checked. I read the statements of the cited theorems in their TeX sources, and proofs only where stated.

## 0. Verdicts

| no. | item | verdict |
|---|---|---|
| 1 | Theorem 1, new parts | **CORRECT WITH REPAIR.** First failing line: Lemma 1.3, step 4, "treated as in step 1". Part (iv) also needs its smallness condition inside the statement |
| 2 | Theorem 2 as literally stated (data on Kilgore's slice) | **CORRECT**, with two short additions |
| 2′ | Summary line 0.2 ("every smooth spherical datum that disperses") and Corollary 2.2 | **CORRECT WITH REPAIR.** The slice of Kilgore is not the usual asymptotically static slice, and "disperses" must be replaced by the condition of Lemma 2.1 |
| 3 | Theorem 3 with Lemma 3.1 | **CORRECT**, given the cited theorems. Lemma 3.1 is an extension of the published statement. It is correct, and Theorem 3 does not need it |
| 4 | Theorem 4(a) | **CORRECT** as an implication. (S) needs four precisions |
| 5 | Theorem 4(b) | **GAP.** (F) is stated in norms that are too weak to supply the hypothesis of (S-layer) |

- 0.1 **Most serious gap:** the junction of (F) and (S-layer) in Theorem 4(b) (Section 4.3). It affects only a conditional and outlined statement. Among the statements that are labeled PROVED, the most serious defect is Lemma 1.3, step 4. It has a short repair (Section 1.3).
- 0.2 Theorems 2 and 3 are true theorems today, if the cited papers are correct. Neither is weak cosmic censorship for an open set of data **with collapse**.

---

# 1. Theorem 1 (new parts only)

## 1.1 The base datum, Lemma 1.1: CORRECT
- Equations (1.1) to (1.3) agree with the constraint equations. The symbolic check in `check.py` compares them with the Einstein tensor computed from the metric.
- With φ′, π, and k_T free, k_s follows from (1.2), because r′ ≠ 0. The extension is smooth at s₁, since the background satisfies the same equations.
- After the cut-off of φ′ and π, m is constant, and r′² = 1−2m/r+r²k_T² ≥ 1−2m/r. So r increases for all s. When k_T = 0, also k_s = 0. The end is exactly the static slice.

## 1.2 The chart, Lemma 1.2: CORRECT
- Target weight δ−2 on ℝ³ gives dual weight −1−δ, which lies in (−½,0). So dual elements tend to zero. The static lapse is excluded, and all other Killing fields also.
- The integration from infinity is correct: if A = sup(abs(λ)+r·abs(∇λ)), then abs(∇λ) ≤ CA/r² and abs(λ) ≤ CA/r.
- The mass is free, because r^{−1} is in the space for δ > −1.

## 1.3 The transversal direction, Lemma 1.3: first failing line
**Step 4:** "By uniqueness Dℛ(x₀)W is V, up to a residual gauge element, treated as in step 1."

- Step 1 treats a gauge field that **vanishes on the late slice**. Its data differ from Y only in the variation of lapse and shift.
- In step 4 the situation is different. The map ℛ starts on Σ with zero variation of lapse and shift, in the reduced gauge. The backward solution has, on Σ, some variation of lapse and shift. The difference is 𝓛_ξ of the background, with ξ = 0 on Σ but in general **ξ ≠ 0 on the late ball**.
- So Dℛ(x₀)W = Y^♭+(data of 𝓛_ξ)+O(ε)(1+‖ξ‖). The claimed bound ‖V−Y^♭‖ ≤ Cε does not follow.
- The component modulo G_u is still that of Y at leading order. But the error Cε‖ξ‖ must be compared with c₁. The size of ξ depends on x₀ and is not bounded uniformly. For data that approach solution 1 late, it can be large. Then the constant ε₀ is not independent of x₀, and step 2 of the proof of Theorem 1 does not close.

**Repair.** Solve the *reduced* linear system backward from Σ′, with the late data Y^♭+O(ε), including V = 0 and zero variation of lapse and shift. Near infinity Σ and Σ′ agree, so nothing changes there. On Σ this gives a geometric datum W ∈ Z₀ and a compactly supported variation (N_W,β_W) of the initial lapse and shift. Choose a continuous linear functional ℓ on Z₀ with ℓ(W) = 1. In the definition of ℛ, start the reduced equations at the datum with chart coordinate z with lapse and shift changed by ℓ(z)(N_W,β_W). The map is still C¹ and still gives the same space-time. Now Dℛ(x₀)W = Y^♭+O(ε) exactly as claimed, with uniform constants. ∎

- *Cost.* The coordinates used in the definition of "singularity of type solution 1" depend on x₀ and W. The report already has this kind of restriction (its 1.6.3).
- *No repair is needed for the datum of Lemma 1.1*, because ℛ is then a restriction to B′ and no evolution takes place.
- Step 3 is correct. The variation r̃ = O(log r) solves the linearized equation in the static end, and log r/r lies in the space for δ > −1.

## 1.4 The theorem
- *Localization* by domain of dependence is correct. ℛ is C¹ as a map with loss of one derivative (the usual loss for differences of quasilinear solutions).
- *(i), (ii), (iii)*: correct after 1.3. The proof uses only the difference estimate, and ε₀ does not depend on x₀.
- *(iv)*: **the statement omits a hypothesis.** The angle of the covariance direction W_ζ to G_u depends on ζ. The tolerance ε of x₀ is given and cannot be made small afterward. The text says this after the theorem. The condition "ε ≤ ε₀(ζ,x₀)" must be in (iv). For the datum of Lemma 1.1 it is empty.
- *Corollary 1.4*: correct.
- *What is proved for whom.* The direction of the lines depends on x₀. The phrase "one fixed direction" in 0.1 means: one direction for each critical datum.

**Verdict: CORRECT WITH REPAIR.** Probability that the new parts are correct after the repair, given the inputs: 88 %.

---

# 2. Theorem 2 (dispersal side)

## 2.1 Hypotheses of the sources against the use

| point | Luk–Oh 2108.13379, Definitions "dispersive spacetime" and "admissible perturbation", Theorem "second version" | use in the report |
|---|---|---|
| perturbation | all of (ĝ,k̂,φ̂,ψ̂), no symmetry in the metric or in the field | correct |
| norm | weights (1+r)^{½+γ+j}, N ≥ 11 derivatives, 0 < γ ≤ 1/8, plus a mass term with abs(M) ≤ ε | correct |
| what "dispersive" means | a quantitative bound on N+1 derivatives in one global coordinate system, not only completeness | correct in 2.1, too loose in 0.2 |
| conclusion | the maximal development is future causally geodesically complete, and stays close | correct |
| null infinity | **not mentioned in the theorem** | added by the report, see 2.3 |

Kilgore 2108.13377, second theorem: a locally scattering spherical solution, asymptotically flat of order ω′ ≥ 2 toward both ends in C^k with k ≥ 11, is dispersive. The report quotes this correctly. Kilgore does not prove that his data give a solution on the whole region. He writes "This is, however true, and we will assume as much". For data that come from a given space-like slice there is nothing to prove.

**Prior result.** The first statement of Theorem 2 (an open set of large data, without symmetry, with complete developments) is already Luk–Oh's corollary "Combining Theorem … with [LO1, LOY, Kilgore]", and a corollary of Kilgore. The new content is only Lemma 2.1 and the link to threshold families. The report should say so.

## 2.2 Lemma 2.1: CORRECT, with a simpler proof
Christodoulou's theorem is quoted correctly in Luk–Oh 1402.2984. One does not need the dichotomy theorem or the change of gauge in step 2.
- Take the small cone itself as Kilgore's cone C₁, with the gauge λ = ½ on it.
- Luk–Oh 1402.2984, theorem "Sharp decay for data with small BV norm", says directly: small ∫abs(∂_v²(rφ)) and asymptotic flatness of order ω′ in C¹ give global scattering, for each R, and the decay rates. This is condition (2) of Kilgore.
- Full causal geodesic completeness (Kilgore's condition (1)) follows by the remark after the definition of scattering in the same paper.
- Step 1 (decay on the two cones) is correct: φ = 0 before the support arrives, and ∂_v(rφ) = O(v^{−3}).

## 2.3 Null infinity
Completeness of the space-time gives infinite affine length of each complete null geodesic. The formulation of Christodoulou concerns generators of a boundary, which can end. So one needs one more line. The coordinate bounds h = O(ε(1+s)^{−1+δ₁}) of Luk–Oh show that the ingoing generators that start at distance d stay generators for an affine length that tends to ∞ with d. The conclusion is correct.

## 2.4 The slice: a point that the report misses
Kilgore uses the slice u+v = 0 in the gauge ν → −½ at null infinity and λ → ½. I computed this slice in a Schwarzschild end of mass M:
- t_S = 2M·log r+O(1), where t_S is the static time (`review_wcc_near/slice.py`; the ratio is 0.96 at r = 10⁸, as it must be with an O(1) term).
- So its second fundamental form is the Hessian of 2M·log r at leading order, with abs(k) = (√12)M/r².
- This is not o(r^{−5/2}). In the norm of Luk–Oh, ∫r^{1+2γ}·r^{−4}·r²dr diverges.

Consequences:
- Theorem 2 as stated is correct, because it takes 𝒢 "on the slice {t = 0} of Kilgore's coordinates".
- **Corollary 2.2 and line 0.2 do not follow as written.** There the data x_p are given on a slice that is static near infinity. That slice and Kilgore's slice separate without bound. Cauchy stability on compact sets does not connect them.

**Repair.** Change the coordinates by the vector field ξ = 2M·χ(r/R)·χ(r/t)·log(v)·∂_v, with M the ADM mass. The new slice t = 0 is static near infinity, up to a constant. The new coordinates still satisfy the definition of a dispersive solution:
- ξ is a multiple of L, and ∇_Lξ and ∇_{E}ξ have no component that contributes to LL or LE. So the good components stay as good as before, also in the cut-off region.
- The other components change by O(log s/s) with symbol-type derivatives, and □x^μ by O(log s/s²). The definition permits both.
- A compact change of the slice is then ordinary Cauchy stability.

So for each datum x on ℝ³ that is static Schwarzschild near infinity and satisfies Lemma 2.1, there is an open neighborhood in the norm of Luk–Oh with the claimed conclusions.

## 2.5 Other points
- "Every smooth spherical datum that disperses" must be "every smooth spherical datum, φ constant outside a ball, that reaches a cone of small variation". It is open whether completeness implies this. The report says so itself in "Not automatic".
- "Arbitrarily large mass and variation": supported by Luk–Oh–Yang 1605.03893, whose data have only ∫_u^v abs(Φ) ≤ ε(v−u)^{1−γ} and abs(Φ)+abs(Φ′) ≤ ε. Their data are on a cone. One extends them a short distance to the past, which is local in time. One line should be added.
- Corollary 2.2 also uses Kuang's claimed theorem, which is unrefereed.

**Verdict: CORRECT (literal statement), CORRECT WITH REPAIR (summary and Corollary 2.2).** Probability given the sources: 94 %.

---

# 3. Theorem 3 (collapse side)

## 3.1 What Kehle–Unger prove, and what is needed
- *Theorem 2A* (real scalar field, no charge): Minkowski sphere of radius R_i < 2M to the Schwarzschild **horizon** sphere, to order C^k, for each finite k and each M. No smooth (C^∞) version is stated.
- *Corollary 1 with the remark on 𝔮 = 0*: one-ended regular Cauchy data of class C^k, complete null infinity, Σ ⊂ J⁻(𝓘⁺), no trapped surface on Σ, exactly Schwarzschild for late advanced time including the horizon. The remark says "a similar statement can be made". It is not written in detail, but the proof is the same.
- *Theorem 2C*: Minkowski to any Reissner–Nordström sphere with R_f ≥ ½M(1+𝔯)𝔮². This includes trapped spheres and 𝔮 = 0. But it is stated for the charged field and for large mass.

So Lemma 3.1 (real field, slightly trapped sphere, each mass) is **not literally in the paper**. It is a small extension.

## 3.2 Lemma 3.1 line by line: CORRECT
- Steps 1 to 4. For η = 0 this is their proof. For η > 0: r_v(0;α) = ∫r(∂_vφ_α)²−η, which is positive for small η by compactness of the sphere of α. Their oddness lemma does not use the value of r_v at the end. So Borsuk–Ulam applies.
- Step 5. With Ω² = 1, 1−2m/r = −4r_ur_v = 4r_u(1)η < 0. The sphere data with φ = 0 to order k are those of a Schwarzschild sphere, by the same argument as their Lemma on horizon spheres.
- **Step 6 (the uniform strip): correct.** The solution to the past of the final cone is a characteristic problem with data on {u = u_\*} down to the center and on {v = 1}. The data lie in a compact set of parameters (α,η), and r, −r_u, and Ω have uniform positive bounds. The existence width is bounded below on a compact set. Up to the center one uses the spherical argument that Kehle–Unger cite. It costs one derivative: one must glue to order k+1.
- The distance u_\*−u_H = O(η): 2M−R_f = O(η), and r_u is bounded away from zero on {v = 1}. Correct.
- Spheres with u < u_H have r_v > 0: r_v = 0 at (u_H,1), and r_v/Ω² does not increase in v. Correct.
- *Small repair:* choose v₁ > 1 strictly. Then x₀ is exactly Schwarzschild, and so smooth, on both sides of r = R₁.

## 3.3 Theorem 3 does not need Lemma 3.1
Step 3 of the report's proof shows more than the report uses. In 𝓜^f no point of {v = v₁, r < 2M} lies in J⁻(𝓘⁺). This set is open. So J⁻(𝓘⁺)∩{v = v₁} ⊂ {r > 2M} = {u < u_H}. **A perturbation of the outside can move the horizon on {v = v₁} only outward, not inward.** So it is enough that the solution is exact Schwarzschild for u ≤ u_H. This is the published horizon gluing. Trapped spheres exist at u slightly larger than u_H, v ≤ v₁, since ∂_u(r r_v) = −Ω²/4 < 0 there.
So Theorem 3 follows from Theorem 2A of Kehle–Unger and their Corollary 1 for the scalar field. The author's first named risk can be removed from the proof. (Lemma 3.1 is still useful for Theorem 4(a).)

## 3.4 Do the data satisfy the hypotheses of Kerr stability?
*What is stated.* Klainerman–Szeftel, main theorem, version 2: an initial layer 0 ≤ u ≤ 3 up to null infinity, plus an ingoing part to r = r₊(1−2δ_H), with k_large+10 derivatives of the norms sup(r²abs(Γ_g)+r·abs(Γ_b)+r^{7/2+δ_B/2}(abs(α)+abs(β))) ≤ ε₀², in the future of an asymptotically flat slice with ADM mass m₀. a₀ = 0 is permitted. The theorem does not itself start from a slice.

*The passage from slice to layer* is documented better than the report says. Szeftel 2609.40068 (remark after the definition of the layer) gives it explicitly:
1. slice data with g−g_Kerr = O(ε₀r^{−3/2−δ}) (Fang–Szeftel–Touati 2405.02071, q = 1, exponent ½+δ);
2. local existence in the compact region;
3. Shen, *Kerr stability in external regions*, arXiv:2303.12758, with s = 4+2δ, outside the domain of influence of a large ball.

I opened Shen's paper. It needs g−g_Kerr = o(r^{−(s−1)/2}) = o(r^{−3/2−δ}), k−k_Kerr = o(r^{−(s+1)/2}) = o(r^{−5/2−δ}), M/R₀ ≪ 1, abs(a) ≤ M, and smallness on a thin layer near the slice. **These are the decay rates in the definition of 𝒱_ε** (with a slightly smaller δ). The slice of the class is static near infinity, as required.
- *Citation repair.* "Shen" in the list of inputs must be two papers: 2205.12336 (hypersurfaces, used inside the proof) and **2303.12758** (exterior region, used for the hypothesis).
- *Derivatives.* Shen's theorem is stated with few derivatives (q = 2). The layer norm needs k_large+10. This is persistence of regularity. Szeftel's remark asserts it. I found no separate statement.
- *Smallness* must be ε ≤ cε₀².
- *Exterior only.* The layer reaches r = 2M(1−2δ_H). In 𝓜^f this part is exact Schwarzschild near the slice. Correct.
- *Regularity.* The glued datum is only C^k inside. This does not matter, because 𝓜^f does not contain the scalar field or the inner ball.

## 3.5 Is the scalar field confined for all data in the class?
Yes, in the following exact sense: φ = 0 on J⁻(𝓘⁺)∩{v ≥ v₁}.
- {v ≤ v₁} is the domain of dependence of the ball {r ≤ R₁}. It is the same for all data in the class.
- 𝖭 consists of {v = v₁, u ≤ u_\*} and Σ∩{r ≥ R₁}. On both φ vanishes, and π also on Σ. So φ = 0 on D⁺(𝖭).
- A past causal curve from J⁻(𝓘⁺)∩{v ≥ v₁} meets Σ∩{r ≥ R₁}, or crosses {v = v₁} at u < u_H. So the set lies in D⁺(𝖭).

But φ is **not** zero in the exterior for v < v₁. The slice Σ lies in J⁻(𝓘⁺), and φ ≠ 0 on Σ. The scalar field falls in completely before the advanced time v₁. Nothing reaches null infinity. The report's wording in 0.7 is correct. The phrase "confined behind the horizon" would be wrong.

*One line to add in step 3.* The rule "a trapped surface does not meet J⁻(𝓘⁺)" is a standard theorem under regularity hypotheses. Here: a generator of ∂J⁺(S) from S to points with r → ∞ has affine length → ∞, by the bounds of Klainerman–Szeftel on r along null geodesics. This contradicts focusing.

## 3.6 Proof step 5 (weights at both ends): CORRECT
I compared with Chruściel–Delay gr-qc/0301073, the theorem and corollary on asymptotically flat manifolds in the section on asymptotically flat data.
- In their notation (n = 3) perturbations of g have weight −1−σ. The class has r^{−3/2−δ}, so σ = ½+δ, which lies in (0,1). They exclude only σ = 0 and σ = 1.
- Their operator is onto the complement of the Killing data with growth below r^σ. The static lapse (growth r⁰) is in this space. Rotations and boosts (growth r¹) are not. So the cokernel is exactly one-dimensional, as the report says.
- The mass variation pairs with the lapse to a nonzero multiple of μ. So the enlarged map is onto.
- They permit the weight at a compact boundary and the weight r at infinity in one construction. Exponential weights at r = R₁ give smooth matching.

## 3.7 In what sense is the class nonempty and meaningful?
- φ is not identically zero: abs(α) = δ₀ > 0 on the gluing cone, and by uniqueness also on Σ.
- The data are complete, regular (C^k, k finite and arbitrary), with one end and topology ℝ³.
- No trapped surface lies in Σ, since Σ ⊂ J⁻(𝓘⁺).
- The members differ by an infinite-dimensional family of vacuum perturbations with all l ≥ 2. A generic one has no symmetry.

*Limits.*
- The exterior is a vacuum perturbation of Schwarzschild. The matter and the metric in the ball are exactly those of one spherical datum. **All asymmetry is gravitational and starts outside the matter.** The scalar field itself is spherical on all of {v ≤ v₁}. It meets the waves only inside the black hole.
- The class has infinite codimension. It says nothing on generic data. The conclusion of weak cosmic censorship holds for each member. It is not a genericity theorem, and there is no exceptional set.
- Without the condition "no trapped surface at the start" a larger class is as easy: any matter model with finite propagation speed, arbitrary data without symmetry inside a trapped sphere, and vacuum near Kerr outside. There the matter part is open inside its ball. This is the report's 3.3.4, and it deserves a statement of its own.

**Verdict: CORRECT, given the cited theorems.** Probability: 92 % as an implication.

---

# 4. Theorem 4

## 4.1 The implication (a): CORRECT
- Σ′ starts at a trapped sphere in {v ≥ v₁, r < 2M}. This needs exact Schwarzschild for some u > u_H. So **here** Lemma 3.1 is used.
- The region between Σ and Σ′ is compact. Cauchy stability gives data on Σ′ that are Cε-close, and the strict trapping persists. For r ≥ R₂ the data are the given ones. So no problem at infinity occurs.
- The conclusion of (S) that the inner boundary is not in the causal past of 𝓘⁺ gives that J⁻(𝓘⁺) near infinity lies in the domain of dependence of Σ′. So the same 𝓘⁺ belongs to the full solution.

## 4.2 (S) needs these precisions
1. ε_S depends on r₁ and on the slice, not only on M. Fix a family of horizon-penetrating slices.
2. Define "complete future null infinity" (for example, the formulation of Christodoulou).
3. Give the norm: weighted H^k or C^k with r^{3/2+δ+j}∂^j(γ−γ_M, φ−c) and r^{5/2+δ+j}∂^j(𝐤,π), and data that are regular up to the boundary sphere.
4. State that the maximal development is that of a manifold with boundary, so a future domain of dependence.
With these it can be checked. It is the scalar analog of the slice form of Kerr stability at a₀ = 0.

## 4.3 The implication (b): GAP
**First failing line:** "(F) near 𝓘⁺, a small perturbation is ε₀-close on the layer".
- (F) is stated in the norms of Luk–Oh. These permit perturbations of size εr^{−1−γ} with γ ≤ 1/8.
- (S-layer) is modeled on Klainerman–Szeftel. It needs r^{7/2+δ_B/2}(abs(α)+abs(β)) small, which corresponds to slice data of size εr^{−3/2−δ}.
- A perturbation of size r^{−1−γ} has curvature of size r^{−3−γ}. So **the output of (F) does not satisfy the input of (S-layer)**, even if (F) is true. The estimates of Luk–Oh also have a loss t^{δ₁}, in wave coordinates and not in a geometric foliation.

*What closes it.*
1. State (F) for perturbations of size O(εr^{−3/2−δ}), with output in the layer norm. The natural model is Shen 2303.12758, plus a large-data semi-global theorem up to 𝓘⁺ for bounded u in the presence of a scalar field (Li–Zhu 1406.0048 is the vacuum model).
2. State (S-layer) without the clause "in the future of a slice with ADM mass m₀". For a late layer the mass parameter is the Bondi mass, and the two differ by an amount of order one.
3. State the norms for φ on the layer. (S-layer) does not give them.
4. State (D) as: convergence to zero, as U → ∞, of the full layer norm with k+10 weighted derivatives, uniformly up to 𝓘⁺. Dafermos–Rodnianski give pointwise bounds of φ and first derivatives only. No rate is needed.

After these changes the implication is plausible. I give 80 % for it. The combined statement in Section 5 of the report and its item 4.3.2 depend on it. Both must carry the changed hypotheses. As stated, (S), (F), and (D) are precise enough to be checked only for (S), after 4.2.

## 4.4 Section 4.2 and 4.4 of the report
- Section 4.2 is labeled FORMAL. The first line to check is named correctly: sources of the Teukolsky equations contain ∇²Ric. I did not check the table against the proofs.
- Section 4.4 (Λ > 0) is conditional on a remark of Hintz. I did not check it.
- My two broad searches found no nonlinear black hole stability theorem with a scalar field without symmetry. This agrees with the report, but it is weak evidence.

**Verdict: (a) CORRECT (94 %). (b) GAP.**

---

# 5. The strongest theorem that is proved today

**With collapse and matter.** I would sign the following.

> **Theorem.** For each finite k there is a complete, one-ended, spherically symmetric initial datum x₀ of class C^k on ℝ³ for the Einstein–massless scalar field system, with scalar field not identically zero, a radius R₁, and ε > 0, as follows. Let x be a datum that is equal to x₀ on the ball of radius R₁, has zero scalar field outside, satisfies the vacuum constraints there, and is ε-close there to a static Schwarzschild slice, with differences O(εr^{−3/2−δ}) in the metric and O(εr^{−5/2−δ}) in the second fundamental form, and enough derivatives. No symmetry is assumed. Then the maximal development of x has a complete future null infinity and a nonempty black hole region with closed trapped surfaces. The slice lies in the past of null infinity and contains no trapped surface. After a finite advanced time the exterior is vacuum and converges to a slowly rotating Kerr solution. These data form an infinite-dimensional family, and its generic member has no symmetry.

*Exact list of inputs.*
1. Kehle–Unger 2211.15742: Theorem 2A, the proposition on space-time gluing, and Corollary 1 for the uncharged real field (their remark on 𝔮 = 0).
2. Klainerman–Szeftel 2104.11857, main theorem, version 2, with a₀ = 0.
3. The papers on which input 2 depends: Klainerman–Szeftel on GCM spheres (two papers), Giorgi–Klainerman–Szeftel 2205.14808, and Shen 2205.12336.
4. Shen 2303.12758 (exterior region), with persistence of higher derivatives, as used by Szeftel 2609.40068.
5. Chruściel–Delay gr-qc/0301073, only for the size of the family.
6. Standard: local well-posedness, Cauchy stability, domain of dependence, and the focusing argument for trapped surfaces.

*What it is.* The conclusion of weak cosmic censorship for each member of a special class. *What it is not.* A theorem for an open set of all data, or for generic data. The matter is spherical and falls in completely before any asymmetry meets it.

**Without collapse.** There is an open set in the space of all asymptotically flat Einstein–scalar data without symmetry, both fields perturbed, with large data in it, whose developments are future geodesically complete, with complete null infinity. Inputs: Luk–Oh 2108.13379, Kilgore 2108.13377, Luk–Oh 1402.2984, Christodoulou 1993, and Luk–Oh–Yang 1605.03893 for "large". This is in essence a published corollary of Luk–Oh and Kilgore. It is the only one of the two that is open in all data.

**Open:** an open set of Einstein–scalar data without symmetry that form a black hole with complete null infinity. The one missing theorem is (S).

**Plain meaning.** One can prove today that some non-round collapses of matter leave no visible singularity. But the examples are arranged so that the round matter is already swallowed when the non-round waves arrive. A result for all small disturbances of such a collapse needs a stability theorem for black holes with a scalar field. I know no proof of it.

# 6. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1, new parts, with the repair of 1.3, given RT, IP, and (Y) | 88 % |
| Theorem 1, Lemma 1.3 as written | not proved |
| Theorem 2, literal statement, given the sources | 94 % |
| Corollary 2.2 with the change of coordinates in 2.4, given Kuang's claim | 90 % |
| Lemma 3.1 | 95 % |
| Theorem 3 as an implication | 92 % |
| Theorem in Section 5, including the correctness of all published inputs | 85 % |
| Theorem 4(a) as an implication, with 4.2 | 94 % |
| Theorem 4(b) as written | not proved |
| Theorem 4(b) with the changed (F), (D), and (S-layer) | 80 % |
| (S) is true | 98 % |
| Novelty of Theorem 3 as a written statement | 60 %. A specialist can see it as a short corollary |

# 7. Repairs in order of importance
1. Theorem 4(b): new (F), (S-layer), and (D) (4.3). Change also 4.3.2 and Section 5 of the report.
2. Lemma 1.3, step 4: lapse and shift in the definition of ℛ (1.3).
3. Corollary 2.2 and line 0.2: the slice and the word "disperses" (2.4, 2.5).
4. Theorem 1(iv): put the smallness condition in the statement.
5. Theorem 3: use horizon gluing directly (3.3), cite Shen 2303.12758 and the remark in 2609.40068, choose v₁ > 1, and add the line in 3.5.
6. Attribute the open set on the dispersal side to Luk–Oh and Kilgore (2.1).
7. (S): the four precisions (4.2).

# 8. Not checked
- The proofs of the cited theorems. I read parts of the proof of Kehle–Unger's Theorem 2A and Corollary 1, and Kilgore's section on coordinates.
- Christodoulou 1993 itself. I read it only as quoted in Luk–Oh 1402.2984. Giorgi–Klainerman–Szeftel and Shen 2205.12336 were downloaded and not read. The two papers on GCM spheres were not opened.
- Kuang's theorems, RT, IP, and (Y), by instruction or for lack of a refereed source.
- Li–Zhu, Hintz, and Hintz–Vasy.
- The change of coordinates in 2.4 was checked by hand at the level of orders of magnitude, not written with all commuted estimates.
