# The whole Cauchy horizon near two-ended rotating Kerr, including the bifurcation sphere

31 December 2026. One author (AI), no second reader. Script: `bifurcation/check_corner.py`, `bifurcation/check_corner.log`.

Evidence levels: **PROVED HERE** (argument in this file, not refereed); **PUBLISHED (id)**; **PREPRINT (id)**; **FILE** (project file with one referee report); **OUTLINE**; **ASSUMED**; **OPEN**. "Proved here" always means: given the inputs that the statement names.
[DL] = Dafermos–Luk, arXiv:1710.01722 (TeX source read). [H] = Hintz, arXiv:2606.28253 (Theorem 13.1 and its proof read). [S] = Szeftel, arXiv:2609.40068. [L] = Luk, arXiv:1107.0898, as quoted in [DL]. [F] = SLAB_FULL. [C] = SLAB_CAUCHY with the repairs of REVIEW_TWO_LINKS. [Int] = KERR_INTERIOR. [Den] = SCC_DENSITY. [TD2] = TOP_DOWN_2.

## 0. Result

| no. | statement | level |
|---|---|---|
| 0.1 | Theorem 1: near two-ended Kerr, with **different** end parameters b₁ ≠ b₂, the bounds of [F] Theorem 1 hold on all of {u+v ≥ C_R}, with u and v both unbounded | PROVED HERE, from [DL] Theorem 4.24 and [L] for existence, and [F] Lemmas 1 to 4 |
| 0.2 | Theorem 2: the comparison estimate and the pulse lower bound of [F] hold for all u ≤ ∞, uniformly | PROVED HERE, from 0.1, [F], [C] |
| 0.3 | Lemma 5: almost no timelike geodesic ends on the bifurcation sphere | PROVED HERE |
| 0.4 | Theorem 3: in 𝒟_w at both ends, w = 3+ε₀, near two-ended Kerr, the data whose maximal development has **any** future extension in class X are meagre. The words "for u < u_f" and "reached by geodesics that end on CH(d)" are not needed | PROVED HERE, conditional on PREPRINT [H], including one smallness property that is in its proof and not in its statement (Section 2.3) |
| 0.5 | Theorem 4: the same in the large space 𝒟 (tails r^{−1}) if a **dense** set of data near Kerr settles at both ends, with small constants | PROVED HERE as an implication; the hypothesis is OPEN |

**Closes / does not close:** *the first theorem of [TD2] 7.2 for M8 closes, and with it the case "part u ≥ u_f of the Cauchy horizon, near two-ended Kerr" of M8 (i). M8 itself does not close (one-ended interiors, large data, M8 (ii)). M8 is the assumed lemma that is weakened. M6 is not weakened in general; near two-ended Kerr it is needed only for a dense set of data.*

**Is strong censorship near two-ended Kerr now based on M6 only?** Yes, in the space 𝒟, class X. In the smaller space 𝒟_w no assumed lemma remains, but one unrefereed preprint does.

**Prior claim.** The unrefereed manuscripts of family 264 claim Theorem 3 in a larger space with another method (LIT.md 2.2). [DL] announce the C⁰ part ("Theorem III, to appear"). So the statement of Theorem 3 is not new as a claim.

---

## 1. What Dafermos–Luk provide

**Proved there.** Theorem 4.24, quoted: "For every fixed Kerr spacetime with 0<|a|<M and every δ>0, C_R∈(−∞,+∞), there exists ε₀ […] and u_f=u_f(a,M,δ,C_R) ≤ −1 such that the following holds": if the data energy 𝒟 ≤ ε², ε ≤ ε₀, then the development of the data on {τ > −u_f+C_R} (the source prints "<") is 𝓤_∞ = {u < u_f, u+u̲ ≥ C_R}×S² in double null form, and "𝒩_int, 𝒩_hyp, 𝒩_sph ≤ Cε²".
The parts of these norms that matter here:
- Σ_{i≤2}‖|u|^{1/2+δ}ϖ^N∇^i(ψ̃_{H̲}, ω̲̃)‖²_{L²_uL^∞_{u̲}L²(S)}: this makes χ̲−χ̲_K and ω̲−ω̲_K integrable in u;
- Σ_{i≤2}‖u̲^{1/2+δ}ϖ^NΩ_K²∇^iψ̃_H‖²_{L²_{u̲}L^∞_uL²(S)}: this makes Ω²(χ−χ_K) integrable in u̲;
- sup bounds of the metric differences, three angular derivatives.

**What is not proved there.** The region is u < u_f ≤ −1, so u and u̲ are never large together with u → +∞. The bifurcation sphere is announced only. Theorem III, "to appear", quoted: "Consider vacuum initial data on a bifurcate null hypersurface 𝓗⁺₁∪𝓗⁺₂, such that both hypersurfaces are future complete, and globally close to, and asymptote to Kerr metrics with nearby parameters 0<|a₁|<M₁, and 0<|a₂|<M₂, respectively. Then the maximal future development (𝓜,g) can be covered by a double null foliation and moreover can be extended as a C⁰ metric across a bifurcate Cauchy horizon". A remark after their Theorem 4.1 says that with this result the restriction to u < u_f "is not necessary".
I searched arXiv (4 queries), the web (1), Zenodo (1), and GitHub (1), and I found no published proof of the announced theorem.

**So Theorem III cannot be used as an input.** It would not be sufficient either: it states C⁰ closeness, and the lower bound needs integrability of χ̲ in u and of Ω²χ in v with several angular derivatives.

