# The strongest form of strong cosmic censorship on closed manifolds that survives the external counterexample (2027-01-01)

**Link to WCC/SCC:** strong cosmic censorship (SCC) for generic vacuum data on a closed 3-manifold is false as stated, if the external papers hold (working assumption; CLOSED_SCC_COUNTEREXAMPLE.md, CLOSED_SCC_HORIZONS.md). This report looks for the strongest restricted form that is still consistent, and proves what the flux criterion gives. Weak censorship (WCC) is not treated.

**Result:** does not close the restricted conjecture. It selects and reduces it.
1. The best candidate is **(R): for generic smooth vacuum data on a closed manifold, no extension (continuous metric, locally integrable connection) passes through a boundary chart whose past has bounded Kretschmann scalar.** In short: predictability can fail only after an unbounded curvature that is visible to the observer.
2. **Theorem 2 (claimed, not reviewed)** gives, for (R) in a harmonic time with bounded lapse, an explicit countable intersection 𝓡ˡᵒᶜ of open sets of data on which it holds. So generic (R) in this form follows from one density statement about finite times, (D-loc). The earlier density statement (D) of FLUX_FLAT.md is false under the working assumption. (D-loc) is not refuted by the external example.
3. Generic T³ Gowdy data, and all homogeneous class A data without rotational symmetry, belong to 𝓡ˡᵒᶜ at the contracting end.
4. Two natural alternatives fail. SCC in a neighborhood of a given solution is false in H^s for every s < 3/2, near every datum that is a limit of data without local Killing data (Theorem 1, claimed). Near the contracting Milne solution it is also false in every H^N, if one named statement (G) on expanding universes holds.

**Implication:** the campaign has a target on closed manifolds that the external example does not contradict, and a reduction of it that needs no control up to the singularity. "Near a big-bang solution" is not by itself a safe restriction: it needs order s > 3/2 at least, and a solution with particle horizons.

**Verdict: good** for the choice of the target and for the reduction; **bad** for SCC in neighborhoods at low order and near Milne; **neutral** for the proof of (R), since (D-loc) is open.

**Review note (2027-01-01).** `RESTRICTED_SCC_2.md` is a referee report on this file. Theorem 2 (a) had a gap (the transferred curve need not be timelike), repaired there. Part (d), Corollary 2, and Theorem 3 (iii), (iv) need corrected hypotheses on the lapse. Use the statements of that report.

One author (AI), one session, no second reader. Marks: **[PROVED]** proved here, not reviewed, so "claimed"; **[CITED]** source opened and compared with the use; **[READ]** read in the external papers; **[PROJECT]** statement of a campaign file; **[INFERENCE]**; **[OPEN]**.
[I], [V], [VI] = papers of family 390, `openai/math`, commit a2bbc6fd79, `build/main.tex`. Script: `restricted_scc/check.py` (floating point, no error bounds).

---

## 1. The external statements

| statement | hypotheses | what matters here | level |
|---|---|---|---|
| [V, Theorem C], label `thm:closed-data` | Σ closed and connected, Λ ∈ ℝ, J large | a nonempty open set of H^J × H^{J−1} constraint data, smooth data dense. An open set of observers receives light from all late emissions and crosses a regular Cauchy horizon. Extensions have level J | [READ], statement and proof, lines 428–446 and 4300–4750 |
| [V, Theorem 3.1], `thm:local` | data on a ball D, within a in H^J × H^{J−1} of a periodic model | attraction on the ball; no condition outside D | [READ], statement |
| [VI, Lemma 21.6], `hidden-test` | smooth vacuum data on a connected slice, close to one datum on one closed ball B at a finite order | an open region Q with J⁻(Q)∩Σ ⊂ int B, and a smooth vacuum extension through an open null patch. Curvature peaks pᵢ with \|𝒦(pᵢ)\| → ∞, and pᵢ ≪ z for each ordinary graph point z and all large i | [READ], statement and proof, lines 32412–32530 |
| [I, Proposition 5.1], `prop:calibration` | – | the interior follows periodic comparison solutions that converge to one limiting periodic solution, through a finite order | [READ], statement |
| [I, Theorem B], `thm:incoming` | – | the collapse is also produced by incoming radiation. Compactly supported pulses, with an exactly flat early past, are dense in the open set of radiation fields | [READ], statement |

𝒦 is the Kretschmann scalar. 𝒪 denotes the open set of CLOSED_SCC_COUNTEREXAMPLE.md, Theorem 1 [PROJECT, conditional]: smooth data on closed Σ with a smooth vacuum extension through a null patch.

> **Lemma 1 [PROVED from the quoted properties].** *Let W be a boundary chart at ordinary points of a horizon patch of [V] or [VI]. Then 𝒦 is unbounded on J⁻(W)∩J⁺(Σ).*

