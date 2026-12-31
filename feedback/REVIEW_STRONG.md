# Referee report: STRONG_REDUCTION.md (2026-12-31)

One referee (AI), one session. Read in full: ESTABLISHED, STRONG_REDUCTION, TOP_DOWN_3, REVIEW_TOWERS, REVIEW_REVERSE, REVIEW_BIFURCATION, REVIEW_EXTREMAL, CSIGMA_LINEAR, `lean/Towers/Main.lean`, astra ROUND4_RIGIDITY and ROUND4_TIDAL. In part: TOP_DOWN_2 (1, 2.3, 3), FULL_SCC_REDUCTION (1 to 6), FULL_WCC_REDUCTION (1 to 5), BIFURCATION (2, 5, 6), EXTREMAL (1 to 3), SLAB_CAUCHY (1 to 3), KERR_INTERIOR (4.1, 4.2).
Script: `review_strong/check.py`, `check.log`. No Lean run.
[S] = STRONG_REDUCTION, [T3] = TOP_DOWN_3, [T2] = TOP_DOWN_2, [RT] = REVIEW_TOWERS, [RR] = REVIEW_REVERSE, [RE] = REVIEW_EXTREMAL, [C] = SLAB_CAUCHY.
Marks: **PROVED** = argument here, not refereed. **CITED** = text quoted in Section 9.

## 0. Result

| item | verdict |
|---|---|
| (1) near and remote ends ([S] 1.2) | **The correction is necessary, and more than [S] says.** (C_σ) as worded in [RT] 2.6 is **false** for some closed Σ with Λ = 0, given a published theorem (1.1). The repair "near" holds. On X_R inner horizons of settled holes were never in the scope, because their trace is not compact. Weak count unchanged |
| (1b) **new defect** | "Enclosed at **small** scales" has no content as defined: the intrinsic diameter of an enclosure can be made arbitrarily small without a change of its boundary (1.4). The chain stays correct. The remainder (Enc) becomes larger than [S] says |
| (2) Proposition 2 | **holds after repair.** Three steps fail as written (n as a pointwise limit of ∂_t; exact geodesics; path independence). The error accumulation named by the author is harmless. Corollary 3 holds. Proposition 4 holds after repair of step 2 |
| (2b) σ > 3/2 | no conflict. It is not needed for the count. Do not raise σ in the assumption list |
| (3) "M9 is no longer separate" | the implication **holds**. Given (C_σ) and M4, (Enc) is **equivalent** to M9 together with M8′ (ii) for near contacts. No content is removed |
| (4) M7′ versus M6 | "does not follow" is correct. Proposition 5 **holds after repair**: M6° does not supply the hypotheses of the area criterion. Given M6°, M7″ is equivalent to M7′ on bad triples. The pulse argument for quiet holes holds as an outline |
| (5) Lemma 6 | **fails at step 4**, already in exact Kerr. A corrected conclusion is proved, and it is sufficient |
| (5b) "the case … is removed" | **fails as a statement on the list**: the case moves from M8 (i) into M6° |
| (5c) (Set₂) from one-ended settling | **holds after repair**, with a shorter proof without gluing |
| (6) count 5 | 5 is correct as the number of listed statements. **It is not a reduction in content: by parts 7 before, 7 after** |

**Plain meaning.** The structure of the strong-censorship argument survives. One assumption was false as worded and must be restricted. The drop from 6 to 5 comes from writing two assumptions as one, not from a proof of one of them.
**Implication:** use the corrected wordings of Section 7. **Verdict: good for exactness, neutral for the conjecture.**

---

## 1. Item (1): compact trace, near ends, inner horizons

### 1.1 (C_σ) as worded in [RT] 2.6
In these files a "singular TIP" is a TIP; the word "singular" adds nothing ([RR] 1.2; [S] 1.1: "no end point in M"). With this reading:

> **Proposition A [PROVED, given CITED gr-qc/0303045].** *There are closed 3-manifolds Σ and nonempty open sets 𝒪 of smooth vacuum data (Λ = 0) such that each x ∈ 𝒪 has a finally unenclosed TIP with compact trace, and no TIP of x has a tower. So for these Σ (C_σ) and the conclusion of Theorem L, as worded in [RT] 2.6, are false.*

