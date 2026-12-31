# Referee check: the two Kerr stability preprints and their use (arXiv:2606.28253, arXiv:2609.40068)

31 December 2026. One referee (AI), one session. No existing file was changed. Downloaded files were deleted.
Read in the TeX sources (numbers and pages from the arXiv PDFs, version 2 of each): see Section 5.
[H] = 2606.28253v2. [H2] = 2606.28008v1. [H3] = 2606.27658v2. [S] = 2609.40068v2. [KS] = 2104.11857 (definitions used by [S]). [Sh-K] = 2303.12758.
[F] SLAB_FULL, [C] SLAB_CAUCHY, [RTL] REVIEW_TWO_LINKS, [B] BIFURCATION, [RB] REVIEW_BIFURCATION, [SS] SETTLING_SLOW, [D] DISPERSAL, [SR] STRONG_REDUCTION, [T4] TOP_DOWN_4.
"PROVED HERE" = argument written here, no second reader.

## 0. Result

| no. | finding | effect |
|---|---|---|
| 0.1 | **The proof of [H], version 2, has a step that applies [H2] outside its hypotheses.** Two project files found this for another purpose (BH_SCALAR_FLAT 1.3; REVIEW_BH_SCALAR_FLAT 1). It is not in ESTABLISHED, [C], [RTL], [B], [RB], [SR], or [T4]. I checked it again in the text and by an independent computation (Section 1.4). A repair is indicated in [H] itself and is not carried out there | **bad.** "Conditional on Hintz's preprint" must say: conditional on [H] Theorem 13.1, whose version 2 proof needs a repair |
| 0.2 | The *statement* of [H] Theorem 13.1 is quoted correctly and its hypotheses are met by the uses. The rate has a margin of one power over the need of [F] | good |
| 0.3 | High-derivative smallness is **not stated** in [H]. It is supported by the text as a second application of the same step (Section 1.5) | good, for the repaired operator |
| 0.4 | The change of slice for boosted ends does not need to stay an outline: it follows from [H] Section 5 (Section 1.6). It must be named for the one-ended theorem too | good |
| 0.5 | [S]: statement quoted correctly up to one constant (ε₀² for ε₀). Its range is \|a₀\| < m₀, with ε₀ small compared with 1−\|a₀\|/m₀ and \|a₀\|/m₀ | neutral |
| 0.6 | The coordinate form of the metric that [S] inherits from [KS] does **not** give (S′)(a): it has no factor r^{−1}. It does give (S′)(b). The translation has four items, and one quoted input ([Sh-K]) has too few derivatives; [H] Theorem 5.17 can replace it (Section 2.4) | the w > 3/2 results stay conditional on an unwritten step |
| 0.7 | The repair of the outer spin in [D] is right. A nonzero outer momentum is a second violation of the same hypothesis, and is not listed | small repair |

**No project result near Kerr fails. Each holds with a corrected hypothesis (Section 3).**
**Implication:** the near-Kerr results for Cauchy data rest on two independent preprints. One has a known unrepaired step in its text; the other needs an unwritten translation of frames. **Verdict: neutral to bad:** nothing is refuted, but the present wording understates the condition.

---

## 1. Preprint [H]

### 1.1 Record
| field | value |
|---|---|
| title, author | *Nonlinear stability of subextremal Kerr black holes*, Peter Hintz |
| dates | v1 26 June 2026; v2 3 August 2026 ("fixed typos, updated references, improved exposition"). v2 is the current version |
| length | 339 pages |
| published version, erratum | none on the arXiv record; none found in one web search |
| method of production | no statement about computer assistance or a language model for the mathematics (one TeX macro is credited to such a tool in a source comment). Conventional paper, one author |
| dependence on unpublished work | **[H3]** (constraint damping, 102 pages) "as a black box"; **[H2]** (tame estimates, 285 pages). Both are unrefereed. Published inputs used as black boxes: mode stability (Andersson–Häfner–Whiting), Saint Raymond's theorem, the exterior method of the author's 2023 ARMA paper |

### 1.2 Statements, verbatim (symbols written in plain text)
**Theorem 13.1** (p. 322). "Fix subextremal Kerr parameters b₀ = (𝔪₀,𝔞₀), |𝔞₀| < 𝔪₀. […] let Σ_IVP = t_IVP^{−1}(0) be a Cauchy hypersurface of the subset Ω := {t_IVP ≥ 0, r ≥ 𝔪₀} […]. Let ε₀ > 0, and let 𝓔₀ ⊂ ℂ×ℕ₀ be an index set with min Re 𝓔₀ > 1+ε₀ and j𝓔₀ ⊂ 𝓔₀ for all j ∈ ℕ. Then there exist ε > 0, d ∈ ℕ₀, as well as 0 < ε_𝓚 < ε₊ < ε_𝓘 < ε₀ and index sets […] such that the following holds. Suppose we are given initial data γ, k on Σ_IVP […] satisfying the constraint equations, the decay and regularity properties
 γ−γ_{b₀} ∈ H_b^{∞,(𝓔₀,3+ε₀)}(Σ_IVP), k−k_{b₀} ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}(Σ_IVP), (13.1a)
