# Referee report: FRAME_TRANSLATION.md (from the frame of arXiv:2609.40068 to the interior argument near Kerr)

31 December 2026. One referee (AI), one session. No Lean check, no human reader. No existing file was changed.
Scripts: `review_frame_translation/check_transform.py`, `check_focal.py`, with logs.
Abbreviations: [FT] FRAME_TRANSLATION, [F] SLAB_FULL, [C] SLAB_CAUCHY, [B] BIFURCATION, [RB] REVIEW_BIFURCATION, [CK] CHECK_KERR_PREPRINTS, [Int] KERR_INTERIOR. [S] = Szeftel 2609.40068v2 (5 November 2026, current version). [KS] = 2104.11857. [Sh] = Shen 2303.12758. [FST] = 2405.02071. [LR] = math/0411109. [MOT] = 2308.13031.
Verdict words: **holds** / **holds after repair** / **fails** / **not checked**.

**Link to WCC/SCC.** Strong censorship, extension class "continuous metric, Christoffel symbols in L²_loc", for Cauchy data near subextremal rotating Kerr with tails faster than r^{−3/2}. The translation decides whether this case can rest on [S] without arXiv:2606.28253. It says nothing about generic data, and nothing about weak censorship.

## 0. Result

1. **Lemma 11 (no focal points) holds after repair.** Three lines are missing in its proof. I supply them (Section 1). One of them makes the last step of the author unnecessary.
2. **One further line of Section 6 fails as written:** the change between the two time functions. The reason is the recoil that [FT] itself names. The repair is short (Section 4.3).
3. **The near-zone and double null parts (T1 to T3) hold after two small corrections.** No power of v is lost. The only margin is δ_dec, and it is sufficient (Section 3).
4. **Assertion (L) is not proved in [S]**, and it is stronger than the literal Remark 1.3 in two respects. The outline in [FT] Section 8 has a gap: the frame that it constructs has, in general, an infinite layer norm (Section 2.3).
5. **(L) can be avoided** by a change of the statement: the data whose development contains an admissible layer, and have an extension, are meagre (Theorem A⁻, Section 2.4). (L) is then needed only to show that this set of data is large.
6. **Ledger:** level [B], conditional. Exact wording in Section 7.

**Implication:** the case near Kerr no longer needs arXiv:2606.28253, but the condition is [S] *plus* (L), not [S] Theorem 1.4 alone. **Verdict: good**, with (L) as the open part.

---

## 1. Lemma 11: no focal points in the harmonic region

### 1.1 The source, compared with its use
[LR], Proposition "Estimates for h": h = h¹+h⁰ solves the reduced equations, and h¹ satisfies the energy bound C ε(1+t)^δ. "Then for any t ∈ [0,T]": |∂h|_{L𝒯}+|∂Zh|_{LL} ≤ Cε(1+t+|q|)^{−2+δ}(1+|q|)^{−δ} for q > 0, and Cε(1+t+|q|)^{−2+δ}(1+|q|)^{1/2} for q < 0; "|∂h|_{𝒯𝒰} ≤ Cε(1+t+|q|)^{−1}, |∂h| ≤ Cεt^{−1} ln t".
𝒯 = {L,S₁,S₂}, 𝒰 = {L̲,L,S₁,S₂}. The source says that the contractions are outside the derivative.
- *Use:* correct. The bound has no loss, holds for both signs of q, and is only for no Z-derivative. [FT] uses it only there. Its hypothesis is the conclusion of the main theorem of [LR].
- *Scaling:* r|∂h| is invariant when lengths are scaled by T/128. So ε = C(m₀/T)^{1/2}+C(T)ε₁ is the constant in the original units too.

### 1.2 The formulas that I derived again
- D_Xp at u = 4: the frame components of ∇v satisfy 𝓁 = rp̸ = O(1) with D̃-derivatives (Lemma 7), so ∇p̸ = O(r^{−2}), and D_Xp = −(p³/r)(1+O(ε₀)+O(r^{−1}))X+cp. **Correct.** The shear χ̲̂ ∈ Γ_b has size ε₀r^{−1}, so it is small relative to 1/r, with no decay needed.
- Only ∂_qh_{L̲L̲} has a logarithm. With ∂_αh_{μν} = B′q_αq_μq_ν+rest, Γ_ν(X,p) = ½B′(q_Xq_νq_p+q_pq_Xq_ν−q_νq_Xq_p) = ½B′q_Xq_pq_ν. Raised with g it is a multiple of L up to O(r^{−2+2ς}). **Correct.**

### 1.3 Three missing lines