*Proof.* Let Σ be a rigid closed hyperbolic manifold, and 𝒪 a small neighborhood of the data of the expanding quotient of the interior of the light cone. (Nearby data have a nearby slice of constant mean curvature, by the implicit function theorem.) The development is future causally geodesically complete.
1. *Compact trace:* Σ is compact.
2. *Every TIP has sup_P d(Σ,·) = ∞.* Suppose d ≤ m on a future inextendible timelike curve γ. Each point of γ is the end of a maximal geodesic normal to Σ of length ≤ m. By completeness these geodesics exist up to length m, and the start vectors form a compact set. So γ stays in a compact set, against strong causality.
3. *No tower:* a tower gives sup_P d(Σ,·) < ∞ (1.2).
4. *No enclosure:* a ball-like Ω lifts to the universal cover, whose Cauchy surface is not compact. θ⁺ < 0 on ∂Ω and null completeness make ∂J⁺(Ω) compact. This is Penrose's contradiction. ∎

So the examples that refute the wording are **complete** expanding ends, not inner horizons. The Kerr–de Sitter control of [S] is correct but has Λ > 0. The Λ = 0 version of it in [S] is HEURISTIC. Proposition A replaces both.

| setting | (C_σ) of [RT] 2.6 |
|---|---|
| closed Σ (part of 𝒟) | **false** for some Σ (Proposition A) |
| 𝒟, asymptotically flat Σ | open. No theorem gives a counterexample. With a nontrivial topology a hole in an expanding region would be one (HEURISTIC) |
| X_R (Σ = ℝ³) | open, not refuted, and well posed |

### 1.2 The repair holds
> **Near:** *P has relatively compact trace, and sup_P d(Σ,·) < ∞.*

- *Towers are near.* q_i ∈ D⁺(U_{j+1}) for i > j. So the longest curve from U_j to q_i meets U_{j+1}, and its first part lies in the slab of G_j. By induction d(U₀,q_i) ≤ CΣs_j. Add sup over U₀ of d(Σ,·).
- *So "near" is the natural restriction:* (C_σ) asserts a tower, and only near ends can have one. The restriction weakens (C_σ), because its hypothesis becomes smaller and E_t does not change.
- *Closed condition.* "d(Σ,·) ≤ m on P" passes to limits, by Cauchy stability. So Theorem 1 of [RR] (E is a countable union of closed sets) stays valid with one more index m.
- Lemma A, Lemmas 1 to 3, Theorem 2′, and Theorem L do not use the condition. **They stay valid.**

### 1.3 Weak side: are inner horizons excluded already?
**Yes, for a reason that comes before "enclosed".** Let x ∈ X_R have a hole that settles. Let P be the past set of a point of its inner horizon {v = ∞}. P contains the late exterior (4.1). So its trace is unbounded, and P is not a candidate for E. No change of (C_σ) is needed for these ends.
Second reason, if the trace condition were dropped: for one-ended data the sphere S_{u,v} with r₋ < r < r₊ bounds a ball and has θ⁺ < 0. For each q ∈ P such spheres meet P∩I⁺(q). So P is met by enclosures arbitrarily late. For two-ended data these spheres do not bound a ball, and this reason is not available.

*What remains on X_R:* a TIP with compact trace and unbounded time separation, for example an expanding region behind a horizon. I know no example on ℝ³ and no proof that there is none. So **the word "near" must be written on the weak side too**, in (C_σ), M4, and M1′.
- *M1′.* It must supply a near end. "M1 implies M1′" ([T3] 167) then needs one more clause: a visible TIP with compact trace is not known to be near. For u₁ < u\* the visible region at v ≤ c is compact, but the bound of d(Σ,·) can grow as u₁ → u\*.
- "Given Theorem L, M1′ ⇔ generic censorship" is still true, with the same proof.
- **The weak count stays 3.** M1′ becomes a little stronger, (C_σ) a little weaker.

**Strong side.** The class of data contains closed Σ, so the restriction is necessary there. Remote ends with compact trace go to M8\* (iii). For closed Σ this part contains everything about holes (settling, extremality, inner horizon), because no trace is unbounded. [S] says this only in its Section 8.

### 1.4 New defect: the diameter in "enclosed at small scales"
[RT] (row 21) and [RR] (1.2, row "3, enclosures") fix the meaning: the diameter of Ω in its own slice.

> **Lemma B [PROVED].** *Let Ω be an outer trapped enclosure and ε > 0. There is an outer trapped enclosure Ω′ with ∂Ω′ = ∂Ω, uniformly close to Ω, with intrinsic diameter < ε. If Ω meets the open set I⁺(q)∩P, so does Ω′.*

*Proof.* Use normal coordinates −dτ²+h_τ near Ω. Let Z ⊂ Ω be a finite net of mesh 1/N, and f = (1−δ)·min(dist(·,Z), dist(·,∂Ω)). The graph of f is achronal and spacelike, with amplitude ≤ 1/N. Along a gradient line of f the length is multiplied by √(1−(1−δ)²) ≤ √(2δ), up to o(1) for N → ∞. Neighboring points of the net are joined by two such lines. So the diameter is ≤ C√δ·diam Ω+C/N. Smooth f. θ⁺ on ∂Ω depends on the 2-surface only. By Bernal–Sánchez Ω′ lies in a Cauchy hypersurface. I⁺(q)∩P is open. ∎
(Numerical check, flat disc of diameter 2: twice the largest distance from the center is 1.56, 0.99, 0.35, 0.15 for δ = 0.3, 0.1, 0.01, 0.001.)