and the smallness conditions ‖γ−γ_{b₀}‖_{H_b^{d,(𝓔₀,3+ε₀)}}, ‖k−k_{b₀}‖_{H_b^{d,(𝓔₀+1,4+ε₀)}} < ε. (13.1b)
Then there exist b = (𝔪,𝔞) and 𝗌 ∈ 𝐒₁, with |b−b₀| and |𝗌| small, and a partially polyhomogeneous tensor
 h ∈ H_b^{∞,(𝓔₀,3+ε₀),(⟨𝓔_𝓘^C⟩,3+ε_𝓘),(𝓔₊,3+ε₊),2+ε_𝓚}(φ_𝗌(Ω)) […] such that the spacetime metric g = g_{b₀,b,−𝗌}+h, g_{b₀,b,−𝗌} := (1−χ_𝓚)(φ_𝗌)_*g_{b₀}+χ_𝓚g_b, attains the initial data (φ_𝗌)_*(γ,k) at φ_𝗌(Σ_IVP) and satisfies Ric(g) = 0."
*Rates listed after it:* "O(t_*^{−2−ε_𝓚}) in spatially compact subsets of {r ≥ 𝔪₀}"; "O(r^{−1}(t_*/r)^{−2−ε_𝓚}) in a narrow timelike cone r/t_* ≪ 1"; "O(t_*^{−1} log t_*) as t_* → ∞ in a region r/t_* ∈ [c,C]"; "O(r^{−1}) in the region r/t_* ≥ C".
*Gauge:* generalized harmonic, with finite-dimensional changes: Υ(g−h_tot(p),g⁰)−ϑ_tot(p) = 0 (Remark 13.4).

**Theorem 1.1** (p. 6): the same for data "(γ,k) = (γ_{b₀},k_{b₀}) outside of a compact set", small "in the Sobolev space H^d(Σ) for some large d"; conclusion |g−g_b| ≲ (1+t̃)^{−2−ε_𝓚} for x in a compact set, "similarly for finite-order derivatives of g−g_b along (1+t̃)∂_t̃ and ∂_x".

**Remarks that limit or extend it.**
- 1.3: removing the expansion "in favor of 'structureless' O(r^{−1−ε₀})-decay conditions cannot be done using only the ideas introduced in the present paper". A footnote after Theorem 1.1: "for structureless data, our result requires O(r^{−3−ε₀})-decay".
- 5.19: decay rates in (0,1] at spatial infinity: "we do not discuss weaker decay rates further here".
- 13.2: b₀ may be replaced by b₁, |b₁−b₀| < ε. 13.3: other Cauchy hypersurfaces are allowed, by Section 5.7.1.
- Introduction, consequence (1): the decay "is strong enough for the main result of Dafermos–Luk […] to apply".

**Theorem 5.17** (exterior, p. 105): for ℓ₀ > 1 and data h₀,h₁ ∈ H_b^{∞,ℓ₀}(Σ_{IVP,r₀}), small in H_b^{k₀,ℓ₀}, the gauge-fixed equation has a unique solution h ∈ H_b^{∞,ℓ₀,(−,ℓ_𝓘)} on Ω_{ext,r₀}. "Moreover, for all ε > 0 and k ∈ ℕ, we can choose k₀ ∈ ℕ₀ and ε₀ > 0 such that we have the smallness property ‖h‖_{H_b^{k,…}} < ε." No expansion is required here. Theorem 5.21, (5.56): the same with expansions.

### 1.3 Architecture, and what would have to be true
1. Exterior solution up to a finite retarded time (Section 5): tame energy estimates and Saint Raymond's theorem.
2. Linearized gauge-fixed operator L: mode stability, constraint damping [H3], 2-admissibility on Kerr (Sections 6–10).
3. Forward solutions of L on dynamical backgrounds: weak bounds with all b-derivatives from [H2] (Theorem 11.12), then decay to t_*^{−2−ε} (Section 11).
4. A parameterization Φ for which the nonlinear error has the decay that step 3 accepts (Section 12). 5. Iteration (Section 13).
I read 1 (statements and proof outline), the definitions in 3 and 4, and 5 in full. **I did not check the estimates of steps 2–4.**

### 1.4 The step that does not follow in version 2
*Text.* The nonlinear operator (Definitions 11.25 and 11.63, and Section 12.2) is
 P(h,p,q) = Ric(g) − δ*( Υ(g−h_tot(p),g⁰) − ϑ_tot(p) ), g = g⁰+h_tot(p)+h_rem(q)+χ₋h_{−𝗌}+h.
