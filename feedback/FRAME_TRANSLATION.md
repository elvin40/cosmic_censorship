# From the frame of arXiv:2609.40068 to the input of the interior argument near Kerr

31 December 2026. One author (AI), one session, **no second reader**. Script: `frame_translation/check_tetrad.py`, `.log`. No existing file was changed.

**Link to WCC/SCC.** Strong censorship, extension class "continuous metric, Christoffel symbols in L²_loc". This file writes the passage from the Kerr stability preprint [S] to the hypotheses of the interior theorem. It concerns data near subextremal rotating Kerr with fast tails. It gives nothing for generic data.

Evidence levels: **PROVED HERE** (argument in this file, given the named inputs, not refereed); **PREPRINT (place)**; **PUBLISHED (id)**; **FILE** (project file with one report); **OUTLINE**; **ASSUMED**.

[S] = Szeftel 2609.40068v2. [KS] = Klainerman–Szeftel 2104.11857 (definitions and norms used by [S]; labels from its TeX source). [Sh] = Shen 2303.12758. [FST] = Fang–Szeftel–Touati 2405.02071. [LR] = Lindblad–Rodnianski math/0411109 (Annals 2010). [MOT] = Mao–Oh–Tao 2308.13031. [DL] = Dafermos–Luk 1710.01722. [H] = Hintz 2606.28253.
[F] SLAB_FULL, [C] SLAB_CAUCHY, [B] BIFURCATION, [RTL] REVIEW_TWO_LINKS, [RB] REVIEW_BIFURCATION, [CK] CHECK_KERR_PREPRINTS.

## 0. Result

| no. | item | result | level |
|---|---|---|---|
| 0.1 | Near zone, horizon included, down to Σ₀ (Section 3) | **closes.** All J derivatives, rate v^{−1−δ_dec}, loss in the rate: none | PROVED HERE, given [S] |
| 0.2 | Double null frame, (f, f̲, λ), Ricci and curvature components, horizon, advanced time (Section 4) | **closes.** (f,f̲,λ) is *not* close to the identity (it is of size a/r already on Kerr); only its difference from the Kerr value decays | PROVED HERE, given [S] |
| 0.3 | Far zone, items T1 to T3 of [CK] 2.4: tetrad, cones, waves, energy (Section 5) | **closes** for u ≥ 1 | PROVED HERE, given [S] |
| 0.4 | Item T4: retarded times u ≤ 2 down to the Cauchy surface, and the match (Section 6) | **closes** with [LR] (published) and [MOT] (read as preprint). Neither [Sh] nor [H] is used | PROVED HERE |
| 0.5 | Change of slice for nonzero outer momentum (Section 7) | **closes** with local theory only. [H] is not used | PROVED HERE |
| 0.6 | From Cauchy data to the "admissible initial data layer" of [S], with k_large+10 derivatives | **asserted in [S], Remark 1.3, not proved there.** The two papers that it cites control at most two derivatives | PREPRINT, as an assertion. Section 8 |
| 0.7 | Theorems A and B (Section 9): extendible data are meagre, conditional on [S] and its companions only | holds with 0.6 as part of the condition | conditional |

**Implication:** the near-Kerr case of strong censorship for Cauchy data with tails r^{−s}, s > 3/2, no longer depends on [H]. It depends on [S], which includes one assertion on the layer (0.6). **Verdict: good for the near-Kerr item, neutral for the conjecture.** A second reader is necessary before the ledger changes.

**On the names T1 to T4.** [CK] 2.4 and the task text use them for different things. In [CK] they are four items on the *far* bounds; the near-zone form needed no item. The task text describes a translation *near the horizon*. I do both: Sections 3, 4 (task text) and Sections 5, 6 ([CK]).

---

## 1. What [S] states

### 1.1 Main theorem, verbatim (symbols in plain text)
**[S], Theorem 1.4.** "Let 𝓛 = 𝓛(a₀,m₀) be an (ε₀,k_large+10)-admissible initial data layer as in Definition 3.4.2 of [KS], with |a₀| < m₀, k_large sufficiently large, and ε₀ > 0 sufficiently small. In particular, we assume the bound (3.4.7) in [KS] for the initial layer norm measuring the perturbation. Then 𝓛 = 𝓛(a₀,m₀) possesses an admissible future complete development 𝓜_∞ as in Definition 3.4.5 of [KS]. Moreover, there exist constants (a_∞,m_∞), |a_∞| < m_∞, such that the following estimates hold true, relative to the norms […] introduced in Section 3.3.5 of [KS], 𝔑^{(Sup)}_{k_large}+𝔑^{(Dec)}_{k_small}+|a_∞−a₀|+|m_∞−m₀| ≤ Cε₀ where C is a large universal constant and k_small = ⌊k_large/2⌋+1. Finally, all the other conclusions in the main theorem of [KS] also hold in the case |a₀| < m₀."

**[S], Theorem 1.2** (called "rough version"). "Let a₀ and m₀ be real constants such that |a₀| < m₀. The future globally hyperbolic development of a general, asymptotically flat, initial data set, sufficiently close to a Kerr(a₀,m₀) initial data set in the sense that g = g_{a₀,m₀}+O(ε₀r^{−3/2−δ}) as r → +∞ along the spacelike initial hypersurface Σ₀, for δ > 0 and for ε₀ > 0 small enough, has a complete future null infinity […] and converges in its causal past […] to another nearby Kerr spacetime".

**[S], Remark 1.3.** "We can immediately identify a large class of initial data sets on Σ₀ which generate (ε₀,k)-admissible initial data layers by: 1. considering on Σ₀ the initial data sets for Kerr stability constructed in Theorem 3.3 of [FST] […] with the constants (q,δ) in that result chosen as q = 1 and δ = ½+δ_B, 2. propagating the above initial data sets all the way to the initial data layer by a combination of local existence in the left region below 𝓛₀ […] and of Theorem 1.7 in [Sh] by Shen, with the constant s in that result chosen as s = 4+2δ_B in the external region on the right below 𝓛₀."

**Constants** ([S], Section 1.3.1): "0 < δ_𝓗 ≪ 1−|a₀|/m₀, 0 < δ_dec < δ_B/2 ≪ 1, r₀ ≫ max{m₀,1}, k_large ≫ 1/δ_B"; then "0 < ε₀ ≪ min{δ_𝓗, δ_dec, δ_B, 1/r₀, 1/k_large, 1−|a₀|/m₀}, ε₀ ≪ |a₀|/m₀ in the case a₀ ≠ 0".

**[KS], Definition 3.4.2.** The layer "is admissible if it lies in the future of an asymptotically flat initial data set, supported on a spacelike hypersurface Σ₀, of ADM mass m₀ and angular momentum a₀"; it is (ε₀,k)-admissible if ℑ_k ≤ ε₀².

### 1.2 Frames, verbatim
**[KS], definition of a PG structure.** "An outgoing PG structure consists of a null pair (e₃,e₄) and the induced horizontal structure 𝓗 = O(𝓜), together with a scalar function r such that 1. e₄ is a null outgoing geodesic vectorfield, i.e. D₄e₄ = 0, 2. r is an affine parameter, i.e. e₄(r) = 1, 3. the gradient of r […] is perpendicular to 𝓗." "Ingoing PG structures are PG structures where the roles of e₃ and e₄ are reversed", so D₃e₃ = 0, e₃(r) = −1, ∇(r) = 0. Normalization g(e₃,e₄) = −2. Coordinates: e₄(u) = e₄(θ) = e₄(φ) = 0 (outgoing); e₃(u̲) = e₃(θ) = e₃(φ) = 0 (ingoing). J^{(0)} = cos θ, J^{(+)} = sin θ cos φ, J^{(−)} = sin θ sin φ.
**The horizontal spaces are not tangent to spheres** (on Kerr ∇u = a Re 𝔍 ≠ 0). So neither frame is a double null frame.

**Regions of 𝓜_∞** ([KS], "Conclusions"): "𝓜^{(int)} = {1 ≤ u̲ < +∞}∪{r₊−δ_𝓗 ≤ r ≤ r₀}, 𝓜^{(ext)} = {1 ≤ u < +∞}∪{r₀ ≤ r < +∞}" (∪ is a misprint for ∩); the first "is covered by a ingoing PG structure", the second "by an outgoing PG structure"; "in the limit u_\* → +∞, the region ^{(top)}𝓜 disappears". The inner boundary is 𝓐 = {r = r₊(1−δ_𝓗)}, spacelike.
**Match on 𝓣 = {r = r₀}:** "u̲ = u, r^{(int)} = r^{(ext)}", angles equal, "^{(int)}e₄ = λ ^{(ext)}e₄, ^{(int)}e₃ = λ^{−1} ^{(ext)}e₃, ^{(int)}e_a = ^{(ext)}e_a", λ = Δ/|q|².

### 1.3 Quantities, norms, and rates
Linearized quantities = quantity minus its Kerr(a_∞,m_∞) value as a function of (r,θ,φ,𝔍,𝔍_±). q = r+ia cos θ.

*Outgoing structure* ([KS], definition of Γ_g, Γ_b):
- Γ_g = {tr X̌, X̂, Ž, tr X̲ˇ, rP̌, rB, rA};
- Γ_b = {Ȟ, X̲̂, ω̲ˇ, Ξ̲, rB̲, A̲; r^{−1}ě₃(r), 𝓓q̌, 𝓓ǔ, r^{−1}ě₃(u); 𝓓J̌^{(p)}, ě₃(J^{(p)}); r(𝓓̄·𝔍)ˇ, r𝓓⊗̂𝔍, r∇₃𝔍ˇ, and the same with 𝔍_±}.

*Ingoing structure:* the same list with the roles exchanged; it contains Ξ, ω̌, Ȟ̲, ě₄(r), ě₄(u̲), e₄(J)ˇ, 𝓓ǔ̲, 𝓓J̌, 𝓓q̌, A, …, A̲ (all components).

