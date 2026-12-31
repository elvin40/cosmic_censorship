# Settling for data with slow tails near subextremal Kerr (first theorem for M6)

31 December 2026. One author (AI), one session, no second reader. No existing file was edited. Script: `settling_slow/check.py`, `settling_slow/check.log`.
Levels: **PROVED HERE** (not reviewed); **PUB (id)**; **PRE (id)** (posted, unrefereed as far as I know); **OUTLINE**; **HEURISTIC**; **ASSUMED**; **OPEN**.
[C] SLAB_CAUCHY, [F] SLAB_FULL, [B] BIFURCATION, [Red] FULL_SCC_REDUCTION, [Den] SCC_DENSITY, [SR] STRONG_REDUCTION. [H] = Hintz 2606.28253. [S] = Szeftel 2609.40068. [KS] = Klainerman–Szeftel 2104.11857. [MOT] = Mao–Oh–Tao 2308.13031. [CS] = Corvino–Schoen gr-qc/0301071. [M] = Millet 2302.06946. [Sh] = Shen 2611.36865.

## 0. Result

**The first theorem does not close, neither in 𝒟 (tails r^{−1}) nor in 𝒟^{(ς)} (tails o(r^{−ς}), ½ < ς < 1).** The plan "exact Kerr outside a ball is dense, and the known stability theorems apply to such data" fails at two different places, one for each space.

| no. | statement | level |
|---|---|---|
| 0.1 | In 𝒟 the data that are Kerr outside a compact set are **not** dense. Their closure is nowhere dense (Proposition 2) | PROVED HERE, given [MOT] operators through [C] Lemma 4 |
| 0.2 | In 𝒟^{(ς)}, ½ < ς < 1, they **are** dense (Proposition 1). This is the space of [Den]. The reduction works in both spaces | PROVED HERE, given PUB/PRE gluing [CS], [MOT] |
| 0.3 | Such data satisfy the *decay* hypotheses of [S], [KS], not the *smallness* hypotheses. The set of data that satisfy decay with any fixed bound, r^{−s} with s > ς (s > 1 for 𝒟), is closed with empty interior (Proposition 3). **So no stability theorem that is small in such a weight can give a dense set of settled data in an open set, by density alone** | PROVED HERE |
| 0.4 | The first theorem in 𝒟^{(ς)} follows from [S] and one statement (L_ς): *a small tail that ends at radius ρ is dispersed at some finite time T(d), with a smallness threshold that does not depend on ρ* | implication: PROVED HERE up to the translation of [C] 3.4(b) (OUTLINE); (L_ς) is **OPEN** |
| 0.5 | The *rate* is not the obstacle. Linear rate at the horizon for r^{−ς} tails: v^{−2−ς}, that is v^{−3} for r^{−1}. [F] needs v^{−1−δ} | mode ℓ = 2, a = 0: numerical; Kerr: PUB [M] gives almost v^{−2}; nonlinear: OPEN |
| 0.6 | For tails faster than r^{−3/2} (fixed topology with such weights) the first theorem holds for *every* datum near Kerr | conditional on PRE [S] and the OUTLINE of [C] 3.4(b); \|a\| ≪ m: [KS] in place of [S] |

**Implication:** the gap is a range of tail exponents: known up to r^{−3/2−δ}, needed at r^{−ς}, ς ≤ 1. **Verdict: bad for the first theorem as a corollary, good for its exact form:** what is missing is one uniform finite-time statement, and no asymptotic decay law.

---

## 1. Spaces and density

### 1.1 Spaces, and which one the reduction needs
E = end, h = γ−δ. For cut data the ball radius is not fixed.
- 𝒟: seminorms sup r^{1+j}|∂^jh|, sup r^{2+j}|∂^jk| ([Red] 1.1, "for example").
- 𝒟^{(ς)}: ∂^jh = o(r^{−ς−j}), ∂^jk = o(r^{−1−ς−j}), seminorms p_{ς,j}, fixed ½ < ς < 1 ([Den] 1).
- 𝒟_s, s > 1: a Kerr slice plus O(r^{−s′}), all s′ < s, as in [C] 3.1.
- 𝒞 = data that are isometric to a slice of a Kerr spacetime (boosted, translated, any J) outside a compact set.