**(a) The size of Λ.** Lemma 10 gives |Λ| ≤ C_T with an unspecified C_T. Lemma 11 needs C_T^kε(T) small, while ε(T) tends to zero as T → ∞. A constant that grows with T would break the proof.
*Repair.* At r ≈ 4T both tetrads are, up to one constant rotation, within C(m₀/T)^{1/2}+C(T)ε₀ of the Cartesian tetrad of K₀. In scaled units the equation e₄(Λ) = Λϖ_E(e₄)−Γ_F(e₄)Λ has a right side ≤ Cε r^{−2+4ς}, r ≥ 1. So |Λ−Λ₀| ≤ C(ε(T)+C(T)ε₀) for all r ≥ 4T, with Λ₀ a constant rotation and C independent of T. This also shows that the recoil is small.

**(b) The component of X transversal to the outgoing cones, and κ′.** [FT] leaves κ′ "not controlled" and removes it by g(X,p) = 0. It is controlled:
- X is tangent to {u = 4}∩{v = c}. Write X = X^ae_a+X³e₃+X⁴e₄. X(u) = 0 gives X³ = O(|X|/r), since ∇u = O(r^{−1}). The direction of e₄ differs from L by O(r^{−1+2ς}), so e_a(q), e₄(q) = O(r^{−1+2ς}).
- Hence **X(q) = O(r^{2ς})** at u = 4, for each size of the recoil, and κ′ = O(|∂h|·|X(q)|) = O(r^{−1+3ς}).
So X(p^μ) = −(p³/r)(1+O(ε+ε₀+r^{−1}))X+cp+O(r^{−1+Cς}), and the relation g(X,p) = 0 is not needed. (The use of that relation in [FT] is also valid.)

**(c) "p^μ changes by O(v_n^{−1+Cς}) with its θ-derivative".** This is asserted. The danger is the component of X(s) along p: cs with c = O(ε₀+R^{−1}+ε), hence of size ε₀v_n, transversal to the outgoing cones, where ∂Γ has no gain 1/r.
*Repair.* Differentiate dp/ds = −Γ(p)p:
- components of X along S and L give rotation or tangential derivatives, |X·∂Γ| ≤ C r^{−1+Cς}(1+|q|)^{−1−γ};
- the component csp gives cs(1+|q|)^{−2−γ}r^{−1+ς}. Along a generator |q| is comparable with |s| up to C log r, so the integral is ≤ Cv_n^{−1+Cς};
- 2Γ(∂_θp,p) is linear in the unknown.
Gronwall's inequality gives |∂_θp(s)−∂_θp(0)| ≤ Cv_n^{−1+Cς}. (Equivalently, work modulo p, which is a change of parameter.) In the part between t̂ = 0 and Σ one has Γ = O(r^{−2}) and the same conclusion.

### 1.4 Conclusion of the proof
X(s) = (1+|s|(p³/r)(1+𝓡))X(0)+csp+O(v_n^{Cς}), |𝓡| ≤ C(ε(T)+C(T)ε₀+v_n^{−1}). The matrix is invertible for |s| ≤ Cv_n, and |X(s)| is comparable with r. So there is no focal point, and no crossing: the map from the parameter sphere to directions x/|x| is a local diffeomorphism of S², hence a diffeomorphism. *Order of the constants:* T first, then ε₀, ε₁. No circle.

*Test* (`check_focal.py`). Metric η+φdq², φ ~ 0.05·r^{−1}log r with angular dependence, so that r|∂_qh_{L̲L̲}| grows like log r; sections boosted by β = 0 and 0.05; exact null normals; generators followed to the past while r doubles. The normalized area element stays in [1.000,1.000] for β = 0 and in [0.913,1.093] for β = 0.05, equal to three digits for v = 10², 10³, 10⁴, 10⁵. No logarithmic growth. Limits: not a vacuum metric, one meridian of nine points.

**Verdict on the focal-point statement: holds after repair (a), (b), (c).** If one does not accept [LR]'s bound for 𝒯𝒰, a weaker statement that suffices is: r|∂h|_{𝒯𝒰} ≤ c₀ on 2 ≤ u ≤ 4 for one small absolute c₀. No decay is needed.

### 1.5 The other claims of Lemma 11
| claim | verdict |
|---|---|
| g^{sA} = O(r^{−1}), g^{AB} = O(r^{−2}), up to v_n^{Cς} | **holds.** ∂_vN and ∂_v log p³ are O(v_n^{−1}), ∂_v𝓁 = O(1); so ∂_vx^μ = O(v_n^{Cς}) along the slab |
| r𝓛B_j = O(r^{−1}+𝖶₁)v_n^{Cς} | **holds.** All ∂_v-terms are 𝓣(∂_vB) up to the listed errors; ∫(r^{−1}+𝖶₁)ds ≤ Cv_n^{Cς} on one dyadic scale |
| energy inequality, ∫𝖶₁dt ≤ v_n^{−1+2ς} | **holds** in the harmonic region |
| match of the energies at u ≈ 4 | **fails as written**, Section 4.3 |
| absorption of v_n^{Cς} (order M, J, then ς, then T, then ε₀) | **holds**, no circle: C_Nε ≤ ς is a condition on T for fixed N = J+4 |

