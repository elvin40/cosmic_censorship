# Two approaches to smooth spherical weak cosmic censorship, combined (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, zero cosmological constant, characteristic data on a complete outgoing cone with regular center. One author, no second reader. Script and log: `synthesis/`.
Body 1 = the files in `feedback/`. Body 2 = the files in `cosmic_censorship_astra/` (rounds 1 and 2, and Theorem 27 of round 3).
Labels: PROVED (argument here, from the named inputs), CONDITIONAL, NUMERICAL (double precision, not certified), FORMAL, CITED, REFUTED, OPEN. "PROVED" never means more than "proved if the named inputs are correct". Several inputs have no outside referee.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Smooth weak censorship is not closed.** The two bodies do not cover complementary cases. The remaining case is stated in Section 7. | – |
| 1.2 | Theorems 1, 12, 14, 18, 20, 21, 23, and 27 of Body 2: I found no failing line. They depend on the preprint arXiv:2612.33501. | Section 2 |
| 1.3 | **Theorem A (density is sufficient).** The untrapped singular data with first singular label at most R form a *closed* set P_R. So, in C^k, in C^∞, in W^{1,q}, and in little Hölder spaces, "each P_R is nowhere dense" is equivalent to "the complement of ∪P_R is dense". If so, weak censorship holds for a residual set of data. | PROVED (Section 4) |
| 1.4 | **Theorem B (finite regularity).** An open set of smooth data in ∪P_R exists if and only if an open ball in C^k exists in it, for some finite k. An open ball in a little Hölder space or in W^{1,q} would also give open sets of smooth data. | PROVED (Section 4) |
| 1.5 | **Theorem C (record times).** Outside one closed nowhere dense set for each R, every smooth untrapped singular datum has this property: the running maximum of b(t) = t − γ(t) grows at least like t/(k+1) − C log t, for some finite k. So the smooth collar of DRIFT.md, with a fixed width, exists on a set of times of positive lower density. **No amplitude ordering and no blueshift gap is assumed.** | PROVED (Section 5) |
| 1.6 | So the open case 6.1.2 of DRIFT.md, "mean blueshift near 1", is removed in the sense of Baire category. | PROVED (5.4) |
| 1.7 | **Theorem D.** Outside the same sets, no smooth singular datum has slowly varying cone data in the sense of DRIFT.md Theorem 4, unless the cone mass ratio tends to 0. This includes a mass ratio that drifts to 1. | PROVED (5.5) |
| 1.8 | **Theorem E (measure form of Theorem 14).** For every p > 0, the naked data with sup_t[γ − pB − (5p+½)log N] = ∞ are *shy* in C^{j,β}, j+β < p. This removes the hypotheses (H2), (H3), and p < 1/20 from WCC.md Theorem 3. | PROVED (Section 6) |
| 1.9 | Exterior bumps cannot replace the amplitude ordering for smooth data. If b grows at least linearly, every smooth exterior change is harmless near the past cone. | PROVED in the collar (3.3) |
| 1.10 | The single missing statement: every smooth untrapped singular datum is a limit, in C^∞, of data outside P_R. An unstable direction *inside* the past cone is necessary, and it must grow for an unbounded time. | OPEN (Section 7) |

1.11 **Plain meaning.** Body 2 destroys a naked singularity with a small bump placed just outside it. For smooth waves this works only if the blueshift is extremely strong. We show that, apart from a negligible set, a smooth naked singularity must therefore have moderate blueshift again and again, and at those times our smoothness estimates apply. We also show that it is sufficient to approximate each smooth naked singularity by good data. We cannot do this in general: the change must come from inside, and nobody has shown that it always grows.

## 2. Referee report on Body 2

2.1 **Common setting.** X = locally absolutely continuous f = rφ_v on [0,∞), f(0) = 0, with norm ‖f′‖₁ + ‖f/v‖₁ + ‖f‖₂; r = v/2 on the first cone. Completeness is defined with the affine length of ingoing rays far out.

2.2 **External inputs of all of them.** arXiv:2612.33501 (An–Chen–He): local theory, uniqueness, stability for absolutely continuous data, and extension if the blueshift exponent is finite on the last cone. I did not check that preprint.