*Proof.* Let a vertical curve of W end at the patch point z. For each large i, pᵢ ≪ z. Chronology is open, so pᵢ ≪ w for w on the curve close to z. So all late pᵢ are in J⁻(W). ∎

This is the property that the restricted statement uses.

---

## 2. Candidate statements and tests

Notation: M is the maximal development of (Σ,h,k), P_z = I⁻(z)∩J⁺(Σ) for a future boundary point z of an extension. All statements are for both time directions; I write the future one. A *boundary chart* W is the region under a Lipschitz graph with vertical timelike curves (FLAT_KASNER Section 1).

### 2.1 Localization at the singular end (candidate 1.1)

Four ways to say "outside the influence of a local collapse" were tested.

| formulation | decision | reason |
|---|---|---|
| (a) boundary points at which a time function with compact Cauchy levels tends to its end | **gives nothing** | [PROVED, one line] If the compact levels of t are Cauchy and exhaust M, t tends to its end along *every* inextendible curve, also along curves that cross a horizon. So (a) is the unrestricted SCC for each datum with such a t, and it has no content for the others. This holds for harmonic time too |
| (b) the same with mean curvature → ∞ ("crushing") | **does not separate** | [PROVED] In Taub–NUT the homogeneous slices have mean curvature κ/V → ∞ at a smooth horizon (FLUX_FLAT 4.2 and 4.5) |
| (c) boundary points whose past contains the past of no other boundary point | **too weak** | [INFERENCE from the standard structure of horizons, source not opened] A Cauchy horizon of a closed Σ in a C² extension is ruled by null generators without past end point. If the extension is strongly causal, an earlier point on the generator has a strictly smaller past. So such points do not exist, and the statement holds without genericity. It sees only horizons with recurrent generators, as in Misner space |
| (d) boundary charts whose past has bounded 𝒦 | **selected: (R)** | consistent with Lemma 1; excludes Taub–NUT, Misner, flat Kasner, and exact Kerr inner horizons as non-generic |

> **(R) [OPEN].** *For generic smooth vacuum data on a closed Σ, the development has no extension with continuous metric and Γ ∈ L¹_loc that has a boundary chart W with 𝒦 bounded on J⁻(W)∩J⁺(Σ).*
>
> **(R⁺) [OPEN].** *For generic data, each future incomplete causal geodesic γ has sup |𝒦| = ∞ on J⁻(γ)∩J⁺(Σ).*

- **(R⁺) implies (R). [PROVED from CITED]** Apply Galloway–Ling–Sbierski arXiv:1704.00353, theorem "timelike geodesics leave M", to M enlarged by the chart. It gives a timelike geodesic of M that ends at the boundary part in the chart. Its past lies in J⁻(W), after W is shrunk.
- (R⁺) is strictly stronger for single solutions: contracting Milne space over a closed hyperbolic manifold is flat and incomplete, so it violates the conclusion of (R⁺). It satisfies the conclusion of (R) at this end (FLUX_FLAT Theorem A).
- *Test on 𝒪:* consistent, by Lemma 1. Observers who cross have bounded curvature along their own path. Their past contains the peaks.
- *Relation to earlier text.* CLOSED_SCC_HORIZONS.md 6.3, item 4, lists "unbounded curvature in the past of each horizon point" as a surviving property for C² extensions. New here: the chart form, the lower class Γ ∈ L¹_loc, and Section 4.
- *What (R) does not say.* It allows an extension after a visible curvature singularity. So it does not restore determinism. It says where determinism can fail.

### 2.2 Neighborhoods of a given solution (candidate 1.2)

> **(N_s) [see Section 3].** *For a given datum d₀, data without extension are generic in an H^s × H^{s−1} neighborhood of d₀.*

**False for s < 3/2 (Theorem 1). False for all s near contracting Milne, under (G). Not refuted for s > 5/2 near solutions with particle horizons.** Details in Section 3.

### 2.3 "Every extension is through a local collapse" (candidate 1.3)

> **(C) [OPEN].** *For generic data, every boundary point of a C² extension lies on a null horizon whose generators end, to the past, at a singular point with a discretely self-similar rescaled limit.*

- *Test on [V] and [I]:* consistent. [V] has one periodic limit. In [I] the rescaled solution converges to one limiting periodic solution through a finite order, so "self-similar" must be read as a limit on bounded windows of scale.
- (C) is (R) plus a classification of all visible singular points. No classification method exists.
- *In the class "continuous metric" (C) is probably false.* For Λ > 0, black holes close to Schwarzschild–de Sitter are expected to have continuous extensions through an inner horizon whose generators go back to infinite time, not to a singular point (CLOSED_SCC_HORIZONS.md Section 5, [PROJECT], conditional). (R) is consistent with this case, because generic curvature is expected to be unbounded at that horizon [INFERENCE].