**Used from their Appendix A (valid on all of {u+u̲ ≥ C_R}, no sign condition on u or u̲):** Ω_K² ≈ e^{−κ(u+u̲)}, κ = (r₊−r₋)/(r₋²+a²); |∇^i(∂_{r_*}log Ω_K+κ/2)| ≤ C|Δ|; coordinate derivatives of b_K are O(|Δ|); γ_K and its derivatives are bounded. I write v for u̲ and s = u+v, as in [F].

---

## 2. The setting

### 2.1 Two different Kerr limits
The ends settle to b₁ = (M₁,a₁) (right, v → ∞ on Σ₀) and b₂ = (M₂,a₂) (left, v → −∞ on Σ₀). In general b₁ ≠ b₂: each end radiates its own amount. **This is the one new feature at the corner.** Then no single Kerr metric is a reference, because log Ω_{b₁}−log Ω_{b₂} = −½(κ₁−κ₂)s+O(1) is unbounded. The correct behavior is

  log Ω² = −κ₁v−κ₂u+O(1), ω̲ → κ₂/2 as u → ∞, ∂_v log Ω → −κ₁/2 as v → ∞. (2.1)

This is Kerr(b₁) after an affine change of u:
> **Reference in the corner.** *W_ref(u,v) = the quantities of [F] 1.3 for Kerr(b₁) in the coordinates (ũ,v), ũ = 1+(κ₂/κ₁)(u−1), u,v ≥ 1.*

This is an exact vacuum solution in the gauge of [F] 1.1. With μ = κ₂/κ₁: Ω²_ref = μΩ²_{b₁}(ũ,v), χ̲_ref = μχ̲_{b₁}, ω̲_ref = μω̲_{b₁}, X, b, I, H, η unchanged. So ω̲_ref = κ₂/2+O(e^{−κs}), χ̲_ref, X_ref, b_ref, H_ref, ∇⁰ω̲_ref = O(e^{−κs}) with all angular derivatives. From here **κ := min(κ₁,κ₂)**, up to a factor 1−O(|b₁−b₂|) from ũ; all constants are uniform for b_i near b₀.

### 2.2 Hypothesis
Σ₀ ≅ ℝ×S², with functions v = τ ∈ ℝ, u = C_R−τ, θ (co-rotating with b₁ for v ≥ 1, with b₂ for v ≤ −1, smooth between). ⟨x⟩ = 1+|x|.

> **(D_ω)** *Smooth vacuum data on Σ₀; |b_i−b₀| ≤ ω; for i ≤ J in the sense of [F] (2.1):*
> *‖W−W_{b₁}‖_J ≤ ω⟨v⟩^{−1−δ} for v ≥ −1, ‖W−W_{b₂}‖_J ≤ ω⟨v⟩^{−1−δ} for v ≤ 1.*

On a fixed interval |v| ≤ V one may exchange b₁ and b₂ at the cost of a factor C(V), since the Kerr data depend smoothly on b.

### 2.3 (D_ω) from Cauchy data
Let the data on a two-ended Σ be close to the data of two-ended Kerr(b₀), 0 < |a₀| < M₀.
1. At each end apply [H], Theorem 13.1. It covers r ≥ 𝔪₀, with r₋ < 𝔪₀ < r₊, and gives the rate t_*^{−2−ε} there. So δ = 1+ε.
2. The region between the two sets {r ≥ 𝔪₀} and Σ₀∩{|v| ≤ V} is reached in finite time. Use Cauchy stability around Kerr(b₀). From r = 𝔪₀ to Σ₀ at large |v|: Cauchy stability, uniform by translation ([F] Proposition 2, step 3).
3. **Smallness in J derivatives.** The statement of [H] Theorem 13.1 gives h ∈ H_b^∞ and "|b−b₀| and |𝗌| small". It does not state that h is small in a high norm. The proof (step 3) finds "a small U ∈ 𝔇^∞" with the theorem of Saint Raymond, and its tame estimates are stated "for d large enough, and for all k": ‖h′‖_k ≤ C_k(‖f‖_{k+d}+(…)‖f‖_d). They stay true for each larger d. So for each J there are d(J), ε(J) such that data ε-small in d(J) derivatives give J derivatives of h of size ≤ ω. **Level: my reading of the proof of a PREPRINT.** A second source with an explicit constant is [S], Theorem 1.4: "𝔑^{(Sup)}_{k_large}+𝔑^{(Dec)}_{k_small}+|a_∞−a₀|+|m_∞−m₀| ≤ Cε₀", k_small = ⌊k_large/2⌋+1, in a frame; the change to the present gauge is OUTLINE.

*This smallness was not needed in [C], which works at late v only. It is needed here, because the region between the ends is not late.*

---

## 3. Theorem 1