**Consequence.** "P is enclosed at small scales" ⇔ "for each q ∈ P **some** enclosure, of any size, meets P∩I⁺(q)".
- *The chain is not damaged.* E is smaller than intended. So (C_σ) and M4 ask less, and a visible TIP meets no enclosure at all, so M1 still gives an unenclosed end.
- *The strong side is affected.* Theorem 1 of [S] removes only contacts that are finally met by **no** enclosure. In a one-ended hole each near contact whose past set is met late by spheres S_{u,v} of the hole itself is "enclosed", although nothing small surrounds it. All these contacts stay in (Enc). So "only contacts enclosed at arbitrarily small scales remain" ([S] 0.1) **fails as a statement about small scales**.
- *Two consistent choices:*

| | A: any enclosure | B: bounded enclosure |
|---|---|---|
| definition of "enclosed" | for each q ∈ P an enclosure meets P∩I⁺(q) | there is n such that for each q ∈ P, ε > 0 there are a slice Φ(B̄₂) with rescaled data in 𝒟_n at a scale s < ε, and Ω ⊂ Φ(B̄_ρ) with rescaled θ⁺ ≤ −1/n that meets P∩I⁺(q) |
| Theorem L | holds | holds: step 3 of [RT] produces exactly such Ω_i |
| (C_σ), M4 | weaker | stronger |
| (Enc) | larger | smaller; close to what Proposition 4 excludes |

I use A below, because it is what the reviewed text and Lean contain. B expresses the intention of [T3], but its (C_σ) is a stronger assumption. The number of statements is the same.

### 1.5 Lean
`Towers/Main.lean` is abstract. No theorem and no proof changes. What changes is the instance:
- `End x` := the **near** TIPs of M(x) (docstring: "singular TIPs with compact trace" → "near TIPs"). So `bad`, `CSigma`, `M4`, `M1'`, and `TheoremL` refer to near ends.
- `closed_graph` contains "∃ E : End y, IsTower i E T". So its geometric justification needs "the end of a tower is near" (1.2). `tower_of_pre` and `base_cofinal` are unchanged.
- `diam` is harmless by Lemma B. For choice B the definition `Enclosed` must change (one more quantifier over n), and so must `enclosure`. `theoremL` then needs a small new proof.
- The new fields and theorems of [RR] 6 have the same instance change only.

---

## 2. Item (2): Proposition 2, Corollary 3, Proposition 4

### 2.1 Steps

| step of [S] 2.3 | verdict | reason or repair |
|---|---|---|
| 1, two charts at one scale | **holds** | e^β = δs/ℓ. Curvature components in the boosted frame at scale ℓ are ≤ C(ℓ/s)²e^{2β} = Cδ². Only bounded curvature is used |
| 2, rigidity with error | **holds** | The two estimates of [48] 48.3 are quantitative: a segment gives the lower bound, concavity of √(1+ϖ−\|v\|²) the upper bound. Squared separations agree up to Cε, ε = δ²+ϖ_i, for pairs ordered with a margin. Four anchors have a fixed inverse Gram matrix. So the map is affine Lorentz up to Cε, at unit scale |
| 2, last sentence: "the direction of ∂_t is parallel" | **fails pointwise** | C⁰ closeness at unit scale does not control the vector ∂_t at one point. Example: a rotation by the angle ε·log\|z\| distorts lengths by O(ε), and its differential has no limit direction. **Repair:** replace ∂_t(y) by the *chord* from y to y+ℓe₀. All later steps use chords only |
| 3, bounded β | **holds** | C/δ steps with error Cε each |
| 4, unbounded β, step count | **holds** | A transverse step has G-length δe^{−β} and angle error εe^{−β}. The quotient ε/δ = C(δ+ϖ_i/δ) does not contain β. **This is the accumulation that the author named. It is harmless** |
| 4, "β itself can vary; this does not enter" | **one line missing** | Over e^β/δ steps β can change by a large amount. If it became bounded at a point of the path, step 3 from that point would give bounded β at ω_i. So β → ∞ uniformly along the path |
| 4, 5: "for each geodesic exp_ω(rX)" | **fails as written** | A step along a fixed geodesic is not transverse to the current chord to accuracy e^{−β}, and then it is not a chart step of length ℓ. **Repair:** choose the path adaptively, with each step orthogonal to the current chord and boost direction. The paths converge in C¹ to the geodesic. (N) holds for *some* points x_i(r) → exp_ω(rX) and not for the exact points |
| 5, change of t | **holds** for the adaptive path | two-sided: \|t(x_i(r))−t(ω_i)\| ≤ C(ε+ϖ_i)s_i = o(s_i) |
| 6, "defined pointwise as a limit of ∂_t, so independent of the path" | **fails** | Two sequences y_i, y_i′ → x can have different limit directions if they are separated along the second null direction. **Repair:** 2.2 |
| 6, consequences | **hold** after 2.2 | Ψ₀ = Ψ₁ = 0 on S. In vacuum this is a repeated principal null direction |

