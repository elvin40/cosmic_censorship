# Referee report: BIFURCATION.md (Cauchy horizon near two-ended Kerr, including the bifurcation sphere)

31 December 2026. One referee (AI). No Lean check, no human reader.
Abbreviations: [B] BIFURCATION, [F] SLAB_FULL, [C] SLAB_CAUCHY, [Int] KERR_INTERIOR, [Den] SCC_DENSITY, [TD2] TOP_DOWN_2, [DL] arXiv:1710.01722, [H] arXiv:2606.28253, [S] arXiv:2609.40068.
Read in TeX source: [DL] Section 4 (norms, Theorems 4.2 and 4.24, remarks), "Completion of the bootstrap argument", the maximality proposition, Appendix A (statements used); [H] Theorem 13.1, its remarks and full proof, the two tame-estimate statements, the exterior smallness statement; [S] main theorem and constants.
Script: `review_bifurcation/check_weights.py`, `.log`. I also ran the author's script again: identical output.
Verdict words: **holds** / **holds after repair** / **fails** / **not checked**.

## 0. Result

1. **The estimates near the corner are carried out, not only asserted.** But [B] does not extend the Dafermos–Luk bootstrap. It extends the different, shorter scheme of [F] (exponential growth at top order, then descent). [DL] is used only for existence in the two arms. I went through every weight and found no line that fails. Theorem 1 holds, given data (D_ω) on Σ₀.
2. **Theorem 2 and Lemmas 3, 4, 5 hold.** Almost no timelike geodesic ends on the bifurcation sphere.
3. **Lemma 7 fails as written at one sentence** ("the function r is convex along ξ"). The repair is short.
4. **Theorem 3 holds after repairs, conditional on [H].** Two inputs are missing in its list: the repeated Nash–Moser argument (repair in Section 3), and the change of slice for boosted ends (outline only).
5. **One conclusion is too strong:** "strong censorship near two-ended Kerr is now based on M6 only". (Set₂) does not follow from M6.

**Implication:** the Cauchy horizon near two-ended rotating Kerr is controlled as a whole, and no part of the boundary escapes the category argument. **Verdict: good for the near-Kerr item; neutral for the conjecture.**

---

## 1. Table

| step of [B] | verdict | reason or repair |
|---|---|---|
| 1, quotations of [DL] | **holds after repair** | Theorem 4.24, its norms, u_f ≤ −1, the announced theorem, and "is not necessary" are quoted correctly. **One wrong attribution**, Section 2.1 |
| 1, no published proof of the announced theorem | **consistent** with one search of mine | not a proof of absence |
| 2.1, reference in the corner | **holds** | Section 2.4 |
| 2.1, formula (2.1) | **fails outside the corner** | in the right arm log Ω² = −κ₁(u+v)+O(1). (2.1) differs by (κ₁−κ₂)u, unbounded as u → −∞. State (2.1) for u,v ≥ −C. The later uses are of this kind |
| 2.2, (D_ω) | **holds** | hypothesis, symmetric under exchange of the ends |
| 2.3 items 1, 2 | **holds**, given [H]; standard steps not written | gauge change and Cauchy stability, uniform by translation. Boost: Section 3.2 |
| 2.3 item 3, smallness in J derivatives | **holds after repair**, given [H] | Section 3.1 |
| 3 step 1, weight 𝖣 | **holds** | Section 2.2 |
| 3 step 2, arms | **holds** | Section 2.3 |
| 3 step 3, data for the corner | **holds** | Section 2.4 |
| 3 step 4, corner | **holds** | Section 2.5 |
| Theorem 1, "the development is 𝓡" | **holds after repair** | maximality is not argued. Section 2.6 |
| Theorem 2, items 1 to 3 | **holds** | Section 4.1 |
| Lemma 3, Lemma 4 | **holds** | equations derived again, Section 4.2 |
| Lemma 5 | **holds** | Section 4.3 |
| Corollary 6 | **holds** | S_i by u_∞ ≤ i; C(i) grows slowly with n |
| Lemma 7 | **holds after repair** | Section 5 |
| Theorem 3 | **holds after repairs, conditional on [H]** | Section 6 |
| Theorem 4 | **holds** as an implication | (P) at one datum of each open set is sufficient |
| 6.1 item 1 | **holds** for data with (P) at both ends | the statement on M2 to M4, M7, M9 is right near two-ended Kerr |
| Proposition 8 | **holds** | the u-length [u_f,U′] is finite, ‖χ̲‖ ∈ L¹, and the iteration (5.3) of [F] uses nothing else |
| 0 and 6.3, "only M6" | **fails as written** | Section 7 |