*Weighted derivatives* 𝔡 = {∇₃, r∇₄, r∇}. *Decay norms:*
- exterior: sup(ru^{1+δ_dec}+r²u^{1/2+δ_dec})|𝔡^{≤k}Γ_g| + sup ru^{1+δ_dec}|𝔡^{≤k}Γ_b| + sup r²u^{1+δ_dec}|𝔡^{≤k−1}∇₃Γ_g| + …
- interior: sup u̲^{1+δ_dec}(|𝔡^{≤k}Γ_g|+|𝔡^{≤k}Γ_b|).

So, with k = k_small, on 𝓜_∞:
 r ≥ r₀: |𝔡^{≤k}Γ_g|, |𝔡^{≤k}Γ_b| ≤ Cε₀r^{−1}u^{−1−δ_dec}; r₊(1−δ_𝓗) ≤ r ≤ r₀: |𝔡^{≤k}(Γ_g,Γ_b)| ≤ Cε₀u̲^{−1−δ_dec}. (1.1)

**Number of derivatives:** k_small for the decay, all directions (transversal and tangential), horizon included, because {r = r₊} is in the interior of 𝓜^{(int)} and 𝔡 has no degenerate weight there. k_large may be any number above a threshold. It is fixed before ε₀.
**Horizon** ([KS], "Asymptotic of the future event horizon"): r_{+,∞}(1−√ε₀ u̲^{−1−δ_dec}) ≤ r ≤ r_{+,∞}(1+√ε₀ u̲^{−1−δ_dec/2}) on 𝓗₊. The upper bound has half of the extra power only. Section 4.4 improves it.

---

## 2. What the interior argument needs

I read [F], [C], [B] with the corrections of their reviews. Write J for the number of derivatives. J depends only on (a,M,C_R) and is locally bounded in (a,M).

**(N1) Near zone** ([C] (S′)(b); [F] (2.1); [B] (D_ω)). For late v, in coordinates that are regular across the horizon, on r₁ ≤ r ≤ R, r₋ < r₁ < r₊:
 |∂^j(g−g_K)| ≤ Cv^{−1−δ}, j ≤ J, 0 < |a| < M, some δ > 0. (2.1)
Equivalent on Σ₀ = {u+v = C_R} inside the hole: |∇̂^i(ĝ−ĝ_K)|, |∇̂^{i}(k̂−k̂_K)| ≤ D₀v^{−1−δ}. In the double null gauge on Σ₀:

| quantity (difference from Kerr) | rate on Σ₀ | derivatives |
|---|---|---|
| metric: γ (frame I), b, log Ω | v^{−1−δ} | J angular |
| Ricci: X = Ω²χ, χ̲, ω̲, ϖ = L log Ω, η, η̲, H | v^{−1−δ} | J angular |
| curvature: α, β, ρ, σ, β̲, α̲ with weights Ω⁴, Ω³, Ω², Ω², Ω, 1 | v^{−1−δ} | J angular |

Only angular derivatives occur in [F]. The surface Σ₀ is at a bounded affine distance inside the event horizon. **The event horizon itself carries no hypothesis in the chain that is used:** [F] Proposition 2 (data on 𝓗₊) is an alternative entrance. If one uses it, the same list is needed on 𝓗₊ with all derivatives ∂_{s̄}, ∂_v, ∂_θ up to order J at rate v^{−1−δ}, and one ingoing cone v = v₀ with bounded data.
The exponent 1 is sharp for [F]: ∫|u|^{−1−δ}du < ∞ is used. **There is no spare power.**

**(N2) Far zone** ([C] (S′)(a)). [C] uses it only for: the incoming cones (Lemma 2), the amplitudes (Proposition 3), the energy estimate (Proposition 5). What these proofs need is a tetrad E near the constants with
 |E^{≤J}ϖ_E| ≤ C𝖶, ∫𝖶 dr ≤ C along {v ≈ v_n}, small for r ≥ R, R and n large. (2.2)
Here ϖ_E are the connection coefficients and derivatives are weighted by r in the angular directions. [CK] 2.4 has shown that the *coordinate* form of the metric in [KS] does not give this. The condition on ∂_tg in (S′)(a) is superfluous ([RTL] 1.3).

**(N3) For two ends** ([B], (D_ω), Lemma 7): the constant in (2.1) is ≤ ω, with a fixed small ω, in J derivatives; and no timelike geodesic of finite length stays outside the hole.

**(N4)** The Cauchy surface may be asymptotic to {t = β·x+O(log r)}, |β| small ([C] (S′)).

---

## 3. Near zone

Put η(v) = ε₀v^{−1−δ_dec}. K = Kerr(a_∞,m_∞). Slab 𝒩_{v} = {r₊(1−δ_𝓗) ≤ r ≤ 2R}∩{advanced time in [v−L,v+L]}, L fixed.

> **Lemma 1 (coordinate form with derivatives; PROVED HERE, given (1.1)).** *The map Φ_i: 𝓜^{(int)} → K, (u̲,r,θ,φ) ↦ the point of K with the same ingoing coordinates, satisfies in smooth local charts of K |∂^j(Φ_{i\*}g−g_K)| ≤ Cη for j ≤ k_small−1. The same holds for Φ_e: 𝓜^{(ext)}∩{r ≤ 2R} → K with outgoing coordinates.*

*Proof.* Let x^α ∈ {u̲,r,J^{(p)}}. [KS]: g^{αβ} = −½e₄(x^α)e₃(x^β)−½e₃(x^α)e₄(x^β)+∇x^α·∇x^β. By 1.3 each e_μ(x^α) is a Kerr function plus an element of (Γ_g,Γ_b) times a power of r, and r is bounded. The products ∇x^α·∇x^β contain Re 𝔍·Re 𝔍 and similar products. Their values are the Kerr functions, because the identities for 𝔍·𝔍̄, 𝔍_±·𝔍̄_±, Re 𝔍_±·Re 𝔍 are propagated exactly ([KS], Lemma on propagation of 𝔍); the remaining product Re 𝔍_+·Re 𝔍_− follows from ∑J^{(p)}∇J^{(p)} = 0, up to Γ_b. So g^{αβ}−g_K^{αβ} = O(η). The matrix (e_μ(x^α)) is invertible uniformly, also at r = r₊: on K, e₃ = −∂_r, e₄ = |q|^{−2}(2(r²+a²)∂_{u̲}+Δ∂_r+2a∂_φ), and e₁, e₂ span the rest. So each ∂_α is a combination of e_μ with coefficients that are bounded with their 𝔡-derivatives, and ∂^j is controlled by 𝔡^{≤j}. One derivative is lost, because the coefficients contain first derivatives of x^α. ∎

> **Lemma 2 (one chart through 𝓣; PROVED HERE).** *There is Φ: 𝒩_v → K, a C^{J+2} diffeomorphism onto its image, J+4 ≤ k_small, with |∂^j(Φ_\*g−g_K)| ≤ Cη, j ≤ J+1, C independent of v.*

*Proof.*
1. On 𝓣 the two maps agree as maps: u̲ = u, r = r₀, equal angles (normalize the two Kerr coordinate systems to agree at r = r₀).
2. *First normal derivative.* dΦ_e(^{(ext)}e₄) = ∂_r|_{out} exactly. dΦ_i(^{(int)}e₄) = e₄^{K,in}+O(η), and on K e₄^{K,in} = λ_K∂_r|_{out}, λ_K = Δ/|q|². With ^{(int)}e₄ = λ^{(ext)}e₄ this gives dΦ_i = dΦ_e+O(η) on 𝓣, with tangential derivatives.
3. *Higher derivatives.* For Φ with Φ^\*g_K = g+ρ one has ∂²Φ = Γ[g]∂Φ−Γ[g_K](∂Φ,∂Φ)+O(∂ρ). g is smooth across 𝓣. So the 2-jets agree up to O(η), and by induction all jets up to order J+2.
4. Let S be an extension operator applied to the jet of Φ_i−Φ_e on 𝓣 (in charts of K): S is supported in r₀ ≤ r ≤ r₀+1, has that jet at 𝓣, and ‖S‖_{C^{J+2}} ≤ Cη. Put Φ = Φ_i for r ≤ r₀, Φ = Φ_e+S for r ≥ r₀. ∎

(If a smooth map is wanted, mollify Φ; the error is as small as desired in C^{J+2} on each compact piece.)

> **Proposition 1 (near-zone input; PROVED HERE, given [S]).** *Let J be given, k_small ≥ J+6. Then (2.1) holds on r₊(1−δ_𝓗) ≤ r ≤ R with δ = δ_dec and constant Cε₀. For each C_R ∈ ℝ the development contains, for v ≥ v₀, the surface Σ₀ = Φ^{−1}{u+v = C_R}, and its data satisfy [F] (2.1) with D₀ = Cε₀ and exponent 1+δ_dec. All quantities in the table of Section 2 have on Σ₀ the rate Cε₀v^{−1−δ_dec} with J angular derivatives.*

*Proof.* The first statement is Lemma 2. On K, the region 𝓩 between {r = r₊(1−δ_𝓗/2)} and {s = C_R} is, for one unit of v, compact, and translation in v is an isometry. The past of a point of Σ₀ with parameter v meets {r = r₊(1−δ_𝓗/2)} in |v′−v| ≤ L(C_R,a,m). This surface is spacelike. The data on it are Cη(v)-close to K in C^{J+1}. Cauchy stability for the vacuum equations on a fixed compact lens gives closeness C′η(v) in C^{J}. C′ does not depend on v. (If Σ₀ already lies in r ≥ r₊(1−δ_𝓗/2), nothing is to be done.) Extend Φ by this comparison. On Σ₀ prescribe u = −v+C_R, v, θ_\* by Φ. This is the gauge of [F] 1.1. By [DL] Propositions 4.9 and 4.11, and the Gauss, Codazzi, and Bianchi equations, all entries of the table are functions of the 3-jet of g along Σ₀. The weights Ω^k are bounded on Σ₀, from both sides. ∎