| theorem | what I checked | first failing line | probability correct, given the inputs |
|---|---|---|---|
| **1** (variance bound: standard deviation of θ/κ at most 10 on an untrapped strip that reaches inner radius 16w) | every line and constant. I get 0.555 + 1.39 + 3.05 + √17 = 9.12 < 10 | none | 96 % |
| **18** (reduction: incomplete ⇒ last escaping label U = first singular label V; completeness ⇔ ∫a_∞ = ∞) | all steps | none | 90 % |
| **20** (closure of incomplete data has empty interior in X, and in X with critical fractional norms) | 20.5 to 20.7 line by line; 20.3 and 20.4 for consistency | none | 89 % |
| **12** (difference of two untrapped continuations) | all steps, both choices of width | none | 90 % |
| **14** (off a closed nowhere dense set in W^{1,q} or C^k: G ≤ βB + (5β+½)log N + O(1)) | all steps | none | 89 % |
| **21** (fixed past: open ball of incomplete continuations, or the bad closure meets each line in one direction at most once) | 21.1 line by line; 21.2 read | none in 21.1 | 87 % (21.1), 82 % (21.2) |
| **23** (W^{1,q}, little Hölder: off a closed nowhere dense set, 2m/r exceeds a universal threshold arbitrarily late) | (23.3) to (23.8) and the two absorption steps, line by line | none | 88 % |
| **27** (round 3: ∫(P_d − 1 + d)dt is bounded below for incomplete C¹ data) | derived (27.2) again from the field equations; 27.3; 27.4 | none | 91 % |

2.3 **Remarks on scope.**
- 2.3.1 Theorem 20: the bump has fixed amplitude τ and width h → 0. It is small in X because ‖f′‖₁ does not see the width. It is not small in W^{1,q}, q > 1, or in C^k. The author says so.
- 2.3.2 Theorem 14 in C^∞: "some finite order β must satisfy the bound". The order comes from the neighborhood, and it can be large.
- 2.3.3 Theorem 21 needs a past with small compactness, small θ/κ on the last cone, and K → 0 (condition 19.1). It says nothing for large compactness.
- 2.3.4 Theorem 23: for data that are Lipschitz at the foot on the past side, small compactness is excluded *without exceptions*. So for smooth data the topological part of Theorem 23 is not needed.
- 2.3.5 Theorem 27 gives an explicit threshold for C¹ data: no incomplete solution has sup 2m/r ≤ u on all late cuts, if 3u − 3log(1−u) < 1, that is u < 0.159.
- 2.3.6 Theorem 28 (small-data amplitude ordering) is not used here.

## 3. Dictionary

3.1 **Symbols.** C = last cone, t = −log r on C, up to a constant.

| Body 2 | Body 1 | relation |
|---|---|---|
| first central label V, foot | v_*, first singular ray | the same |
| terminal cone | past cone C (or N) of O | the same |
| μ = 2m/r, F = 1−μ | μ, N = 1−μ | the same |
| K = λ/F on C | e^{−γ}/(1−μ_C), up to a constant | λ = ∂_vr |
| G = log K(0)/K(t) | γ = ∫a_C dt, a = μ/(1−μ) | **G = γ + log F(t) − log F(0)**. By NOLIMIT.md 3.1, F ≥ g_* > 0, so G = γ + O(1) |
| B = max_{s≤t}(s − G(s)) | running maximum of b = t − γ | up to O(1). Our lag function is D_c(t) = max_{s≤t}(b−cs) − (b(t)−ct) |
| N = 1+t+G | – | ≤ C(1+t), because a_C ≤ A |
| exponent β (W^{1,q}: 1−1/q; C^k: k) | regularity j+β in WCC.md | the same role |
| p in G ≈ pt | mean ⟨a⟩ of a_C | e = p/(1−p). "β = p/(1−p)" of Theorem 21 is our exponent e |
| – | central blueshift K_c(y) = −log ∂_vr at the center | no counterpart in Body 2 |

 Check of the relation for G and of the lag function on two threshold lines at 801 and 1601 rays: identity error 1.3e−3 to 2.7e−3 (`dictcheck.py`, NUMERICAL).

3.2 **Which hypotheses each body removes from the other.**