---

## 2. Theorem 1, checked weight by weight

### 2.1 What [DL] supply
- [B] says that the Kerr bounds of Appendix A are "valid on all of {u+u̲ ≥ C_R}, no sign condition". For Ω_K, b_K, and ∂_{r_*}log Ω_K this is what is printed. **For the Ricci coefficients it is not:** the proposition on higher angular derivatives of χ̲, χ, ζ, ω̲ is stated on "{u+u̲ ≥ C_R, u ≤ −1}".
- *Repair, one line.* In the co-rotating angle all Kerr quantities depend on (s,θ) only. Each point with s ≥ C_R has the same s as a point with u ≤ −1. So the restriction can be removed.
- The norms in [DL] do contain |u|^{1/2+δ} with u ≤ −1 as standing assumption. Their proof does not extend to u → ∞ without change. [B] does not claim that it does.

### 2.2 The weight 𝖣(u,v)
- (i) The interval [C_R−u,v] grows in u and in v. So 𝖣 is nondecreasing in both variables. This is all that Lemma 4 of [F] needs to take 𝖣 out of ∫du and ∫dv.
- (ii) follows from ⟨x+y⟩ ≤ ⟨x⟩⟨y⟩. The polynomial ⟨s⟩^{1+δ} is multiplied by e^{−3κs/4} or e^{−κs/2} each time it occurs. Correct.

### 2.3 Arms: every use of a weight in [F] Sections 3 and 4

| place in [F] | weight used there | in [B] | check |
|---|---|---|---|
| Lemma 3, data | 𝔇 ≤ Cs^{1/2}𝖣(u) | data in the past of (u,v) ≤ Cω𝖣(u,v) | holds, by definition of 𝖣 |
| Lemma 3 (c), ϵ₁ | \|u_f\|^{−1−δ/2} | ω^{1/2} | C_Jϵ₁ ≤ 1 for ω small. λ₂ is unchanged |
| Lemma 4 step 1, δη | ∫‖X′,∇⁰b′‖dv ≤ C | integral over v ∈ ℝ | at fixed u: ∫(e^{−κs}+ω^{1/2}⟨v⟩^{−1−δ})dv ≤ C |
| step 2, δ(χ̲,ω̲) | 𝖣(u) constant in v | (i) in v | small coefficient C/(μκ)+Cω^{1/2}/ρ |
| step 3, δ(X,b,H) | 𝖣(u) increasing | (i) in u | same |
| step 4, δI, δϕ | smallness from step 2 | same | order of the steps is kept |
| Section 4 step 3, decay of δ(χ̲,ω̲) | \|u\|^{−1−δ} | sources ≤ Cωe^{−κs/2}⟨u⟩^{−1−δ}; δX·χ̲_K ≤ Cωe^{−3κs/4}𝖣; X′·δχ̲ by Gronwall | ≤ Cω⟨u⟩^{−1−δ} |
| same, δ(X,b,H) | v^{−1−δ} | X_K·δχ̲ ≤ Ce^{−κs/2}ω⟨v⟩^{−1−δ} by ⟨v⟩ ≤ ⟨u⟩⟨s⟩ | ≤ Cω⟨v⟩^{−1−δ}, also for u ≫ 0 |
| step 4, ϖ, curvature | sources integrable | same | ω̲ → κ/2 is not integrable, but it does not occur on the right side of any equation of (T) |