**Margin.** The exponent of [S] is 1+δ_dec, the need is 1+δ with any δ > 0. Lemmas 1, 2 and Proposition 1 contain no integration in v over an unbounded interval. So **no power and no logarithm is lost.** For [B]: ω = Cε₀, J derivatives. This is stated in [S], and not an additional use of a proof, in contrast to [H] ([RB] 3.1).

---

## 4. The double null frame near the horizon

This section writes the translation in the notation of [KS]. Section 3 already gives all that [F] needs. The section is a second derivation of the table, and it supplies the alternative entrance on 𝓗₊.

### 4.1 Optical functions
On K∩{r₋ < r₁ ≤ r ≤ 2R} the function v_K of [DL], extended outward along the generators, is smooth, with regular spheres: [C] Lemma 1 shows that the cones v = const have no focal point for r ≥ r₊, and for r < r₊ this is [DL], Appendix A. For the interior u_K is smooth on each {s ≥ −s₁}.

> **Lemma 3 (PROVED HERE).** *For late v there are functions v, θ^A on 𝒩_v and u on 𝒩_v∩{r ≤ r₊−c}, with g^{−1}(dv,dv) = 0, g^{−1}(du,du) = 0, g^{−1}(du,dθ^A) = 0, equal to the Kerr values on Φ^{−1}(Σ₀), and*
> |∂^j(v−v_K, θ−θ_K)| ≤ Cη, |∂^j(u−u_K)| ≤ Cη (j ≤ J).

*Proof.* dv is the null covector field whose Hamiltonian flow H = ½g^{αβ}p_αp_β starts from Σ₀. The covector p on Σ₀ is determined by the values of v on Σ₀ and H = 0, one root of a quadratic equation with a nonzero discriminant (Σ₀ is spacelike). So p−p_K = O(η). The flow from Σ₀ to r = 2R has bounded length and stays in the compact set 𝒩_v. Its right side differs from that of K by O(η) in C^{J}. Gronwall's inequality gives the bound for the flow map and its derivatives. The flow map of K is a diffeomorphism with bounded inverse, so the flow map of g is one for late v. The same for u. ∎

(Here the coefficients of the transport equations are those of [S], and the length is bounded. This is the reason that no decay is lost. Over an unbounded length the statement is Lemma 6 below.)

### 4.2 Lorentz coefficients
Let e be the ingoing PG frame and e′ the double null frame e₃′ = ∂_u (parallel to −∇v), e₄′ = Ω^{−2}(∂_v+b), e_a′ tangent to S_{u,v}. [KS], Lemma on frame transformations:
 e₄′ = λ(e₄+f^be_b+¼|f|²e₃), e_a′ = (δ_a^b+½f̲_af^b)e_b+½f̲_ae₄+(½f_a+⅛|f|²f̲_a)e₃,
 e₃′ = λ^{−1}((1+½f·f̲+(1/16)|f|²|f̲|²)e₃+(f̲^b+¼|f̲|²f^b)e_b+¼|f̲|²e₄). (4.1)

> **Lemma 4 (PROVED HERE).** *On 𝒩_v∩{r ≤ r₊−c}: (f,f̲,log λ) = (f,f̲,log λ)_K+O(η) with J−1 derivatives. (f,f̲)_K is of size a sin θ and does not decay in v.*

*Proof.* Two null pairs that are nowhere cross-parallel (e₄′ not parallel to e₃) are related by one (f,f̲,λ), and by (4.1) λ = −½g(e₄′,e₃), λf_a = g(e₄′,e_a), and f̲ is a smooth function of g(e₃′,e_a), f, λ. These are smooth functions of the components of g, du, dv, dx^α, and e_μ(x^α). All differ from K by O(η) (Lemmas 1, 3). The condition holds on K on the compact set, and so near K. On K, f ≠ 0 for a ≠ 0: the principal null directions are not orthogonal to the spheres S_{u,v}. ∎

**Consequence.** The simplified transformation formulas ("for small |F|") of [KS] may not be used. The full formulas with all higher terms hold for every size of (f,f̲).

### 4.3 Components and rates
For each Ricci coefficient Γ′ ∈ {χ, χ̲, η, η̲, ζ, ω, ω̲, ξ, ξ̲} and each curvature component, [KS], Proposition on transformation formulas, has the form
 Γ′ = 𝒫_Γ(Γ; f,f̲,λ^{±1}; ∇′f, ∇′f̲, ∇′log λ, ∇₃′, ∇₄′ of the same), R′ = 𝒫_R(R; f,f̲,λ^{±1}), (4.2)
with universal polynomials 𝒫, linear in Γ, R, and the derivatives. Examples, verbatim to leading order: "λ^{−1}tr χ′ = tr χ+div′f+f·η+f·ζ+Err", "λχ̲̂′ = χ̲̂+∇′⊗̂f̲+f̲⊗̂η̲−f̲⊗̂ζ+Err", "λ^{−2}α′ = α+(f⊗̂β−\*f⊗̂\*β)+(f⊗̂f−½\*f⊗̂\*f)ρ+(3/2)(f⊗̂\*f)\*ρ+l.o.t.". Subtract (4.2) on K:
 Γ′−Γ′_K = 𝒫_Γ(Γ;F;∂F)−𝒫_Γ(Γ_K;F_K;∂F_K) = O(|Γ̌|+|F−F_K|+|∂(F−F_K)|).

| needed ([F]) | source terms in (4.2) | rate in v | need | margin | derivatives left |
|---|---|---|---|---|---|
| χ̲′, ω̲′ (∂_u-direction) | X̲̂, tr X̲ˇ; ξ̲ = ω̲ = 0; ∇′f̲; ∇₃′log λ | 1+δ_dec | 1+δ | δ_dec−δ > 0, any δ < δ_dec | J−2 |
| X′ = Ω²χ′ | X̂, tr X̌, ∇′f, f·(H,Z) | 1+δ_dec | 1+δ | same | J−2 |
| η′, η̲′ (ζ′ = η′) | Ȟ, Ž, Ȟ̲; ∇₃′f, ∇₄′f̲, ∇′log λ | 1+δ_dec | bounded; on Σ₀ 1+δ | same | J−2 |
| ϖ = L log Ω, H | b, I, and one derivative | 1+δ_dec | same | same | J−2 |
| α′, β′, ρ′, σ′, β̲′, α̲′ | A, B, P̌, B̲, A̲, and F−F_K times P_K | 1+δ_dec | same | same | J−1 |

**α̲′ is contained.** A̲ is in Γ_b of the interior norm with the full rate. [F] needs α̲ and α only on Σ₀, where Ω is bounded from both sides.
**Order of loss.** Metric 1, frame 1, Ricci coefficients 1, curvature through (4.2) 0. In total at most 4 derivatives between k_small and Σ₀. I use k_small ≥ J+10.

### 4.4 The horizon and the time parameters
> **Lemma 5 (PROVED HERE, given (1.1) and [KS] on 𝓗₊).** *In the chart Φ the event horizon is a graph r = r_{+,∞}+h(v,θ), |∂^{j}h| ≤ Cε₀v^{−1−δ_dec} for j ≤ J−2.*

*Proof.* 𝓗₊ is an achronal null hypersurface without future end points of its generators. Write the generator direction as e₄+f·e+¼|f|²e₃ in the ingoing PG frame, f = 0 on K at r₊. Put ϱ = r−r_{+,∞}. With e₃(r) = −1, e₄(r) = Δ/|q|²+O(η), and the transport equation of [KS] for F = f+i\*f (∇_{λ^{−1}e₄′}F+½tr X F+2ωF = −2Ξ−χ̂·F+E₁(f,Γ)), and tr X_K = O(ϱ), 2ω_K = −c₊+O(ϱ) near r₊, c₊ > 0:
 ϱ′ = c₊ϱ+O(ϱ²)−¼|f|²+O(η), f′ = c₊f+(rotation)+O(ϱ+η)f+O(|f|²)+O(η).
By [KS] |ϱ| ≤ C√ε₀ on 𝓗₊. Then f is small there: if |f| ≥ ε₀^{1/8} at one time, f grows exponentially to a fixed size c and stays above c/2 for a time ≥ c, so ϱ decreases by a fixed amount; contradiction. So (ϱ,f) is a small bounded solution of a system whose linear part is expanding. It is unique, and (ϱ,f)(v) = O(∫_v^∞e^{−c₊(v′−v)/2}η(v′)dv′) = O(η(v)). Derivatives in v and θ satisfy the differentiated system: the same expanding part, and coefficients O(η) on the base, with ∫η dv < ∞. ∎

- This improves the exponent 1+δ_dec/2 of [KS] to 1+δ_dec.
- *Definition of the horizon.* [S] and [KS] use the boundary of the past of null infinity. So does Lemma 5. In [F] the horizon is not used; there the boundary is {v = ∞} inside. No identification between two different definitions is necessary.
- *Advanced time.* On K, 2v_K = u̲+w(r,θ), w smooth near r₊ (normalization v = ½(t+r_\*)). On 𝓜, v = v_K∘Φ on Σ₀, and |v−v_K∘Φ| ≤ Cη in 𝒩_v. So ½u̲ and v differ by a bounded function that converges. There is no logarithmic drift: ě₄(u̲) ∈ rate 1+δ_dec is integrable, and the reference parameters are the final ones.
- *Reference sphere.* [F] prescribes u = −v+C_R and θ_\* on Σ₀. The values θ_\*∘Φ satisfy this exactly. The co-rotating angle of [F] is θ_\*−b_∞v, a change that is the same on g and on K.

**Proposition 2 of [F]** (entrance on 𝓗₊) has its hypothesis satisfied: Lemma 5 and Lemma 2 give all derivatives of the parallel frame quantities W^♯ on 𝓗₊ at rate Cε₀v^{−1−δ_dec}. This is not used below.