| hypothesis | removed by |
|---|---|
| (H2) and (H3) in WCC.md Theorems 1 and 3 | Theorem 12: the same comparison with the running maximum B, at the cost of powers of N |
| amplitude ordering (E_c) for the class "mean blueshift near 1" | Theorem 14 with 5.4 below, in the category sense |
| amplitude ordering for growth exponent e > k in C^k | Theorem 14 (nowhere dense) and Theorem E (shy) |
| "trapped sphere ⇒ complete null infinity" (Dafermos) as an input | Theorem 18: a sphere with ∂_vr ≤ 0 on a cone u₀ < V gives U ≤ u₀ < V, and U < V gives completeness |
| small variation theorem of 1993 for weak smooth singular points (LIMITS.md Theorem 6) | Theorems 23 and 27, in terms of 2m/r |
| "no uniform gap from trapping known" (Body 2) | NOLIMIT.md 3.1: 1−μ ≥ g_* on and inside the last cone, always |
| no smoothness statement at the last cone (Body 2) | DRIFT.md Theorems 1 and 2 |
| no classification of limits (Body 2) | NOLIMIT.md 3.4, NODUST.md, LIMITS.md Theorems 3 to 5 |

3.3 **The two theorems on exterior changes agree.** For a smooth change with fixed past, the change vanishes to every order at the foot. If b ≥ ct − C, SMOOTHNOISE.md Proposition 1 says that it has no effect in the collar. Theorem 21 says, for small pasts, that such directions form the first alternative: an open ball of incomplete continuations. So exterior changes give no genericity there. This is not a weakness of the proofs.

## 4. Density is sufficient, and finite regularity is sufficient

4.1 **Definition.** Let V(f) = supremum of the L such that the solution is regular on the closed triangle 0 ≤ u ≤ v ≤ L. P_R = set of f with V(f) ≤ R such that, for every b < V(f), the solution exists on [0,b]×[b,∞) with ∂_vr > 0, F > 0, −r_u > 0. P = ∪_R P_R ("untrapped singular data").

4.2 **Lemma 1 [PROVED; input Theorem 18].** If f is not in P, null infinity is complete.
*Proof.* Let U be the last escaping label of 18.1.
- If V = ∞ and the integral (18.1) is finite, then U < ∞ and a regular triangle extends beyond U. This contradicts 18.4.
- Let V < ∞ and let the strip condition fail for some b < V. While ∂_vr ≥ 0, the solution continues at r > 0 (6.2 of Body 2). So a sphere with ∂_vr ≤ 0 exists on a cone u₀ ≤ b. This cone does not escape, so U ≤ u₀ < V. A regular triangle extends beyond U. By 18.4 the integral is infinite, and null infinity is complete. ∎

4.3 **Lemma 2 [PROVED; inputs 14.2 and 20.4].** P_R is closed in X.
*Proof.* Let f_j ∈ P_R, f_j → f in X.
- *V(f) ≤ R.* If f had a regular triangle on [0,L], L > R, then by 20.4 the f_j would have regular triangles on [0,b] for some b > R and large j. Contradiction.
- *Strips.* Let b < b′ < V(f). By 20.4, V(f_j) > b′ for large j, and the traces converge on the ingoing ray v = b′. The solutions of f_j on [0,b′]×[b′,d] have ∂_vr > 0. The bounds of 14.2 are uniform for each d. So the limit exists there and solves the equations, with ∂_vr ≥ 0 and κ > 0. If ∂_vr = 0 at a sphere with u ≤ b, then ∂_vr < 0 for slightly larger u < b′, because ∂_u∂_vr = −a·κ/r < 0 there. Contradiction. So f ∈ P_R. ∎

4.4 **Theorem A [PROVED; inputs Theorems 18, 14.2, 20.4].** Let Y be a complete metrizable space of data that is continuously included in X (for example X with C^k, C^∞, W^{1,q}, or little Hölder convergence on compact sets). Then the following are equivalent:
- (i) Y∖P is dense in Y;
- (ii) P_R ∩ Y is closed and nowhere dense for every R;
- (iii) P ∩ Y is meager.

 If they hold, the data with complete null infinity contain a residual set. If they fail, some P_R contains an open ball of Y.
*Proof.* P_R ∩ Y is closed by Lemma 2. (i) ⇒ (ii): P_R has empty interior. (ii) ⇒ (iii) is the definition. (iii) ⇒ (i) is Baire's theorem. The last statements are Lemma 1 and the negation of (ii). ∎

- 4.4.1 *Consequence.* For smooth data it is sufficient to approximate each singular datum by data with one trapped sphere, or with a later first singular label than any given R. No openness has to be proved, and no codimension.
- 4.4.2 *What is known.* Li, arXiv:2508.07655, Remark 1.7 [read], gives the same type of argument in the BV topology: density plus Cauchy stability gives genericity in the sense of Baire. Theorem A is the version for finer topologies. I claim no novelty for the idea.