- *Symmetry.* The left arm uses the gauge ∂_uθ = 0, not its mirror image. This is legitimate: X = ½𝓛_Lγ and χ̲ = ½∂_uγ have the same role, 𝐚 and 𝐚̲ are the coordinate components in the L and ∂_u directions, and (S), (T) contain no asymmetric weight. The mirrored [DL] theorem is used for existence only; a change of θ constant along ∂_u is regular at each finite distance.
- *Existence.* The shift (u−c,v+c), c fixed, puts the arm into u′ < u_f. The energy is ≤ C(c)ω². [DL] 4.24 allows every C_R and δ > 0. Correct.
- *Finiteness of 𝖭_j before the argument starts.* In each arm {v ≤ v_f} or {u ≤ u_f′} is compact. Correct.

*Independent test of the scheme.* `check_weights.py`, part 1: a linear model of (T) at fixed angular frequency k, with the terms that lose derivatives (k²I, kη with factor e^{−s}; kX in the η equation), on {s ≥ 0} with u and v up to L = 10, 20, 40. For k = 2 sup ⟨u⟩^{1+δ}|δχ̲| = 1.698, 1.698, 1.698; sup ⟨v⟩^{1+δ}|δX| = 1.666, 1.668, 1.668; |δI|, |δη| bounded. The script of [B] does not test derivative loss; this model does, but it does not test uniformity in k or the nonlinear terms.

### 2.4 Reference and matching (different end parameters)
- An affine change ũ = 1+μ(u−1) gives dũ = μdu. So Ω², χ̲, ω̲ are multiplied by μ = κ₂/κ₁, and X, b, I, H, ϖ, η are unchanged. ω̲_ref → κ₂/2. Exact vacuum solution in the same gauge. Correct.
- On v = 1: −κ₂(u+1)+κ₂(u−1)+2κ₁ = 2(κ₁−κ₂), for all u. All other components are smooth in (e^{−κ_bs},θ,b). ϖ differs by O(κ₁−κ₂), and no line needs its decay. Correct.
- The rotation between the two co-rotating angles is constant in u, because ∂_uθ = 0 in both. So it is O(ω) on all of v = 1. [B] does not give this reason.
- *Test (part 2, axis of Kerr, M = 1, a = 0.6).* With the rescaled ũ, sup over 1 ≤ u ≤ 120 of |δlog Ω²|/ω is bounded by 1.1. Without rescaling it is about 3000: linear growth in u. The reference is necessary and sufficient here.

### 2.5 Corner
- *Orders.* Arms: all components in C^{m−3}, m = J−4−2N. Corner: J_c = m−3, m′ = J_c−4−2N = J−11−4N. J_c ≥ 4N+30 gives J ≥ 6N+37. Correct.
- *Lemma 3 on a rectangle.* The fluxes on u = 1 (P) and v = 1 (Q) are data; both are O(ω²(1+s)).
- *Descent with 𝖣 = 1.* Quantities with an 𝓛-equation start on v = 1, those with a ∂_u-equation on u = 1. The components with a decay requirement are the ones that have decay there. No mismatch.
- *Sharp step.* The sources are ≤ Cωe^{−κ(u+v)/4}. Their v-integral is ≤ Cωe^{−κu/4}, their u-integral ≤ Cωe^{−κv/4}. Both are below the required weights.
- *Continuation.* [DL] Proposition 15.3 gives the full length of one cone and a short length of the other. For fixed u₁ this is enough.

### 2.6 Maximality (missing line)
Suppose the maximal development contained a boundary point p of 𝓡. Then J⁻(p)∩Σ₀ is compact. Points q ∈ 𝓡 near p have the points v′ = v(q) and v′ = C_R−u(q) of Σ₀ in their past. So u, v stay bounded, and p ∈ 𝓡. Contradiction. This is the argument of the maximality proposition in [DL].