### 2.2 Path independence through t [PROVED]
Call x *reached* if x = lim x_i with |t(x_i)−t(ω_i)| = o(s_i) and the chords at x_i converge to a null direction n(x). A timelike curve of G-length L changes t by at least (1−o(1))Ls_i.
1. *No two reached points near ω are timelike related.* Otherwise t would differ by ≥ cs_i.
2. *n(x) is unique.* If n and n′ occur at x, then exp_x(n^⊥) and exp_x(n′^⊥) consist of reached points near x (steps 4, 5). If n ≠ n′, choose Y ∈ n′^⊥ with ⟨Y,n⟩ > 0. The vector rY−λn is timelike for λ > r|Y|²/(2⟨Y,n⟩). This contradicts 1.
3. *S = exp_ω(n^⊥) is a null hypersurface with normal n(x).* If T_xS ≠ n(x)^⊥, the two surfaces S and exp_x(n(x)^⊥) contain timelike related reached points.
So n is parallel up to a factor along every curve in S. ∎ This replaces the first sentence of step 6.

> **Proposition 2, signed form.** *Pieces with bounded geometry in C² along an exit curve of a continuous extension, ω_i → ω with images tending to p. After a subsequence, G is flat near ω, or there is a null hypersurface S ∋ ω, S = exp_ω(n^⊥), with normal n, ∇_Yn ∥ n for Y ∈ TS, and n is a repeated principal null direction along S. For each x ∈ S near ω there are x_i → x with |t(x_i)−t(ω_i)| = o(s_i).*

### 2.3 Corollary 3
**Holds.** If two exponents of a nonflat Kasner metric are equal, they are ⅔, ⅔, −⅓. For distinct exponents p_i(1−p_i)−p_j(1−p_j) = (p_i−p_j)p_k ≠ 0 and the magnetic part is zero, so the type is I. For (−1,2,2)/3 the only repeated directions are ∂_T±T^{1/3}∂_x, and ∇_{E_y}k = (2/3T)E_y. (`check.log`: minimum of |Ψ₀|²+|Ψ₁|² is 0 and 0.0150 for the two cases tested.) So "excludes all nonflat Kasner limits" is correct, for limits **along points near the exit curve**.

### 2.4 Proposition 4

| step | verdict |
|---|---|
| 1, local minimum of t | **holds.** The family of target points in steps 4, 5 stays in the chart: t stays near t(p) along it, and t(y)−t(q_i) ≥ (1−o(1))\|z(y)−z(q_i)\| |
| 2, bounded β: change to a boosted chart | **not shown**: the boosted time function has another minimum point, and β there is not controlled. **Repair [PROVED]:** if β is bounded at one point, it is bounded on the connected set 𝒦. So G is flat, and the chart converges to a developing map. Take a null linear function ν on the flat region and its minimum over the compact Ω. An interior minimum is impossible, since a null covector does not vanish on a spacelike tangent space. At a boundary minimum step 5 gives θ⁺ ≥ 0. Contradiction |
| 3, 4, 5 | **hold**, with x_i(r) in place of exact points. Signs checked: ⟨II(X,X),n⟩ ≤ 0 for all X gives θ⁺ = −tr⟨II,n⟩ ≥ 0 (round sphere: II = −ν/r, θ = 2/r) |

So [S] 0.3 holds in this form only: *a contact point is not enclosed by trapped regions with bounded rescaled geometry that satisfy (T)*. Without (T) nothing is proved.

### 2.5 Relation to Lean
`Rigidity` proves the exact limit statements: `lorentz_of_dense`; `IsBoost.bivSq_le`, `boosted_curvature` (step 1); `kasner_no_tidal_free_null_segment`, with the hypothesis `Function.Injective p`, that is distinct exponents. **Not in Lean:** rigidity with error, the case of unbounded β as used here, 2.2, repeated exponents, Proposition 4. So Proposition 2 is not a corollary of the library.