### 2.4 Genericity in low regularity (candidate 1.4)

> **(L_s) [OPEN].** *Smooth data without extension are dense, in the H^s × H^{s−1} topology, in all smooth vacuum data on Σ.*

- *False for s ≥ J* in the setting of [V]: 𝒪 is open there. So there is one critical order s_\* ≤ J (the monotonicity of RATE_DICHOTOMY Proposition 3).
- *For s < 3/2, data with an extension are dense* near data without local Killing data, by Theorem 1. So "open dense" and "residual relative to smooth data of order J" are not available there. Only density can hold, and both kinds of data can be dense.
- *For s < 1/2, (L_s) is expected for a reason without physical content [OUTLINE].* LOW_REGULARITY_WCC.md Theorem 1 approximates any pair (h,k) by slices of Minkowski space. The same local steps in a fixed solution c²g₀ on ℝ × Σ, where g₀ has no extension and c is large so that the metric h is short, would approximate any pair on Σ by slices of c²g₀. Nonflat Kasner space gives this for T³. I did not write the curved version.
- The range 1/2 ≤ s < s_\* is open. Growth at low order is a statement on the linear equation only. [V] says: "We infer no instability among vacuum constraint data" [READ].

### 2.5 Formulations in the literature (candidate 1.5)

| formulation | source | status under the working assumption |
|---|---|---|
| "For generic … spatially-compact initial data for Einstein's vacuum equations, the MGHD is inextendible" | Ringström, Living Rev. Relativ. 13 (2010) 2, Conjecture 1, which credits Chruściel, based on ideas of Eardley and Moncrief [CITED]. Chruściel's text: not opened | **refuted** |
| "curvature blows up in the incomplete directions of causal geodesics", with 𝒦, for generic data | same paper, Conjecture 2 [CITED] | **refuted**: an open set of observers ends at the horizon with bounded 𝒦 on its own path |
| Conjecture 2 with "along the geodesic" replaced by "in the past of the geodesic" | (R⁺); not found in the literature | survives |
| Ringström's version inside a symmetry class | Ann. Math. 170 (2009) [PROJECT] | theorem for T³ Gowdy; not affected |
| "cannot be extended as solutions past a Cauchy horizon", generically | Isenberg arXiv:1505.06390, Conjecture 1 [CITED] | **refuted** |
| no singularity visible to an observer, also inside a black hole ("locally naked") | Penrose, as quoted in Van de Moortel arXiv:2501.13180, Section 1 [CITED, quotation]; original not opened | **refuted**: late peaks are visible to crossing observers |
| inextendibility with continuous metric | Sbierski arXiv:1507.00601 [CITED]: theorems on Minkowski and Schwarzschild space | theorems not affected; the generic statement is **refuted** |
| no compact Cauchy horizon, generically (Λ = 0, smooth) | CLOSED_SCC_HORIZONS Theorem A [PROJECT] | survives, with a proof; it is a special case of (R) for smooth extensions [INFERENCE] |

**(R) is the opposite half of Penrose's local form.** His form says: no singularity is seen. (R) says: if the future is not determined, then a singularity is seen.

---

## 3. Can a small perturbation of a big-bang datum contain the collapse piece?

### 3.1 Insertion on the initial slice: the exact exponent

The insertion at scale ε is h_ε(x) ≈ ĥ(x/ε), k_ε(x) ≈ ε^{−1}k̂(x/ε). In homogeneous norms on ℝ³

 ‖ĥ(·/ε)−δ‖_{Ḣ^s} = ε^{3/2−s}‖ĥ−δ‖_{Ḣ^s}, ‖k_ε‖_{Ḣ^{s−1}} = ε^{3/2−s}‖k̂‖_{Ḣ^{s−1}}. [PROVED, change of variables]

**So the size tends to 0 for s < 3/2, is constant at s = 3/2, and tends to infinity for s > 3/2.**

> **Theorem 1 [PROVED, conditional on [VI, Lemma 21.6] and Hintz arXiv:2210.13960].** *Let d₀ be smooth vacuum data on a closed Σ, Λ = 0, without Killing initial data on some connected neighborhood U of a point p. Then for every s < 3/2 there are smooth vacuum data d_ε → d₀ in H^s × H^{s−1}, with d_ε = d₀ outside U, such that each d_ε is an interior point of 𝒪 in a topology H^N × H^{N−1} of finite order N.*