**Theorem 1 holds, given (D_ω), [DL] 4.24, Luk 1107.0898, and [F] Lemmas 1 to 4** (one earlier report; I used their statements and followed their proofs for the changes above).

---

## 3. From Cauchy data to (D_ω)

### 3.1 Smallness in J derivatives (the author's weakest link)
*What [H] states.* h ∈ H_b^{∞,…}, and "|b−b₀| and |𝗌| small". No smallness of h in any norm is in the conclusion. [B] reports this correctly.
*What the proof gives.* "we can find a small U ∈ 𝔇^∞ such that P(Ψ(U)) = 0, provided P(Ψ(0)) is sufficiently small in 𝔅^∞ with respect to some fixed high-regularity norm". The formula that [B] quotes is from the corollary on forward solutions. The one that the iteration uses is ‖U′‖_k ≤ C_k(‖f‖_{k+d}+‖U‖_{k+d}‖f‖_d), "for d large enough, and for all k".
*Gap in [B].* "They stay true for each larger d" is right, but it does not say why U is small in a high norm.
*Repair.*
1. In the theorem of Saint Raymond the iterates stay in a ball ‖U‖_{3d} < δ, d the loss of derivatives, δ any radius on which the tame estimates hold. The estimates stay valid if (d,δ) is replaced by (d′,δ′), d′ ≥ d, δ′ ≤ δ. The decay weights and index sets are fixed before d.
2. For given J and ω choose 3d′ ≥ J+C and δ′ small. The solution then has ‖U‖_{3d′} ≤ δ′ if P(Ψ(0)) is small in a norm that depends on d′. Φ and Ψ are tame with Φ(0) = 0, so h has J derivatives of size ≤ ω.
3. The part before ft_* = 2: [H] states exactly this form of smallness for the exterior solution: "given any k ∈ ℕ and ε > 0, there exist k₀ ∈ ℕ and ε₀ > 0 such that …" the data norm of order k₀ below ε₀ gives the solution norm of order k below ε.
4. The solution U may depend on d′ (the right inverse is not unique). This is harmless: the development is unique up to isometry, and (D_ω) is asked for one fixed J.

So this link is not an additional assumption beyond [H]. It is an additional use of the *proof* of [H]. **Holds after this repair.** I quote the theorem of Saint Raymond from memory; I did not open that paper.
The second source is quoted correctly ([S]: 𝔑^{(Sup)}_{k_large}+𝔑^{(Dec)}_{k_small}+|a_∞−a₀|+|m_∞−m₀| ≤ Cε₀), and its change of gauge is an outline, as [B] says.

### 3.2 An input that [B] does not name
𝒟_w contains Kerr ends with small boost and shifted center. A boost changes the metric at order r^{−1}, and [H] Theorem 13.1 requires r^{−1−ε₀}. [C] 3.4(a) treats this by a change of slice near spatial infinity, in outline. Here the new slice must also be small **in d(J) derivatives**. I expect this: the region {|t| ≤ cr} is a finite time after scaling, and [H] has an exterior theorem with boosted background and data. It is standard, but it is not written. It must be listed with Theorem 3. One cannot avoid it by asking for zero boost, because the gluing step changes the ten parameters.

---

## 4. Theorem 2 and the geodesics

### 4.1 Theorem 2
- f(u) ≤ C(e^{−κ(u+v₁)}+⟨u⟩^{−1−δ}) is integrable on [−v₁+C_R,∞). For u > 0, Ω² ≈ e^{−κ₁v−κ₂u} ≤ Ce^{−κs}. So (5.3) of [F] and its iteration with N > λ₂/κ hold up to u = ∞ with the same constants.
- ω̲ has a nonzero limit as u → ∞. In (S) it is a bounded coefficient and enters λ₂. In (T) only δω̲ and ∇⁰ω̲ occur. So it does no harm.
- Lemma 5 of [F]: ∫_{u_R}^∞|r|du ≤ C(e^{−κR}+v_n^{−1−δ})ε. ∂_uδX̂ is integrable, so the limit u → ∞ in (4.1) exists.
- "The corner needs only ∫sup_v‖χ̲‖du < ∞ and X → 0": correct for the *lower bound*, given Theorem A. Theorem A itself needs also ∇⁰ω̲ ∈ L¹(du), the exponential bound of Ω², and a bounded background with k+1 derivatives.
- No new pulse: correct for {v = ∞}. For {u = ∞} the pulse from the left end and the mirrored gauge are needed, as [B] says.