### 2.6 σ
- *Where 3/2 comes from.* G ∈ H^{2+σ} has continuous curvature if and only if σ > 3/2, by the Sobolev inequality in dimension three. [CSIGMA_LINEAR] has σ_c = κ̄/(1−κ̄)−½ with κ̄ = ⅔. **The two values 3/2 are equal by coincidence.** At other Kasner parameters σ_c = u+u²−½, for example 3.7 at u = 1.618.
- *No contradiction with σ_c.* The linear theorem gives bounds for smooth data at every σ, modulo finitely many modes. σ_c concerns data that are only in H^{2+σ}. σ = 2 lies above σ_c at u = 1 and below it for u > 1.16. No fixed σ is above σ_c on the whole Kasner circle.
- *No contradiction with σ ≥ 1.* (C_σ) for σ = 2 implies (C_σ) for σ = 1 ([RT] 2.6). But [S] 1.2, last line, sets σ ≥ 2 for the whole list. **This strengthens (C_σ) without need:** Theorem 1 and Theorem T-S° do not use Propositions 2 and 4. Keep σ ≥ 1 in the list, and state "bounded in C²" as a hypothesis of Propositions 2 and 4.

---

## 3. Item (3): M9

**Lemma 1 holds.** The past cone of c_z(t), up to slope 1+o(1), stays strictly below a graph of slope a < 1. So B̄_λ with R < 1/a catches each past inextendible curve. **Theorem 1 holds**, with "near" and with "enclosed" as in 1.4 A.

**What is gained and what is not.**
> **Remark C [PROVED].** *Assume (C_σ) and M4. Then (Enc) ⇔ "no bad triple has near contacts" ⇔ M9 and M8′ (ii) for near contacts.*

*Proof.* By Theorem 1 the enclosure condition of (Enc) holds automatically for residual d. A bad triple with near contacts contains, after a smaller seed ball, one of type 1 or of type 2 (countable union and Lebesgue density). ∎

- So M9 is a consequence of (C_σ), M4, and (Enc). This is a correct theorem, and it is useful: (C_σ) and M4 already cover unenclosed spacelike contacts.
- But inside the list nothing is weaker. (Enc) contains M9 in full strength once (C_σ) and M4 are assumed. As a statement *alone* (Enc) is weaker than M9.
- *Is (Enc) one estimate?* The rule of [T3] 2.9 says: "A merged statement counts as one only if it is one estimate." The only known first failing lines are different: for a spacelike contact, small-data regularity below H^{3/2} ([T2] M9); for a null contact, none is known. So the merger does not satisfy this rule. M8 never satisfied it either.
- [S] 2.1, last paragraph (ℐ = ∞ needs nothing), holds.
- [S] 2.4 holds as an implication and is correctly not counted.

---

## 4. Item (5): M8′ (i), M6°, (Set₂)

### 4.1 Lemma 6
Steps 1 to 3 **hold**: ξ enters the hole, and P contains points y_k with r = r₁ and v(y_k) → ∞.

**Step 4 fails, already in exact Kerr.** Claim of [S]: each point of 𝓗⁺ with v ≤ V−C_\* lies in the past of each point {r = r₁, v = V}.
*Counterexample [PROVED].* For r₋ < r < r₊ the Kerr metric is
 −ϱ²dr²/|Δ| + (|Δ|/ϱ²)(dt−a sin²θ dφ)² + ϱ²dθ² + (sin²θ/ϱ²)((r²+a²)dφ−a dt)²
(checked symbolically). So on causal curves |dθ| ≤ dr/√|Δ|. The total change of θ from r₊ to r₁ is at most ∫dr/√|Δ|, which is < π for r₁ > r₋, and = π only for r₁ = r₋. So a point at the north pole of 𝓗⁺ is in the past of no point at the south pole with r > r₋, for every V. "One can go around the sphere between r₊ and r₁" is false. For ξ on the south axis, P does not contain the north generator of 𝓗⁺.

> **Lemma 6, signed form.** *Under the hypotheses of [S] Lemma 6: ξ enters the hole; P contains points {r = r₁} with v → ∞; and P contains the exterior {r > r₊, v ≥ v₀} (the part outside the hole). So 𝓗⁺∩{v ≥ v₀} lies in the closure of P, and P contains a nonempty open part of each late section of 𝓗⁺.*

*Proof of the new part.* A point x outside the hole can reach a radius r ≥ r₊+c. There one can go around the sphere and then fall to {r = r₁} at every angle, all in a bounded time C(x). In the late region this persists, since the metric converges. V_k → ∞, so x ∈ I⁻(y_k) for large k. The past of y_k at 𝓗⁺ contains a cap of fixed size. ∎