---

## 2. The preprint and assertion (L)

### 2.1 Quotations
**Theorem 1.4**, compared with the TeX source of version 2: [FT] 1.1 is verbatim, with one cut marked. The statement: "Let 𝓛 = 𝓛(a₀,m₀) be an (ε₀,k_large+10)-admissible initial data layer as in Definition 3.4.2 of [KS], with |a₀| < m₀, k_large sufficiently large, and ε₀ > 0 sufficiently small. In particular, we assume the bound (3.4.7) in [KS] for the initial layer norm measuring the perturbation. Then 𝓛 […] possesses an admissible future complete development 𝓜_∞ as in Definition 3.4.5 of [KS]. Moreover, there exist constants (a_∞,m_∞), |a_∞| < m_∞, such that […] 𝔑^{(Sup)}_{k_large}+𝔑^{(Dec)}_{k_small}+|a_∞−a₀|+|m_∞−m₀| ≤ Cε₀ […] k_small = ⌊k_large/2⌋+1. Finally, all the other conclusions in the main theorem of [KS] also hold in the case |a₀| < m₀."

**Remark 1.3**: "We can immediately identify a large class of initial data sets on Σ₀ which generate (ε₀,k)-admissible initial data layers by: 1. considering on Σ₀ the initial data sets for Kerr stability constructed in Theorem 3.3 of [FST] by Fang, Touati and the author, with the constants (q,δ) in that result chosen as q = 1 and δ = ½+δ_B, 2. propagating the above initial data sets all the way to the initial data layer by a combination of local existence in the left region below 𝓛₀ in Figure […] and of Theorem 1.7 in [Sh] by Shen, with the constant s in that result chosen as s = 4+2δ_B in the external region on the right below 𝓛₀."
**[FT] omits the footnote to item 1:** "This corresponds to initial data sets measured in weighted Sobolev spaces implying in particular the pointwise estimate g = g_{a₀,m₀}+O(ε₀r^{−3/2−δ_B}) […], as well as corresponding estimates for higher order weighted derivatives." So [S] does claim higher derivatives, for the *data*.

### 2.2 Uses of Theorem 1.4
| use in [FT] | source | verdict |
|---|---|---|
| (1.1), k ≤ k_small, both regions | [KS] decay norms: exterior (ru^{1+δ_dec}+r²u^{1/2+δ_dec})\|𝔡^{≤k}Γ_g\|, ru^{1+δ_dec}\|𝔡^{≤k}Γ_b\|; interior u̲^{1+δ_dec}\|𝔡^{≤k}(Γ_g,Γ_b)\|; "analog statements […] also hold for 𝔡^k derivatives with k ≤ k_small" | **holds** |
| derivatives of coordinates and of 𝔍 are controlled | they are elements of Γ_{b,2..4}, Γ_{g,2}, including re₄(J), r∇₃𝔍ˇ | **holds** |
| k_large arbitrary above a threshold, before ε₀ | "k_large ≫ 1/δ_B", then "ε₀ ≪ min{…,1/k_large,…}" | **holds** |
| horizon inside the interior region | 𝓐 = {r = r₊(1−δ_𝓗)}, and [KS] places the horizon in the interior of 𝓜^{(int)} | **holds** |
| 𝐓 has deformation tensor in Γ_b | [KS], conclusions: \|π^{(𝐓)}\| ≲ ε₀r^{−1}u^{−1−δ_dec} | **holds** |
| size of the layer norm | ≤ ε₀²; [KS] permits ℑ_{k_large+10} ≤ ε₀ and ^{(ext)}ℑ₃ ≤ ε₀² | **holds** |

### 2.3 (L): what is proved, what is needed
| | content |
|---|---|
| [FST], Theorem 3.3 | data in H²_{−q−δ}×H¹; a family obtained by corrections in a space of dimension 4q². No higher derivatives in the statement |
| [Sh], main theorem | metric quantities with at most two, Ricci coefficients and curvature with at most one derivative; the paper says "we only need first order derivatives of both Ricci coefficients and curvature components". Data: curvature with two derivatives. No higher-order statement, and no remark on it, found by text search |
| [S] | the assertion of Remark 1.3 |
| (L) needs | *every* datum of an open set, k_large+10 derivatives in 𝔡 = {∇₃,r∇₄,r∇}, with r²\|Γ_g\|+r\|Γ_b\|+r^{7/2+δ_B/2}(\|A\|+\|B\|) ≤ ε₀² |