So the metric in Ric and the metric in the gauge term differ by h_tot(p). After the first of these definitions (p. 248): "the operator L_{h,𝗌,b} is thus admissible (i.e., Corollary 11.10 holds verbatim), and hence Theorem 11.12 applies as well". Theorem 11.12 is [H2] Theorem 11.1. The definition of admissible in [H2], item 1: "**The principal symbol of P is scalar**, and equal to the dual metric function of an asymptotically Kerr metric".
*Computation.* Put g′ = g−h_tot. The symbol of L is u ↦ ½g^{−1}(ξ,ξ)u+ξ⊗_s(ι_{ξ♯}G_{g′}u−ι_{ξ♯}G_gu), each sharp taken with its own metric. I built the 10×10 matrix from the formula for D_gRic. Its eigenvalues are ½g^{−1}(ξ,ξ) six times and ½g′^{−1}(ξ,ξ) four times (random h_tot; for h_tot = 0 the symbol is scalar). **So the symbol is not scalar where h_tot(p) ≠ 0, and the cited theorem does not apply.**
*Where.* h_tot is supported in supp dχ_𝓚 (r comparable to t_*), of size t_*^{−1} log t_*. It is nonzero for generic parameters, because it contains the final black hole parameters and the boost.
*Not affected:* Section 5 of [H] (exterior theorem), because there is no h_tot.
*Repair.* Remark 11.27 of [H] describes another definition of P (full metric in the gauge term, one counterterm) for which "Theorem 11.12 would be immediately applicable as stated", and calls it "slightly cleaner". It is necessary, not only cleaner. The change alters the nonlinear map, so Sections 11.5–12 must be read again for it.
*State of the repair in this project.* BH_SCALAR_FLAT_V2 Lemma 1.3 (one author). REVIEW_BH_SCALAR_FLAT 1.4: correct with repair. The external review REVIEW_BH_SCALAR_FLAT_V2_ASTRA 1.5: the background estimate is accepted; the proof for the successive elimination of parameters and for Theorems 12.3 and 12.8 is a **gap** ("promising", not a proof). I agree with the second reading: orders and supports match, but a new version of Theorem 12.3 is not written.
**Assessment:** a local error of argument with a plausible repair, no indication that the theorem is false. Until the author or a full reading supplies it, use the name **[H]ʳ = Theorem 13.1 with the operator of Remark 11.27**.

### 1.5 High-derivative smallness (question d)
*What the text contains.*
1. Theorem 12.8: "we have tame estimates: for d large enough, and for all k ∈ ℕ₀, ‖U′‖_k ≤ C_k(‖f‖_{k+d}+‖U‖_{k+d}‖f‖_d)". The same for Ψ in place of Φ.
2. Proof of 13.1, step 3: P(Ψ(0)) "is small in any desired fixed high-regularity version of this space", and "we can find a small U ∈ 𝔇^∞ such that P(Ψ(U)) = 0, provided P(Ψ(0)) is sufficiently small in 𝐁^∞ with respect to some fixed high-regularity norm".
3. Theorem 5.17 and (5.56): smallness of order k of the exterior part, stated.

*Saint Raymond's theorem.* [RB] quoted it from memory. I found it written out in Hintz–Vasy, arXiv:1606.04014, section "Nash–Moser iteration". The hypotheses are required for |u−u₀|_{3d} < δ, the tame inverse has loss d with ‖h‖_{2d} in the second term, and the conclusion holds if ‖φ(u₀)‖_{2d} is small "depending on δ, |u₀|_D and (C_s)_{s≤D}, where D = 16d²+43d+24". The memory of [RB] is right on these points. The quoted conclusion is only "there exists u ∈ B^∞ such that φ(u) = 0". The bound |u−u₀|_{3d} ≤ δ is in the proof (the iterates stay in the ball); the same paper says that norm bounds follow "from the proof". I did not open the 1989 paper.