This is sufficient for every use in [S]: Theorem T-S° uses unbounded trace and M8\* (i), and not the horizon part. The sentence in M6 of [T2], "whose past contains the late part of an event horizon", must be read in this sense.

### 4.2 "The case 'the hypothesis of M6 fails' is removed"
**Fails as a statement on the list.** Lemma 6 presupposes a settled end. The old M6 was conditional: *if* more than 1% of O enters a hole and ends on such a null piece, *then* settling. M8 (i) contained the other case. M6° has no such hypothesis. It asserts a settled end for **every** bad triple with unbounded trace. So the other case is now inside M6°. Examples of what M6° must exclude in addition: past sets with unbounded trace that do not enter a hole (loss of null infinity), and infinitely many holes.
- So M6° is weaker than M6 in three respects (one datum; a sequence of slabs; no condition on ∂_tg) and stronger in this one. **M6 and M6° are not comparable.** [S] "The three statements outside the local problem are weaker than before" must be deleted.
- M8\* (i) is weaker than M8′ (i) by exactly this case.

### 4.3 M6° (Set°)
- *One datum in each bad triple:* **holds** ([T2] Lemma 2.1; a nonempty open subset of a bad triple gives a bad triple, by the definition).
- *Far bounds only in slabs around v_n:* **holds on my reading** of [C] 2.1 to 2.8. The cones, the progressive waves, the constraint correction, and the energy estimate are in {|v−v_n| ≤ 2}, and the difference vanishes for v ≤ v_n−¾. The constants must be uniform in n; write this.
- *Missing in (Set°).* Lemma 6 and (Comp) use a function v on all of {v ≥ v₀, r ≥ r₁}, nondecreasing on causal curves, with {r = r₁} as the only exit to the future. Slab bounds do not give it. Add it.
- *Missing for |a| = M:* see Section 5.

### 4.4 (Set₂) from one-ended settling
[S] Proposition 7 has one gap. Step 2 extends d_R′ beyond ∂E_R. The constraint error is supported in the collar, but it reaches ∂E_R, where it vanishes only to infinite order. For smooth solutions gr-qc/0301073 uses exponential weights, or a cutoff that is constant near the boundary. Vanishing to infinite order is not the first, and one-sided data exclude the second.
**Repair without gluing [PROVED].** State the hypothesis on the space of two-ended data:
> **(Set₁ʳ), signed form [OPEN].** *For a residual set of d ∈ 𝒱 the development of the right part E_R satisfies the bounds listed in [S] 5.3. The same for E_L.*

Two residual sets have a residual intersection, and 𝒱 is a Baire space, so (Set₂) holds. The middle region needs only Cauchy stability. This form is implied by the version on 𝒟(E_R) whenever the restriction map is open. It is what one needs, and Beig–Chruściel–Schoen is not used.
- "A dense set in each one-ended problem is not sufficient": **correct** as a statement of logic.
- For all d ∈ 𝒱 near Kerr with r^{−1} tails no theorem is available. First failing line unchanged.

---

## 5. Item (4): M7′ and M6

- **"M7′ does not follow from M6": correct.** M6 permits |a| = M at all settled data of an open set. (This shows that there is no formal implication. It is not a model.)
- **Proposition 5: holds after repair.** The logic is correct. But the area criterion S1 of [RE] has hypotheses that M6° does not supply: complete null infinity, *one* final hole, complete horizon generators, section areas that tend to the Kerr area, and M_f ≤ m_B(u). For |a| = M (Set°) asks for "convergence" only, and the far bounds hold on slabs only. M_f ≤ m_B(u) is a statement at null infinity, and [RE] 1.4 says that it is not automatic. **Repair:** add these properties to the conclusion of M6° in the case |a| = M.
- **Remark D [PROVED].** *Given M6° (repaired), M7″ ⇔ "each bad triple with unbounded trace, for which the final hole is one, contains a settled datum with |a| < M".* (⇒ is Proposition 5. ⇐: then the hypothesis of M7″ is never satisfied.) So, inside the list, M7″ and M7′ have the same content on bad triples. M7″ is the better target, because it is a finite-time statement. It is not a smaller assumption.
- **Quiet holes: holds as an outline.** (3.1) agrees with [RE] 2: the gain in area is linear in ε, and θ⁺ and the mass change at order ε². The condition η ≪ ε² is correct. Closeness in k weighted derivatives gives ε ≲ v^{−k} for a pulse of fixed wavelength, because a derivative costs a factor v at r ≈ 2v. For smooth data all k are needed, so η must be smaller than every power of v. For η = 0 this is S2 of [RE].
- "Second law and mass bound are not the obstruction": correct for one hole. For several holes the area criterion gives nothing about a small extremal component ([RE] 1.4). [S] keeps M7′ there. This must stay in the final statement.