> **Theorem 1 (PROVED HERE, given [DL] 4.24, [L], [F] Lemmas 1–4).** *Let 0 < |a₀| < M₀, C_R ∈ ℝ, δ > 0. There is N(b₀,C_R) such that for J ≥ 6N+37 there are ω₀, C > 0 with: if (D_ω) holds with ω ≤ ω₀, then the development of the data on Σ₀ is 𝓡 = {s ≥ C_R}×S² in double null gauge, u, v ∈ ℝ. With W_* = W_{b₁} on {u ≤ 1}, W_{b₂} on {v ≤ 1, u ≥ 1}, W_ref on {u ≥ 1, v ≥ 1}, and m′ = J−11−4N:*
> ‖χ̲−χ̲_*, ω̲−ω̲_*‖_{m′} ≤ Cω⟨u⟩^{−1−δ}, ‖X−X_*, b−b_*, H−H_*‖_{m′} ≤ Cω⟨v⟩^{−1−δ}, (3.1)
> ‖I−I_*, log Ω−log Ω_*‖_{m′}+‖η−η_*, η̲−η̲_*‖_{m′−1} ≤ Cω, *all of W−W_* (also α, α̲) ≤ Cω in C^{m′−3}.* (3.2)

(On {v ≤ 1, u ≥ 1}, |v| ≤ 1, the comparison may use either Kerr metric with an error Cω. W_* may jump across the dividing cones by Cω; the solution is smooth.)

*Consequences.* sup_v∫‖χ̲,∇⁰ω̲‖du ≤ C, sup_u∫‖X,b,H‖dv ≤ C over the **whole** range, and (2.1) holds. The metric is within Cω of the reference in C⁰, uniformly up to the bifurcation sphere.

*Proof.* If C_R > 2 replace the number 1 by |C_R|+1. The proof has two arms and a corner.

**Step 1. A weight that replaces |u|^{−1−δ}.** In [F] the weight 𝖣(u) = |u|^{−1−δ} increases in u, and this lets it leave the u-integrals. For u > 0 this fails. Put
 𝖣(u,v) := sup{⟨v′⟩^{−1−δ} : C_R−u ≤ v′ ≤ v}. (3.3)
This is the supremum of the data weight over the past of (u,v) in Σ₀. It has two properties:
- (i) it does not decrease in u or in v;
- (ii) 𝖣(u,v) ≤ C⟨s⟩^{1+δ}min(⟨u⟩^{−1−δ},⟨v⟩^{−1−δ}), because each v′ there satisfies |v′−v| ≤ s−C_R and |v′−(C_R−u)| ≤ s−C_R, and ⟨x+y⟩ ≤ ⟨x⟩⟨y⟩.

**Step 2. Arms.** Consider the right arm {u ≤ 1, s ≥ C_R} with reference Kerr(b₁), and the left arm {v ≤ 1, s ≥ C_R} with reference Kerr(b₂). In each arm the data on the relevant part of Σ₀ satisfy ‖W−W_K‖_J ≤ Cω⟨v⟩^{−1−δ}.
*Existence.* Kerr is invariant under (u,v) ↦ (u−c,v+c). Take c = 1−u_f(δ/2). In the shifted coordinates the right arm is {u′ ≤ u_f}, and the hypothesis of [DL] 4.24 holds with energy ≤ C(c)ω², c fixed. So the smooth solution exists in the right arm. The functions u, v are the same for both choices of the angular gauge, so the mirror image (u ↔ v) of [DL] 4.24 gives the left arm; there θ is transported along ∂_u from Σ₀, which is an ordinary differential equation at finite distance.
*Bounds.* Bootstrap assumption (B): (3.1), (3.2) with ω^{1/2} in place of Cω, order m = J−4−2N, and ‖W−W_K‖_{m−3} ≤ 1. Follow [F] Section 4.
- *Top order.* [F] Lemma 3 is symmetric in u and v and uses no sign of u. By (i) the data in the past of (u,v) are ≤ Cω𝖣(u,v). So order J−2 is ≤ Cωe^{λ₂s}𝖣(u,v).
- *Descent.* [F] Lemma 4 with 𝖣(u,v) in the norm 𝖭_j^ρ. In step 1 and step 2 there, 𝖣 leaves the v-integral by (i); in steps 3 and 4 it leaves the u-integral by (i). The coefficient of 𝖭_j^ρ on the right side was C/(μκ)+C|u_f|^{−1−δ/2}/ρ; now it is C/(μκ)+Cω^{1/2}/ρ. It is small for μ large and then ω small. Gronwall's factor for δη is exp∫‖X′,∇⁰b′‖dv ≤ C over v ∈ ℝ. After N steps: order m+2 is ≤ Cωe^{κs/4}𝖣(u,v).
- *Sharp bounds.* Every source with the factor Ω² is ≤ Cωe^{−κs}e^{κs/4}𝖣 ≤ Cωe^{−κs/2}min(⟨u⟩^{−1−δ},⟨v⟩^{−1−δ}) by (ii). (For the terms with ∇δη one loses e^{κs/4} once more; e^{−κs/4} remains.) In the 𝓛′-equation of δ(χ̲,ω̲) the other terms are X′·δχ̲ with ∫‖X′‖dv ≤ C, and δX·χ̲_K with χ̲_K = O(e^{−κs}). Data: ω⟨C_R−u⟩^{−1−δ}. So ‖δ(χ̲,ω̲)‖_m ≤ Cω⟨u⟩^{−1−δ}. In the ∂_u-equation of δ(X,b,H): χ̲′·δX with ∫‖χ̲′‖du ≤ C, X_K·δχ̲, and Ω² terms. Data ω⟨v⟩^{−1−δ}. So ≤ Cω⟨v⟩^{−1−δ}. For X_K·δχ̲ use e^{−κs}⟨u⟩^{−1−δ} ≤ Ce^{−κs/2}⟨v⟩^{−1−δ}.
- *Rest.* ∂_uδI, ∂_uδϕ integrate to ≤ Cω∫⟨u⟩^{−1−δ}du. η, ϖ, 𝐚, 𝐚̲, 𝐛, 𝐫, 𝐛̲ as in [F] Section 4, step 4; each source contains Ω², X·χ̲, or a product with X (integrated in v) or χ̲ (integrated in u).
Cω ≤ ½ω^{1/2} closes (B). ∎ (arms)