- The claim of [FT] "its citations cover at most two derivatives" is **correct**.
- **(L) is stronger than the literal Remark 1.3 in a second respect.** Remark 1.3 speaks of "a large class", the family of [FST]. The category argument needs an *open set* of 𝒟_w (or a nonmeagre one). [FT] says that the construction in [FST] "is not needed for given data". This is right for the mathematics, but then the citation supplies nothing for a given datum. The support for "general" data is Theorem 1.2 only, which [S] calls the rough version.
- *Severity.* The inner part of the layer follows from finite-time Cauchy stability in all derivatives. For the outer part, commuted estimates are standard in kind. I see no indication that (L) is false. Levels: **an assertion of a preprint, without proof.**

*The outline in [FT] Section 8.*
- Steps (1) to (3): plausible. The weights are consistent: s₀ > 3/2+δ_B on the data, δ_B/2 in the norm.
- **Step (4) has a gap.** A PG frame started from a sphere at r = r₀ gives, along e₄, γ = r²γ_∞(1+O(r^{−1})) with Gauss curvature K_∞ = 1+O(ε₂), not equal to 1. By the Gauss equation tr χ̲ = −2K_∞/r+O(r^{−2}). So tr X̲ˇ = O(ε₂r^{−1}), and **r²|tr X̲ˇ| is unbounded**: tr X̲ˇ belongs to Γ_g, and the layer norm is infinite for each ε₂ > 0. The generators must be normalized by e₄ → λ(θ)e₄ with λ from the uniformization of γ_∞, or from infinity inward. This is a standard step, but it must be written. It uses the limit of the geometry at null infinity from step (2).
**Verdict on the outline: plausible, not a proof; one step must be changed.**

### 2.4 A version without (L)
The category theorem that the project uses ([Int] Theorem 2; [C] Theorem 3) is a statement on an arbitrary subset 𝒴 of the data space on which (P) holds. No openness of 𝒴 is used. The perturbed data d_n[t] must lie in 𝒟_w and need not lie in 𝒴. So (L) can be removed from the proof and put into the description of 𝒴.

> **Definition.** Let 𝒱 ⊂ 𝒟_w(Σ), w > 3/2, be the open set of data that are ε₂-close to Kerr(m₀,a₀) on E = {r ≥ r₊(1−2δ_𝓗)} with weight s₀ ∈ (3/2,w) and d₁ derivatives, small outer momentum included. Let **𝒴_adm ⊂ 𝒱** be the set of d for which the development of the slice Σ′ of Lemma 12 contains an (ε₀,k_large+10)-admissible initial data layer 𝓛(a,m) in the sense of [KS] Definition 3.4.2, with |a−a₀|+|m−m₀| ≤ Cε₀.
>
> **Theorem A⁻.** *Let 0 < |a₀| < m₀, w > 3/2. Assume [S] Theorem 1.4 (with its companions and the parts of [KS] that it uses). The d ∈ 𝒴_adm whose maximal development has a future extension with continuous metric and L²_loc Christoffel symbols, whose boundary meets {v = ∞, u < u_f(d)} in positive three-dimensional measure in an exit chart, form a meagre subset of 𝒟_w(Σ).*

*Proof.* Every step of [FT] Sections 3 to 7 is made at one datum d and uses [S] only through (1.1) for this d. So (P) holds at each d ∈ 𝒴_adm. Apply [Int] Theorem 2 with 𝒴 = 𝒴_adm. ∎
- *Status:* **unconditional on (L).** It has content exactly if 𝒴_adm is not meagre. (L) says 𝒴_adm = 𝒱 for ε₂ small. A weaker statement is enough: 𝒴_adm is dense in some open set, or only not meagre.
- *Two ends:* the same with "an admissible layer at each end", all extensions, and the proof of [B] Theorem 3 applied to a datum d ∈ U∩𝒴_adm that has an extension.

**A version with the layer itself as datum** (not signed). Let 𝔏 be the space of smooth vacuum metrics on the layer region 0 ≤ u_{𝓛₀} ≤ 3, r ≥ r₊(1−2δ_𝓗), in a fixed principal geodesic gauge, with all layer norms ℑ_k finite, and the open set {ℑ_{k_large+10} < ε₀²}. Statement: the layers with an extension of the class, as above, are meagre in 𝔏. This would be a statement between "data inside the hole" and "Cauchy data", and it would not need Sections 6 and 7 of [FT] at all, because the pulse would be prescribed at u = 0, r ≈ v_n. Three things are missing: (i) [KS] Definition 3.4.2 contains the clause that the layer "lies in the future of an asymptotically flat initial data set […] of ADM mass m₀ and angular momentum a₀", so Theorem 1.4 as printed is not a theorem on an abstract layer; (ii) the solution with a pulse must be constructed in the whole unbounded layer, with the tail behind the pulse in the layer norm; (iii) 𝔏 must be shown to be a Baire space in the chosen gauge. **I recommend Theorem A⁻**, which needs none of these.

---

## 3. T1 to T3: near zone and double null frame