---

## 6. Item (6): Theorem T-S° and the count

**Theorem T-S° holds, given the repaired statements of Section 7.** Step 1: the conditions "trace ⊂ K_n" and "d(Σ,·) ≤ m on P_z" are relatively closed in z, by the proof of Lemma 2.3 of FULL_SCC_REDUCTION. Step 2: Theorem 1 and (Enc). Step 3: M8\* (iii). Step 4: Proposition 5 on each open subset, then M8\* (i) and Lemma 2.1 of [T2]. I found no circle.

| way of counting, class X | before | after |
|---|---|---|
| listed statements, M8 counted as one remainder statement | 6 | **5** |
| parts | **7**: (C_σ), M4, M6, M7′, M8 (i), M8 (ii), M9 | **7**: (C_σ), M4, M6°, M7″, M8\* (i), (Enc), M8\* (iii) |

- (iii) was hidden before in the false wording of (C_σ). If (iii) is empty for a given Σ, the second line gives 6. This is not proved for any Σ, also not for ℝ³. So "6, and (iii) for data where it can occur" in [S] 6.2 must be 7.
- *Decision.* **I sign 5 as the number of listed statements for class X and for the Lipschitz class. I do not sign "6 → 5" as a reduction.** By Remarks C and D and 4.2, no assumption was removed and none became weaker inside the list, except (C_σ), by the restriction to near ends that was necessary.
- For closed Σ no trace is unbounded. So M6°, M7″, and M8\* (i) are not used, and the list is (C_σ), M4, (Enc), (iii). There (iii) contains the whole problem of holes.
- Class C²: 5 listed statements, as before. (Enc) concerns null contacts only.
- Near two-ended Kerr: 1, (Set₁ʳ) in the form 4.4, or (Set₂).
- Both conjectures: 6 listed statements. (C_σ) and M4 are used on two data spaces, X_R and 𝒟. These are two instances of one statement, and neither implies the other.

---

## 7. Assumed statements after this review

**Common definitions.** σ ≥ 1. X is X_R or 𝒟. A TIP is *near* if its trace is relatively compact and sup_P d(Σ,·) < ∞. *Unenclosed:* there is q ∈ P such that no outer trapped enclosure (compact ball-like Ω in a Cauchy hypersurface, θ⁺ < 0 on ∂Ω) meets P∩I⁺(q). E = the data with a near unenclosed TIP. E_t = those for which such a TIP has a tower ([RT] 2.1).

### 7.1 Weak censorship (Definition W, X = X_R)
1. **M1′.** *If 𝒪 ⊂ X_R is nonempty and open with Λ_{R′} ≤ m on 𝒪, then E∩𝒪 is nonmeagre.*
2. **(C_σ).** *If 𝒪 ⊂ X_R is open and E∩𝒪 is nonmeagre, then E_t∩𝒪 is nonmeagre.*
3. **M4′.** The signed form of [RR] 3.3 for x ∈ E_t, with "enclosure" in place of "enclosure of diameter < 1/m" in (b) and in Γ_{l,m}. (The graph of this set stays closed, by the same proof. M4 of [RT] 2.6 is sufficient.)

### 7.2 Strong censorship (class X, X = 𝒟)
1. **(C_σ)** and 2. **M4′**: as in 7.1, on 𝒟.
3. **M6°.** *Let (U,O,K) be a bad triple whose contacts have unbounded trace. Then one d ∈ U has an end e with 0 < |a| ≤ M such that more than 1% of O consists of seeds with finite lifetime and trace unbounded in e, and:*
 - *a function v on {v ≥ v₀, r ≥ r₁}, nondecreasing on future causal curves, with {r = r₁} as the only future exit; (Comp);*
 - *if |a| < M: (Set°), with constants uniform in n;*
 - *if |a| = M: complete null infinity, complete horizon generators, section areas that tend to the Kerr area, and M_f ≤ m_B(u) for every retarded time u (one final hole).*
4. **M7″.** As in [S] 3.1, for one final hole. For several final holes: M7′ of [T3].
5. **M8\*.** Three parts:
 - *(i)* as in [S] 4.3;
 - *(ii)* **(Enc):** *there is no bad triple with near contacts such that for a residual set of d ∈ U every contact point has a past set that is enclosed (not unenclosed in the sense above);*
 - *(iii)* *there is no bad triple whose contacts have compact trace and unbounded time separation from Σ.*

For class C² the contacts in (Enc) are null.

---

## 8. Lines that must change

**TOP_DOWN_3.md** (in addition to the changes of [RT] 5):