**Step 3. Data for the corner.** On {u = 1, v ≥ 1} and {v = 1, u ≥ 1} put δ = W−W_ref. I claim, in C^{m−3}:
 δ = O(ω) in all components; δ(χ̲,ω̲) = O(ω⟨u⟩^{−1−δ}) on {v = 1}; δ(X,b,H) = O(ω⟨v⟩^{−1−δ}) on {u = 1}. (3.4)
On {u = 1}: ũ = 1, so W_ref = W_{b₁} except for the constant factor μ = 1+O(ω) in Ω², χ̲, ω̲. Use the right arm. On {v = 1}: use the left arm and compare Kerr(b₂) at (u,1) with W_ref:
- log Ω²: the linear terms are −κ₂(u+1) and −κ₁(ũ+1) = −κ₂(u−1)−2κ₁. The difference is 2(κ₁−κ₂)+(difference of bounded smooth functions of b) = O(ω), **for all u**. This is the reason for the factor κ₂/κ₁.
- ω̲: both tend to κ₂/2, with differences ≤ Cω⟨u⟩e^{−κu}. The same for χ̲.
- The other components are smooth functions of (e^{−κ_b s},θ,b) up to the end s = ∞, or e^{−κs} times a polynomial in s when differentiated in b. Their differences are O(ω).
- The angle is the same function on Σ₀; its two definitions differ for |v| ≤ 1 by a rotation of size O(ω).

**Step 4. Corner.** On {u,v ≥ 1} solve the characteristic problem. Bootstrap (B) as in step 2, with the reference W_ref and orders J_c = m−3, m′ = J_c−4−2N (J_c ≥ 4N+30 by the choice of J).
- *Top order.* [F] Lemma 3 on 𝒯 = [1,u]×[1,v]. The boundary terms are ∫w|V_P|²dv on {u = 1} and ∫w|V_Q|²du on {v = 1}, both ≤ Cω²(1+s) by (3.4). Its hypotheses on the background hold for W_ref with every number of derivatives. Result: order J_c−2 is ≤ Cωe^{λ₂s}.
- *Descent.* [F] Lemma 4 with 𝖣 ≡ 1. The initial values of the 𝓛-equations (η, χ̲, ω̲) are on {v = 1}, those of the ∂_u-equations (I, b, ϕ, X, H) on {u = 1}. After N steps: order m′+2 is ≤ Cωe^{κs/4}.
- *Sharp bounds.* ‖δ(χ̲,ω̲)‖(u,v) ≤ C(ω⟨u⟩^{−1−δ}+∫₁^vωe^{−κ(u+v′)/4}dv′) ≤ Cω⟨u⟩^{−1−δ}. ‖δ(X,b,H)‖(u,v) ≤ C(ω⟨v⟩^{−1−δ}+∫₁^uωe^{−κ(u′+v)/4}du′) ≤ Cω⟨v⟩^{−1−δ}. The products are treated as in step 2. The rest is as before.
- *Continuation.* On {1 ≤ u ≤ u₁, 1 ≤ v ≤ v₁} the bounds control all angular derivatives up to a finite order, and then all derivatives (linear equations at higher order, [DL] Section 14). [DL] Proposition 15.3 (from [L]) solves the characteristic problem on the full length of one cone and a short length of the other. Increase v₁ at fixed u₁: the set of v₁ is open and closed. Then let u₁ → ∞; the constants do not depend on u₁, v₁. ∎

*Check (script, spherical Einstein–Maxwell–scalar model of the corner, κ_a = 0.8, κ_b = 0.6, square of side 40).* |log Ω²+κ_av+κ_bu| changes by less than 0.10 between side 20 and side 40; |r_v| ≤ 0.6(e^{−κs}+⟨v⟩^{−2p}), |r_u| ≤ 1.1(e^{−κs}+⟨u⟩^{−2p}). This tests (2.1) with different rates, not the vacuum equations. Property (ii) of 𝖣 was tested on 20,000 random points: no violation.

**Symmetry.** The hypotheses are symmetric under the exchange of the ends, (u,v,b₁,b₂) ↦ (v,u,b₂,b₁). So Theorem 1 holds also in the gauge in which θ is transported along the other null direction.

---

## 4. Comparison estimate and lower bound up to the bifurcation sphere

> **Theorem 2 (PROVED HERE, given [F], [C] Sections 2.2–2.8).** *Let d satisfy (D_ω), ω ≤ ω₀, and (S′) of [C] at the right end, with 0 < |a₁| < M₁. Then [F] Theorem A, [F] Lemma 5, and [C] Theorem 1 hold in 𝒲×{u ≥ u_*}, for **all** u < ∞, with constants independent of n and u. In particular, for the data d_n[t] of [C] 2.5, n ≥ n₀, v ∈ 𝒲:*
> |X̂[t]−X̂[t′]|(u,v,θ) ≥ |t−t′|ε_n(c|q(θ)||F₀′(v)|−Cv_n^{−σ′}) *for all u ≥ u_*, also in the limit u → ∞.* (4.1)