*What the reduction uses* ([Den] 2.5, [C] 3.3, [B] Theorem 4): (1) a Baire topology that is finer than C^∞_loc, for the semicontinuity of the tidal test; (2) d_n[t] → d for the late pulses. The correction tail o(1)·r^{−1} of [C] Lemma 4 is allowed in 𝒟 and in 𝒟^{(ς)}. So **the reduction holds in each of these two spaces, and nothing in it selects one.** The conclusions are different statements: 𝒟 ⊂ 𝒟^{(ς)} is meagre there, and 𝒟_s, s > 1, is meagre in both ([C] Lemma 8 and its proof).

### 1.2 Density in 𝒟^{(ς)}
> **Proposition 1 (PROVED HERE, given [MOT], gluing theorem).** *Let d ∈ 𝒟^{(ς)}, ½ < ς < 1, with ADM energy E > |P|. For each large ρ there is a smooth d_ρ ∈ 𝒞 with d_ρ = d for r ≤ ρ, d_ρ = Kerr for r ≥ 2ρ, and d_ρ → d in 𝒟^{(ς)}.*

*Proof.*
1. Scale the annulus r ≈ ρ to unit size. The norm of (h,k) in C^j is ε_ρ = o(ρ^{−ς}) for each j. Put ε = ε_ρ+Cρ^{−1}.
2. [MOT], exterior gluing: if the size is ≤ ε < ε_c, and a family of model data with charges Q contains the ball |Q−Q̊| ≤ M_cε², with size ≤ ε and Lipschitz constant K, Kε < ε_c, then there is a solution equal to d inside and to a model outside, with size ≲ ε; "Persistence of regularity" holds.
3. The Kerr family contains this ball. The scaled energy is E/ρ, and ε² = o(ρ^{−2ς})+O(ρ^{−2}) ≪ ρ^{−1} because ς > ½. [MOT], proof of their version of [CS]: |(C,J)(Q)| ≤ CD₀²ρ^{2−2ς}. So the center |C|/E and the length |J|/E are O(ρ^{2−2ς}) ≪ ρ, and the Kerr slice is regular for r ≥ ρ.
4. *Cost.* On ρ ≤ r ≤ 2ρ: p_{ς,j}(d_ρ−d) ≤ Cρ^{ς}(ε_ρ+ρ^{−1}) → 0. For r ≥ 2ρ: the tail of d contributes o(1), the Kerr tail ≤ Cρ^{ς−1} → 0. ∎

Published form: [CS], Theorem: *"Given any ε>0, there is a solution within ε of (g,π) … so that near infinity [it] agrees with a member of an admissible asymptotic model family"*, in a weighted Sobolev space; the text above gives the topology of 𝒟^{(ς)}.

*Warning on the parameters.* The outer Kerr has angular momentum up to O(ρ^{2−2ς}). It can have |J| > M², although the hole inside is subextremal. This is no contradiction (only r ≥ ρ is used), but "d_ρ is close to Kerr(b₀) at infinity with subextremal parameters" is false in general.

### 1.3 No density in 𝒟
For data near an end let 𝐄, 𝐁 be the electric and magnetic parts of the spacetime curvature, computed from (γ,k). Let F_𝔭(ω) be the limit of r³(𝐄,𝐁) for a Schwarzschild solution with energy-momentum 𝔭. Put
 D(d) = inf_𝔭 limsup_{r→∞} sup_ω |r³(𝐄,𝐁)−F_𝔭|.
> **Proposition 2 (PROVED HERE, given [C] Lemma 4).** *D is continuous on 𝒟, and D = 0 on 𝒞. So D = 0 on the closure of 𝒞 in 𝒟. The set {D > 0} is open and dense in 𝒟. So the closure of 𝒞 is nowhere dense, and Kerr is in the closure of {D > 0}.*