*Proof.*
1. Hintz, detailed theorem (`ThmGlT`) [CITED]: there are vacuum data d_ε that equal d₀ outside U and equal the rescaled datum of [VI, Lemma 21.6] exactly on a ball |x| ≤ R₀ε that contains the copy of B. That datum is exactly Schwarzschild near infinity, so its index set starts at 1. So d_ε passes the test of the lemma with distance 0, and nearby data pass it also.
2. The theorem gives a family that is smooth in the sense of joint expansions, with exponent greater than a at the face that corresponds to d₀, for any fixed a ∈ (½,1). So on |x| ~ ρ, ε ≤ ρ ≤ 1, one has h_ε−h₀ = O((ε/ρ)^a) and k_ε−k₀ = O(ρ^{−1}(ε/ρ)^a), each derivative costing ρ^{−1}. [INFERENCE from the definition of the function classes; the same reading as LOW_REGULARITY_WCC Theorem 3]
3. Summation over dyadic annuli: ‖h_ε−h₀‖_{H¹} ≤ Cε^{1/2}, ‖h_ε−h₀‖_{H²} ≤ Cε^{−1/2}, and the same for k_ε−k₀ in L² and H¹ (script, part 3). Interpolation gives Cε^{3/2−s} for 1 ≤ s < 3/2. Smaller s follow. ∎

> **Corollary 1 [PROVED from CITED].** *Let d₀ be a limit, in C^{k,α} with k ≥ 6, of smooth vacuum data without Killing initial data near some point. Then every H^s × H^{s−1} neighborhood of d₀, s < 3/2, contains an open set (at order N) of data with a smooth extension.*

- Beig–Chruściel–Schoen gr-qc/0403042, Theorems 1.2 and 1.3 by source order (`T1global2`, `T1global`) [CITED]: on a compact manifold, data of constant mean curvature with (tr K)² ≥ 3Λ are such limits. This covers Kasner data on T³ and homogeneous data. They work with C^{k,α} data; smooth approximants need one more smoothing step, which I did not write.
- So **(N_s) in the residual or open dense form is false for every s < 3/2 near these data**, whatever the singularity of d₀ is.

*Upper side.* For s > 5/2, Cauchy stability holds: for each regular slab of the development of d₀ there is an H^s neighborhood in which the slab persists. So any extendible end of a nearby datum lies beyond this slab, and a collapse piece cannot be present on the initial slice at a small scale. [PROVED, standard] So for s > 5/2 the only question is whether the piece can form late, near the singular end.

### 3.2 Insertion at a late time

Insert the piece at a time t₀ close to the singular end, with size ε = ηt₀, and evolve backward to the time t = 1. The question is the H^s size of the change at t = 1.

Linear count for waves of short length on the background −dt²+Σt^{2pᵢ}dxᵢ² [INFERENCE; conservation of wave action checked numerically, script part 1]:
- amplitude² × frequency × volume is conserved, and a wave along axis i has frequency t₀^{pᵢ}/ε at t = 1;
- so its norm at t = 1 satisfies

 ‖·‖²_{H^s} ~ ε²(t₀^{pᵢ}/ε)^{2s−1} ~ t₀^{2−(2s−1)(1−pᵢ)}, fixed η. (3.1)

- **It tends to 0 for t₀ → 0 exactly for s < s(pᵢ) = ½+1/(1−pᵢ).** This is the critical order ½+1/(1−κ̄) of RATE_DICHOTOMY with κ̄ = pᵢ.

The piece needs waves from all directions (no reduction to fewer directions is known), so the smallest pᵢ decides. Insertion at a fixed time gives 3/2 in every case. The border is the larger of the two numbers.

| background, toward the singular end | smallest exponent | border order for a small change |
|---|---|---|
| nonflat Kasner | p₁ < 0 | 3/2 |
| flat Kasner (1,0,0) | 0 | 3/2 |
| oscillating (mixmaster), at times when the three scale factors are comparable | effective 1/3 | 2 |
| isotropic with stiff matter (not vacuum) | 1/3 | 2 |
| contracting Milne, closed hyperbolic | 1 | **none: small at every order** |

- *Consistency.* For stiff matter the big bang is known to be stable at high order, and the count gives instability to insertions only for s < 2.
- *Meaning.* Smooth data have rapidly decreasing amplitude at high frequency. If pᵢ < 1 for some i, the needed frequency at t = 1 tends to infinity as t₀ → 0. So a linear supply from a fixed smooth datum fails for late times. If all pᵢ = 1 the needed frequency stays bounded. Then no order of differentiability helps. The condition pᵢ < 1 is the existence of a particle horizon along axis i.
- *Limit.* The count is linear and does not exclude that a nonlinear process near an oscillating singularity (for example at spikes) produces the piece. [OPEN]