*Proof.* I list every place where [F] or [C] uses u < u_f.
1. *[F] Theorem A.* It uses: (a) W[g] is bounded in C^{k+1}: Theorem 1. (b) f(u) = sup_{𝒲}(‖χ̲,χ̲′‖_{i+1}+‖∇⁰ω̲‖_i)+e^{−κ(u+v₁)} has a bounded integral: here f ≤ C(e^{−κs}+⟨u⟩^{−1−δ}), integrable on [−v₁+C_R,∞). (c) Lemma 3 with ϵ₁ ≤ C(v_n^{−1−δ}+ε^{1/2}): b is O(e^{−κs}+ω⟨v⟩^{−1−δ}) for all u. (d) The iteration of (5.3): the factors e^{−κx_i}, x_i = u_i+v₁, are integrable to ∞. The perturbed solution is continued in u without end, because its bounds are uniform. So (5.1) holds for all u.
2. *Lemma 5.* ∂_uδX̂ = −½tr χ̲′δX̂−½χ̲̂′δtr X+r. The integrating factor lies in [e^{−C},e^{C}] because ∫_ℝ‖χ̲′‖du ≤ C. |r| ≤ C|X||δχ̲|+CΩ²‖δ(I,ϕ,η)‖, and ∫_{u_R}^∞|r|du ≤ C(e^{−κR}+v_n^{−1−δ})ε, since |X| ≤ C(e^{−κs}+⟨v⟩^{−1−δ}) and ∫_ℝ‖δχ̲‖du ≤ Cε.
3. *[C] Theorem 1.* Steps (1) and (2) take place in C_R ≤ s ≤ R_n = O(log v_n), v ≈ v_n, so u ≈ −v_n: the region of [F]. Step (3) is Lemma 5. The comparison solution is Kerr(b₁).
∎

**Which additional estimate the lower bound needs at the corner: only ∫_ℝsup_v‖χ̲‖du < ∞, and X → 0 as v → ∞ uniformly in u.** Both are in Theorem 1. ω̲ has no limit zero in either horizon direction, and it does not enter ∂_uδX̂ (the weight Ω² of X removes it).

**Pulse near the corner.** No new pulse is needed. The pulse of [C] enters from the right end at advanced time v_n and crosses all u up to ∞ inside 𝒲. The bifurcation sphere is the limit v_n → ∞ together with u → ∞, and (4.1) is uniform there. For the horizon {u = ∞, v < ∞} use pulses from the left end and the mirrored gauge. *(Script: a pulse at v = 10, 20, 30, 38 keeps the ratio 2.185 to 2.196 between u = 40 and u = 0; no dependence on v_n beyond this.)*

> **Lemma 3 (geodesics; PROVED HERE).** *Let ξ be a future unit timelike geodesic that enters 𝓡. Put ξ̂³ = ξ³e^{−κ₂u₊}, ξ̂⁴ = ξ⁴e^{κ₂u₊}, u₊ = max(u,0). Then ξ̂³, ξ̂⁴ ∈ [c,C] up to the end, with c, C depending only on a compact set that contains the entry data.*

*Proof.* From [F] Lemma 7: d(log ξ⁴)/dt = −2ω̲ξ³+(ζ−η̲)(ξ̸)−½χ̲(ξ̸,ξ̸)/ξ⁴, with ξ³dt = du. So for u ≥ 0 the first term gives (κ₂−2ω̲)du for log ξ̂⁴, and by (3.1) |κ₂−2ω̲| ≤ C(e^{−κs}+⟨u⟩^{−1−δ}) is integrable. (On {v ≤ 1} the same holds with Kerr(b₂).) Next |ξ̸| ≤ ξ̂³+ξ̂⁴, ∫ξ̂³dt = ∫e^{−κ₂u₊}du ≤ C, ∫ξ̂⁴dt = ∫Ω²e^{κ₂u₊}dv ≤ C∫e^{−κ₁v}dv ≤ C by (2.1); for v ≤ 1 the remaining v-length is bounded in terms of the entry point. Finally |χ̲(ξ̸,ξ̸)|/ξ⁴dt ≤ C|χ̲|du and |χ(ξ̸,ξ̸)|/ξ³dt ≤ C|X|dv. Both are integrable. The same for ξ̂³. ∎

> **Lemma 4 (PROVED HERE).** *Each such geodesic ends in finite proper time, with u → ∞ or v → ∞.*

*Proof.* If u and v stay bounded, ξ stays in a compact part of 𝓡 with bounded components; this contradicts inextendibility. The proper time is bounded, since e^{−κ₂u₊} decreases at the rate ≥ c for u ≥ 0, and dv/dt = Ω^{−2}ξ⁴ ≥ ce^{κ₁v} for v ≥ 1. ∎

> **Lemma 5 (the bifurcation sphere is not seen by geodesics; PROVED HERE).** *The seeds whose geodesic has u → ∞ **and** v → ∞ form a set of measure zero.*

*Proof.* Let A be a compact set of such seeds, T the end time. Put x = e^{−κ₂u}, y = e^{−κ₁v}. By Lemma 3 and (2.1), |ẋ| = κ₂ξ̂³ ≤ C and |ẏ| = κ₁e^{−κ₁v−κ₂u}Ω^{−2}ξ̂⁴ ≤ C near the end. So at time T−h′, h ≤ h′ ≤ 2h, the point lies in B_h = {x,y ≤ Ch}. The volume of B_h is ≤ C∫Ω²du dv ≤ Ch². The velocities lie in a set of bounded invariant volume (Lemma 3). By invariance of the Liouville measure, the phase points {ξ_z(T−h′) : z ∈ A, h ≤ h′ ≤ 2h} have measure = c·h·μ(A). So chμ(A) ≤ Ch², and μ(A) = 0 as h → 0. ∎