> **Lemma 1 (PROVED HERE, given [H]ʳ and Saint Raymond's theorem with the ball in its conclusion).** *For all J and ω > 0 there are d(J), ε(J,ω) such that data that are ε-small in (13.1b) with d(J) derivatives have a solution as in Theorem 13.1 with |b−b₀|+|𝗌| ≤ ω and ‖h‖ ≤ ω in the space of (13.2) with J derivatives.*

*Proof.* The weights, index sets, and the loss d are fixed first. Let d′ ≥ d with 3d′ ≥ J+C, and δ′ ≤ δ. The hypotheses hold with (d′,δ′): enlarging the loss weakens each estimate. The constants C_s, s ≤ D(d′), depend on norms of the family h_{−𝗌} of order at most D(d′)+C. By (5.56) these are ≤ 1 if the data are small in enough derivatives. So C_s is fixed before the smallness of P(Ψ(0)) in order 2d′ is chosen; there is no circle. The solution satisfies ‖U‖_{3d′} ≤ δ′. Φ is tame with Φ(0) = 0, so h has order J norm ≤ ω for δ′ small. U can depend on d′; the developments are isometric. ∎
**Answer to (d): supported by the text, not stated in it.** One addition to [RB] 3.1: the number of derivatives of the data is of order D(d′), so quadratic in J, and not 2d′. This is harmless because J is fixed.

### 1.6 Change of slice for ends with small boost
𝒟_w allows a small momentum. Then γ−γ_{b₀} contains r^{−1} terms and k−k_{b₀} contains r^{−2} terms, and (13.1a) fails. [C] 3.4(a) and [RB] 3.2 list an outline. It follows from [H] Section 5:

> **Lemma 2 (PROVED HERE, given [H] Theorems 5.17, 5.21, Remark 5.20, Section 5.6; none of this uses Section 1.4).** *Let the data on Σ_IVP be the data of φ_𝗌^\*g_{b₁} plus a perturbation that is small in (13.1b), with |b₁−b₀|, |𝗌| small. For each d there is d₁ such that smallness with d₁ derivatives gives a slice Σ′ = φ_𝗌^{−1}(Σ_IVP) of the vacuum development (to both sides), equal to Σ_IVP for r ≤ 5𝔪₀, whose data satisfy (13.1a) and (13.1b) relative to b₁ with d derivatives and the same weight.*

*Proof.* Solve the gauge-fixed equation with background g⁰ = φ_𝗌^\*g_{b₁}. Remark 5.20 permits every Ricci-flat g⁰ of this kind, with "the important special case […] g⁰ = φ_𝗌^\*g_{b₀}". The domain of Theorem 5.17 contains −(r−r₀)/4 ≤ t_IVP ≤ 0 too, so it contains φ_𝗌^{−1}(Σ_IVP) for r ≥ r₀ and small 𝗌; on r ≤ r₀ use local existence. φ_𝗌 is the identity for r ≤ 5𝔪₀. Push forward by φ_𝗌: the metric is g_{b₁}+(φ_𝗌)_\*h, and its restriction to Σ_IVP is the new datum. Section 5.6: "pullback by φ_𝗌 maps elements of (weighted and partially polyhomogeneous) b-Sobolev spaces near compact subsets of (I⁰)° to elements of b-Sobolev spaces (with the same weights and index sets)", with "a finite loss" of regularity. Smallness is (5.56). ∎
*Convention needed in 𝒟_w:* the reference slice Kerr_𝔭 must be the t_IVP-slice of φ_𝗌^\*g_b (or a Boyer–Lindquist slice; Section 5.7.1 then adds logarithms to the index set). Shift of the center and change of spin give index set (2,0) with successors and logarithms. This is allowed for ε₀ < 1.
The same lemma with ℓ₀ ∈ (1,3/2+δ) and no expansion is what [S] needs (Section 2.4).

### 1.7 Comparison with each use

| place | use | hypotheses | conclusion used = proved? |
|---|---|---|---|
| [C] 2.1 (S′)(b), [F] (2.1) | \|∂^k(g−g_Kerr)\| ≤ Cv^{−1−δ}, r₁ ≤ r ≤ R, r₋ < r₁ < r₊ | met | **yes, with margin.** Proved: t_*^{−2−ε_𝓚} for r ≥ 𝔪₀, and 𝔪₀ lies between the horizons, so the event horizon is inside the region. All derivatives, because h ∈ H_b^∞ |
| [C] 2.1 (S′)(a), first bound | Cr^{−1} | met | no; r^{−1} log r (repair of [RTL] 1.2 is right, from rate 3) |
| [C] 2.1 (S′)(a), other bounds | ∂g = O(r^{−1}⟨U⟩^{−1}log r+r^{−2}), ∂_tg | met | **deduction, correct**: membership in H_b^∞ permits ⟨U⟩∂_U, r∂_r, Ω; it is not a sentence of [H]. The bound on ∂_tg is not needed ([RTL] 1.3) |
| [C] 3.1, 3.4(a); ledger "tails beyond r^{−3}" | w = 3+ε₀ | met for ε₀ < 1, with Lemma 2 for the boost | **number correct**: it is the weight of the remainder in (13.1a). It is a condition on *structureless* tails. [H] allows also finite expansions r^{−z}(log r)^k, 1 < Re z ≤ 3; 𝒟_w omits them. With [S] the number is 3/2+δ |
| [C] Theorem 4; "constants of [H] not needed" | one datum at a time | met | yes. (0 < \|a\| < 𝔪 for the limit uses "\|b−b₀\| small", so ε small compared with \|a₀\| and 𝔪₀−\|a₀\|) |
| [C] Section 5: Σ arbitrary behind r = 𝔪₀ | data on {r ≥ 𝔪₀} only | met | yes: Ω is the development of this part, {r = 𝔪₀} is spacelike |
| gauge (question c) | [F] starts on Σ₀ inside the hole, data relative to Kerr in the [DL] coordinates | – | for [H] no frame translation is necessary: the bound is on components in coordinates (t_*,x) regular across the horizon. From r = 𝔪₀ to {s = C_R}: finite-time Cauchy stability, uniform by translation in v; one power of margin. The double null gauge is then built inside |
| [B] 2.3 item 1, (D_ω) | rate ω⟨v⟩^{−1−δ}, J derivatives, small ω | met | rate yes; smallness by Lemma 1 |
| [B] Lemma 7, [RB] Section 5 | \|∂_tg\| ≤ Cωr^{−1}⟨U⟩^{−1} without logarithm near null infinity | met | yes: index (1,0) at null infinity for the components that do not decay faster; the logarithm is on supp dχ_𝓚 (Remark 13.4(1)). Smallness by Lemma 1 |
| [RB] 3.1 "not an additional assumption beyond [H]" | rerun of step 3 | – | right in kind; but it is a rerun of a step whose operator needs 1.4 |
| [SR] table lines 6, 7; [T4] 6.1.6, 6.1.7 | as above | line 7 and 6.1.7 omit the change of slice | add Lemma 2 |
| [SS] 2.1–2.3 | limits of [H] | – | quotations correct. "[H] is not suitable for the final step", because the r^{−2} coefficients (center, spin) must be small: correct from (13.1b) |
| LIT.md line 172, item 3 | 339 pages, class, "C⁰ form false" | – | correct as a statement; add 1.4 |

---

## 2. Preprint [S]

### 2.1 Record
| field | value |
|---|---|
| title, author | *Kerr stability in the full subextremal range*, Jérémie Szeftel |
| dates | v1 30 September 2026; v2 5 November 2026 ("fixed typos and updated introduction"). v2 is the current version |
| length | 166 pages by the arXiv record |
| published version, erratum | none on the arXiv record; none found in one web search |
| method of production | no statement about computer assistance. Conventional paper, one author |
| dependence on unpublished work | arXiv:2410.02341 and arXiv:2603.23437 (Ma–Szeftel, energy–Morawetz estimates; 2603.23437 has 247 pages) and arXiv:2609.40315 (Szeftel, 154 pages; Teukolsky system, and the theorems used for spacetimes that end at Σ_\*). All posted, none shown as published. Published inputs: [KS] and Giorgi–Klainerman–Szeftel (Pure Appl. Math. Q.), the papers on spheres and hypersurfaces (Ann. PDE), [Sh-K] (Ann. PDE) |

### 2.2 Statements, verbatim
**Theorem 1.2** (rough, p. 4). "Let a₀ and m₀ be real constants such that |a₀| < m₀. The future globally hyperbolic development of a general, asymptotically flat, initial data set, sufficiently close to a Kerr(a₀,m₀) initial data set in the sense that g = g_{a₀,m₀}+O(ε₀r^{−3/2−δ}) as r → +∞ along the spacelike initial hypersurface Σ₀, for δ > 0 and for ε₀ > 0 small enough, has a complete future null infinity 𝓘⁺ and converges in its causal past J^{−1}(𝓘⁺) to another nearby Kerr spacetime Kerr(a_f,m_f) with parameters (a_f,m_f) close to the initial ones (a₀,m₀)."

**Theorem 1.4** (precise, p. 15). "Let 𝓛 = 𝓛(a₀,m₀) be an (ε₀,k_large+10)-admissible initial data layer as in Definition 3.4.2 of [KS], with |a₀| < m₀, k_large sufficiently large, and ε₀ > 0 sufficiently small. In particular, we assume the bound (3.4.7) in [KS] for the initial layer norm measuring the perturbation. Then 𝓛 […] possesses an admissible future complete development 𝓜_∞ as in Definition 3.4.5 of [KS]. Moreover, there exist constants (a_∞,m_∞), |a_∞| < m_∞, such that […]
 𝔑^{(Sup)}_{k_large}+𝔑^{(Dec)}_{k_small}+|a_∞−a₀|+|m_∞−m₀| ≤ Cε₀, where C is a large universal constant and k_small = ⌊k_large/2⌋+1. Finally, all the other conclusions in the main theorem of [KS] also hold in the case |a₀| < m₀."

**Constants** (p. 13–14): "0 < δ_𝓗 ≪ 1−|a₀|/m₀, 0 < δ_dec < δ_B/2 ≪ 1, r₀ ≫ max{m₀,1}, k_large ≫ 1/δ_B"; "0 < ε₀ ≪ min{δ_𝓗, δ_dec, δ_B, 1/r₀, 1/k_large, 1−|a₀|/m₀}, ε₀ ≪ |a₀|/m₀ in the case a₀ ≠ 0".
**Region:** the other future boundary "is given by the spacelike hypersurface 𝓐 = {r = r₊(1−δ_𝓗)}".

**From [KS], used by reference.**
- Definition 3.4.2: the layer "is admissible if it lies in the future of an asymptotically flat initial data set, supported on a spacelike hypersurface Σ₀, of ADM mass m₀ and angular momentum a₀", and (ε₀,k)-admissible if ℑ_k ≤ **ε₀²**. A remark permits ℑ_{k_large+10} ≤ ε₀ together with ^{(ext)}ℑ₃ ≤ ε₀².
- ^{(ext)}ℑ₀ = sup(r²|Γ_g|+r|Γ_b|+r^{7/2+δ_B/2}(|A|+|B|)).
- Exterior, r ≥ r₀: |Γ_g| ≲ ε₀ min{r^{−2}u^{−1/2−δ_dec}, r^{−1}u^{−1−δ_dec}}, |Γ_b| ≲ ε₀r^{−1}u^{−1−δ_dec}. Interior, r ≤ r₀: every linearized quantity ≲ ε₀u̲^{−1−δ_dec}. The same for 𝔡^k, k ≤ k_small, 𝔡 = {∇₃, r∇₄, r∇}.
- Metric in the exterior, coordinates (u,r,θ,φ): g = g_{a_∞,m_∞}+(du,dr,r dθ,r sin θ dφ)²·O(ε₀u^{−1−δ_dec}).
- Metric in the interior, coordinates (u̲,r,θ,φ): g = g_{a_∞,m_∞}+(du̲,dr,r dθ,r sin θ dφ)²·O(ε₀u̲^{−1−δ_dec}). Near the axis with x¹ = J^{(+)}, x² = J^{(−)}.

**Gauge:** principal geodesic structures (nonintegrable frames), normalized on a spacelike hypersurface Σ_\* that goes to infinity.
**Remark 1.3** (p. 14) gives a large class of data that produce admissible layers: the data of Fang–Szeftel–Touati (q = 1, δ = ½+δ_B), local existence, and [Sh-K] Theorem 1.7 with s = 4+2δ_B.

### 2.3 Architecture, and what would have to be true
The proof of [KS] has the steps M0–M8. [S] states that M0, M3–M7, and the Ricci-coefficient part of M8 "already hold for all subextremal angular momenta", and proves the remaining parts: decay of the Teukolsky quantities (Theorems 1.5, 1.6) and curvature estimates at top order (Theorem 1.7). What must be true:
1. The unchanged parts of [KS], and of the papers on spheres and hypersurfaces, really do not use |a| ≪ m. [KS] (introduction) says that its "only limitation" comes from the Morawetz estimates. The main theorem of [KS] is stated only for small |a₀|/m₀. I did not verify this claim.
2. The energy–Morawetz estimates of the two Ma–Szeftel preprints, and their versions for spacetimes that end at Σ_\* (2609.40315).
3. The passage from data on Σ₀ to the layer (Remark 1.3).
I read Section 1 of [S], and Sections 3.1–3.4 of [KS] in part. I checked no estimate. I found no step in Section 1 that does not follow.

### 2.4 The gauge translation of [C] 3.4(b): what it needs (question c)
**(S′)(b): no translation is missing.** The interior form of the metric above is in coordinates regular across the horizon, for r₊(1−δ_𝓗) ≤ r ≤ r₀, with rate v^{−1−δ_dec} and k_small derivatives. So r₁ = r₊(1−δ_𝓗), and finite-time Cauchy stability continues to {s = C_R}. [F] needs exactly v^{−1−δ}, any δ > 0. **The margin in the rate is zero powers**: it is enough, but nothing can be lost in this step. The same gives (D_ω) of [B] with ω = Cε₀; this part of "OUTLINE" in [B] 2.3 is only the standard change of gauge.

**(S′)(a): the coordinate form is not sufficient.** The exterior form is O(ε₀u^{−1−δ_dec}) without r^{−1}. At u ≈ 1, r ≈ v_n it gives neither |g−η| ≤ Cr^{−1} log r nor |∂g| ≤ CW, W = r^{−1}⟨U⟩^{−δ}+r^{−1−δ}. Reason: e₃(J^{(±)}) is only O(r^{−1}u^{−1−δ_dec}), so the angular coordinates move, and r·e₃(J) has no r-weight. So the translation has to use the frame and not the coordinates. It needs:

| item | statement to prove | state |
|---|---|---|
| T1 | From the frame, r, and N = (J^{(+)},J^{(−)},J^{(0)}) build an orthonormal tetrad E whose connection coefficients ϖ_E satisfy \|𝔡^{≤k}ϖ_E\| ≤ C(r^{−2}+\|𝔡^{≤k+1}Γ_g\|+\|𝔡^{≤k+1}Γ_b\|) | plausible: 𝒟J, e₃(J) are in the list Γ_b of [KS] with 𝔡-derivatives, and the Kerr part is O(r^{−2}). One finite computation; not written |
| T2 | [C] Lemma 2 with ϖ_E in place of ∂g, and (u,r,N) in place of Cartesian coordinates | plausible: ∫_{v=v_n}(\|Γ_b\|+\|Γ_g\|)dr ≤ C(R^{−δ}+v_n^{−δ}) for r ≥ R, since u = v_n−2r+O(log r); 𝔡 contains ∇₃ without a weight, as D̃_v needs |
| T3 | [C] Proposition 3, Lemma 4, and Proposition 5 use Cartesian components, commutators ∂^i, and the slices t = const. Rewrite with E: [E_a,E_b] = O(ϖ_E) | not written; [C] says "the proofs use only such a tetrad" without the check. Lemma 4 is on Σ, where Cartesian coordinates exist |
| T4 | The region U ≤ 1, with J_♯ derivatives, and the match with E at U ≈ 1 | **[Sh-K] is not sufficient as stated.** Its main theorem controls at most one derivative of the Ricci and curvature quantities from two on the data. Higher derivatives are "persistence of regularity", not a statement there |

*Replacement for T4 (PROVED HERE, given [H] Theorem 5.17, which does not use the step of 1.4).* For data with weight ℓ₀ ∈ (1,3/2+δ) and no expansion, Theorem 5.17 gives in {t_\* ≤ 1, r ≥ r₀}, in Cartesian components and for all b-derivatives, h = O(r^{−1}⟨U⟩^{1−ℓ₀}). So ∂g = O(r^{−1}⟨U⟩^{−ℓ₀}+r^{−2}). This is (S′)(a) for U ≤ 1 directly. With Remark 5.20 it holds also for a boosted background. It remains to relate the two frames near U ≈ 1: a Lorentz transformation whose derivatives are bounded by the two sets of connection coefficients.
**Verdict on (c): the outline is plausible, with T1, T2, T3 and the match open as written work.** Verdict words of [C] ("PROVED, OUTLINE", "CONDITIONAL") are right for w > 3/2.

### 2.5 The spin (question e)
1. *Range:* |a₀| < m₀, where in the precise theorem (a₀,m₀) are the ADM parameters of the slice and also the reference of the norm. The final parameters satisfy |a_∞| < m_∞ and |a_∞−a₀| ≤ Cε₀. For a₀ ≠ 0, ε₀ ≪ |a₀|/m₀ gives a_∞ ≠ 0, as [F] requires.
2. *The issue.* For approximants cut at radius ρ with outer spin O(ρ^{2−2ς}) ([SS] 1.2), the ADM spin can exceed the mass. Then no layer of theirs is admissible in the literal sense. **[SS] and [D] are right that [S] cannot be cited for them.**
3. *Is the clause essential?* In the TeX source of [KS] the word "ADM" occurs once, in this definition; this confirms [D]. The spin term is r^{−4} in curvature and is allowed by the weight r^{7/2+δ_B/2}. So the clause looks like a normalization. This is a text search and not a reading of the proof, so it cannot replace the repair.
4. *The repair, [D] Proposition 1:* outer Kerr with fixed a_out, for example a₀. The clause |a₀| < m₀ is then met. **The repair is adequate for the spin** (given the gluing theorem of [MOT], which I did not re-read).
5. *What [D] does not list.* The outer slice has momentum P ≠ 0 in general. Then k−k_{a₀,m₀} has size |P|r^{−2}, and the class needs r^{−5/2−δ}. The slice must be changed first. For cut data this is elementary (the far region is exactly a boosted Kerr spacetime, so take a slice at rest there). For the space 𝒟_s, 3/2 < s ≤ 2, which contains the momentum as a parameter, it is the ℓ₀ version of Lemma 2.
6. For general data in the class r^{−3/2−δ} the ADM spin exists (the flux changes by ∫r³·r^{−2}·r^{−5/2−δ}dr < ∞) and differs from the reference a₀ by O(ε). So one re-centers the reference; no condition is lost.

### 2.6 Comparison with each use

| place | use | verdict |
|---|---|---|
| [C] 3.4(b) | "initial layer norm with k_large+10 derivatives ≤ ε₀" | **correct to ≤ ε₀²** (or ε₀ with ^{(ext)}ℑ₃ ≤ ε₀²). No later use of the constant |
| [C] 3.4(b) | rates of Γ_g, Γ_b; v^{−1−δ_dec} for r ≥ r₊(1−δ_𝓗) | correct |
| [C] 3.4(b) | choose k_small ≥ J_♯, then ε₀ | correct: k_large is any number above a threshold, chosen before ε₀. J_♯ is locally bounded in (a,M) |
| [C] 3.4(b) | (i) tetrad, (ii) [Sh-K] for U ≤ 1 | (i) = T1–T3; (ii) insufficient in derivatives, replace as in 2.4. **Add: change of slice for the momentum** |
| [B] 2.3 item 3, "second source" | explicit constant | correct for the near zone, k_small derivatives. Lemma 7 of [B] and (S′)(a) still need T1–T4 |
| [SS] 0.6, [D] 0.7, [D] Section 6 | for tails faster than r^{−3/2} every datum near Kerr settles, from [S] and the outline of [C] 3.4(b) | holds with the corrected list: T1–T4 and the change of slice |
| [SS] 2.1 | quotations; ℑ with r^{7/2+δ_B/2} | correct |
| [SS] 4.1, "to be checked in [KS]" | ADM clause | item 3 above: not decided by a text search; avoided by [D] |
| [SS] Theorem 4, [D] Theorem 5 | (L_ς) or (L_ς⁰) ⇒ dense settled set | implication holds given T1–T4. (L_ς⁰) must say that the layer is adapted to the rest frame of the outer Kerr solution |
| [T4] line 352, "tails r^{−3/2−δ}: [PRE 2609.40068]" | settling | convergence and near-zone rate: yes. (S′) far bounds: only with T1–T4 |

---

## 3. Verdict for each project result

"Interior data" results use neither preprint and do not change: [F]; [B] Theorem 1; ledger 6.3, first half; [B] statement A of [RB].

| result | verdict | corrected hypothesis |
|---|---|---|
| [C] Theorem 4 (one end near Kerr, 𝒟_w, u < u_f) | **holds with a corrected hypothesis** | (α) [H]ʳ (Section 1.4) and Lemma 2; **or** (β) [S] and T1–T4 and the change of slice. 𝒟_w is contained in the class of [S], so (β) is an independent second route |
| [B] Theorem 3 (two ends, 𝒟_w, every class-X extension) | **holds with a corrected hypothesis** | (α) [H]ʳ, Lemma 1 (smallness), Lemma 2 (slice); **or** (β) as above |
| [C] Theorem 3, Corollary 4 of SLAB_INPUTS (data that satisfy (S′), without a stability theorem) | **holds as stated** | – |
| [C] version w > 3/2 | **holds as stated (conditional)** | the condition is T1–T4 and the change of slice |
| [SS] Propositions 1–3 | not affected by the preprints (not refereed here) | – |
| [SS] Theorem 4, [D] Theorem 5 | **hold with a corrected hypothesis** | 2.6 |
| [D] Section 6, substitute space 𝒟_s, s > 3/2 | **holds with a corrected hypothesis** | change of slice added; T1–T4 |
| SLAB_INPUTS Theorem 3(c) (almost every sequence of pulses) | stays conditional on uniform constants | Lemma 1 does not give uniform bounds for all high orders |
| "C⁰ form false near Kerr" (LIT, SCC, [T4] C⁰ row) | **holds with a corrected hypothesis** | [H]ʳ; or [S], whose near-zone metric form gives the hypothesis of Dafermos–Luk without T1–T4 (rate v^{−1−δ}, after finite-time Cauchy stability) |
| **fails** | none | – |

## 4. Lines to change (not changed by me)

**ESTABLISHED.md**
1. Entry 6.3, all four places "Hintz's (unrefereed) preprint": replace by "Hintz's preprint arXiv:2606.28253, whose version 2 proof applies its companion's linear theorem to an operator without scalar principal symbol (repair indicated in its Remark 11.27, not carried out; CHECK_KERR_PREPRINTS 1.4), or alternatively Szeftel's preprint arXiv:2609.40068 with an unwritten frame translation".
2. Entry 6.3, "fast-tail space (tails beyond r^{−3})": add "structureless tails O(r^{−3−ε₀}), the remainder class of [H]; with Szeftel's preprint the exponent is 3/2+δ, conditional on the translation".
3. Entry 6.3, "with high-derivative smallness obtained by rerunning its Nash–Moser step": keep; add "supported by the text (Lemma 1), for the repaired operator".
4. Entry 6.3, "on a change of slice for boosted ends (outline)": replace by "change of slice: from Section 5 of the same preprint (CHECK_KERR_PREPRINTS Lemma 2, one session)"; mention it also for the one-ended statement.
5. Entry 6.8, last sentence, "no settling statement is assumed beyond a Kerr stability preprint": add "and the conditions of 6.3". "reduces to one open statement on slow-weight stability": add "plus Szeftel's preprint, the frame translation, and a slice at rest".
6. Audit notes: add a note 6 with finding 0.1.

**TOP_DOWN_4.md**
1. Line 141 (C⁰): "given exterior stability" → name the preprints and the condition.
2. Line 352: add the condition on [PRE 2606.28253]; for [PRE 2609.40068] add "far bounds only after a frame translation".
3. Line 370 (M8\* (i)): "closed near two-ended subextremal Kerr" → "for data with (D_ω); for Cauchy data in 𝒟_w conditional as in line 392".
4. Line 392: "[PRE 2606.28253] with its proof, and one outline (boosted ends)" → "[PRE 2606.28253] with the repair of its Section 11.4 and with its proof (or [PRE 2609.40068] with a frame translation)". The count of assumed lemmas stays 0, but **the preprint cannot be cited as it stands**.
5. Lines 478 and 479 (6.1.6, 6.1.7): the same; in 479 add the change of slice.
6. Line 530 (row 8): add "and a frame translation for the far bounds".

**Others.** SLAB_CAUCHY 2.1, 3.4(a), 3.4(b) (ε₀²; [Sh-K]), Section 5 table; BIFURCATION 0.4 and 2.3; REVIEW_BIFURCATION 3.1, 3.2; STRONG_REDUCTION lines 242, 262, 292, 293; SETTLING_SLOW 4.1; DISPERSAL 0.7 and Section 6; LIT.md item 3 and line 172; README line 35 ("not reviewed" is outdated).

**Next step with a decision value:** write Theorem 12.3 and Theorem 12.8 of [H] for the operator of its Remark 11.27, or look for a version 3 of [H]. Second: T1–T3, which would make the near-Kerr results independent of [H] except for its Section 5.

## 5. Places where this check can be wrong, and limits

1. *Section 1.4.* The principal symbol was computed at one random covector and one random h_tot, and it agrees with the two earlier derivations in the project. The definition of admissibility was read in [H2] (Definition 5.18), and its use in [H2] Theorem 11.1. A reader could argue that the proof of [H2] extends to this operator, because the second light cone occurs only in the gauge part. Such an argument is not in either paper.
2. *Lemma 2.* The reference slices of 𝒟_w must be compared with the t_IVP-slices of [H]. I used that they differ by O(log r) in time and by a change of chart.
3. *Table 2.4.* T1 and T2 are estimates of orders, not proofs.

**Read in TeX source.** [H]: Section 1 to the description of the proof, 4.2, 5 (statements, 5.4 to 5.7 in full), Definition 11.25 to Lemma 11.28, Definition 11.63, Corollary 11.66, Section 12 (statements), Section 13 in full. [H2]: Definition 5.18, Theorem 11.1. [S]: Section 1. [KS]: the norms, Definition 3.4.2, the main theorem. [Sh-K]: main theorem and norms. 1606.04014: the quoted Nash–Moser theorem.
**Not checked.** The estimates in [H] Sections 6–12, [H2], [H3]; the proofs of [S], [KS], and their companions; Saint Raymond's paper itself; the gluing theorem used in [D].
**Search for errata or comments:** one web query for each preprint and the arXiv records. This is weak evidence of absence.