### 4.2 Lemmas 3 and 4
For −4Ω²u̇v̇ the Euler–Lagrange equations give d log ξ³/dt = 2ω̲ξ³ and d log ξ⁴/dt = −2ω̲ξ³, ξ³ = u̇, ξ⁴ = Ω²v̇. So ξ̂³, ξ̂⁴ satisfy equations with the integrable coefficient 2ω̲−κ₂. The other terms: |ξ̸| ≤ ξ̂³+ξ̂⁴; ∫e^{−κ₂u₊}du and ∫Ω²e^{κ₂u₊}dv are bounded; |χ̲||ξ̸|²/ξ⁴dt ≤ 4|χ̲|du; |χ||ξ̸|²/ξ³dt ≤ 4|X|dv. **Holds.** One line should be added to Lemma 4: if u, v stay bounded, the proper time is finite because u̇ ≥ c.

### 4.3 Lemma 5: is the measure really zero?
**Yes.** I checked each factor.
1. ẋ = −κ₂ξ̂³ and ẏ = −κ₁e^{−κ₁v−κ₂u}Ω^{−2}ξ̂⁴ are bounded along the whole geodesic, not only near the end (entry data are in a compact set, Ω^{−2} is bounded where u, v are bounded). So x, y ≤ C(T−t), uniformly on A.
2. Volume of {x,y ≤ Ch}: ∫Ω²du dv ≤ C∫∫dx dy = Ch².
3. Invariant velocity measure dξ³d²ξ̸/ξ³ on ξ̂³ ∈ [c,C], |ξ̸| ≤ C: bounded, because it is invariant under the scaling of ξ³.
4. (z,h′) ↦ ξ_z(T−h′) is injective (each geodesic meets Σ once), and the flow preserves the Liouville measure. T is semicontinuous, so the set is measurable. The measure is hμ(A).
5. So hμ(A) ≤ Ch². A set of seeds of positive measure contains a compact subset of positive measure. **Holds.**

*Control:* on exact Kerr the condition is one equation between E and L (codimension one). The estimate μ ≤ Ch agrees with this. For one horizon alone the volume is Ch, and no conclusion follows, as [B] says.

---

## 5. Lemma 7

- *Failing sentence:* "For e ≥ Λ the function r is convex along ξ". False: a radial outgoing timelike geodesic of Schwarzschild has r̈ = −M/r² < 0 for every energy.
- *Repair.* Only critical points matter. If ṙ = 0, r ≥ R, and e ≥ Λ, the angular speed is close to one, so r̈ ≥ e²/(2r)−C(M+ω)e²/r²−Cωe²/r > 0 for R large and ω small. So each critical point is a strict local minimum. An excursion into r ≥ R with e ≥ Λ has at most one, and after it leaves r = R outward it does not return. This is the conclusion that [B] uses.
- *Case e < Λ at the exit.* The speed is bounded away from one while e ≤ 3Λ, so ⟨U⟩ ≥ ct, and ∫|∂_tg|dt ≤ Cω along the path. This is the reason for "e ≤ 3Λ until it returns"; it is not stated.
- *Growth t^{Cω}.* It needs |∂_tg| ≤ Cωr^{−1}⟨U⟩^{−1} near null infinity **without a logarithm**. With r^{−1}log r the bound would be exp(Cω log²t), and ∫dt/e could converge. [H] gives index (1,0) at null infinity and places the logarithm t_*^{−1}log t_* on supp dχ_𝒦, where r ≈ t_*. There ∂_tg = O(t^{−2}log t) is integrable. So the use is correct, but the proof must say it.
- *Step 1.* The coefficient A is −g(ξ,K) near the horizon, up to c₀B, and is bounded by G. The generator component B obeys the redshift inequality. Correct sign. The perturbation of the Carter constant is cubic in ξ, so dG²/dt_* ≤ C‖h‖_{C¹}e². Correct.