| line | change |
|---|---|
| 13 (d), 15 | strong class X: "5 listed statements (7 by parts, as before)" |
| 94 | delete "of diameter < ε", or use version B of 1.4. Add "near" to the definition. Delete "singular" |
| 96, 97 | "contains" is correct. Add: a visible TIP is not known to be near |
| 111 | (C_σ): "near" in place of "singular TIP with compact trace". Without it the statement is false for some closed Σ |
| 113, Lemma A (ii) | add: the end of a tower is near |
| 121 | Theorem L: "near TIP"; delete "at arbitrarily small scales", or use version B |
| 151 | M4: "near" |
| 165, 167 | M1′ must supply a **near** end. "M1 implies M1′" needs this as an additional clause of M1 |
| 168 | "enclosed at small scales" → "enclosed" |
| 169 | equivalence unchanged, with the near form |
| 175 to 178 | add M7″ as the finite-time target, equivalent on bad triples given M6° |
| 180 | M6 → M6° (7.2); say that the two are not comparable |
| 182 | M8′ → M8\* with three parts |
| 184 | M9: contained in (Enc), given (C_σ) and M4 |
| 194 | "generic singular ends" → "generic near ends" |
| 201 to 206 | Theorem T-S: division into near, compact trace and not near, unbounded trace |
| 241 to 253 | class X: 5 listed, 7 by parts; both: 6 listed; add the sentence "no reduction in content" |
| 263 | Problem O: the end is near by definition of a tower; no change |
| 504 | M9 as above; M8′ → M8\* |

**STRONG_REDUCTION.md:** lines 9, 13 (0.1: "at arbitrarily small scales"), 17 (0.5), 23, 39 (use Proposition A), 46 (σ ≥ 2), 67, 78 and 85 (chords, adaptive path, 2.2), 87, 100, 148, 154, 159, 178, 189, 208 to 215, 237 to 244, 255, 298 ("nonflat Kasner or no repeated direction" is correct), 310.
**REVIEW_TOWERS.md** 2.6: "near" in (C_σ), M4, Theorem L, Proposition 4. Row 21: the diameter has no content. **REVIEW_REVERSE.md** 1.3, 3.3: the same; add the index m for d(Σ,·) ≤ m.
**lean/Towers/Main.lean:** docstring of `End` only (1.5).
**ESTABLISHED.md:** no entry is refuted.

---

## 9. Published statements used

- **gr-qc/0303045** (Andersson–Moncrief), main theorem, TeX read: *"Let (M,γ) be a compact hyperbolic 3-manifold and assume that (M,γ) is rigid … Assume that (M,g⁰,k⁰) is a CMC vacuum data set with (g⁰,k⁰) ∈ H^s×H^{s−1}, s ≥ 3 … Then there is an ε > 0 so that if"* the rescaled data are ε-close to (γ,γ) in H³×H², *"(M̄,ḡ) is future causally geodesically complete."* Also: *"The class of rigid hyperbolic 3-manifolds … is non-empty."* The step from CMC data to all nearby data is mine (implicit function theorem).
- **gr-qc/0403042** (Beig–Chruściel–Schoen), TeX read: *"𝒱 is of second category in a neighborhood of (K₀,g₀)"*, with *"a set is of second category if it contains a countable intersection of open dense sets"*. So their term means **residual**, and the use in [S] is correct. The topology is C^{k,α}. It is not needed after 4.4.
- **gr-qc/0301073** (Chruściel–Delay), TeX read: *"if g and K are smooth, then smooth solutions can be obtained by using the exponentially weighted spaces … one should choose the cut-off function χ to be constant in a neighborhood of the boundary of the annulus"*. This is the reason for the gap in 4.4.
- Bernal–Sánchez gr-qc/0512095: through [RT], not opened. Penrose's compactness argument and the Carter form of the Kerr metric: standard, the second checked symbolically.

## 10. Not checked, and likely places for an error
1. Not checked: the proofs of SLAB_FULL; [C] 2.7, 2.8 beyond one reading; SCC_DENSITY; MARGIN Theorem 5, used in [S] 2.4; the table of [S] Section 7 beyond its agreement with the reviews that I read; prior work on Proposition 2.
2. Lemma B: the smoothing near ∂Ω, where the slope 1−δ must be kept, is described in words only.
3. 2.2 is short. The point to test is step 2, that surfaces built from two different sequences both consist of reached points.
4. Proposition A uses "singular TIP = TIP". If a later file gives "singular" a stronger meaning, (C_σ) is a different statement and Theorem 1 of [RR] must be proved again.

## 11. Count
**Weak censorship (Definition W): 3 — M1′, (C_σ), M4′, all for near ends. Unchanged.**
**Strong censorship (class X): 5 listed — (C_σ), M4′, M6°, M7″, M8\*; by parts 7, the same as before. No reduction in content.**