*Proof.*
1. (𝐄,𝐁) is linear in (∂²h,∂k) up to O(r^{−4}) terms. So |D(d)−D(d′)| ≤ Cp₂(d−d′), p₂ = the seminorm with j ≤ 2.
2. On 𝒞, J, the center, and changes of the slice or chart by O(log r) with the corresponding derivative bounds change the curvature by O(r^{−4}log r) only. So D = 0. No choice of gauge enters, because D uses curvature.
3. Let D(d) = 0. Take a nonzero smooth transverse trace-free tensor κ with support in 1 < |x| < 2 (these exist: compactly supported solutions of the linearized constraints), radii ϱ_i = 2^{2^i}, and add k ↦ k+Σ_iηϱ_i^{−2}κ(x/ϱ_i). Each term has size η in 𝒟. The energy of one term is O(η²/ϱ_i), which is summable. The correction of [C] Lemma 4 (with λ = 1 and v_n replaced by ϱ_i) has relative size O(ϱ_i^{−1}+η) compared with the term. So for small η there is a vacuum datum d′ within Cη of d.
4. Between the annuli r³(𝐄,𝐁) → F_{𝔭′} for one 𝔭′. In them it differs from F_{𝔭′} by ≥ cη at some point. So for every 𝔭 the limsup is ≥ cη/2, and D(d′) > 0. ∎

*Cost of a cut in 𝒟.* A tail ηr^{−1} that is cut at any radius ρ changes the datum by about η. This does not tend to zero with ρ. If one replaces O by o (tails that are Kerr up to o(r^{−1})), 𝒞 becomes dense, but this closed subset is nowhere dense in 𝒟.

---

## 2. What the stability theorems give

### 2.1 Statements (read in the TeX sources)

| source | data | range |
|---|---|---|
| [S] rough version | "g = g_{a₀,m₀}+O(ε₀r^{−3/2−δ}) … for δ>0 and for ε₀>0 small enough, has a complete future null infinity and converges in its causal past to another nearby Kerr spacetime" | \|a₀\| < m₀; PRE |
| [S] precise version | an "(ε₀,k_large+10)-admissible initial data layer"; the layer norm contains sup r²\|Γ_g\|+r\|Γ_b\|+r^{7/2+δ_B/2}(\|A\|+\|B\|) ([KS] 3.3.6) | the same |
| [KS] (series with Giorgi and Shen) | the same | \|a₀\| ≪ m₀; PUB series, not checked here |
| [H] Theorem 1.1 | data equal to Kerr "outside of a compact set, and … small in the Sobolev space H^d(Σ)". The threshold depends on the compact set through the weights below | \|a₀\| < m₀; PRE |
| [H] Theorem 13.1 | finite expansion in r^{−z}(log r)^k, z > 1, with small coefficients, and a small remainder in the weight r^{3+ε₀} | the same |
| [H], remark on initial data | removal of the expansion for "structureless O(r^{−1−ε₀})-decay … cannot be done using only the ideas introduced in the present paper"; the expected gauge problem is "unavoidably infinite-dimensional" | |
| [H], remark "Weaker decay at I⁰" | r^{−1} and slower: "we do not discuss weaker decay rates further here"; the proof "frequently takes advantage of r^{−1−ε}-decay" | |
| [Sh] | **Minkowski**: global stability for borderline decay, k = O(ε₀r^{−1}), h = O(ε₀) with weighted L² bounds | no black hole; PRE |

I found no theorem for Kerr with tails between r^{−3/2−δ} (structureless) and r^{−1} (Section 6, search). In the notation of Shen, h = O(r^{−(s−1)/2}): 𝒟^{(ς)} is s = 1+2ς > 2, 𝒟 is s = 3, and [S], [KS] are s = 4+2δ. For Minkowski all s ≥ 1 are covered. **For Kerr the range 2 < s ≤ 4 is open.**

### 2.2 The step that fails
A datum in 𝒞 has finite norm in every weight. Its norm is not small: a tail of size ηr^{−ς} that ends at ρ has size ηρ^{3/2+δ−ς} in the weight of [S].
> **Proposition 3 (PROVED HERE).** *Let s > 1 and N < ∞. Let Z_{s,N} be the set of data for which, for all r ≥ r₀, some 𝔭 with |𝔭| ≤ N satisfies sup_ω|r³(𝐄,𝐁)−F_𝔭| ≤ N(r^{1−s}+r^{−1}log r). Then Z_{s,N} is closed with empty interior in 𝒟 and in 𝒟^{(ς)}. The union over N is meagre.*