(On u = +∞ alone, or v = +∞ alone, the same estimate gives only h ≤ Ch: no conclusion, as it must be.)

> **Corollary 6 (window property; PROVED HERE).** *Let S_R(d) = {seeds that enter 𝓡 with v → ∞, u_∞ < ∞}, S_L(d) = {u → ∞, v_∞ < ∞}. If d satisfies (D_ω) and (S′) at the right (left) end, then (P) of [Int] 4.1 holds at d for S_R(d) (for S_L(d)).*

*Proof.* [F] Lemma 8 and the proof of [F] Theorem C, as in [C] Corollary 2. The seeds are exhausted by the sets S_i with entry data in a compact set and u_∞ ≤ i, in place of u_∞ ≤ u_f−1/i. On S_i Lemma 3 gives the bounds of [F] Lemma 7, with constants C(i); i = i(n) → ∞ slowly. ν_n = e^{κ₁v_n}. ∎

---

## 5. The category argument

> **Lemma 7 (nothing else ends; PROVED HERE, given [H]).** *Near two-ended Kerr (ω small) each seed with finite lifetime enters 𝓡.*

*Proof.* A geodesic that reaches r ≤ r₊−c₀, c₀ fixed and small, at late time reaches Σ₀ (∇r is timelike there), and the region between the ends is compact. So let ξ stay in r ≥ r₊−c₀ of one end. Let e = dt_*/dτ. I show ∫dt_*/e = ∞.
1. *Kerr.* E, L, and the Carter constant 𝒦 ≥ 0 are conserved. Put G² = E²+L²+𝒦+1. In the regular principal null frame (n̂,l̂), ξ = An̂+Bl̂+ξ_⊥, one has |ξ_⊥| ≤ CG and A ≤ CG+Cc₀B; for r ≥ r₊+c₀ also B ≤ CG. For |r−r₊| ≤ c₀ the redshift gives dB/dτ ≤ −cB²+CB(A+|ξ_⊥|)+C|ξ_⊥|², c > 0, so B decreases if B ≥ C′G. So for r ≤ R: e(t) ≤ C(sup G+e(t₀)).
2. *Perturbation, r ≤ R.* dG²/dt_* ≤ C‖h‖_{C¹}e² with ∫‖h‖_{C¹}dt_* < ∞ by [H]. The equation for B changes by O(‖h‖_{C¹})e². By Gronwall's inequality e stays bounded while r ≤ R, by C(R)(1+e(t₀)).
3. *r ≥ R, R large.* e ≤ 2|E| if e ≥ Λ, and dE²/dt_* ≤ C|∂_tg|e². Along the path ∫|∂_tg|dt_* ≤ C+Cω log t_* (the term r^{−1}⟨U⟩^{−1} near null infinity is the largest). So e ≤ Ct_*^{Cω}. For e ≥ Λ the function r is convex along ξ, so ξ enters r ≤ R at most once from outside with e ≥ Λ and, if it leaves again with e ≥ Λ, does not return. If e < Λ when it leaves, then e ≤ 3Λ until it returns, with G ≤ C(R)Λ; so later returns do not accumulate growth.
Hence e ≤ Ct_*^{1/2} for ω small, and ∫dt_*/e = ∞. ∎

**Space.** 𝒟_w^{(2)}: smooth vacuum data on ℝ×S² with the topology of 𝒟_w ([C] 3.1), w = 3+ε₀, at both ends. 𝒱: data close to two-ended Kerr(b₀), 0 < |a₀| < M₀, in the norm of [H] (13.1), with weight slightly below w and d(J) derivatives, J fixed by Theorem 1 and by J_♯ of [C].

> **Theorem 3 (PROVED HERE, conditional on PREPRINT [H] as read in 2.3).** *The set of d ∈ 𝒱 whose maximal development has a future extension in class X (continuous metric, Christoffel symbols in L²_loc) is meagre in 𝒟_w^{(2)}. The same holds for past extensions, and for extensions in the Lipschitz and C² classes.*

*Proof.*
1. Let d ∈ 𝒱 have such an extension. By [Den] Section 2 (covering step: [C] 4.1, REVIEW_TWO_LINKS 1.11), J_d < ∞ on a set of seeds of positive measure. J contains the lifetime. So there are a rational seed ball O and K ∈ ℕ with μ(O∩{J_d ≤ K}) ≥ (7/8)μ(O). Let E(O,K) be the set of these d; E(O,K) ⊂ F(O,K) = {μ(O∩{J ≤ K}) ≥ (3/4)μ(O)}, which is closed ([Int] Proposition 1).
2. Suppose E(O,K) is dense in a nonempty open U ⊂ 𝒱. Then U ⊂ F(O,K). Take **any** d ∈ U. By Lemmas 7, 4, and 5, almost every seed in O∩{J_d ≤ K} is in S_R(d)∪S_L(d). So one of the two sets, say S_R(d)∩O, has measure ≥ (3/8)μ(O).
3. By Corollary 6 and [Int] 4.2, there are d_n[t] → d in 𝒟_w^{(2)} (with the gluing of [C] 3.4(a) at the right end; the left end is not changed), and for large n some t with J_{d_n[t]} > K on a set of measure > (3/8−o(1))μ(O) > ¼μ(O). Since d_n[t] ∈ U ⊂ F(O,K), this set has measure ≤ ¼μ(O). Contradiction.
4. So each E(O,K) is nowhere dense. Past: (h,k) ↦ (h,−k) maps a neighborhood of the two-ended Kerr data to such a neighborhood, with a₀ ↦ −a₀ (compose with the reflection of φ). ∎