| item | verdict | reason or repair |
|---|---|---|
| Lemma 1 (coordinate form) | **holds** | the products of ∇x^α: [KS] lemma on the propagation of 𝔍 gives 𝔍·𝔍̄, 𝔍_±·𝔍̄_±, Re 𝔍_±·Re 𝔍 exactly; the rest follows from ∑J∇J = 0. Exactness is not needed; O(η) is enough. The frame matrix is invertible at r = r₊ |
| Lemma 2 (one chart through 𝓣) | **holds** | the map agrees on 𝓣, and one transversal vector (e₄) is mapped equally up to O(η), so the 1-jets agree. ∂²Φ is determined by the 1-jet and the two connections |
| Proposition 1 | **holds** | lens of bounded size, translation invariance. ϖ and H on Σ₀ need the tangential derivative of Ω, b, I plus −ω̲, χ̲: contained in the 3-jet |
| **Lemma 3** | **holds after repair** | *wrong covector:* the condition on θ in the gauge of [F] 1.1 is g^{−1}(**dv**,dθ^A) = 0, since e₃ = ∂_u is parallel to ∇v and ∂_uθ = 0. [FT] prints g^{−1}(du,dθ^A) = 0; in the metric of [F], g^{−1}(du,dθ^A) = −½Ω^{−2}b^A ≠ 0. With dv the proof is unchanged, and θ is then defined on all of 𝒩_v, as [FT] uses |
| **Lemma 4** | **holds after repair** | "f̲ is a smooth function of g(e₃′,e_a), f, λ" is false: f̲+¼\|f̲\|²f = w has two solutions in general (f = 1, w = −½: f̲ = −0.586, −3.414). Correct: f̲_a = λg(e₃′,e_a)+½λg(e₃′,e₃)f_a, which is smooth and unique (inversion tested, error 10^{−40}) |
| T2, "the simplified formulas may not be used" | **holds** | but [KS] prints the higher terms only as "l.o.t.". The polynomial form (4.2) needs the argument of 3.1 |
| Lemma 5 (horizon) | **holds** | the sign of −¼\|f\|² and 2ω_K = −c₊ are right. Not used in the chain |
| Section 4.4, advanced time | **holds** | v differs from ½u̲ by a bounded convergent function |

### 3.1 The form (4.2)
Write e′_A = M_A{}^De_D with M polynomial in (f,f̲,λ^{±1}) by (4.1). Then g(D_{e′_A}e′_B,e′_C) = M_A{}^D[M_B{}^EM_C{}^FΓ_{DEF}+e_D(M_B{}^E)M_C{}^Fg_{EF}]. This is exact, for every size of (f,f̲), and linear in Γ and in the first derivatives. Curvature is multilinear in M. So the difference from Kerr is O(|Γ̌|+|F−F_K|+|∂(F−F_K)|) on compact sets. **Holds.**

### 3.2 Components computed again
In the gauge of [F]: e₄′ = Ω^{−2}L = −2∇u, e₃′ = ∂_u = −2Ω²∇v, Ω^{−2} = −2g^{−1}(du,dv).
1. **λ and f.** λ = −½g(e₄′,e₃) = **e₃(u)**, f_a = −2e_a(u)/e₃(u). λ_K > 0 on r₋ < r ≤ r₊−c, since two future null vectors that are not parallel have negative product. Rate: ∂(u−u_K) = O(η). One derivative of u.
2. **ω̲′, with λ and two derivatives.** D_{3′}e₃′ gives λω̲′ = ω̲_E+½λe₃′(log λ), ω̲_E = ¼g(D_{E₃}E₃,E₄), E₃ = λe₃′, E₄ = λ^{−1}e₄′. Independently ω̲′ = −∂_u log Ω = ½∂_u log(−2g^{−1}(du,dv)). It contains second derivatives of u and v and first derivatives of g, so the difference is O(η) in C^{J−2}: exponent 1+δ_dec. The need is 1+δ. **Agrees with the table.**
3. **tr χ′** = λ(tr χ+div′f+f·(η+ζ)+…). div′f contains two derivatives of u. Difference O(η) in C^{J−2}. **Agrees.**
4. **η′** = η+½λ∇₃′f+¼f̲tr χ−¼\*f̲ atr χ−ω̲f+…: two derivatives of u. **Agrees.**
5. **α̲′** = λ^{−2}(A̲-term+f̲⊗̂β̲+f̲⊗̂f̲ρ+…) : no derivative of F; A̲ ∈ Γ_b has the full rate in the interior norm. **Agrees.**

*Script:* Kerr, a = 0.8, r between the horizons, (f,f̲) of size one. The displayed [KS] formulas for ω̲′, tr χ′ leave a residual that is cubic in (f,f̲) (ratio 1044 and 1042 per decade), ω′ is exact there, and the response to a perturbation of size d is linear in d. *Side remark:* the displayed formula for η′ leaves a quadratic residual; with coefficient −½ in place of −1 before (f̲·f)η′ the residual is cubic. A derivation by hand gives −½ too. This looks like a misprint in the arXiv text of [KS]. [FT] does not use this coefficient.