---

## 5. Far zone, u ≥ 1 (items T1 to T3 of [CK])

R ≥ r₀ is large; all constants C are independent of R, n, ε₀. For k ≤ k_small−2 put
 𝖶 = r^{−2}+ε₀r^{−1}u^{−1−δ_dec}. By (1.1) every element q̌ of Γ_g∪Γ_b satisfies r^{−2}+|𝔡^{≤k+1}q̌| ≤ C𝖶.
**O_\*(𝖶)** denotes a function bounded by C𝖶 with all 𝔡-derivatives up to the order in question.

### 5.1 T1: the tetrad
N^1 = J^{(+)}, N^2 = J^{(−)}, N^3 = J^{(0)}, so ∑(N^i)² = 1. Put
 E₀ = ½(e₄+e₃), N̂ = ½(e₄−e₃), Y_i = r∇N^i (horizontal), Ẽ_i = N^iN̂+Y_i, G_ij = g(Ẽ_i,Ẽ_j), E_i = (G^{−1/2})_{ij}Ẽ_j. (5.1)

> **Lemma 6 (T1; PROVED HERE, given (1.1)).** *For R large and ε₀ small E is an orthonormal tetrad on {r ≥ R, u ≥ 1}, |G−1| ≤ C(r^{−2}+ε₀u^{−1−δ_dec}), and all connection coefficients ϖ_E(E_a;b,c) = g(D_{E_a}E_b,E_c) are O_\*(𝖶). Also ϖ_E(e₄;·,·) = O_\*(r^{−2}+|Γ_g|).*

*Proof.* g(E₀,E₀) = −1, g(N̂,N̂) = 1, E₀ ⊥ N̂, Y_i ⊥ E₀, N̂. In Kerr r²∇N^i·∇N^j = δ_ij−N^iN^j+O(r^{−2}) (inverse metric components in [KS], Lemma on (u,r,x¹,x²)). The perturbation adds rΓ_b. This gives G. The Ricci formulas of [KS] give, with ξ = ω = 0 and η̲ = −ζ:
1. D_aE₀ = ½(χ+χ̲)_{ab}e_b−½ζ_ae₄+½ζ_ae₃; D₃E₀ = ω̲(e₄−e₃)+(ξ̲+η)_be_b; D₄E₀ = −ζ_be_b. On Kerr tr χ+tr χ̲ = 2r|q|^{−2}(1−Δ|q|^{−2}) = O(r^{−2}), and the traces of the antisymmetric parts, η, ζ, ω̲ are O(r^{−2}). So DE₀ = O_\*(𝖶).
2. D_aN̂ = ½(χ−χ̲)_{ab}e_b−½ζ_a(e₄+e₃) = r^{−1}e_a+O_\*(𝖶); D₃N̂, D₄N̂ = O_\*(𝖶).
3. D_aẼ_i = e_a(N^i)N̂+N^iD_aN̂+∇_aY_i+½χ_{ab}Y_i^be₃+½χ̲_{ab}Y_i^be₄. The last two terms are −r^{−1}(Y_i)_aN̂+O_\*(𝖶) = −e_a(N^i)N̂+O_\*(𝖶). ∇_aY_{i,b} = r∇_a∇_bN^i, since ∇r = 0. ∇N^i is −Im 𝔍 or Re 𝔍_± plus Γ_b, and ∇𝔍_± consists of 𝓓̄·𝔍_± and 𝓓⊗̂𝔍_±; with their Kerr values, r∇_a∇_bN^i = −r^{−1}N^iδ_ab+O_\*(𝖶). It cancels N^ir^{−1}e_a. So D_aẼ_i = O_\*(𝖶).
4. *Direction e₃; this is the line that matters.* For scalars, [∇₃,∇_b]N = −χ̲_{bc}∇_cN+(η−ζ)_be₃(N)+ξ̲_be₄(N), and e₄(N) = 0. So
  ∇₃Y_i = (e₃(r)−½r tr χ̲)∇N^i−½r atr χ̲ \*∇N^i−rχ̲̂·∇N^i+r∇(e₃N^i)+r(η−ζ)e₃(N^i). (5.2)
  On Kerr e₃(r)−½r tr χ̲ = −Δ|q|^{−2}(1−r²|q|^{−2}) = O(r^{−2}). In the perturbation ě₃(r) ∈ rΓ_b is multiplied by ∇N = O(r^{−1}), and r∇(ě₃N^i) ∈ r∇Γ_b ⊂ 𝔡Γ_b. e₃(N^i) on Kerr is O(r^{−2}). So ∇₃Y_i = O_\*(𝖶). D₃Ẽ_i = e₃(N^i)N̂+N^iD₃N̂+∇₃Y_i+(η·Y_i)e₃+(ξ̲·Y_i)e₄ = O_\*(𝖶).
5. ∇₄Y_i = (1−½r tr χ)∇N^i−½r atr χ \*∇N^i−rχ̂·∇N^i, D₄Ẽ_i = N^iD₄N̂+∇₄Y_i+(η̲·Y_i)e₄: only r^{−2} and Γ_g occur.
6. e_μ(G_ij) = g(D_μẼ_i,Ẽ_j)+g(Ẽ_i,D_μẼ_j) = O_\*(𝖶). G^{−1/2} is a smooth function of G near 1. So DE_i = O_\*(𝖶). ∎

*Why the coordinates fail and the tetrad does not.* G_ij−δ_ij is only O(ε₀u^{−1−δ_dec}), without decay in r. An estimate of e₃(G) by "a derivative of rΓ_b" would give u^{−1−δ_dec}, which is not O(𝖶). Step 6 shows that the derivative is better than this.
*Check (script).* Kerr, a = 0.9: r²·max|ϖ_E| = 1.00 to 1.20 for r = 20, 200, 2000 and three angles, also near the axis. A nonvacuum test metric with an outgoing PG structure and ě₃(r), ě₃(J), ∇u-type deviations of the size of Γ_b: r·max|ϖ_E| = 0.043, 0.055, 0.056 at r = 50, 500, 5000, while r·max|∂g| in the coordinates (u+r, rN) is 2.6, 25.8, 258. This confirms the lemma and the statement of [CK] that the coordinate form is not sufficient.

*Coordinates.* (u,r,N) are coordinates on r ≥ R. ∂_r = e₄, and ∂_u, ∂_N at fixed other coordinates are combinations of e₃, e₄, re_a with coefficients that are bounded with all 𝔡-derivatives. So ∂_u, ∂_N, r∂_r applied to elements of Γ_g∪Γ_b keep the bounds.

### 5.2 T2: the incoming cones
v, θ are the functions of Section 4, extended outward along the generators. p = ∇v up to a constant sign, normalized so that p³ > 0, p = p³e₃+p⁴e₄+p̸, p⁴ = |p̸|²/(4p³), 𝓁 = rp̸ (components 𝓁·Y_i).

> **Lemma 7 (T2; PROVED HERE).** *For n large the cones {v = c}, |c−v_n| ≤ 2, extend smoothly through {r ≥ r₁, u ≥ 1}. With X = (u,N,𝓁,log p³) as functions of (r;v,θ): |D̃^αX| ≤ C for |α| ≥ 1, D̃ = (∂_v,∂_θ) at fixed r; the matrix ∂(u,N)/∂(v,θ) differs from its value at r = R by at most C(ε₀+R^{−1}); ∂_vN = O(v_n^{−1}) for r ≥ v_n/8; −C ≤ du/dr ≤ −1 along the generators.*

*Proof.* D_pp = 0 and the Ricci formulas give (derivative along p, e₄ geodesic)
 p(p³) = 2ω̲(p³)²−p³(η+ζ)·p̸−½χ(p̸,p̸),
 ∇_pp̸_a = −p³χ̲_{ab}p̸^b−p⁴χ_{ab}p̸^b−2(p³)²ξ̲_a−2p³p⁴(η+η̲)_a. (5.3)
Also p(r) = p³e₃(r)+p⁴, p(u) = p³e₃(u)+p̸·∇u, p(N) = p³e₃(N)+p̸·∇N. In 𝓁 = rp̸ the terms r^{−1} cancel:
 d𝓁/dr = O_\*(r𝖶_b)+O_\*(𝖶)(𝓁+𝓁³), d log p³/dr = O_\*(𝖶)(1+𝓁²), dN/dr = O_\*(𝖶)(1+𝓁), du/dr = −2+O(r^{−1})+O_\*(ε₀u^{−1−δ_dec})+O_\*(𝖶)𝓁, (5.4)
with r𝖶_b = ε₀u^{−1−δ_dec} (from ξ̲). The Kerr part of du/dr does not depend on u, and its N-derivative is O(r^{−2}).
*Integrals.* du/dr ∈ [−3,−1] for R large, ε₀ small. So ∫u^{−1−δ_dec}dr ≤ C and ∫𝖶dr ≤ C(R^{−1}+v_n^{−1}): for r ≤ v_n/8 one has u ≥ v_n/2; for r ≥ v_n/8 the factor r^{−1} is ≤ 8/v_n. (5.5)
At r = R the values are O(η(v_n))-close to K (Lemma 3), where 𝓁 is bounded by [C] Lemma 1. By (5.4), (5.5) 𝓁 is bounded and N changes by O(R^{−1}+v_n^{−1}).
*Derivatives.* D̃X solves the linearized system. Its coefficients are derivatives of the right sides in (u,N,𝓁,log p³). By the remark on coordinates they have the bounds in (5.4). Their integrals are ≤ C, and those of the (u,N)-block are ≤ C(ε₀+R^{−1}+v_n^{−1}). Gronwall's inequality and induction on |α| give the bounds. **No logarithm occurs.** The matrix at r = R is close to that of K: ∂_vu = 2, ∂_vN = 0, ∂_θN nondegenerate ([C] Lemma 1). ∂_vN(r) = O(η(v_n))+∫D̃_v(dN/dr)dr, and the Kerr part of dN/dr depends on (r,N,𝓁) only; with ∂_v𝓁 = O(η+∫ε₀u^{−1−δ_dec}…) one obtains, for the part from r ≤ v_n/8, O(v_n^{−1−δ_dec} log v_n), and O(v_n^{−1}) from the rest. ∎