> **Theorem 4 (the space 𝒟; PROVED HERE as an implication).** *Let 𝒱 be a nonempty open set of two-ended data in 𝒟 (weights r^{−1−j}, r^{−2−j}). Assume*
> **(Set₂)** *a **dense** subset 𝒴₀ ⊂ 𝒱 consists of data that satisfy: (S′) at both ends with limits b₁, b₂, 0 < |a_i| < M_i; (D_ω) on some Σ₀ with ω ≤ ω₀; and the conclusion of Lemma 7.*
> *Then the d ∈ 𝒱 with a future extension in class X form a meagre set.*

*Proof.* Steps 1 to 3 with d ∈ U∩𝒴₀ in step 2. In 𝒟 the correction tail of [C] Lemma 4 is allowed, so no gluing is used. ∎
No property of the data outside 𝒴₀ is used, and no uniform S(d) as in [C] Proposition 9: the seeds in {J_d ≤ K} are incomplete, so they are in S_R(d)∪S_L(d) automatically. (Set₂) for one datum in each open subset is the same as density.

---

## 6. What this changes in M8 and in the list for strong censorship

### 6.1 The part of M8 that is proved
1. *Near two-ended subextremal rotating Kerr, for each d with (Set₂)-type bounds, M8 (i) holds in full:* case (3b) of [TD2] 2.3 is empty, since every incomplete seed ends on S_R∪S_L up to measure zero. M8 (ii), M9, and the local lemmas M2 to M4 are not needed there, because no contact of type 1 or type 2 with positive measure exists. (At a contact set of positive measure a positive-measure set of seeds ends [Den 2.1], and these seeds are in S_R∪S_L.) M7 is not needed, because the limits are near b₀.
2. *For general settled data* the number u_f can be replaced by a number defined by the solution:
> **Proposition 8 (PROVED HERE).** *Let d satisfy (Set) at an end, 0 < |a| < M. Let U_*(d) be the supremum of the U for which the development contains {u < U, v ≥ v₀(U)} in the double null gauge and there, for one m ≥ m_♯(M,a):*
> ‖X,b,H‖_m ≤ C(e^{−κv}+v^{−1−δ}), sup_v‖χ̲,∇⁰ω̲‖_m ∈ L¹(du) on (−∞,U), W bounded in C^m, Ω² ≈ e^{−κv} for each u-interval [u_f,U′], U′ < U. (6.1)
> *Then (P) holds at d for all seeds that end on {v = ∞, u < U_*(d)}.*
 Proof: on u ≤ u_f use [F], [C]. For u_f ≤ u ≤ U′ the u-length is finite; Theorem 2, items 1 and 2, use only (6.1). ∎ By [F] Theorem 1, U_* ≥ u_f. Near two-ended Kerr U_* = ∞.

### 6.2 What M8 still assumes
> **M8′.** *(i) Let (U,O,K) be a bad triple of type 3. Suppose that M6 and M7 lead to subextremal holes, but for nonmeagre many d ∈ U at most 1% of O ends on the sets {v = ∞, u < U_*(d)} of the settled ends; or that the hypothesis of M6 fails. Then some d ∈ U has J_d > K on more than 1% of O.*
> *(ii) unchanged: type 2 contacts in case (2b): generators imprisoned in a compact set toward the past; ends enclosed by trapped spheres at arbitrarily small scales; pieces that do not issue from one end point; compact horizons of extensions that are not smooth or not Ricci-flat.*

Open cases by name:
1. **One-ended interiors.** v is bounded below by the center; there is no left end, so there is no second integrable direction. The first missing statement: which boundary the region u ≥ U_* has. No method.
2. **Two-ended data far from Kerr.** Both ends may settle, but the arms start at u_f, v_f ≪ −1, and the region between them is not controlled. The corner estimate (step 4) starts only from cones with bounds (3.4).
3. **Several black holes; noncompact null pieces whose past contains no late part of a settled horizon** (imprisoned complete generators).
4. Loss of (6.1) at U_* < ∞: a type 2, type 1, or trapped singular end on or before the horizon. This connects M8 with M2 to M4.

### 6.3 List of assumed lemmas for strong censorship, class X

| scope | assumed lemmas before | now |
|---|---|---|
| near two-ended Kerr, 𝒟_w at both ends | M8 (corner); [H] as preprint | **none**; input PREPRINT [H], with J-derivative smallness from its proof |
| near two-ended Kerr, 𝒟 | M6 and M8 (corner) | **only M6**, in the form (Set₂): settling with small constants for a dense set of data with r^{−1} tails |
| all data ([TD2] 2.3) | M2, M3, M4, M6, M7, M8, M9 | the same seven, with M8′ in place of M8 |

(Set₂) is weaker than M6 in one respect (dense set, no triple) and stronger in one (both ends, and smallness ω₀ on Σ₀). The first failing line in 𝒟 is unchanged: no theorem gives settling for a dense set of data with r^{−1} tails ([C] 3.3).