### 3.3 The margin
[F] (2.1) asks for D₀τ^{−1−δ} on Σ₀ with any δ > 0, any D₀, i ≤ J+3 and J+2 derivatives; its first use is ∫|u|^{−1−δ}du < ∞. [S] gives Cε₀v^{−1−δ_dec} in k_small derivatives. Every integration in Sections 3 and 4 has bounded length in v. **"No power is lost; the only margin is δ_dec" is confirmed.** k_small ≥ J+10 is sufficient. For [B], ω = Cε₀ with J derivatives is part of the statement of Theorem 1.4.

---

## 4. T4: the region u ≤ 2

### 4.1 [MOT] and [LR], hypotheses
| source | hypothesis | use | verdict |
|---|---|---|---|
| [MOT] Theorem "obstruction-free gluing for almost flat data on annuli" | s > 3/2, Γ > 1; ΔE > \|ΔP\|; ΔE/√(ΔE²−\|ΔP\|²) < Γ; ΔE < ε_o²; \|ΔC\|+\|ΔJ\| < μ_oΔE; ‖in‖²+‖out‖² < μ_oΔE | flat inside; ΔE ≈ cm₀/T; ΔP, ΔC, ΔJ = O(T^{−2})+C(T)ε₁; norms squared O(T^{−2}) | **holds** for T ≥ T(s). s = N+3 is used directly, so the bound C_oΔE holds in H^{N+3}; "persistence of regularity" is needed for smoothness only. The rest-frame slice is necessary for ΔP |
| [LR] main theorem | Σ ≅ ℝ³; g₀ = δ+χ(r)(M/r)δ+h₀¹; E_N(0)+M ≤ ε ≤ ε₀; N ≥ 6; γ > γ₀(ε₀), γ₀ → 0; energy theorem for 0 < γ < ½ | ε = C(m₀/T)^{1/2}+C(T)ε₁; h₀¹ = O(r^{−s₀}), s₀ > 3/2 > 1+γ | **holds**: the integral of r^{1+2γ−2s₀} converges. Spin and center are O(r^{−2}) |
| [LR], decay | \|∂Z^Ih¹\|, \|Z^Ih¹\| for \|I\| ≤ N−2 (N−3 for r ≤ t) | (6.1) with N = J+4 | **holds**; q ≥ −C_T log r on 𝓔 |
| [LR] | published | Ann. of Math. 171 (2010) from the project's citation; arXiv record has no journal line | not checked further |
| [MOT] | preprint | the arXiv record shows no journal reference | list as preprint |

### 4.2 Proposition 2, Lemma 10
- Proposition 2: **holds.** The definition of 𝓔 from time T is correct and necessary. The comparison of the function u of [S] with that of K₀ is only up to O(1); this is enough, since u ≥ T/4 on the boundary.
- Lemma 10: **holds after repair** (a) of Section 1.3. The structure is right: ∂_{L̲} falls only on h_{LL}, h_{LS} in Γ_F(L), and the component with both indices L̲ vanishes by antisymmetry.

### 4.3 A line that fails: the change of the time function
[FT] uses t = u+r for u ≥ 3 and the harmonic time t̂ for u ≤ 6, and says that inside {3 ≤ u ≤ 6} "the slab pieces of two such level sets bound a region of bounded size". **This is false when there is recoil.** On the set {3 ≤ u ≤ 6, |v−v_n| ≤ 2} the function t varies by O(1), while t̂ varies over the sphere by an amount of order |β|v_n+log v_n, β = O(ε₀) the relative velocity. So a level set of t̂ meets this set only over a narrow band of angles.
*Repair.* Do not use t̂-slices as the last slices. In the harmonic region use the leaves of 𝔣 = −q+(v−v_n)/10, and for u ≥ 3 the leaves of 𝔣′ = u+(v−v_n)/10.
1. g^{−1}(dq,dq) = O(r^{−1}), g^{−1}(du,du) = |∇u|² = O(r^{−2}), and g^{−1}(dv,du), −g^{−1}(dv,dq) are negative and bounded away from zero. So both families are spacelike, uniformly, in the slab |v−v_n| ≤ 2.
2. For fixed angle −q is an increasing function of u up to O(log r). So the region between one 𝔣-leaf and one 𝔣′-leaf has thickness O(log v_n) in q, for every angle, and is covered by both frames with |Λ| bounded.
3. The divergence theorem with the multiplier F₀ or E₀ in this lens costs exp(C∫𝖶₁) ≤ C. The first 𝔣-leaves are reached from Σ by the t̂-foliation, or directly.
4. Since the slab has bounded width in v, energies on these leaves control the same L² norms, and Sobolev embedding on the leaves has the same constants up to v_n^{Cς}.
**With this repair the energy estimate (2.6) of [C] passes from Σ to {u ≥ 4}.**