> **Lemma 8 (PROVED HERE).** *□v = p(r)(2/r+O_\*(𝖶)), up to the constant sign of p. The volume density √g in (r,v,θ) satisfies ∂_r log(√g p(r)) = 2/r+O_\*(𝖶).*

*Proof.* div p = p³tr χ̲+p⁴tr χ+div p̸+(η+η̲)·p̸+e₃(p³)+e₄(p⁴)−2ω̲p³. div p̸ = O_\*(r^{−2}); e₃ = (p−p̸−p⁴e₄)/p³ and p(p³) = O_\*(𝖶), re_a(p³) = O_\*(1), so e₃(p³) = O_\*(𝖶). p³tr χ̲ = −2p³/r+O_\*(𝖶), and p(r) = −p³(1+O(r^{−1})+rΓ_b)+O(r^{−2}). The second statement is the coordinate formula for the divergence of p = p(r)∂_r. ∎

### 5.3 T3: amplitudes and energy
**Proposition 3 of [C].** Parts (i) and (iii) are identities for tensors; no gauge or frame occurs. Part (ii) must be shown with b_j(a,c) = rB_j(E_a,E_c).

> **Lemma 9 (PROVED HERE).** *If D̃^αb_i = O(1) for i ≤ j, then r𝓛B_j(E_a,E_c) = O_\*(𝖶) in {r ≥ R, u ≥ 1}. The solution of 𝓣B_{j+1} = −𝓛B_j has D̃^αb_{j+1} = O(1). Constants do not depend on n.*

*Proof.*
1. *Transport.* 𝓣B(E_a,E_c) = 2p(B(E_a,E_c))+ϖ_E(p)∗B+(□v)B = 2p(r)r^{−1}(∂_rb+O_\*(𝖶)b) by Lemmas 6 and 8. With (5.5) this gives the second statement from the first.
2. *Scalar part.* Let f = b/r be one component. In (r,v,θ): g^{vv} = g^{vA} = 0, g^{rv} = p(r). Put V = g^{rv}∂_v+g^{rA}∂_A, ζ = (∂_θN)^{−1}∂_vN, T₀ = ∂_v−ζ^A∂_A. ∇r = −½e₃−½e₃(r)e₄, so (∇r)(N) = −½e₃(N) = O_\*(𝖶). The left side is g^{rr}∂_rN+p(r)∂_vN+g^{rA}∂_AN. By (5.4) ∂_rN = O_\*(𝖶). So **V = p(r)T₀+O_\*(𝖶)∂_θ**. By (5.4) also ∂_rζ = O_\*(𝖶).
3. □f = g^{−1/2}∂_r(√g g^{rr}∂_rf)+g^{−1/2}∂_r(√gVf)+V(∂_rf)+κ∂_rf+g^{−1/2}∂_A(√gg^{AB}∂_Bf), κ = g^{−1/2}∂_i(√gV^i).
  - Second plus third term: p(r)[(∂_r+2/r)T₀(b/r)+T₀∂_r(b/r)] = p(r)[2r^{−1}T₀∂_rb+r^{−1}(∂_rζ)∂_θb+(2/r²−1/r²−1/r²)T₀b] = r^{−1}O_\*(𝖶). **The terms r^{−2}T₀b cancel.** The rest O_\*(𝖶)∂_θ gives the same bound.
  - κ: from □r = g^{−1/2}∂_r(√gg^{rr})+κ. The Ricci formulas give □r = −½tr χ̲+2ω̲−½e₃(r)tr χ = 2/r+O_\*(𝖶). With g^{rr} = −e₃(r), p(r) = −p³g^{rr}+p⁴, and Lemma 8: κ = 2/r−g^{rr}(2/r−∂_r log p(r))−∂_rg^{rr}+O_\*(𝖶). Here (1−g^{rr})/r = O_\*(𝖶), and g^{rr}∂_r log p(r)−∂_rg^{rr} = O_\*(𝖶), because ∂_r log p³ = O_\*(𝖶). So κ = O_\*(𝖶), and κ∂_rf = r^{−2}O_\*(𝖶).
  - First term: √gg^{rr} = r²·(slowly varying factor with ∂_r log = O_\*(𝖶)), and r²∂_r(b/r) = −b+r∂_rb. The result is r^{−2}(O_\*(𝖶)+∂_r(r∂_rb)) = r^{−1}O_\*(𝖶), since ∂_rb = O_\*(𝖶), and ∂_r along the generator keeps O_\*(𝖶).
  - Angular term: g^{AB} = O_\*(r^{−2}). It gives r^{−3}.
4. *Tensor part.* □(B)(E_a,E_c)−□(B(E_a,E_c)) = ϖ_E∗E(B(·,·))+(Eϖ_E+ϖ_E∗ϖ_E)∗B = r^{−1}O_\*(𝖶). Riem∗B = O_\*(𝖶)r^{−1}, since every curvature component is r^{−3} or in Γ_g∪Γ_b. ∎

**Proposition 5 of [C] (energy).** Its proof uses: a time function with uniformly spacelike level sets, a timelike multiplier, commutators, the slab width, and the outer boundary {v+t/(8v_n) = const}.
- *Time.* t = u+r: g^{−1}(dt,dt) = −e₄(t)e₃(t)+|∇u|² = −1+O(r^{−1}+ε₀). Uniformly timelike.
- *Unknown.* δ = g̃−g in wave gauge relative to g solves (g+δ)^{αβ}D_αD_βδ+2Riem∗δ = Q(Dδ,Dδ). This is a tensor equation. Take the components δ(E_a,E_b). The multiplier E₀ has deformation tensor O_\*(𝖶) (Lemma 6). The commutator of the equation with E_c has coefficients E^{≤k}ϖ_E, E^{≤k}Riem = O(𝖶). So (2.7) of [C] holds with 𝖶 in place of W, and ∫𝖶dt ≤ C by (5.5).
- *Boundary.* g^{−1}(d(v+t/(8v_n)),·)²: g^{−1}(dv,dv) = 0 exactly and g^{−1}(dv,dt) < −c; the argument of [RTL] 1.7 holds.
- *Source.* F_M𝓛B_M has L²-norm ≤ Cε_n𝖶λ^{K+1−M} on a slice by Lemma 9.
So the estimate (2.6) of [C] holds on {u ≥ 1} once data are given at the end u ≈ 2. For R₁ ≤ r ≤ R, and inside the hole, [C] uses (N1) only, which is Proposition 1. **Sections 2.7 and 2.8 of [C] are inside the hole and do not change.**

---

## 6. The region u ≤ 2 and the match (item T4)

Data on Σ: the rest-frame slice of Section 7, with sup r^{s₀+j}|∂^j(γ−γ_K)|, sup r^{s₀+1+j}|∂^j(k−k_K)| ≤ ε₁, j ≤ d, s₀ > 3/2. K₀ = Kerr(a₀,m₀).

**What is wrong with the two sources named in [CK].** [Sh], Theorem 1.7 (main theorem, version 2), controls O_q, q ≤ 2, and curvature with at most one derivative in the solution. [H], Theorem 5.17, is not affected by the unrepaired step, but it is in the preprint that this run wants to avoid.

> **Proposition 2 (PROVED HERE, given [LR], main theorem (published), and [MOT], obstruction-free gluing on annuli).** *For every J, ς ∈ (0,1/10), and γ < 1/2 there are T(J,ς,γ,a₀,m₀), and then ε₁ > 0, d, such that the development of Σ contains 𝓔 = D⁺({t = T, r ≥ T/2}), with harmonic coordinates (t,x) in which, h = g−η, q = r−t̂ (t̂ = t−T), Z ∈ {∂, Ω_{αβ}, x^α∂_α}:*
> |Z^Ih| ≤ C_Tr^{−1+ς}, |∂Z^Ih| ≤ C_Tr^{−1+ς}(1+|q|)^{−1−γ}+C_Tr^{−2+ς}, |I| ≤ J. (6.1)
> *𝓔 contains {1 ≤ u ≤ T/8, t ≥ T} of 𝓜^{(ext)}. The coordinates extend to {|t̂| ≤ cr, r ≥ C_T} to the past, with |(r∂)^jh| ≤ Cr^{−1} there.*