### 3.3 Contracting Milne space: a conditional counterexample to (N_s) at every order

Let h be the hyperbolic metric on a closed Σ, and d_M = (h,h) the datum at proper time −1 in the metric −dT²+T²h, T < 0. All slices T = const give the same datum up to scale.

> **(G) [OPEN].** *For one collapse datum d̂ of [VI, Lemma 21.6], and one small η, insert d̂ at scale η into (h,h). In the expanding time direction the development exists for all time. For each N it contains Cauchy slices whose rescaled data converge to (h,h) in H^N × H^{N−1}.*

> **Theorem 2′ [PROVED as an implication, from (G), [VI, Lemma 21.6], and Hintz].** *If (G) holds, then every H^N × H^{N−1} neighborhood of d_M, every N, contains a nonempty open set of smooth data with a smooth vacuum extension at the contracting end. So d_M is a limit of 𝒪 in the C^∞ topology.*

*Proof.* d_M has no global Killing initial data: R = −6 and h has no Killing field (CLOSED_SCC_COUNTEREXAMPLE 1.2). Lemma 1 there gives a connected U ∋ p without Killing data, although Milne space is locally flat. So the insertion d_η exists. Its development M_η has the extension in the contracting direction. By (G), M_η has a Cauchy slice, far in the expanding direction, whose rescaled datum d′ is as close to d_M as desired. The maximal development of d′ is M_η. Scaling does not change extendibility. The extension is stable: by Cauchy stability, data near d′ have a slice near the slice of d_η, and the test of the lemma applies to this connected slice. A diagonal choice over N gives the last sentence. ∎

- *Evidence for (G) [INFERENCE].* The reverse evolution of the piece is complete and disperses, and a dense set of pulses gives an exactly flat early past ([I, Theorems A (1), B] [READ]). Andersson–Moncrief arXiv:0908.0784, Theorem `globalexist` and (`energy-decay`) [CITED]: data of constant mean curvature near (h,h), in H^s with s > n/2+1, are complete in the expanding direction and converge exponentially to the Einstein metric, under a condition on deformations. What is missing is the passage from the insertion, which is large in H^s, into this neighborhood.
- *No conflict with Theorem D of FLUX_FLAT.* (d_M, constant lapse) belongs to 𝓡 (FLUX_FLAT 4.6: I ≥ ∫P → ∞). The sets 𝒪_L around it shrink as L → ∞. Theorem 2′ then shows that 𝓡 has points that are limits of 𝒪. So Corollary E there cannot be made uniform in L near Milne data. [PROVED under (G)]
- *No conflict with (R).* Lemma 1 applies to these data.

### 3.4 Decision for 1.2
"SCC near a big-bang solution" must be restricted at least to: order s > 3/2 (by the linear count, s > 2 in the oscillating case; s > 5/2 to have Cauchy stability), and a background with particle horizons in all directions. With these restrictions no counterexample was found, and no proof exists in vacuum without symmetry in 3+1 dimensions.

---

## 4. What can be proved for (R)

### 4.1 Setting
Consider d = (h,k,N₀), smooth vacuum data on closed Σ and a smooth positive function N₀, in the C^∞ topology. t is the solution of □t = 0 on M with t = 0 and lapse N₀ on Σ. It exists on all of M. Its gradient can fail to be timelike at some points. Let N = (−g(∇t,∇t))^{−1/2} where ∇t is timelike. For q ∈ I⁺(Σ) put 𝒫(q) = J⁻(q)∩J⁺(Σ), a compact set, and

 c(q) = max{ sup_{𝒫(q)} |𝒦|, sup_{𝒫(q)} N }, and c(q) = ∞ if ∇t is not timelike at some point of 𝒫(q).

For a timelike curve γ in a set where ∇t is timelike, I(γ) = ∫N(tr K−K(v,v))dt is the integral of the flux criterion (contraction positive, |v| < 1).

> **Definition.** *For L, Λ ∈ ℕ let 𝒪_{L,Λ} be the set of d for which there are Λ′ > Λ and a compact spacelike Cauchy surface S ⊂ I⁺(Σ) such that*
> *inf{ I(γ) : γ timelike from Σ to a point q ∈ S with c(q) ≤ Λ′ } > L.* *(The infimum over the empty set is +∞.)* *Put 𝓡ˡᵒᶜ = ∩_{L,Λ} 𝒪_{L,Λ}.*

### 4.2 Theorem