4.5 **Theorem B [PROVED; same inputs].** Let Y_∞ = X with C^∞ convergence on compact sets.
- (i) P ∩ Y_∞ has interior in Y_∞ if and only if there is a finite k such that P ∩ Y_k has interior in Y_k (C^k convergence).
- (ii) Let Y be a space as in Theorem A in which smooth data are dense and into which Y_∞ is continuously included. If P ∩ Y has interior in Y, then P ∩ Y_∞ has interior in Y_∞.

*Proof.*
- *(i), "only if".* By Theorem A some P_R contains a neighborhood of a smooth f. It contains all smooth g with ‖g−f‖_{C^k[0,L]} + ‖g−f‖_X < δ, for some k, L, δ. Let G in Y_k satisfy the same inequality. Smooth g_j → G in Y_k exist (mollify, and correct the value at 0). They are in P_R for large j. P_R is closed in X. So G ∈ P_R.
- *(ii), and "if" in (i).* An open ball of Y in P lies in some P_R after shrinking (Theorem A). It contains a smooth datum, by density. Its inverse image in Y_∞ is open. ∎

- 4.5.1 *Meaning.* Smooth genericity is the strongest statement of this type. It implies genericity (in the sense of Theorem A) in every C^k, W^{1,q}, and little Hölder space. Conversely, it fails only if it fails in some C^k. Theorem 20 says that it does not fail in X.
- 4.5.2 *Full Hölder spaces are different.* Smooth functions are not dense there. Zheng, arXiv:2605.16235 [abstract and search summary], claims stability of the rough k-family in a localized Hölder topology. This gives open sets of naked data in that topology. It does not contradict Theorem B, and it gives no smooth naked datum.

## 5. Record times of a typical smooth singular datum

5.1 **Theorem C [PROVED; inputs Theorems 12 and 14.3, NOLIMIT.md 3.1, arXiv:2612.33501].** Let f be a smooth datum in P_R that is *interior* to P_R in Y_∞, and let k be the order of a neighborhood of f contained in P_R. Let b(t) = t − γ(t) on the past cone. Then:
- (i) max_{s≤t}b(s) ≥ t/(k+1) − C log(2+t) for all t ≥ 0.
- (ii) Let 0 < c < 1/(k+1). The set of times with D_c(t) = 0 has lower density at least (1−(k+1)c)/((k+1)(1−c)) > 0.
- (iii) At these times a_C ≤ 1−c, and DRIFT.md Theorems 1 and 2 give universal bounds for all derivatives ∂_σ^jθ, j ≤ m, on a collar of fixed width d(c,m) on both sides of C, for late t. No trapped sphere is in this collar.

 The smooth data in P that are not interior to P_R for any R with V(f) ≤ R lie in ∪_R∂P_R, a countable union of closed nowhere dense sets.

*Proof.*
- *Terminal geometry.* For f in P, the ray v = V is regular at positive radius, and r ≤ (V−u)/2 → 0. If γ were bounded, the extension theorem would give a regular triangle beyond V. So γ → ∞, and Theorem 12 applies to any two members of P with the same past.
- *(i).* This is the argument of 14.3 with P_R in place of the closure of the incomplete data. For a fixed smooth bump η and small c₀, the data f + c₀h^k(v/V)η((v−V)/(2h)) are in the neighborhood for all small h. They have the same past. So both exteriors are untrapped. Their mean square difference at width h is at least c₁h^k. Theorem 12 bounds it by Ce^{−G}√N at h = c₂e^{−B}N^{−5}. So G ≤ kB + (5k+½)log N + C. By 3.1, γ(t) ≤ k·max_{s≤t}b(s) + C log(2+t). At time t, t = b(t) + γ(t) ≤ (k+1)max_{s≤t}b(s) + C log(2+t).
- *(ii).* Put Φ = b − ct, M(t) = max_{s≤t}Φ(s). Then D_c = M − Φ. By (i), M(t) ≥ (1/(k+1) − c)t − C log(2+t). M is Lipschitz. For almost every t, M′ = 0 if D_c > 0, and M′ ≤ Φ′ ≤ 1−c if D_c = 0. Integrate.
- *(iii).* At a time with D_c = 0, Φ is at its running maximum, so Φ′ ≥ 0 from the left, and a_C ≤ 1−c. The rest is DRIFT.md, for any m with mc ≥ A+3 and the condition of Theorem 2 there. Smoothness of every order is used here. ∎