**Holds after repair.**

---

## 6. Theorem 3: logic of the category argument

- *Does meagreness follow from the two one-sided results plus the corner?* **Yes, and this is a second proof.** If d has a class-X extension, [Den] gives a set of seeds of positive measure with J < ∞. By Lemmas 7, 4, 5 almost all of them lie in S_R(d)∪S_L(d). So d is in E_R or E_L, where E_R (E_L) is the set of data for which a positive-measure subset of S_R(d) (S_L(d)) has J < ∞. (P) for S_R and S_L at each d ∈ 𝒱 and [Int] Theorem 2 make E_R and E_L meagre. The union of two meagre sets is meagre.
- *Needed for this:* (P) for **all** of S_R(d), u_∞ < ∞, and not only u_∞ < u_f. This is Corollary 6. The old one-sided results with u < u_f plus Lemma 5 would **not** suffice: the seeds with u_f ≤ u_∞ < ∞ have positive measure.
- *Direct proof in [B].* Numbers: E ⊂ F with ¾; one side has ≥ ⅜; for large n one t has J > K on > ¼. F permits at most ¼. Contradiction. Correct. (P) is applied at every d ∈ U, so (S′) at both ends of every d ∈ 𝒱 is used; [H] supplies it.
- *"Any boundary point".* The theorem excludes the whole extension, so there is no boundary point left, also not one on the bifurcation sphere. The reason is [Den] 2.1: each extension, wherever it is attached, is reached by a positive-measure set of seeds. For a generic d this set is empty up to measure zero. No statement on single points is needed. **The words "for u < u_f" and "reached by geodesics that end on CH(d)" can be removed.**
- *Smaller classes.* Lipschitz and C² extensions are class-X extensions, so the statement is trivial for them.
- *Past.* (h,k) ↦ (h,−k) with a reflection of φ preserves neighborhoods of two-ended Kerr data. Correct. The two exceptional sets have a meagre union.
- *Space.* Unchanged: 𝒟_w is meagre in 𝒟. Theorem 3 says nothing on 𝒟.

---

## 7. What is too strong

1. **"Now based on M6 only"** ([B] 0 and 6.3). (Set₂) asks for settling at *both* ends, in a dense set, with (D_ω) for a small fixed ω₀ in about 6N+37 derivatives, and the conclusion of Lemma 7. M6 of [TD2] gives (Set) at one end, without smallness, and only for a bad triple. So (Set₂) is not a consequence of M6. [B] 6.3 mentions the difference after the table, but the table and the bold answer in Section 0 omit it. Correct form: "**on (Set₂), a quantitative form of settling that M6 does not imply**".
2. Table row "near two-ended Kerr, 𝒟_w: none; input [H]": add "and its proof (3.1), and the change of slice for boosted ends (3.2)".
3. The script of [B] is a spherical matter model. It supports (2.1) with two rates only. [B] says so.

---

## 8. The strongest statement that I would sign

> **A (interior).** *Let 0 < |a₀| < M₀, C_R ∈ ℝ, δ > 0. There are J, ω₀, C such that smooth vacuum data on Σ₀ ≅ ℝ×S² that satisfy (D_ω), ω ≤ ω₀ (ends asymptotic to Kerr(b₁), Kerr(b₂), |b_i−b₀| ≤ ω, rate ⟨v⟩^{−1−δ}, J derivatives) have the maximal future development {u+v ≥ C_R}×S² in double null gauge, with (3.1), (3.2). In particular sup_v∫‖χ̲,∇⁰ω̲‖du+sup_u∫‖X,b,H‖dv ≤ C, and the metric stays Cω-close to the reference up to the bifurcation sphere. Almost no unit timelike geodesic ends on that sphere.*