### 4.4 Lemma 4 of [C]
"Does not change" needs one sentence. Its step 2 uses that the front {v = v_n−¾}∩Σ is C¹-close to a round sphere after scaling. With recoil it is a sphere up to O(ε₀+ε(T)) in C¹, not o(1). The support argument (cones of small fixed angle about the radial direction) needs only that this is smaller than the angle. **Holds** for ε₀ small.

---

## 5. Far zone, change of slice, geodesics

| item | verdict | check |
|---|---|---|
| Lemma 6: ϖ_E = O_\*(r^{−2}+ε₀r^{−1}u^{−1−δ_dec}) | **holds** | derived again for all directions. The cancellations e_a(N^i) = (Y_i)_a/r and r∇_a∇_bN^i = −r^{−1}N^iδ_ab are right; (5.2) is right, and ě₃(r) ∈ rΓ_b occurs only times ∇N = O(r^{−1}). r𝓓̄·𝔍ˇ ∈ Γ_b and r∇(𝓓J−𝔍) ∈ 𝔡Γ_b give the second derivatives of N. G−1 is only O(r^{−2}+ε₀u^{−1−δ_dec}), its derivatives are O_\*(𝖶) |
| Lemma 7: (5.3), (5.4), (5.5) | **holds** | (5.3) derived again, all signs agree. rξ̲ is the only term without r-decay; its exponent 1+δ_dec is needed. The bound for ∂_vN needs that the Kerr part of dN/dr does not contain u: true |
| Lemma 8 | **holds** | div e₃ = tr χ̲−2ω̲, div e₄ = tr χ |
| Lemma 9 | **holds** | the coefficients 2−1−1 = 0; □r = −½tr χ̲+2ω̲−½e₃(r)tr χ; κ = O_\*(𝖶) because g^{rr}∂_r log g^{rr} cancels ∂_rg^{rr}. Derived again |
| Energy, u ≥ 1 | **holds** | g^{−1}(dt,dt) = −1+O(r^{−1}+ε₀) |
| Lemma 12 (change of slice) | **holds after rewording** | local theory on scaled annuli is correct, to both sides of Σ. The sentence "t = t′ on r ≤ R₂ after a constant shift" cannot hold for β ≠ 0 and is not needed: Σ′ = {t = χ(r/R₂)t\|_{t′=0}(x)} is well defined, with slope ≤ C(\|β\|+R₂^{−1}log R₂). On r ≤ 2R₂ the change is O(\|β\|R₂) = O(ε₂) |
| ADM clause for 3/2 < w ≤ 2 | **holds** | the angular momentum flux changes by a convergent integral ∫r^{−3/2−δ}dr in the rest frame, although single surface integrals are only bounded by r^{1/2−δ}; the constraint equation gives this |
| Lemma 13 (geodesics) | **holds after one sentence** | dP/dτ = (e²−1−P²)/r+O(𝖶)e² is right, and r is not differentiated twice. Add: if e falls below Λ on an outgoing piece, then u ≥ cτ and ∫𝖶 e dτ ≤ C(ε₀+R^{−1}), so the argument for low energy applies. For completeness of ξ only e ≤ Ct^{1/2} is used |

---

## 6. The theorems that I would sign

**Theorem A⁻ and its two-ended form:** Section 2.4. Condition: [S] Theorem 1.4 with companions.

> **Theorem A (one end).** *Let 0 < |a₀| < m₀, w > 3/2. Assume (i) [S] Theorem 1.4, with its companions, and (ii) (L): for each k and ε₀ there are d₁, ε₂ such that every smooth vacuum datum that is ε₂-close to the rest-frame slice of Kerr(m₀,a₀) with weight s₀ > 3/2+δ_B and d₁ derivatives has a development that contains an (ε₀,k)-admissible layer. Let Σ have a distinguished asymptotically flat end that contains {r ≥ r₊(1−2δ_𝓗)}, and be arbitrary otherwise. Then there is a nonempty open set 𝒱 ⊂ 𝒟_w(Σ), a neighborhood of Kerr(m₀,a₀) on this region, small outer momentum included, such that for d ∈ 𝒱 the end settles to Kerr(a_∞,m_∞), 0 < |a_∞| < m_∞, at rate v^{−1−δ_dec}, {v = ∞, u < u_f(d)} is a Cauchy horizon, and the d ∈ 𝒱 with a future extension (continuous metric, L²_loc Christoffel symbols) whose boundary meets {v = ∞, u < u_f(d)} in positive three-dimensional measure in an exit chart are meagre in 𝒟_w(Σ).*