*Proof.*
1. *To time T.* For fixed T the development for 0 ≤ t ≤ T, r ≥ r₊(1−δ), is C(T)ε₁-close to K₀ with the same weights: finite-time Cauchy stability on each unit ball, with the weight r^{s₀} constant up to a factor C(T) over the domain of dependence.
2. *Scaling.* Scale lengths by T/128. On r ≥ T/4 the data are Kerr data of mass ≤ Cm₀/T, plus C(T)ε₁. In isotropic-type coordinates of the Boyer–Lindquist slice g_ij = (1+M/r)δ_ij+O(m₀²T^{−2}r^{−2}), k = O(a₀m₀T^{−2}r^{−3}).
3. *Filling.* [MOT], theorem on almost flat data on annuli (shortened, not verbatim): given s > 3/2 and Γ > 1, let ΔE > |ΔP|, ΔE/√((ΔE)²−|ΔP|²) < Γ, ΔE < ε_o², |ΔC|+|ΔJ| < μ_oΔE, ‖(g_in−δ,k_in)‖²+‖(g_out−δ,k_out)‖² < μ_oΔE, with ε_o, μ_o depending on s, Γ. Then there is a solution (g,k) of the constraints on B₆₄∖B₁ with (g,k) = (g_in,k_in) in A₁, (g,k) = (g_out,k_out) in A₃₂, ‖(g−δ,k)‖² < C_oΔE. Take the inner data flat, the outer data those of step 2, s = N+3. ΔE ≈ c m₀/T; ΔP, ΔC, ΔJ = O(T^{−2})+C(T)ε₁; the norms squared are O(T^{−2}). So all conditions hold for T ≥ T(N), then ε₁ small. "Persistence of regularity" gives smooth data.
4. *Global theorem.* [LR]: data g₀ = δ+χ(r)(M/r)δ+h₀¹ with E_N(0)+M ≤ ε, E_N(0) = ∑_{|I|≤N}‖(1+r)^{1/2+γ+|I|}∇∇^Ih₀¹‖_{L²}+‖(1+r)^{1/2+γ+|I|}∇^Ik₀‖_{L²}, N ≥ 6, have "a future causally geodesically complete solution", with |∂Z^Ih¹| ≤ C′_Nε(1+t+r)^{−1+C_Nε}(1+|t−r|)^{−1−γ} for r > t, (1+|t−r|)^{−1/2} for r ≤ t, |I| ≤ N−2, and the bounds for Z^Ih¹. The energy theorem there is stated for 0 < γ < ½. *Hypotheses:* ε = C(m₀/T)^{1/2}+C(T)ε₁. The tail of h₀¹ is O(r^{−s₀}), s₀ > 3/2 > 1+γ, so E_N(0) is finite. (Shift of the center and spin are O(r^{−2}).) Choose N = J+4 and T with C_Nε ≤ ς. In 𝓔 one has q ≥ −C_T log r, so the factor in r ≤ t costs a power of log r, contained in r^{ς} after a change of ς. h⁰ gives r^{−2}. By uniqueness this solution is the development of Σ in 𝓔.
5. *𝓔 contains {1 ≤ u ≤ T/8}.* The boundary of 𝓔 in the future is the outgoing cone 𝒞_T from S_T = {t = T, r = T/2}. On K₀ u = T/2−O(m₀ log T)+O(1) on S_T. The O(1) is bounded independently of T: {u = 1} meets the layer region 0 ≤ u_{𝓛₀} ≤ 3 ([KS], Theorem M0, estimates "on the initial data hypersurface 𝓑₁∪𝓑̲₁" in 𝓛₀), and two near-isometries into Kerr differ by a near-isometry of Kerr. Along a generator e₄+f·e+¼|f|²e₃ of 𝒞_T: ξ = ω = 0 give ∇f+½tr χf = O(Γ_g)f+O(r^{−2})f+O(|f|²)Γ, so rf is bounded, and du/dr = f·∇u+¼|f|²e₃(u) = O(r^{−2}). So u ≥ T/4 on 𝒞_T.
6. *Past.* In {|t̂| ≤ cr} rescale each dyadic annulus to unit size: the data are O(r^{−1}) small with all scaled derivatives, and the harmonic-gauge equations have a solution on a fixed scaled time interval, equal to that of step 4 in the overlap. ∎

> **Lemma 10 (match; PROVED HERE).** *On {2 ≤ u ≤ 8, r ≥ 4T} let Λ be the matrix with E_a = Λ_a{}^μF_μ, F the orthonormalized harmonic frame. Then |Λ|+|Λ^{−1}| ≤ C_T, and |D̃^αΛ| ≤ C_Tr^{C_ας} for derivatives along E and rotations.*

*Proof.* At r ≈ 4T both frames are close to frames of K₀, so Λ is bounded there. e₄(Λ) = Λ·ϖ_E(e₄)-terms − Γ_F(e₄)·Λ. The first is O(r^{−2}+|Γ_g|) = O(r^{−2}) for u ≥ 1 (Lemma 6, last statement).
*Second term.* Γ_F(L)_{μν} = ½(∂_νh_{μL}−∂_μh_{νL})+O(|h||∂h|). A derivative transversal to the outgoing cones falls only on h_{LL}, h_{LT}: for μ = L̲, ν ∈ {L,T}, the term ∂_{L̲}h_{νL} contains these components, and the component μ = ν = L̲ is zero. [LR], the same proposition: |∂h|_{L𝓣} ≤ Cε(1+t+|q|)^{−2+δ}(1+|q|)^{−δ} for q > 0, and with (1+|q|)^{1/2} for q < 0 (from the wave coordinate condition). So Γ_F(L) = O(r^{−2+2ς}). The direction of e₄ differs from L by O(r^{−1+2ς}): the outgoing geodesic has bounded direction, its position is its integral, and Γ_F = O(r^{−1+ς}) acts on this difference. So Γ_F(e₄) = O(r^{−2+4ς}), integrable. Λ is bounded. In the other directions dΛ(X) = Λϖ_E(X)−Γ_F(X)Λ, and r|Γ_F| ≤ C_Tr^{ς}. ∎

**Recoil: a point that the outlines miss.** Λ is not the identity at r = ∞. The final hole moves with a velocity O(ε₀) relative to the rest frame of the data, and rΓ_b ≠ 0 at null infinity makes Λ depend on the direction N. So in the harmonic coordinates the generators of the cones v = c have angular momentum 𝓁 = O(ε₀r), not O(log r). The scheme of [C] 2.3 (𝓁 = O(log r)) does not apply in this region as written. It is not needed:

> **Lemma 11 (one dyadic scale; PROVED HERE).** *In the slab |v−v_n| ≤ 2 the region from u = 4 to Σ has r ∈ [v_n/8,8v_n]. There the cones extend smoothly without focal points, with D̃-derivatives of (x/v_n, p) bounded by Cv_n^{Cς}; r𝓛B_j = O(r^{−1}+𝖶₁)v_n^{Cς}, 𝖶₁ = r^{−1+ς}(1+|q|)^{−1−γ}+r^{−2+ς}; |D̃^α(rB_j)| ≤ C_jv_n^{C_jς}; the energy inequality (2.7) of [C] holds with 𝖶₁, ∫𝖶₁dt ≤ v_n^{−1+2ς}.*

*Proof.* In Cartesian components dp/ds = −Γ_F(p)p, so p changes by ∫𝖶₁ = O(v_n^{−1+2ς}) along a generator, with D̃-derivatives up to v_n^{Cς}. So the generators are straight lines x = x_h+sp up to O(v_n^{2ς}). At u = 4 the data (x_h/v_n,p) are given by Lemma 7 and Lemma 10. *No focal point.* Let X = ∂_θx, tangent to the cone section, |X| ≈ r. The bound of D̃_θΛ in Lemma 10 has a factor v_n^{Cς}, which is not admissible in a Jacobian. So I use the intrinsic form. At u = 4: D_Xp = −(p³/r)(1+O(ε₀+R^{−1}))X modulo p, since the second fundamental form of the cone is p³χ̲+p⁴χ+(terms O(r^{−2})), and χ̲̂ ∈ Γ_b is O(ε₀r^{−1}). In components X(p^μ) = (D_Xp)^μ−(Γ_F(X)p)^μ. [LR], Proposition "Estimates for h", states without loss: |∂h|_{𝓣𝓤} ≤ Cε(1+t+|q|)^{−1}, 𝓣 = {L,S₁,S₂}, 𝓤 = {L,L̲,S₁,S₂}. The only component with a logarithm is ∂_qh_{L̲L̲} =: B. It has the form ∂_αh_{μν} = B′q_αq_μq_ν, q_α = ∂_αq, since dq annihilates L, S₁, S₂. In Γ_F(X)p it contributes ½B′(q_Xq_νq_p+q_pq_Xq_ν−q_νq_Xq_p) = ½B′q_Xq_pq_ν, a multiple of L. So X(p) = −(p³/r)(1+O(ε+ε₀+R^{−1}))X+κ′L modulo p, κ′ not controlled by this formula. Along the generator X(s) = X(0)+sX(p)+O(v_n^{Cς}), because p^μ changes by O(v_n^{−1+Cς}) with its θ-derivative. So X(s) = Y(s)+κL modulo p, where Y(s) = (1+|s|p³/r(1+…))X(0) outward has length comparable with r(s). The relation g(X,p) = 0 holds for all s and g(L,p) ≈ −2p³. It gives κ = O((ε₀+T^{−c}+r^{−1+ς})r). Hence |X(s)| is comparable with r(s) for ε₀ small, T large, and the sections stay immersed with area comparable with r².
In coordinates (s,v,θ), p = ∂_s: g^{sv} = 1, g^{vv} = g^{vA} = 0, g^{ss} = O(1), g^{sA} = O(r^{−1}) (here ∂_vN = O(v_n^{−1}) of Lemma 7 is used), g^{AB} = O(r^{−2}). The terms of 𝓛B with ∂_v are 𝓣(∂_vB)+(connection O(𝖶₁))∂_vB; 𝓣(∂_vB) = ∂_v(𝓣B)−(∂_v□v+∂_vΓ(p))B = O(r^{−2}+𝖶₁)r^{−1}; all other terms have two factors r^{−1}. Every bound may carry v_n^{Cς}. Integration over a length ≤ Cv_n gives the bound of B_{j+1}. The energy inequality uses ∂g = O(𝖶₁) only. ∎

*Where the factors v_n^{Cς} go.* The data on Σ have size τ_n = ε_nv_n^{−1+Cς}. In [C] the constants are chosen in the order K, σ, M, J, m. Here ς is chosen after M and J, with C_{J}ς ≤ σ/100, then T, then ε₀, ε₁. Replace M by M+⌈1/σ⌉ and m by m+1. Then every occurrence of v_n^{Cς} is absorbed by λ^{−1} = v_n^{−σ}. Lemma 4 of [C] concerns Σ in Cartesian coordinates and does not change. The lower bound of [C] Theorem 1 is prescribed inside the hole (B̸₀ = q on 𝒞), so the factors do not enter it.

*Change of slices.* t = u+r is used for u ≥ 3, the harmonic time for u ≤ 6. Inside {3 ≤ u ≤ 6} the slab pieces of two such level sets bound a region of bounded size with bounded geometry (Lemma 10), so the energies are equivalent up to a constant (up to v_n^{Cς} for higher orders).