*Proof.* *Closed:* for fixed r the condition is closed under C²_loc convergence, since {|𝔭| ≤ N} is compact and F is continuous (for 𝔭 in a fixed compact set of timelike vectors). *Empty interior:* add to d one bump of Proposition 2 at one radius ϱ, with k-amplitude ηϱ^{−1−ς} (ηϱ^{−2} for 𝒟). Its distance from d is ≤ Cη. It changes r³(𝐄,𝐁) at r ≈ ϱ by a nonconstant pattern of size ≥ cηϱ^{1−ς} ≥ cη, and at r = ϱ, just outside its support, by o(η). No 𝔭 satisfies both conditions as ϱ → ∞. ∎

*The case s ≤ 1, s > ς, in 𝒟^{(ς)}:* the same proof with r^{2+s}(𝐄,𝐁) bounded by N: the bump has size ηϱ^{s−ς} → ∞.

*Consequences.*
1. The data on Σ to which [S], [KS], or [H] applies near Kerr(b₀) lie in one set Z_{s,N}: s = 3/2+δ for [S], [KS]; any s < 1+ε₀ for [H]. This set is nowhere dense. So these theorems do not give a dense set of data with (Set) in any open set of 𝒟 or 𝒟^{(ς)}. Enlarging N does not help.
2. The same holds for every future theorem whose smallness is measured in a weight r^{s} with s > ς (s > 1 for 𝒟). **A usable theorem must have its smallness in the weight of the data space itself.**
3. M6° of [SR] asks for one datum in each bad open set. Every open set contains open subsets outside Z_{s,N}. So near Kerr nothing is gained from "one datum".
4. For each fixed ρ, data cut at ρ with η ≤ ε₀ρ^{−(3/2+δ−ς)} are covered. The threshold tends to zero.

### 2.3 Why waiting does not repair this for free
A solution starting from d_ρ becomes small in the norm of [S] only after a time T ≫ ρ. Up to this time only smallness in the weight r^ς is available, on a background with trapping and an ergoregion. No quoted theorem covers this period with a threshold independent of ρ. For fixed d and T, Cauchy stability around *Kerr* needs η ≤ η(T).
[H] is not suitable for the final step: the coefficient of r^{−2} in the data contains the center and J−J₀. By 1.2 these can grow like ρ^{2−2ς}, and waiting does not change them near spatial infinity. In [S] such a term is multiplied by r^{−1/2+δ} at r ≳ T, and becomes small for T ≫ ρ^{4−4ς+}.

---

## 3. Rates for r^{−1} tails

### 3.1 Classification of the leading term of a tail
| part of the r^{−1} term | effect at the horizon |
|---|---|
| energy and momentum (F_𝔭) | a boosted Schwarzschild term; no decay problem after change of slice ([C] 3.4(a), OUTLINE) |
| pure gauge, supertranslation-like terms of size r^{−1} | zero curvature at order r^{−3}; no effect on the geometry |
| center and angular momentum | not at order r^{−1}; order r^{−2}. For r^{−ς} data they can diverge: O(r^{2−2ς}), logarithmic for ς = 1 |
| total angular momentum j ≥ 2: D(d) > 0 | genuine radiation at every scale; not removable; infinite-dimensional |

### 3.2 Linear rate
- *Scaling.* In flat space a field of degree −ς in ℓ = 2 behaves in r ≪ t like r²t^{−2−ς}. So near the hole: tidal field v^{−2−ς}.
- *Check (numerical, a = 0, ℓ = 2, Regge–Wheeler, r = 6M).* Measured rates on t ∈ [1100,1400]: 2.985, 2.743, 2.547 for ς = 1, 0.75, 0.55. Expected 3, 2.75, 2.55.
- *Kerr, |a| < M (PUB [M]).* For Teukolsky fields of spin s with data like r^{−1−α}, α ∈ (0,1): "pointwise decay of order t^{−1−α−s−|s|+ε} on spatially compact regions". Curvature of an r^{−ς} tail decays like r^{−2−ς}, which is faster than required for every α < 1. So the component without extra growth decays at least like t^{−2+ε}. (My translation of the normalization. The rate v^{−2−ς} on Kerr is not in the quoted statement.)
- *Metric.* The passage from the Teukolsky scalars to the metric in one gauge near the hole is not done here for these data.