---

## 7. Three places where an error is most likely

**1. Different parameters at the two ends (Section 2.1, step 3).** A proof with one Kerr reference fails: log Ω−log Ω_{b₁} would grow like (κ₁−κ₂)u/2, ω̲−ω̲_{b₁} would tend to (κ₂−κ₁)/2 ≠ 0 and would not be integrable in u, and (B) could not hold.
- *Check.* On {v = 1} the linear terms cancel: −κ₂(u+1)+κ₂(u−1)+2κ₁ = 2(κ₁−κ₂). ω̲_ref = μκ₁/2+… = κ₂/2+…. An affine change of u keeps the metric form, ∂_uθ = 0, and the vacuum equations.
- *Which quantities keep a mismatch at the corner?* ϖ = L log Ω differs by O(κ₁−κ₂) on {v = 1}, all u. It has no decay requirement in (3.2), and it does not occur in the transport equations (T) that give (3.1). On the right horizon it tends to −κ₁/2, as W_ref does.
- *Model:* the script uses two different rates and finds (2.1).

**2. The weight for u > 0 (step 1).** |u|^{−1−δ} decreases for u > 0 and cannot be taken out of ∫du. A careless use gives a wrong bound of δX at large u.
- *Check.* With (3.3): for v > 0 and u from C_R−v to ∞, δX has sources Ω²·δI with δI built up from Σ₀. Near Σ₀, δI ≤ ω∫⟨u′⟩^{−1−δ} over a length s ≤ Cω s⟨s⟩^{1+δ}⟨v⟩^{−1−δ}, and Ω² = e^{−κs} removes the polynomial. For s ≥ v/2 the factor e^{−κs} alone is smaller than ⟨v⟩^{−1−δ}. So δX = O(ω⟨v⟩^{−1−δ}) also at u ≫ 0. Consistent with (3.1).
- δX need not tend to zero as u → ∞ at fixed v: at the left horizon X is regular and not zero. (3.1) allows this. For the mirrored quantity: χ̲ at v → ∞.

**3. Smallness in many derivatives, and the claim that nothing else ends (2.3, Lemma 7).**
- [F] and [C] use large constants D₀ and late times. Here the corner bootstrap starts at u = v = 1 and needs ω ≤ ω₀ in about 6N+37 derivatives, N = ⌈λ₂/κ⌉+1. If only low-order smallness and high-order boundedness were known, Theorem 3 would hold for the subset of data with the bounds, without a proof that this subset is not meagre. **This is the weakest link.** It rests on my reading of the Nash–Moser step of [H], or on [S] after a change of gauge (OUTLINE).
- Lemma 7 is needed: without it a positive-measure set of incomplete geodesics could stay outside, and Theorem 3 would again need the words "that enter the hole". The danger is growth of e along nearly null geodesics near the horizon, near trapped orbits, or near null infinity. Near the horizon the sign of the redshift is used. At trapped orbits E, L, 𝒦 bound e on Kerr, without any use of stability of the orbit. Near null infinity |∂_tg| ~ ω/r is not integrable; it gives t^{Cω}, which is harmless only for small ω.
- Lemma 5 does not use a chart at the bifurcation sphere, only (2.1) and Lemma 3.

**Controls.**

| case | result |
|---|---|
| exact two-ended Kerr | (D_0) holds, W = W_*; the datum is extendible and lies in the meagre set |
| b₁ = b₂ | W_ref = Kerr, the corner step is not needed (step 2 covers all u, v once existence is known) |
| \|a\| → M | κ → 0, N → ∞, ω₀ → 0: no uniformity |
| a₀ = 0 | no Cauchy horizon; excluded |
| C⁰ extensions | Theorem 1 shows that W−W_* is small in C⁰, consistent with Theorem III of [DL]. No conflict: only Ω^{−2}X̂ is large |
| one-ended data | v ≥ −C at the center; Theorem 1 has no analog |

## 8. Proposed changes to other files (not made)
1. ESTABLISHED 6.3: add "Near two-ended Kerr the restriction u < u_f is removed, and every class-X extension is covered (BIFURCATION.md, one author, not reviewed; conditional on Hintz's preprint including high-order smallness)". The rule of that file asks for a second source first.
2. [TD2] M8: replace u_f by U_*(d) and the text by M8′; 7.2 row M8: the first theorem is done, subject to review.
3. [C] 4.3, table, row 1: "missing: a neighborhood of the bifurcation sphere" is supplied by Theorem 1.

## 9. Not checked
[F] Lemmas 1 to 4 and [C] Section 2 were used as reviewed. Of [H] I read the statement and the proof of Theorem 13.1 and the tame estimate of one corollary, not the theorems behind them. Of [S]: the statement of the main theorem only. Gauge change from [H] to Σ₀ at finite v is standard Cauchy stability and was not written. The model computation is spherical and not vacuum.

**Plain meaning.** The inner horizon of a rotating black hole with two outside regions has two parts that meet in a sphere. Earlier results covered only the far piece of one part. The estimates now hold on both parts up to the common sphere, also when the two sides settle to slightly different black holes. So near such a black hole, no typical disturbance permits a continuation with finite connection energy, for data that fall off fast.
**Implication:** near two-ended Kerr, strong censorship in class X depends on settling only. **Verdict: good for the near-Kerr item; neutral for the general conjecture**, because collapse with one end stays open.