**Result of Sections 5, 6:** [C] Propositions 3, 5 and Theorem 1 hold with (S′)(a) replaced by the conclusions of [S].

---

## 7. Change of slice for nonzero outer momentum

𝒟_w, w > 3/2 ([C] 3.1): data = slice of Kerr with parameters 𝔭 + h, sup r^{s+j}|∂^jh_γ|, sup r^{s+1+j}|∂^jh_k| finite for s < w. 𝔭 contains mass and momentum, and for w > 2 also center and spin. For P ≠ 0 the slice is boosted, k has a part |P|r^{−2}, and neither [S] (weight r^{5/2+δ} on k) nor [LR] (k = o(r^{−2−α})) applies.

> **Lemma 12 (PROVED HERE, local theory only).** *Let d ∈ 𝒟_w, 3/2 < s₀ < w, with velocity β of the outer Kerr slice, |β| ≤ ε₂, and ∑_{j≤d₁}(sup r^{s₀+j}|∂^jh_γ|+sup r^{s₀+1+j}|∂^jh_k|) ≤ ε₂. The maximal development of d contains a spacelike slice Σ′ that equals Σ for r ≤ R₂, and whose data differ from the rest-frame slice of a Kerr metric K₁ = Kerr(a₁,m₁) by h′ with ∑_{j≤d₁−5}(…)(h′) ≤ Cε₂ in the same weights. Σ is asymptotic to {t′ = β·x′+O(log r)} in the coordinates of Σ′.*

*Proof.*
1. Let g_{K₁} be the Kerr metric whose slice is the outer slice of d, in coordinates (t,x) adapted to Σ = {t = 0}. In r ≥ R₂ solve the vacuum equations for g = g_{K₁}+h in wave gauge relative to g_{K₁}, h_{0μ} = 0 on Σ, ∂_th_{0μ} from the gauge condition.
2. Rescale {ϱ/2 ≤ r ≤ 2ϱ} to unit size. g_{K₁} is η+O(m/ϱ) with all derivatives, and the data for h have size Cε₂ϱ^{−s₀}. Local existence on the scaled time interval |t| ≤ 1/8 gives |∂^jh| ≤ Cε₂ϱ^{−s₀−j}, j ≤ d₁−4 (energy estimates and Sobolev embedding, the constant does not depend on ϱ). Overlapping solutions agree, because the gauge is the same. So h is defined in {|t| ≤ r/8, r ≥ R₂} with |∂^jh| ≤ Cε₂r^{−s₀−j}.
3. Let t′ be the rest-frame time of K₁, t = t′ on r ≤ R₂ after a constant shift. On Σ, t′ = O(|β|r+m log r); so {t′ = 0} lies in {|t| ≤ r/8} for ε₂ small, R₂ large. Let Σ′ = {t = χ(r/R₂)·t|_{t′=0}}, χ = 0 for r ≤ R₂, 1 for r ≥ 2R₂. Its slope is ≤ C(|β|+R₂^{−1} log R₂) and tends to zero with ε₂ when the logarithmic part of the reference slices is chosen equal for r ≤ 2R₂. So Σ′ is spacelike.
4. For r ≥ 2R₂ the data of Σ′ are those of {t′ = 0} in K₁ plus the restriction of h: size Cε₂r^{−s₀−j}. For r ≤ 2R₂ they are O(ε₂)-close to Kerr data by smooth dependence on β. ∎

*Remarks.*
- For two ends apply the lemma at each end.
- *ADM clause of [KS], Definition 3.4.2.* (a₁,m₁) must be the ADM parameters of Σ′. The mass is the parameter of K₁. For w > 2 the spin is a parameter too. For 3/2 < w ≤ 2 the ADM angular momentum of Σ′ exists, because in the rest frame its change is ≤ C∫r³·r^{−2}·r^{−5/2−δ}dr < ∞; re-center the reference to it. This changes h′ by O(ε₂r^{−2}), which is allowed for s₀ < 2. Rotate the coordinates so that its direction is the axis. |a₁−a₀|+|m₁−m₀| ≤ Cε₂. The shift of the center is O(r^{−2}).
- The pulses of [C] are imposed on Σ, not on Σ′. The slab between Σ′ and Σ lies in {|t̂| ≤ cr}, where the last sentence of Proposition 2 applies. This is (N4).
- Compared with Lemma 2 of [CK], [H] Sections 5.4 to 5.7 are not used.

---

## 8. The one assertion that is not proved in the sources

**(L)** *For each k and ε₀ there are d and ε₂ such that data on Σ′ as in Lemma 12 (weights s₀ > 3/2+δ_B, d derivatives, size ε₂) generate an (ε₀,k)-admissible layer.*

- [S] asserts this: Remark 1.3 ("We can immediately identify a large class"), and Theorem 1.2 is formulated for "general" data O(ε₀r^{−3/2−δ}).
- *What the two cited papers contain.* [FST], precise theorem: data in H²_{−q−δ}×H¹_{−q−δ}. This is a construction; for given data it is not needed. [Sh], main theorem: norms 𝒪 with q ≤ 2 and curvature with at most one derivative. The layer norm needs k_large+10 derivatives, with r²|Γ_g|+r|Γ_b|+r^{7/2+δ_B/2}(|A|+|B|) ≤ ε₀². **So the number of derivatives in Remark 1.3 is not covered by its citations.** The usual statement is that higher derivatives follow by commutation.
- *Severity.* I see no sign that (L) is false. The size ε₀² is a fixed number, so only qualitative smallness is needed.
- **OUTLINE of a proof with the means of this file.** (1) Proposition 2 gives existence for u ≤ T/8 and all derivatives with the loss r^{ς}. (2) Remove the loss: integrate the Bianchi equations of B̲, A̲, P̌ and the null structure equations of Γ_g, Γ_b along e₄ from the compact part, with sources O(r^{−2+Cς}); integrate ∇₃(r²B) and ∇₃(rA) from spatial infinity, where ∫^{r}|U|^{−1/2−δ}dU = O(r^{1/2−δ}) gives B, A = O(r^{−7/2−δ}). (3) Smallness: weighted room δ−δ_B/2 > 0 for A, B; for the other components the integrals from r = R′ are O(R′^{−1+Cς}), and the value at R′ is small by finite-time stability. (4) Construct the PG frame from a sphere at r = r₀, u ∈ [0,3]. *Not written:* the frame in step (2) before the PG frame exists, and the commutators of step (2) with the logarithmic divergence of the cones.

**Consequence:** "conditional on [S]" must be read as: conditional on [S], Theorem 1.4 **and** Remark 1.3 in the form (L). (L) is a part of the preprint, so no second preprint enters. The condition is stronger than Theorem 1.4 alone.

*Also in [S]:* it states that Theorems M0, M3 to M7, and the Ricci part of M8 of [KS] "already hold for all subextremal angular momenta". [KS] states its main theorem for small |a₀|/m₀ only. I did not check this claim, nor the companions 2609.40315, 2603.23437, 2410.02341.

---

## 9. Conclusion

### 9.1 The lemma on geodesics for (N3)
[B] Lemma 7 used [H] for |∂_tg| near null infinity and the function r, whose second derivative is not controlled here (e₃(ě₃r) is only O(u^{−1−δ_dec})). Replacement:

> **Lemma 13 (PROVED HERE).** *For ε₀ small every future timelike geodesic ξ that stays outside {r ≤ r₊−c₀} for all its life is complete.*

*Proof.* If ξ stays in the region 𝓔 of Proposition 2, it is complete by [LR]. Otherwise it enters {u ≥ 1}. Put e = −g(ξ,E₀), P = g(ξ,N̂).
1. *r ≤ R:* steps 1, 2 of [B] Lemma 7 with Proposition 1 (∫‖g−g_K‖_{C¹}dv < ∞).
2. *Growth for r ≥ R.* 𝓔_T = −g(ξ,𝐓), 𝐓 = ½(e₃+Δ|q|^{−2}e₄−2a Re 𝔍·e). [KS], Proposition on π^{(𝐓)}: all components are in Γ_g∪Γ_b. So |d𝓔_T/dτ| ≤ Cε₀r^{−1}u^{−1−δ_dec}e². Along ξ, for r ≥ t/4 the factor is ≤ Cε₀/t, and for r ≤ t/4 it is ≤ Cε₀t^{−1−δ_dec}. So e ≤ Ct^{Cε₀} on each excursion.
3. *No accumulation.* By Lemma 6 (steps 1, 2) dP/dτ ≥ (e²−1−P²)/r−C(r^{−2}+ε₀r^{−1})e², and |de/dτ| ≤ C(r^{−2}+ε₀r^{−1})e². So for e ≥ Λ, R large, ε₀ small, P/e increases at the rate ≥ ce/r while |P| ≤ e/2. dr/dτ = P+O(ε₀+r^{−1})e. If ξ leaves r = R outward, then P ≥ −C(ε₀+R^{−1})e; after a time ≤ Cr/e one has P ≥ e/2, in which r changes by a factor 1−C(ε₀+R^{−1}) at most; from then on P/e stays ≥ ½ and r increases. So there is no return to r ≤ R/2. For e < Λ use [RB] Section 5: the speed is bounded away from one, u ≥ ct, and the growth is ≤ Cε₀.
So e ≤ Ct^{1/2}, and ∫dt/e = ∞. ∎