> **Theorem 2 [PROVED, from the flux criterion].**
> *(a) Each 𝒪_{L,Λ} is open. So 𝓡ˡᵒᶜ is a countable intersection of open sets.*
> *(b) If d ∈ 𝓡ˡᵒᶜ, no extension of M to the future with continuous metric and Γ ∈ L¹_loc has a boundary chart W with sup_W c < ∞.*
> *(c) 𝓡ˡᵒᶜ contains the set 𝓡 of FLUX_FLAT Theorem D. It also contains each d such that for every Λ there is a compact spacelike Cauchy surface S with c > Λ on S (uniform blow-up of 𝒦).*
> *(d) If 𝓡ˡᵒᶜ is dense in 𝒰 × {N₀ > 0}, 𝒰 an open set of data, then for a residual set of data in 𝒰 there is a lapse N₀ for which the conclusion of (b) holds.*

*Proof of (a).* Let d ∈ 𝒪_{L,Λ} with S and Λ′, and put Λ″ = (Λ+Λ′)/2. By Cauchy stability, for d′ near d the slab J⁺(Σ)∩J⁻(S) is in both developments, g′ and t′ are C^k-close to g and t there, and S is a compact spacelike Cauchy surface for g′. I claim that d′ satisfies the definition with S and Λ″. If not, there are d_j → d and timelike curves γ_j for g_j from Σ to q_j ∈ S with c_j(q_j) ≤ Λ″ and lim sup I_j(γ_j) ≤ L. Pass to a subsequence with q_j → q ∈ S.
1. *c(q) ≤ Λ″.* If x ∈ I⁻(q)∩I⁺(Σ) for g, a timelike curve from x to q persists, so x ∈ I⁻(q_j) for g_j and large j. So |𝒦(x)| ≤ Λ″, and −g(∇t,∇t) ≥ Λ″^{−2} at x. Such x are dense in the compact set 𝒫(q), and both quantities are continuous there.
2. *Transfer of the curve.* ∇t is timelike on a compact neighborhood 𝒱 of 𝒫(q). For large j the sets 𝒫_j(q_j) lie in 𝒱, by upper semicontinuity of causal pasts. Use t as parameter and the integral curves of ∇t to write γ_j as a curve x_j(t) in Σ. Fix δ > 0. Solve backward from q the equation that gives a curve x̂_j the velocity (1−δ)ẋ_j, moved to x̂_j by parallel transport over the short distance (adjust the parameter at the end by O(|t_j(q_j)−t(q)|)). By Gronwall's lemma x̂_j stays within C(δ+|q_j−q|+‖g_j−g‖) of x_j. For j ≥ j(δ) it is timelike for g, it ends at q, and it reaches Σ. The integrand is continuous in the metric, its first derivatives, and v, |v| ≤ 1. So I(x̂_j) ≤ L+Cδ+o(1).
3. Since c(q) ≤ Λ″ < Λ′, the infimum for d is at most L+Cδ for each δ > 0. This contradicts inf > L. ∎

*Proof of (b).* Let W be such a chart, sup_W c ≤ Λ, with ∫_W|Γ| < ∞ after shrinking. Let S_L be the surface for (L,Λ). Let C be the compact union of the sets 𝒫(w), w in the compact bottom of W. We may take the bottom in I⁺(Σ).
1. *S_L does not meet C for large L.* ∇t is timelike on C and C is compact. So |I| ≤ C₁ for all timelike curves from Σ in C. A point q ∈ S_L∩C has c(q) ≤ Λ, so a curve to it would have I > L. This is impossible for L > C₁.
2. *Every vertical curve meets S_L inside W.* Extend the curve over z to the past to Σ. It is future inextendible in M, since it ends at ∂M. So it meets the Cauchy surface S_L exactly once. By 1 this is not in C, so it is above the bottom, at a point (h_L(z),z) ∈ W.
3. *Flux.* The review of the flux criterion (REVIEW_FLAT_KASNER 2.3) [PROJECT] gives for spacelike Cauchy surfaces that are graphs over D: ∫_D dz/(EN)(h_L(z),z) ≤ Cμ₀. Here μ₀ < ∞, as Σ is compact, and only the timelike gradient on J⁻(W)∩J⁺(Σ) is used. With EN ≤ C(z)e^{−I}, C(z) < ∞ almost everywhere, and I ≥ L−C₁ from the bottom to S_L, this gives e^{L−C₁}∫_D C(z)^{−1}dz ≤ C′ for all large L. Contradiction. ∎

*Proof of (c).* For 𝓡: take the level t_L as S; the infimum over all curves is > L. For the second set the infimum is over the empty set. *(d)* is the argument of FLUX_FLAT Theorem D (d) (Baire, Kuratowski–Ulam). ∎

**What is new against Theorem D of FLUX_FLAT.** No foliation by levels of t is needed, and t may lose its timelike gradient elsewhere. Curves whose past contains large curvature or large lapse are ignored. Blow-up of curvature and divergence of the flux integral enter in one definition.