[F] and (S′)(b) of [C] need v^{−1−δ}. **The linear margin is more than one power.**

### 3.3 Nonlinear effects (HEURISTIC)
1. Energy flux for u → ∞: news ~ ηu^{−ς}, so the mass aspect converges like η²u^{1−2ς}. This needs ς > ½. The horizon receives only ~v^{−4−2ς}. So the parameters near the hole converge fast.
2. The hole accelerates. The quadratic recoil is u^{−2ς}; the linear part is u^{−1−ς} (compare [H]: O(r^{−1−δ}) data produce "structureless O(t_*^{−δ}) center-of-mass motions"). Both are integrable for ς > ½, so in coordinates that move with the hole (S′)(b) is consistent. The position can diverge: log u for ς = 1, u^{2−2ς} for ς < 1.
3. *Far condition (S′)(a).* It asks |Ω^j(g−η)| ≤ Cr^{−1}log r. For structureless r^{−ς} tails with ς < 1 it is false as stated. The slab argument in [C] 2.3 would then lose powers v_n^{C_j(1−ς)} in j angular derivatives. **For d_ρ ∈ 𝒞 the condition is reasonable, since its constants may depend on the datum.** This is a second reason to use the dense set 𝒞 and not all data.
4. *First line that fails in the known proofs:* [S], [KS] bootstrap Γ_b = O(r^{−1}u^{−1−δ_dec}), which is integrable in u. A tail r^{−ς} gives r^{−1}u^{−ς} near null infinity, which is not integrable for ς ≤ 1. In [H]: the structureless center-of-mass motion.

So within linear theory the genuine radiative tail is harmless for [F]. I have no nonlinear proof for r^{−1} tails.

---

## 4. The assembled statement

### 4.1 The missing statement
Fix b₀, 0 < |a₀| < m₀, ½ < ς < 1, and let ε₀, k_large be the constants of [S] for b near b₀, with k_small ≥ J_♯.
> **(L_ς) [OPEN].** *There are η > 0 and k such that each d ∈ 𝒞 with Σ_{j≤k}p_{ς,j}(d−Kerr(b₀)) < η on r ≥ 𝔪₀ has the following property. For some T = T(d) < ∞ the development of the end contains the region r ≥ 𝔪₀ between Σ and an initial layer at retarded time T, and this layer satisfies the bound of [KS] 3.4.2 with (ε₀,k_large+10), relative to some Kerr(a′,m′) near b₀.*

*The threshold η does not depend on the radius ρ(d). T may depend on d in any way. No decay rate is asked.*
The definition in [KS] also asks that the ADM parameters of the data are (a′,m′). Here they differ, by the energy radiated before T and by the outer J. That this clause is only a normalization is **to be checked in [KS]**; I did not check it.

> **Theorem 4 (first theorem for M6, conditional).** *Assume (L_ς), PRE [S] (for |a₀| ≪ m₀: the [KS] series), and the translation [C] 3.4(b) (OUTLINE). Then the open set 𝒱 = {d ∈ 𝒟^{(ς)} : Σ_{j≤k}p_{ς,j}(d−Kerr(b₀)) < η at the end} has the dense subset 𝒱∩𝒞, and each datum in it satisfies (Set), with rate v^{−1−δ_dec} and 0 < |a| < m.*

*Proof.* Density: Proposition 1 (E > |P| holds near Kerr). Let d ∈ 𝒱∩𝒞. (L_ς) gives the layer; [S] gives the future development with k_small derivatives and final parameters near b₀. The region before T is a compact time interval, so it changes only constants. [C] 3.4(b) translates the frame bounds to (S′). Finite-time Cauchy stability carries (S′)(b) to the slice inside the hole, and [F] Theorem 1 applies there for late v. ∎