5.2 **Sharper use of the neighborhood.** All members of the ball satisfy (i) with the same k. The constant C is uniform for common bounds of the data near V. By Theorem B the ball contains also C^k data. For those, (i) and (ii) hold, and (iii) needs more derivatives than k.

5.3 **What is not claimed.** I do not have b(t) ≥ ct at all times. A gap in the sense of (H3) is stronger. Between record times, a_C can be near its upper bound for a long time.

5.4 **Corollary 1 [PROVED].** Smooth untrapped singular data with max_{s≤t}b(s) = o(t) along a sequence of times lie in ∪_R∂P_R. This contains the case b(t) ≤ o(t) of DRIFT.md 6.1.2, that is, all data with liminf γ/t ≥ 1.

5.5 **Theorem D [PROVED; input DRIFT.md Theorem 4].** Let f be as in Theorem C. If a_C varies slowly, ∫_t^{t+1}(ζ_C ± √a_C) → 0 for one sign, and limsup a_C > 0, then trapped spheres accumulate at the singular point. This contradicts f ∈ P. So such f do not exist.
*Proof.* By (i), there are s → ∞ with b(s) ≥ s/(k+1) − C log(2+s): take s as the point of the maximum. So limsup(b(s) − cs) = ∞ for c < 1/(k+1). This is hypothesis (b) of DRIFT.md Theorem 4. ∎
- DRIFT.md needed a_C ≤ 1−ε, or (b), as an assumption. Here it is a conclusion.

5.6 **Corollary 2: persistent variation [PROVED; input DRIFT.md Theorem 5].** Let f be as in Theorem C, 0 < c < 1/(k+1), and 0 < ε ≤ c/2. There are S, η > 0 that depend on ε and c only. For every late time t with D_c(t) = 0, one of these holds:
- a_C is less than 2ε at t; or
- the cone data (a_C and the unit means of ζ_C) deviate on [t,t+S] by at least η from every constant state (K, ±√K).

*Proof.* D_{ε/2} ≤ D_c = 0, since ε/2 ≤ c. If the data are within η of a constant state K, then abs(a_C(t) − K) ≤ η. With a_C(t) ≥ 2ε, a_C(t) ≤ 1−c, and small η, K is in [ε,1−ε]. DRIFT.md Theorem 5 gives a trapped sphere, against f ∈ P. ∎

5.7 **Dichotomy [PROVED; inputs NOLIMIT.md 3.4, NODUST.md, LIMITS.md (2.3)].** Let f be as in Theorem C. Then one of these holds:
- **(I)** There are ε > 0 and t_n → ∞ with D_{c/2}(t_n) = 0 and a_C(t_n) ≥ ε. Along a subsequence the rescaled interiors converge, strongly in L² of the derivatives at r > 0, to an exact eternal solution without null dust. It is not flat, and it is smooth in a collar of fixed width at its past cone at time 0.
- **(II)** a_C → 0. Then sup of 2m/r over r ≥ e^{−L}r_C tends to 0 for every L, and there are arbitrarily late cones on which 2m/r > 0.159 at radii that are o(r_C).

*Proof.* If a_C does not tend to 0, take ε < min(limsup a_C, c/2). If a_C ≥ ε at late record times of D_c, use them. If not, start at a record time with a_C < ε and let t_n be the next time with a_C = ε. Until then b′ ≥ 1−ε ≥ 1−c/2 > c/2, so D_{c/2} stays 0. The limit is NOLIMIT.md 3.4 with NODUST.md Theorem 1. If a_C → 0: m increases in r, so μ(r) ≤ e^Lμ_C on r ≥ e^{−L}r_C. Theorem 27 (2.3.5) gives the large values. Its proof uses only that the last cone ends at a singular center, so it applies to data in P. They must be at r/r_C → 0. ∎
- Case (II) is concentration at the center at a scale much smaller than the distance to the singular point. Theorem 23 excludes it only if 2m/r is small everywhere.

## 6. The measure form

6.1 **Theorem E [PROVED; inputs Theorem 12, WCC.md 3.1 and 3.5].** Let p > 0, and let W be the Gaussian process of WCC.md 3.5.1, of regularity C^{p−}. For every spherical datum h₀ in some C^{0,β′}, β′ > 0, almost surely h₀ + W is not naked with
 (6.1) sup_t[G(t) − pB(t) − (5p+½)log N(t)] = ∞.
So these naked data are shy in C^{j,β} for all j+β < p.