> **(D-loc) [OPEN].** *For each L and Λ, 𝒪_{L,Λ} is dense in the smooth vacuum data on Σ with lapse.*

> **Corollary 2 [PROVED].** *(D-loc) implies (R) for all boundary charts on whose past N is bounded for the chosen harmonic time. Under the working assumption (D) of FLUX_FLAT is false on 𝒪 [PROJECT]. (D-loc) is not refuted by the horizon patches of 𝒪: by Lemma 1 every chart W there has sup_W c = ∞, so Theorem 2 (b) permits it.*

### 4.3 Classes in which the conclusion holds

> **Theorem 3 [PROVED from FLUX_FLAT Theorems A, D and FLAT_KASNER Corollary 3; PROJECT].** *At the contracting end, with extensions of class "continuous metric, Γ ∈ L¹_loc":*
> *(i) Homogeneous class A data on closed Σ: if the metric is not rotationally symmetric with a horizon, there is no extension at all, and the datum is in 𝓡 ⊂ 𝓡ˡᵒᶜ.*
> *(ii) T³ Gowdy data in Ringström's set 𝒢_c, which is dense in the class: the same.*
> *(iii) For each datum d₀ of (i) or (ii), and each L and Λ, there is a neighborhood of d₀ in all smooth vacuum data, without symmetry, that lies in 𝒪_{L,Λ}.*
> *(iv) The rotationally symmetric homogeneous data with a horizon (Taub–NUT, NUT, flat Kasner), on quotients by left translations, are not in 𝓡ˡᵒᶜ. They are limits of 𝓡.*

*Proof.* (i), (ii): FLUX_FLAT Theorem D (c) and Theorem 2 (c). (iii): Theorem 2 (a). (iv): they extend analytically through a chart in which 𝒦 is bounded and N = V is bounded. So Theorem 2 (b) excludes them from 𝓡ˡᵒᶜ. The last sentence is FLUX_FLAT Corollary F. ∎

Item (iv) shows that (D-loc) has content: 𝓡ˡᵒᶜ is not the whole space.

### 4.4 The exact missing step
1. **Density.** Let d be a datum, and q late with c(q) ≤ Λ. One must show that an arbitrarily small smooth change of d makes I large on all curves that end at such points. Sufficient estimates are (S1) to (S3) of FLUX_FLAT 6.1, now needed only on curves whose past has |𝒦| and N bounded. [INFERENCE] No method is known without symmetry.
2. **The lapse.** Theorem 2 says nothing on charts where N is unbounded or ∇t degenerates. To remove this, one needs for each chart with bounded 𝒦 a harmonic function with timelike gradient and bounded N on J⁻(W), from a fixed countable set of initial values. [OPEN]
3. **The neighborhood.** In (iii) the neighborhood depends on L. Near Milne data it must shrink to a point (3.3). Whether it must shrink near nonflat Kasner or mixmaster data is open.

---

## 5. Search for a counterexample to (R)

A counterexample is an open set of data with an extension whose past has bounded 𝒦. In a C² extension the null generators of the horizon were followed to the past. The three cases are those of CLOSED_SCC_HORIZONS 4.