*Consequences, under the same assumptions.*
1. [C] Theorem 3 and Proposition 9: in 𝒱 the data with a class-X extension that is reached through {v = ∞, u < u_f} by a positive-measure set in a common seed ball form a meagre set. The common seed ball has to be checked, since u_f depends on d.
2. For all of the Cauchy horizon near two-ended Kerr one needs (Set₂) of [B]. A dense set at each end separately is not sufficient ([SR] 5.3). For cut data, cut **both** ends of one two-ended datum: 𝒞₂ is dense by Proposition 1 applied at each end, because the gluing changes only r ≥ ρ. So (L_ς) at both ends gives (S′) on one common dense set. **This avoids the residual one-ended statement (Set₁ʳ) of [SR].** In addition (D_ω) of [B] with small ω is necessary, so (L_ς) must be extended by the near-zone bound |g−g_Kerr| ≤ ωv^{−1−δ} for r₁ ≤ r ≤ R and v ≤ T. Linear theory gives ηv^{−2−ς} there.

### 4.2 Is (L_ς) plausible, and is it weaker than before?
- *Weaker than M6 near Kerr:* only data that are exactly Kerr outside a ball, only finite time, and no rate. The time T is not bounded in terms of ρ.
- *Necessary in this form:* by Proposition 3 the uniformity in ρ cannot be removed.
- *Linear support.* Script, part 2: ℓ = 2 waves from r ≈ ρ with amplitude ρ^{−ς}, ς = 0.75, for ρ = 50, 100, 200, 400. The peak near the hole times ρ^{2+ς} is 293, 264, 248, 240, so it is bounded. The peak occurs at t ≈ 1.2ρ. At t = 8ρ the size is below 10^{−7} of the peak. The size of the same data in the weight of [S] grows: 20, 33, 56, 95 times the amplitude.
- *At time T (HEURISTIC).* Backscattering and quadratic terms leave h ≲ C(ρ)T^{−2} at r ≈ T. Then r^{7/2+δ}|A| ≲ C(ρ)T^{−1/2+δ} → 0. So a finite T should exist.
- *Without a hole* the analog is a consequence of PRE [Sh]. So the open part is the interaction of a weak field at all scales 1 ≤ r ≤ ρ with trapping, superradiance, and the drift of the hole.
- *Method that exists:* repeat [KS], [S] with the weight r^{ς} in the initial norm and u^{−ς} in place of u^{−1−δ} near null infinity, with flux bounds as in [Sh] in place of pointwise bounds. Not carried out. This is a complete stability proof, not a corollary.

### 4.3 The space 𝒟 itself
There the dense set cannot be 𝒞 (Proposition 2). On the open dense set {D > 0} every datum has radiation at every scale near infinity, and no nearby datum is Kerr near infinity. So the first theorem in 𝒟 needs infinite-time stability for structureless r^{−1} tails. (L_ς) is not sufficient. **If the strong statement is formulated in 𝒟^{(ς)}, ½ < ς < 1, the settling input near Kerr becomes the smaller statement (L_ς).** I recommend this space for M6. The result there does not transfer to 𝒟.

### 4.4 What remains of M6, and the count

| setting | before | after |
|---|---|---|
| strong, class X, general data | 5 ((C_σ), M4, M6°, M7″, M8*) | 5, unchanged |
| near two-ended Kerr, 𝒟 | 1: (Set₂) or (Set₁ʳ) | 1, unchanged; no reduction to cut data possible |
| near two-ended Kerr, 𝒟^{(ς)} | 1: (Set₂) | 1, smaller: (L_ς) at both ends with the near-zone bound; plus PRE [S] and the OUTLINE [C] 3.4(b) |
| near two-ended Kerr, tails faster than r^{−3/2} | open in the files for 3/2 < s < 3 as a conditional case | 0 assumed statements for (S′); inputs PRE [S], OUTLINE [C] 3.4(b); (D_ω) from [S] not checked |

M6 for large data (final state problem): not touched. For M6° far from Kerr no method is known.

**One line: the first theorem for M6 does not close. In 𝒟^{(ς)} it is conditional on (L_ς) (open), [S] (preprint; [KS] series for |a| ≪ m), and the frame translation of [C] 3.4(b) (outline). In 𝒟 the density route is refuted.**

---

## 5. Three places where an error is most likely