### 9.2 Theorem A (one end)
> **Theorem A (conditional).** *Let 0 < |a₀| < m₀, w > 3/2 (for example w = 3+ε₀). Assume arXiv:2609.40068, Theorem 1.4 and Remark 1.3 in the form (L), with its companions. Let Σ be a smooth 3-manifold with a distinguished asymptotically flat end that contains {r ≥ r₊(1−2δ_𝓗)}, and arbitrary otherwise. There is a nonempty open set 𝒱 ⊂ 𝒟_w(Σ) of smooth vacuum data that are close to Kerr(m₀,a₀) on this region, in finitely many derivatives with weight s₀ ∈ (3/2,w), small outer momentum included. For d ∈ 𝒱 the end settles to Kerr(a_∞,m_∞), 0 < |a_∞| < m_∞, at rate v^{−1−δ_dec}, and {v = ∞, u < u_f(d)} is a Cauchy horizon. The d ∈ 𝒱 whose maximal development has a future extension with continuous metric and Christoffel symbols in L²_loc, whose boundary meets {v = ∞, u < u_f(d)} in positive three-dimensional measure in an exit chart, form a meagre subset of 𝒟_w(Σ).*

*Order of the constants.* (a₀,m₀,C_R) → N, λ₂, κ, K, σ, M (maxima over a neighborhood of parameters) → J → k_large with k_small ≥ J+10, δ_B with 3/2+δ_B < s₀, r₀, R → ς → T → ε₀ → ε₂, d₁. No later choice changes an earlier one: J does not depend on m, ε_n, or n ([C] 2.8).
*Proof.* Lemma 12; (L); Theorem 1.4 of [S]; Proposition 1 gives [F] Theorem 1 on Σ₀; Sections 5, 6 give [C] Theorem 1 and Corollary 2 at every d ∈ 𝒱, one datum at a time; [C] 3.4(a) (gluing of d_n[t] to a Kerr slice in 3v_n ≤ r ≤ 6v_n) puts d_n[t] into 𝒟_w; [Int] Theorem 2 and [Den] Section 2. ∎

### 9.3 Theorem B (two ends)
> **Theorem B (conditional).** *Let 0 < |a₀| < m₀, w > 3/2, and the same assumption. In a neighborhood of two-ended Kerr(m₀,a₀) in 𝒟_w at both ends, the data whose maximal development has **any** future or past extension with continuous metric and L²_loc Christoffel symbols form a meagre set.*

*Proof.* [B] Theorem 3. Its inputs from [H] are replaced: (D_ω) with ω = Cε₀ and J derivatives by Proposition 1 at both ends and Cauchy stability in the compact region between them; |b_i−b₀| ≤ Cε₀ from Theorem 1.4; (S′) by Sections 5, 6; Lemma 7 there by Lemma 13; boosts by Lemma 12. ∎

### 9.4 Inputs

| input | type |
|---|---|
| [S] Theorem 1.4 and Remark 1.3 (L); companions 2609.40315, 2603.23437, 2410.02341; the parts of [KS] said to hold for \|a\| < m | **preprints**, not checked here |
| [KS] (definitions, transformation formulas), [LR], [DL] Theorem 4.24, Luk 1107.0898, exterior gluing | published |
| [MOT]: conic operators, gluing | read as preprint; publication not checked |
| [F], [C], [B], [Int], [Den] | FILES, one report each (critical steps of [Den] derived twice) |
| Lemmas 1 to 13, Propositions 1, 2 of this file | **no second reader** |
| **Not used** | **[H] in any part**, [Sh] except through (L) |

### 9.5 Margins

| step | rate given | rate needed | loss |
|---|---|---|---|
| near zone to Σ₀ | v^{−1−δ_dec} | v^{−1−δ}, δ > 0 | none (bounded lengths) |
| double null components on Σ₀ | v^{−1−δ_dec} | v^{−1−δ} | none |
| horizon position | v^{−1−δ_dec} | not used | – |
| far zone, u ≥ 1 | ∫𝖶dr ≤ C(R^{−1}+v_n^{−1}) | bounded, small | none, no logarithm |
| u ≤ 2 | v_n^{Cς}, ς free | any fixed power < σ | absorbed by λ^{−1} |
| data tail | s₀ > 3/2+δ_B | [S] 3/2+δ_B; [LR] > 1 | none |

**The spare exponent is δ_dec only, and it is not consumed.** If [S] gave exactly v^{−1}, the interior theorem would fail (∫|u|^{−1}du = ∞).

### 9.6 What is still unwritten
1. (L) with k_large+10 derivatives (Section 8): asserted in the preprint, outline here.
2. Nothing else in items T1 to T4 and the change of slice is left as an outline. All of it has one author.

---

## 10. Three places where an error is most likely, each checked

**1. The derivative e₃ of quantities of type rΓ_b (Lemma 6).** ě₃(r) and G−1 are only O(ε₀u^{−1−δ_dec}). If their e₃-derivative entered ϖ_E, one would have ϖ_E = O(u^{−1−δ_dec}), ∫ϖ_Edr = O(1), not small, and the amplitudes would not be controlled with r-weights.
- *Check by formula:* (5.2). ě₃(r) occurs only undifferentiated and times ∇N = O(r^{−1}).
- *Check by computation:* script, two metrics; the second has all types of deviations with u-dependence, and its Cartesian coordinate derivatives grow like r relative to r^{−1}. Limits: first order of the connection only, one point per radius, a test metric that is not vacuum.
- *Same danger elsewhere:* the second derivative of r in Lemma 13 (avoided by the use of P), and κ in Lemma 9 (∂_rg^{rr} cancels against ∂_r log p(r); without this cancellation one would have r𝓛B = O(u^{−1−δ_dec}), too large by a factor r).

**2. The long slab (Lemmas 7, 9, 11).** Length v_n, all derivatives, constants independent of n.
- The coefficients r^{−2}T₀b cancel in Lemma 9 step 3 (2−1−1 = 0). In flat space this is □(r^{−1}b(t+r,θ)) = O(r^{−3}).
- The variable 𝓁 has the source rξ̲ = O(ε₀u^{−1−δ_dec}), not small in r but integrable. With the first bound of Γ_g alone (r^{−2}u^{−1/2−δ_dec}) this would fail; ξ̲ ∈ Γ_b has the exponent 1+δ_dec, which is just sufficient. So the far zone too has no spare power.
- *Recoil* (Section 6): a first version of the argument carried 𝓁 = O(r^{ς}) through the harmonic region. This is wrong for Λ ≠ 1. Lemma 11 uses one dyadic scale instead.
- *Focal points in Lemma 11.* A second version bounded the shear by ∫|Riem|ds. With the bounds (6.1) this gives r·shear = O(r^{ς}), which is not small, and the version fails. The present proof needs the bound of [LR] for the components 𝓣𝓤 without the loss r^{ς}, and it removes the logarithm of the last component h_{L̲L̲} by the relation g(X,p) = 0. **This is the step where a second reader should look first.**

**3. The chart through 𝓣 and the region between Σ and the layer (Lemma 2, Proposition 2).**
- The two PG structures are matched on 𝓣 only to first order (frames), and Γ jumps there. A chart made of the two coordinate systems is only Lipschitz. Lemma 2 repairs this, because two near-isometries with nearly equal 1-jets have nearly equal higher jets. If the frame on 𝓣 had been matched with an error that does not decay, the lemma would fail; [KS] matches exactly with λ = Δ/|q|², the function of the actual (r,θ).
- [LR] gives a solution on D⁺ of the exterior of a ball. If the ball is taken on Σ, this misses the strip between retarded time −R and 1. Proposition 2 starts at time T, so that u ≤ T/8 is covered. T is chosen before ε₁, so C(T)ε₁ is harmless.
- The growth rate C_Nε of [LR] depends on N. N is fixed by J before T is chosen. No circle.

**Controls.** Exact Kerr: all Γ̌ = 0, 𝖶 = r^{−2}; the statements reduce to [C]. |a| → m: κ → 0, ε₀ → 0: no uniformity. a₀ = 0: excluded. Tails r^{−1}: Lemma 12 step 2 still works, but [S] does not apply. A preprint rate v^{−1}: fails (9.5).

---

## 11. Proposed changes to other files (not made)
1. ESTABLISHED_2, 6.3 (e)(β), after a second reader: replace "an unwritten translation of frames (items T1 to T4 of the check) and a change of slice" by "Remark 1.3 of the preprint for k_large+10 derivatives (asserted there; its citations cover at most two); translation and change of slice in FRAME_TRANSLATION". Level [C] until reviewed. (β) then uses no part of 2606.28253.
2. 6.3 (c), (d): the class is w > 3/2. 6.8 (b): "the frame translation T1 to T4" → FRAME_TRANSLATION; the layer adapted to the outer rest frame stays.
3. CHECK_KERR_PREPRINTS 2.4, T4: published replacement in Section 6; Lemma 2 there has a proof without [H] (Section 7).
4. SLAB_CAUCHY 2.3: in the region of bounded retarded time the bound 𝓁 = O(log r) holds only in the rest frame of the final hole.

## 12. Read, and not checked
*Read in TeX source:* [S] Section 1, definitions of Γ_g, Γ_b, Sections 4.1 and 4.2 in part; [KS] Sections 2.1 to 2.6 (definitions, formulas), Chapter 3 (layer, GCM spacetimes, norms, main theorem, conclusions), 4.1, proof of the lemma on extension of frames; [Sh] introduction, norms, main theorem; [FST] rough and precise theorem; [LR] main theorem, strategy, statement of the energy theorem and of the pointwise estimates for h; [MOT] gluing theorem; [DL] 4.1, A.1.
*Not checked:* every estimate of [S], [KS], and companions; the proofs of [LR], [MOT]; [F], [C], [B] beyond what Sections 5 to 9 change. Theorem numbers of [KS], [LR] are from the TeX labels and [S]. One arXiv query for new work on this passage: nothing found; no priority claim.

**Plain meaning.** A recent preprint proves that a disturbed rotating black hole settles down, but it describes the space-time with different measuring axes from those the inner-horizon argument uses. This file converts one description into the other, near the hole and far away, and shows that no decay is lost. **Implication:** one closed case of strong censorship now needs one preprint in place of a choice between a preprint with a gap and an unwritten step. **Verdict: good**, subject to a second reader and to assertion (L) in that preprint.