| candidate | 𝒦 in the past | open set? | decision |
|---|---|---|---|
| compact horizon (Taub–NUT, Misner, Moncrief's families) | bounded | no: nowhere dense for smooth extensions, Λ = 0 [PROJECT, Theorem A there] | no counterexample. For finite regularity of the extension and for Λ ≠ 0: open |
| noncompact horizon with one recurrent generator | bounded | no example known, no theorem | **the main gap of (R)** |
| inner horizon of Kerr in a universe that expands forever, Λ = 0 | bounded for exact Kerr; for slow decay unbounded, by the blueshift | not expected | needs the C² blueshift instability; open on closed Σ |
| inner horizon of Kerr–de Sitter, Λ > 0 | bounded 𝒦 needs (decay rate)/(surface gravity) ≥ 2, up to equality; known modes have a ratio < ½ (CLOSED_SCC_HORIZONS 5) | not expected, linear level | no counterexample. In charged, near-extremal models smooth extension is expected, so the electrovacuum version of (R) is probably false for Λ > 0 |
| self-similar tip with bounded 𝒦 | see below | – | excluded for generic tips |
| contracting Milne type end | bounded | no extension in the class (flux) | consistent with (R); violates (R⁺) for one datum. The nearby set of 3.3 has unbounded 𝒦 |
| polarized Gowdy with velocity 1 on an interval | bounded on the patch | no: condition on a function | consistent |
| a horizon patch of 𝒪 far from the tip, or combination of several inserts | unbounded | yes | Lemma 1: consistent |

> **Lemma 2 [PROVED].** *Let a tip have metric e^{−2τ}G with G periodic in τ, and let 𝒦(G₀) ≠ 0 at one point x₀ of one period, g the physical metric. Then 𝒦 is unbounded along the copies of x₀. If these copies are in the past of a boundary point, this point does not violate (R).*

*Proof.* 𝒦 scales by e^{4τ} under the discrete scaling. ∎ So a tip gives a counterexample only if 𝒦 vanishes identically near it. Vacuum metrics with 𝒦 ≡ 0 and nonzero curvature exist (plane waves). Three further scalar invariants can be added to c(q) without change in the proof of Theorem 2, because each is continuous. Metrics with all scalar invariants equal to 0 remain. I know no open set of data with this property at a tip.

**No counterexample to (R) was found. Its weakest point is the noncompact horizon with a recurrent generator.**

*Counterexample to (D-loc) only.* A stable end with a boundary chart with c bounded is the same as a counterexample to (R). A weaker failure is possible: I bounded on one exceptional curve for an open set of data. Then 𝒪_{L,Λ} is not dense, and (R) can still hold. The polarized Gowdy solutions with isolated points of velocity 1 show this behavior for single data, if c is bounded there (FLUX_FLAT Section 3). So (D-loc) is sufficient and not necessary.

---

## 6. Ranking (relative; conditional on the external papers)

*Strength* compares logical content. *Support* means how well the statement agrees with the known theorems and examples.

| rank by usefulness | statement | strength | support |
|---|---|---|---|
| 1 | **(R)**, bounded 𝒦 in the past excludes extension | high: all closed Σ, all data, low class of extensions | good: agrees with all examples found; holds in the symmetric classes |
| 2 | (R⁺), geodesic form | higher than (R) | less than (R): needs blow-up also where no extension exists |
| 3 | (N_s), s > 5/2, near data whose singular end has particle horizons | low to medium: local in the data space, but excludes all extensions there | medium: linear count only; no proof in 3+1 vacuum |
| 4 | no compact Cauchy horizon, generically | low | best: claimed proof in this repository |
| 5 | (C), every tip self-similar | highest for C² extensions | weak: no classification; probably false for continuous metrics |
| 6 | (L_s), density at low order | incomparable | open for 1/2 ≤ s < s_\*; without physical content for s < 1/2 |
| – | formulations (a), (b), (c) of 2.1; (N_s) for s < 3/2; (N_s) near Milne | – | no content, too weak, false (claimed), false under (G) |

---

## 7. Weak points and record
1. Theorem 2 (a), step 2, was written without constants. The adjustment of the end parameter and the transport of velocities need a second reader.
2. Theorem 2 depends on REVIEW_FLAT_KASNER 2.3, which has one reader.
3. Theorem 1, step 2, reads uniform bounds from the function classes of Hintz's theorem.
4. Section 3.2 is a linear count for one insertion, with one scale. It is not a theorem on the Einstein equations.
5. (R) uses a scalar invariant. See Lemma 2 for the limit of this choice.
6. All statements on 𝒪 depend on unreviewed preprints. If these are wrong, (R) is still a consequence of SCC in its class, so the work is not lost.
7. *Opened:* the external statements of Section 1; Hintz 2210.13960 (`ThmGlT`); Beig–Chruściel–Schoen (two theorems); Andersson–Moncrief 0908.0784 (global theorem, decay); Ringström, Living Reviews 2010, Section 4; Isenberg 1505.06390 (Sections 1 and 3); Van de Moortel 2501.13180 (Section 1); Galloway–Ling–Sbierski (theorem used); Sbierski 1507.00601 (one theorem). *Not opened:* Chruściel 1991, Penrose 1974 and 1979, and Hawking–Ellis.
8. *Search:* four web queries on restricted or local forms of SCC. None returned (R). This is not a claim of novelty. Downloads were temporary and are deleted.

**Next steps, in order.** (1) A second reading of Theorem 2. (2) Estimates (S1) to (S3) for one passage near a class A solution, only on curves with c ≤ Λ. (3) Statement (G): it decides whether smooth neighborhoods of Milne data contain collapse, and it is an expansion problem without singularities. (4) Recurrent generators in noncompact horizons.

**Supported wording:** "If the external preprints hold, strong censorship on closed manifolds can hold only in a restricted form. A form that is consistent with them is: for generic data there is no extension through a boundary chart whose past has bounded Kretschmann scalar. This is a conjecture. In harmonic time with bounded lapse it follows from a density statement at finite times, which is open. (One report, no review.)"
**Not supported:** "(R) is proved", "SCC holds near big-bang solutions", and "SCC fails near Milne data".