*Proof.* Follow WCC.md 3.5. Steps 1 to 4 and 6 do not use the growth condition, except for its measurability, which is the same. Replace Step 5.
- G is nondecreasing, so (6.1) gives G → ∞. If the datum h and the resampled datum h′ are both naked, both exteriors are untrapped for V ≤ v ≤ v̄ and all cones before O. They have the same past. So Theorem 12 applies. It needs only continuous fields in the first-order system.
- Let t_n be the first time at which the bracket in (6.1) is at least n. It depends only on the interior. Put s_n = (R₀/K_*)e^{−B(t_n)}N(t_n)^{−5}. Then s_n → 0, and (12) of Theorem 12 gives
 s_n^{−p}F(s_n) ≤ C·exp(pB + 5p log N − G + ½log N) ≤ Ce^{−n}.
- C is finite almost surely. Given the interior, s^{−p}F(s) converges in law to a variable Q with P(Q = 0) = 0. So the conditional probability is 0. ∎

6.2 **Consequence.** In C^{j,β}, outside a shy set, every naked datum satisfies the inequality of Theorem C (i) with every p > j+β in place of k. So the "nowhere dense" set in Theorem 14 is also shy, with a loss that is arbitrarily small in the exponent. No ordering is used.

6.3 **C^∞ stays open here.** Fresh smooth noise is flat at the foot (SMOOTHNOISE.md Section 2). So Theorem E gives no shy set in C^∞. In C^∞ only the category statement (5.4) is proved. OPEN: is the class of 5.4 shy in C^∞?

## 7. Answers to the synthesis questions, and the exact remaining gap

7.1 **(a) Do the two bodies cover complementary cases? No.**

| smooth untrapped singular datum | status | uses |
|---|---|---|
| 2m/r ≤ u < 0.159 on all late cuts | does not exist | Theorem 27 (or 23) |
| convergence to a self-similar state on the cone; slow variation with ε ≤ a_C ≤ 1−ε | does not exist | LIMITS.md, DRIFT.md |
| mean blueshift near 1; slow variation up to a_C → 1 | meager in C^∞ | 5.4, 5.5 |
| echoing limit with non-monotone central blueshift; non-monotone histories of small entropy | measure zero on amplitude lines, **CONDITIONAL on (X), (E_c)** (and (B) for the second) | SHARP2.md, NOLIMIT.md |
| case (I) of 5.7 without these limits | OPEN | – |
| case (II) of 5.7: a_C → 0 with recurrent concentration | OPEN | – |

 - Echoing limits are in case (I). Without (E_c) they are not excluded, also not in the category sense. A proved growing mode that leads out of P would replace (E_c) for one given echoing solution.

7.2 **(b) Can a bump replace the amplitude ordering?**
- *Bump outside the cone:* **no** for smooth data. Theorem C (i) is exactly the information that such bumps give. At linear growth of b, more is impossible (3.3).
- *Bump inside the cone, at scale t.* The allowed size in C^k is c₀h^k with h ≈ e^{−b(t)}. Relative to the field at that scale (division by λ ≈ e^{−γ}) it is about c₀·exp(t − (k+1)b(t)). By (i) this is at most a power of t at record times of b, and usually it is exponentially small. So compact stability at one scale is not sufficient. The perturbation must grow by the factor exp((k+1)b(t) − t) at later scales. FORMAL (sizes only).
- *What the collar and compactness give:* they supply uniform backgrounds at the times t_n of 5.7 (I). They give no lower bound for growth between these times.

7.3 **(c) Upgrades.** From W^{1,q} to C^k and C^∞: Theorems A to D. Theorem 23 itself has no content left for smooth data, because its conclusion holds without exceptions. From nowhere dense to shy: Theorem E in each finite class. In C^∞: OPEN.

7.4 **(d) Does Theorem 21 give "no interval of naked amplitudes"? No.** It changes only the exterior. An amplitude line changes the interior. In the residual class (b with linear records) its first alternative is the expected one. Its second alternative needs y^β/K unbounded, which is the class already removed by Theorem C.

7.5 **The missing lemma.**

 > **Exit lemma [OPEN].** Let f be smooth, f ∈ P_R. Then every C^∞ neighborhood of f contains a datum outside P_R.

 - By Theorem A it is *equivalent* to: P_R is nowhere dense in C^∞ for each R. It implies smooth weak censorship for a residual set of data.
 - By Theorems B and C it is sufficient to exclude an open C^k ball, k finite, such that every datum in the ball is untrapped and singular with V ≤ R; every one satisfies 5.1 (i) with this k; and every smooth one satisfies 5.1 (ii), (iii), 5.6, and 5.7.
 - V is lower semicontinuous on this ball. So it is continuous at the points of a residual subset. One may choose f there.
 - *What must be true for the lemma:* at each smooth singular point some perturbation supported inside the past cone grows without bound relative to the solution, and the growth is not only a shift of the singular ray.
 - *What the lemma would imply:* also genericity in every C^k, W^{1,q}, and little Hölder class (Theorem B). So it is not easier than any of these.