Inputs of A: [DL] Theorem 4.24 (existence), equations (3.2)–(3.6), Appendix A; Luk 1107.0898; [F] Lemmas 1 to 4 (one earlier report). No 2026 preprint.

> **B (Cauchy data).** *Assume [H] Theorem 13.1 in the form of Section 3.1 (J-derivative smallness, from its proof), and the change of slice for ends with small boost with smallness in finitely many derivatives. Then in 𝒟_w at both ends, w = 3+ε₀, in a neighborhood of two-ended Kerr(b₀), 0 < |a₀| < M₀, the data whose maximal development has a future or past extension with continuous metric and L²_loc connection form a meagre set.*

Inputs of B: A; [F] Theorem A, Lemmas 5, 7, 8; [C] with the repairs of REVIEW_TWO_LINKS; [Int] Proposition 1 and 4.2; [Den] Section 2; exterior gluing; Lemma 7 with the repair of Section 5.

> **C (implication).** *Theorem 4 of [B] as stated, from (Set₂).*

**Weakest link:** still [H], now including its proof. Next: the unwritten change of slice (3.2).

**Closes / does not close:** *the first theorem of [TD2] 7.2 for M8 **closes** (statement A, from data on Σ₀ inside the hole, without a preprint; for Cauchy data conditional on [H]). M8 itself does not close.*

---

## 9. Changes in other files (proposals; not made)

**ESTABLISHED 6.3 must change** (line 69), now that a second reading exists:
- "The part u ≥ u_f of the Cauchy horizon stays open" → "stays open except near two-ended Kerr (BIFURCATION, REVIEW_BIFURCATION)";
- at the end, "for u < u_f only" → add: "Near two-ended Kerr, in the fast-tail space at both ends, the restriction u < u_f and the restriction on the geodesics are removed: data with any class-X extension are meagre, conditional on Hintz's preprint, including high-order smallness from its proof, and on a change of slice for boosted ends (outline). The interior bounds up to the bifurcation sphere use no preprint."

**TOP_DOWN_2 must change:**

| line | change |
|---|---|
| 86 | 5.1.5: near two-ended Kerr the whole Cauchy horizon, all class-X extensions |
| 162 | S(d): replace u_f(d) by U_*(d) (Proposition 8) |
| 277 | M8 (i): "the parts u < u_f" → "u < U_*" |
| 282 | "a neighborhood of the bifurcation sphere remains" → closed near two-ended Kerr |
| 283 | "The part u ≥ u_f" → "the part u ≥ U_*, away from two-ended Kerr" |
| 333 | M8, "(u ≥ u_f, one-ended)" → "(u ≥ U_*, one-ended)" |
| 387 | "Part u ≥ u_f open" → open except near two-ended Kerr |
| 559 | first theorem done; the next one becomes the target |
| 568 | delete "the near-Kerr part of M8" |

The number of assumed lemmas in [TD2] 4.2 does **not** change. M6 should not be described as sufficient near two-ended Kerr; add (Set₂) there as a separate first target.

**BIFURCATION.md:** restrict (2.1) to u,v ≥ −C; correct the statement on [DL] Appendix A; add 2.6, 3.1, 3.2; replace the convexity sentence in Lemma 7; correct "M6 only".

## 10. Not checked
1. The proof of [H] beyond Section 13, and the paper of Saint Raymond.
2. [F] Lemmas 1 to 3 and [C] Section 2 from the start: I rely on the two earlier reports.
3. The change of slice for boosted ends, and the gauge change from [H] to Σ₀, which is not written anywhere.
4. [S] beyond the statement.
5. The vacuum equations numerically: my model is linear, at two frequencies.
6. Prior work: one search. No priority statement.