1. **Proposition 2: is the obstruction only a gauge effect?** A tail of size r^{−1} could be a change of chart or of slice. *Check.* D is defined by curvature. Chart changes O(log r) and slice changes with k = O(r^{−2}) alter r³(𝐄,𝐁) by O(r^{−1}log r). The bump κ is transverse trace-free in k with k ≠ 0; its linear curvature is 𝐁 = curl κ, 𝐄 = 0 at first order. If curl κ = 0 for a compactly supported transverse trace-free κ, then κ satisfies an elliptic first-order system with compact support, so κ = 0. So the pattern is not zero. *Constant rotations of the chart* only rotate F_𝔭. *Remaining point:* the summation of infinitely many corrections (step 3) uses [C] Lemma 4 infinitely often; the radii 2^{2^i} make the changes summable.
2. **Proposition 1: do the charges prevent gluing in 𝒟^{(ς)}?** For ς < 1 the center and J can diverge, and only slow growth keeps the Kerr family inside its domain. *Check.* [MOT] state |(C,J)(Q)| ≤ CD₀²r^{2−2α} with α = ς and the validity condition r ≥ C(|M|+|M|^{−1}|(C,J)|). This is satisfied exactly because 2−2ς < 1. At ς = ½ both this and the energy step fail. The consequence |J| > M² outside is real and was not noted in our files. It excludes [H] for the final step, and is allowed in [S] only after a long time.
3. **Proposition 3 and (L_ς): is the uniformity in ρ really necessary, or can one choose better approximants?** *Check.* An open set of 𝒟^{(ς)} fixes the datum up to a small error for all r ≤ ρ₀, with ρ₀ arbitrary. So a tail of relative size η at ρ₀ stays in every approximant. Changing the topology to a coarser one does not help, as long as open sets control large balls. *Second danger:* a theorem could be small in the weighted norm of a *different* slice. For a slice at bounded time the bump at ϱ → ∞ is unchanged up to a small error, so the same proof applies. For slices at times T ~ ϱ and later this is exactly (L_ς).

*Other points.* The numerical check is for a = 0 and one mode. The clause on ADM parameters in 4.1 needs a reading of the proof in [KS]. Quoted theorems were read as statements; their proofs were not checked.

---

## 6. Sources, search, and limits

**TeX sources, statements read:** [H] (abstract, Theorems 1.1 and 13.1, remarks on initial data, on weaker decay at I⁰, and on structureless terms, examples of data); [S] (abstract, both versions of the main theorem, comparison with [H], admissible layers); [KS] (layer norm 3.3.6, Definition 3.4.2); [MOT] (gluing on annuli, their version of [CS], Kerr family, proof of the asymptotically flat case); [CS] (two main theorems); [Sh] (main theorem, table of decay assumptions, sharpness for s < 1); [M] (abstract and two main theorems). Abstract only: 2511.23242 (Gajic–Kehrberger: on dynamical backgrounds the decay for compactly supported data is slower than Price's law "by exactly one additional power"; consistent with 4.2). Not opened: 2606.08716, 2602.01557.
**Search for Kerr stability with slower tails:** three web queries and the reference lists seen in [Sh], [S], [H]. No theorem with structureless decay slower than r^{−3/2−δ} was found. LIT.md 2.2 records a claimed near-Kerr evolution for O(r^{−1}) symbol tails "on finite slabs" (unrefereed; not read here). If its slab length and its constants are uniform in the sense of (L_ς), it would be a candidate input. A reader must check this.
**Project files:** read in full: ESTABLISHED, SLAB_CAUCHY, STRONG_REDUCTION. In part: SCC_DENSITY and FULL_SCC_REDUCTION (first sections), SLAB_FULL (to 2.2), BIFURCATION (statements of 2, 4, 5), and the lines on M6, (Set), and 𝒟_w in TOP_DOWN_2, TOP_DOWN_3, REVIEW_TWO_LINKS, REVIEW_BIFURCATION.

**Proposed changes elsewhere (not made; a second reader is necessary first).** TOP_DOWN_2 7.2, row M6: replace "extension of 2609.40068" by "(L_ς) in 𝒟^{(ς)}; in 𝒟, stability for structureless r^{−1} tails". SLAB_CAUCHY 3.3, item 4: the remark on the growing norm is confirmed and strengthened by Proposition 3. ESTABLISHED 6.3: after review, add that the settling gap near Kerr is the range of tails between r^{−3/2−δ} and r^{−1}, and that the linear rate is not the obstacle.