7.6 **With the amplitude ordering [CONDITIONAL on (X), (E_c)].** Suppose P_R contains a ball. On every amplitude line through the ball, an interval of amplitudes is in P. By SHARP2.md, NOLIMIT.md 2.5 and 4.7, for almost every such amplitude: K_c(y) ≤ log 1/(V−y) + C; and either a limit history of K_c is nondecreasing, or the histories have entropy at least β, or bound (B) of NOLIMIT.md fails. By 5.1 these data also have records of b of linear size. (E_c) alone gives only b ≥ −C. So the two bodies give different information here, and both are needed for the residual list.

7.7 **First failing step of my attack on the exit lemma.**
- I tried to use that *every* perturbation in the ball stays in P. For growth exponent e > 1 this would give infinite one-sided slopes of V along lines, if ∂_s e^{−K_c(y;s)} were bounded away from 0 near V. Finite or infinite two-sided slopes are restricted by the Denjoy–Young–Saks theorem.
- It fails at two places. First, the lower bound of ∂_s e^{−K_c} is a form of the ordering (condition (D′) of SMOOTHNOISE.md). Second, without a sign, V can have dense downward jumps, and the theorem permits this.
- A pure shift of the singular ray, V → V + δ, with no other change is consistent with all statements of both bodies. So a proof needs one lower bound for growth from the field equations.

## 8. The strongest theorem that follows now

**Theorem F [PROVED from Theorems 12, 14.2, 18, 20.4, 27 of Body 2; NOLIMIT.md 3.1 and 3.4; NODUST.md; DRIFT.md Theorems 1, 2, 4, 5; the 1991 trapping criterion; arXiv:2612.33501].** Consider smooth data in X with C^∞ convergence on compact sets. There is a meager set 𝓜 = ∪_R∂P_R, a countable union of closed nowhere dense sets, such that each smooth datum f outside 𝓜 satisfies one of the following:
- (1) the solution has complete future null infinity; or
- (2) f has an open C^k neighborhood, k finite, that consists only of untrapped singular data with first singular label at most R. Every smooth datum in the neighborhood has recurrent values 2m/r > 0.159 at late times; records of b of size at least t/(k+1) − C log t; a uniformly smooth collar on a set of times of positive lower density; no slow variation of the cone data unless a_C → 0; and property (I) or (II) of 5.7.

 So weak cosmic censorship holds for a residual set of smooth data **if and only if alternative (2) is excluded up to data in P with complete null infinity.** In particular it holds if the exit lemma 7.5 holds.
*Proof.* Let f be outside 𝓜. If f is not in P, use Lemma 1. If f is in P, take R ≥ V(f). f is in the interior of P_R. Use Theorems C and D, 5.7, and 2.3.5 for every smooth member of a small ball. If (2) never occurs, P ⊂ 𝓜. ∎
- "Up to data in P with complete null infinity": Theorem 18 gives "incomplete ⇒ in P". I did not prove the converse. A datum in P could have an event horizon with no trapped sphere before O.
- In X (absolutely continuous data) alternative (2) is excluded for incomplete data by Theorem 20. There weak censorship holds on an open dense set.

## 9. What remains open

- 9.1 The exit lemma. Its two cases are 5.7 (I) and (II).
- 9.2 For case (I): a lower bound for the growth of one interior perturbation, uniform along a non-convergent sequence of scales. (E_c) would give order along one direction. It would still leave nondecreasing histories and histories of large entropy.
- 9.3 For case (II): rule out concentration at r ≪ r_C while a_C → 0 and ∫a_C = ∞. In (23.4) each core of radius ρ costs √ρ in L², and √ρ ≤ C√(r_C μ_C) by monotone mass. So one core costs a constant times the main term, not a small multiple. The number of cores in one dyadic step is not bounded. This is the first failing step.
- 9.4 (E_c), (B), and the entropy bound, for the measure statements.
- 9.5 Shy in C^∞.

## 10. Numerical check