> **Theorem B (two ends).** *Under (i) and (ii), 0 < |a₀| < m₀, w > 3/2: in a neighborhood of two-ended Kerr(m₀,a₀) in 𝒟_w at both ends, the data whose maximal development has any future or past extension of this class are meagre.*

(In (ii), "Kerr(m₀,a₀)" must be read for all parameters near (m₀,a₀), since Lemma 12 changes them. It is one hypothesis, locally uniform.)
Both spaces 𝒟_w are meagre in the space with r^{−1} tails (ledger 6.3 (f)). Theorem A is not a statement on one-ended collapse unless 𝒱 contains one-ended data, which is not shown.

### Inputs on which strong censorship near Kerr for Cauchy data rests, route (β)
1. **[S] Theorem 1.4**, preprint. With: 2609.40315, 2603.23437, 2410.02341 (preprints; the arXiv records show no journal reference); [KS]; Giorgi–Klainerman–Szeftel; the papers on GCM spheres and hypersurfaces, *in the range |a| < m*, which [S] asserts ("already hold for all subextremal angular momenta") and which [KS] states only for |a₀| ≪ m₀. **[FT] 9.4 omits the last two groups.**
2. **(L)**, asserted, not proved. *Not needed for Theorem A⁻.*
3. [LR] (published), [MOT] (preprint: conic operators, gluing on annuli, exterior gluing; for the last also Corvino–Schoen, Chruściel–Delay), [DL] Theorem 4.24, Luk 1107.0898.
4. Project files, one report each: [F], [C] with REVIEW_TWO_LINKS, [B] with [RB], [Int], SCC_DENSITY.
5. [FT] with the repairs of this report. *My repairs have one reader.*
**Not used:** arXiv:2606.28253. [Sh], [FST] only as the cited support of (L).

---

## 7. Decision for the ledger

**May enter at level [B], conditional.** Proposed text for 6.3 (e)(β):
"Szeftel arXiv:2609.40068v2, Theorem 1.4, with its companions, **and (L)**: data near Kerr with tails r^{−s}, s > 3/2, generate an admissible initial layer in k_large+10 derivatives. (L) is asserted in the preprint (Remark 1.3, Theorem 1.2); the works that it cites control at most two derivatives. The translation of frames and the change of slice are written (FRAME_TRANSLATION, with the repairs of REVIEW_FRAME_TRANSLATION). Without (L) the conclusion holds for the set of data whose development contains an admissible layer (Theorem A⁻); it is not proved that this set is nonmeagre. arXiv:2606.28253 is not used."
- 6.3 (c), (d): tail exponent w > 3/2 under (β).
- The conditions of [FT] itself (Lemmas 1 to 13): [B]. The repairs 1.3 (a) to (c), 4.3, and Theorem A⁻: [C] until read by a second person.
- 6.8 (b): replace "the frame translation T1 to T4" by "(L)" and keep the clause on the rest frame.

**Text changes in [FT]:** Lemma 3 (dv for du), Lemma 4 (formula for f̲), Lemma 10 (constant), Lemma 11 (three lines), "Change of slices" (4.3), Lemma 12 step 3 (wording), Section 8 (footnote of Remark 1.3; open set; normalization at null infinity), 9.4 (inputs).

## 8. Summary table and limits

| no. | item | verdict |
|---|---|---|
| 1 | Lemma 11, no focal points | holds after repair (1.3) |
| 2 | Theorem 1.4 and Remark 1.3, quotations and uses | hold; one footnote omitted |
| 2 | (L) | not proved; outline plausible with one gap; avoidable by Theorem A⁻ |
| 3 | T1, T2, T3 | hold after two small corrections; margin δ_dec confirmed |
| 4 | T4 | holds after repair (Lemma 10 constant; time functions) |
| 5 | Far-zone tetrad | holds |
| 6 | Change of slice | holds after rewording |
| 7 | Theorems A, B | hold, conditional on [S] and (L) |

*I went through all six points of the task.* *Not checked:* the estimates of [S], [KS], their companions, and the proofs of [LR], [MOT]; that the unchanged parts of [KS] hold for |a| < m; [F], [C], [B] beyond the interfaces; the construction of (L). The two scripts test algebra and one model metric, not the vacuum equations. I made no search for prior work.
*Where this report can be wrong:* 1.3 (c) (the weight argument for the component along p), 4.3 step 2 (comparison of −q and u with angular dependence), and the claim in 2.3 that the frame from r = r₀ has unbounded r²|tr X̲ˇ|.

**Plain meaning.** The conversion between the two descriptions of a disturbed rotating black hole is correct after small repairs. What remains assumed is one preprint and one sentence in it, which says that ordinary starting data lead to the kind of early space-time region that the preprint's theorem needs. **Implication:** near Kerr, the strong form of censorship for this class of data depends on that preprint and that sentence, and no longer on the preprint with a known gap. **Verdict: good for the near-Kerr item; neutral for the conjecture.**