10.1 `synthesis/dictcheck.py`: pulse and pair lines at relative distance 1e−13 below threshold, `refcode/ref.py`, 801 and 1601 rays. NUMERICAL, four runs.

| quantity | range over the four runs |
|---|---|
| length of t on the last ray | 9.5 to 11.2 |
| mean of a_C over this length | 0.436 to 0.491 (finite window; the period mean in our files is 0.386) |
| a_C | 0.185 to 1.130 |
| fraction of time with D_c = 0, c = 0.05 / 0.25 / 0.45 | 0.91 to 1.00 / 0.89 to 0.97 / 0.67 to 0.72 |
| lower bound from the formula of 5.1 (ii), with the observed M | 0.49 to 0.54 / 0.38 to 0.42 / 0.20 to 0.23 |
| largest standard deviation of abs(θ)/κ on strips with w ≤ r/16 (bound of Theorem 1: 10) | 0.045 to 0.059 |

- The signs of θ were lost in the last row, so it is a lower estimate. It shows that the constant 10 is far from the values on a threshold solution.
- These runs are near solution 1. They do not test the open cases. The two resolutions of the pair line do not agree in the largest a_C (1.130 and 0.824), because the selected last ray differs. The table is a consistency check only.
- I did not run a new test of the exit lemma. SMOOTHNOISE.md Section 6 already tests it near solution 1: the threshold moves transversally in all tested interior directions.

## 11. Prior work for the combined statement

11.1 **Effort.** Four web searches and two page fetches in this session, plus the project notes. Li's Remark 1.7 was read in the PDF. The other items are from abstracts, search summaries, or notes. This is not a complete search.

| class | known | source |
|---|---|---|
| BV | exceptional data have two-parameter families of good perturbations; positive codimension | Christodoulou 1999 |
| absolutely continuous | codimension at least one, given the continuation theorem | An–Chen–He 2612.33501; draft of 2026-10-30 (Cicortas–Kehle–Shlapentokh-Rothman–Van de Moortel). The draft does not claim openness, C¹, or smooth genericity [notes] |
| absolutely continuous / BV topology | Baire genericity from density plus Cauchy stability | Li 2508.07655, Remark 1.7 [read] |
| k-family, below the threshold regularity | interior and exterior instability | Li 2508.07655, Theorems 1.1 and 1.2 |
| k-family, Hölder class of the background | stability claimed | Zheng 2605.16235; Singh–Zheng 2605.16095 |
| charged field, AC | An–Tan 2402.16250 | – |
| non-spherical perturbations | first category | Li–Liu 1710.02422 |
| 2+1 dimensions, Λ < 0, C^k, k ≥ 2 | generic censorship; open and dense set [notes] | Cicortas 2605.19143 |
| 3+1, C^k or smooth | open | Cicortas 2605.19143 [notes] |

11.2 **Content that I did not find elsewhere:** Theorem A in finer topologies (the idea is Li's), Theorem B, Theorem C with its use for the collar, and Theorem E without cone hypotheses. I claim no novelty.

## 12. Probabilities (my judgment)

| statement | probability |
|---|---|
| Lemma 1, Lemma 2, Theorem A, given the inputs | 90 % |
| Theorem B, given the inputs | 90 % |
| Theorem C (i), (ii), given the inputs | 88 % |
| Theorem C (iii), Theorem D, 5.6, 5.7, given the inputs | 78 % |
| Theorem E, given Theorem 12 and WCC.md 3.5 | 85 % |
| Theorem F in full, all inputs included | 60 % |
| the exit lemma is true | 80 % |
| the exit lemma is proved within two years by these methods | 2 to 3 % |
| case (II) of 5.7 excluded within one year | 15 % |

## 13. What to check first

- 13.1 Lemma 2, the use of 20.4 and 14.2 for data in P_R instead of incomplete data.
- 13.2 Theorem C (i): Theorem 12 with P_R, and G = γ + O(1).
- 13.3 Theorem E: that Theorem 12 holds for Hölder data (only the first-order system with continuous fields is used).
- 13.4 5.7, the choice of t_n.
- 13.5 *Not checked by me:* arXiv:2612.33501, the 1991 criterion, NODUST.md beyond its first lemmas, COUNTING.md 4.1, and the exterior classification in LIMITS.md 4.2.

## 14. Files (`synthesis/`)

dictcheck.py and dictcheck.log (Section 10). Run from `synthesis/` after `source ../refcode/env.sh` with `$PY dictcheck.py`.
