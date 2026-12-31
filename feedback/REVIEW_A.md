# Referee report A: Theorem A, Lemma B, and the cone average γ̄ (2026-12-28)

Object: FEEDBACK.md, Sections 1.2, 2.5, 2.7, 4.3, 5.1–5.6, 5.8, 6.9.
Notation as there. γ(t) = ∫₀ᵗ μ/(1−μ) dt′ on the past cone, F = t − γ, κ = 1/(1−μ), κ₀ = κ on the cone, Θ = e^sθ, ψ = e^{−γ}(Θ − θ₀), L(s) = 1 + log(1/s), x = value of s at t = 0 on an ingoing ray.
Labels: [RV] read at the source; [D] derived in this report, no second reader; [N] numerical.

## 1. Verdicts

| Claim | Verdict | Severity |
|---|---|---|
| Theorem A | CORRECT under H1–H3. It is an extension of known arguments, not a new mechanism. | Novelty is smaller than FEEDBACK says (Section 5) |
| Hypotheses of Theorem A | Two are stronger than necessary. Corrected statement in 2.4. | Minor |
| Lemma B | CORRECT. One hypothesis is redundant, and H3 can be weakened. Corrected statement in 3.2. | Minor |
| γ̄ = 0.388 ± 0.005 | CORRECT. The value from published data is 0.38614. | Replace the value |
| Conflict with gr-qc/0304070 | RESOLVED. The remark in that paper is wrong. Its own Table contradicts it. | Closes FEEDBACK 6.9 |
| FEEDBACK 2.5, 5.8.2, 7.6 (status of H1 and of infinite γ) | OUT OF DATE. arXiv:2612.33501 changes both. | Medium |

## 2. Theorem A

### 2.1 The criterion of Christodoulou [RV]

2.1.1 Annals 149, Theorem*, quoted there from his 1991 paper: with δ₀ = r₂/r₁ − 1 and η₀ = 2(m₂ − m₁)/r₂, there are constants c₀ ≤ 1/e and c₁ ≥ 1 such that, if δ₀ ≤ c₀ and

  η₀ > c₁ δ₀ log(1/δ₀),

"then S₂ intersects an apparent horizon before S₁ reduces to a point on Γ". No numerical values of c₀ and c₁ are given.
2.1.2 He applies it with the past cone of O in the role of the inner hypersurface, and η = μ − μ₀e^{−s}. The contrapositive is his (2.12): η ≤ c₁ s log(1/s), for all rays that start at s₀ ≤ ε, if none of them meets an apparent horizon. (δ₀ = e^s − 1 is replaced by s; this only changes the constants.)
2.1.3 FEEDBACK uses exactly this contrapositive. At the end it needs only η̂ < 1. So the perturbed data satisfy the criterion: at fixed s_*, η̂ grows without bound while c₁s_* log(1/s_*) is fixed.

### 2.2 Step by step

| Step | Verdict | Derivation |
|---|---|---|
| Cone equations (1.20) | CORRECT | dκ₀/dt = κ₀(κ₀−1−ζ₀²), dθ₀/dt = (κ₀−1)θ₀ + ζ₀ [RV]. |
| 5.2.1, ψ equation | CORRECT | From (1.18d) and (1.24a), dΘ/dt = [1 + E(κ−2)]Θ + ζ₀ + ξ, and 1 + E(κ−2) = ω + κ₀ − 1. Subtract the θ₀ equation. Result: dψ/dt = e^{−γ}(ωΘ + ξ), ξ = −∫EΘ ds. |
| 5.2.1, J | CORRECT | ∂β/∂s = 2 − κ₀ − ω, so J = exp(F − τ). This is (3.12c). |
| 5.2.1, negation of the claim | CORRECT | The bound on η̂ holds only for rays with x ≤ ε. This is enough, because x = s_*e^{−F(t)}(1+o(1)) → 0. State it. |
| 5.2.2, κ̂ ≤ 2K | CORRECT | 1 − μ̂ = 1 − μ₀e^{−s} − η̂ ≥ 1/K − c₁sL. μ₀ is unchanged, because the perturbation is zero for s < 0. |
| 5.2.2, ω = O(sL) | CORRECT | κ − κ₀ = κκ₀(η − μ₀(1−e^{−s})) and E − 1 = O(s). |
| 5.2.2, s(t′) ≤ C e^{−(1−γ̄)(t−t′)}s(t) | CORRECT | d log s/dt = 2 − κ₀ + O(sL). The bootstrap runs backward from s(t) = s_* and closes for small s_*. This step uses γ̄ < 1. |
| 5.2.3, Δκ | CORRECT | Split Θ̂²κ̂⁻¹Ĵ − Θ²κ⁻¹J into three terms. (i) \|ΔΘ\|(\|Θ\|+\|Θ̂\|): Cauchy–Schwarz with ∫Θ̂²Ĵ ≤ CsL gives NsL^{1/2}. (ii) Θ̂²Δ(κ⁻¹): at most CsL sup\|Δκ\|, absorbed. (iii) ΔJ with the background Θ only: M²sP. |
| 5.2.3, Δω and Δξ | CORRECT | Δ log E = ∫Δ((κ−2)J)dx′ = O(s sup\|Δκ\| + sP). |
| 5.2.4, P | CORRECT | s(t′)e^{γ(t′)} = x e^{t′}(1+o(1)). So the time integral is a geometric sum for every γ. |
| 5.2.5, B ≤ 2\|λ\|x^α | CORRECT | d(Δψ)/dt = ω̂Δψ + e^{−γ}(ΔωΘ + Δξ). The background ΔΘ = e^γΔψ holds because θ₀(0) does not change (α > 0). |
| 5.2.6, exponent | CORRECT | Z ≥ c s_*^α e^{γ − αF} = c′ e^{(γ̄ − α(1−γ̄))t}. It is unbounded exactly when α < γ̄/(1−γ̄). |
| 5.2.7 | CORRECT | The rays x′ in [x/2, x] cover a fixed fraction of [0, s_*], so η̂ ≥ c s_*(Z−M)²/K. |

2.2.1 Both signs of λ: CORRECT. The last step uses |Θ̂| ≥ Z − M, and Z depends only on |λ|.
2.2.2 Placement outside the past cone: CORRECT and necessary for this proof. It keeps μ₀, γ, ζ₀, and θ₀ unchanged.
2.2.3 "Each line meets the set in one point; codimension at least one": CORRECT, in the sense of one fixed direction s₊^αχ. The direction depends on α, and the set must have γ̄/(1−γ̄) > α. Christodoulou's planes have two dimensions and need no lower bound on γ.
2.2.4 FEEDBACK 5.3: CORRECT. With h ~ s^α, g = s^{γ̄/(4+20γ̄)} for γ = γ̄t.

### 2.3 Role of the hypotheses

2.3.1 H1 bounds κ on and near the cone. For a first singular point it is not an extra assumption. arXiv:2612.33501, Proposition "gap" and its corollary, prove 1 − μ ≥ g_* with a universal g_* > 0 near every such point, up to and including the past cone. I read that proof for zero charge and found no error.
2.3.2 H2 bounds θ just outside the cone. It is used only as M in terms (i) and (iii) and in ΔωΘ.
2.3.3 H3 is used in two places: the backward decay of s(t′), and Z → ∞. γ̄ = 1 is not covered.

### 2.4 Corrected statements [D]

2.4.1 **Theorem A, without exact linear growth.** Assume H1, H2, and F(t) − F(t′) ≥ a(t − t′) − C for some a > 0 and all t ≥ t′ ≥ 0. If limsup (γ(t) − αF(t)) = ∞, the conclusion of Theorem A holds for x₊^α and every λ ≠ 0. The proof in FEEDBACK applies without other changes. This removes the restriction in FEEDBACK 6.6 in part.

2.4.2 **Theorem A for α < 1, without H2.** Assume H1, H3, |θ₀(t)| ≤ M on the cone, and α < min(1, γ̄/(1−γ̄)). If the background satisfies ψ(0,x) = o(x^α), then adding λx₊^α traps for every λ ≠ 0.
Proof. Work with the perturbed solution alone. |ξ| ≤ Cs(M + e^γB), so |dψ/dt| ≤ C sL B + C sL M e^{−γ}, B = sup|ψ|. The first term integrates to Cs_*L B. The second integrates to at most CMx∫₀ᵗe^{t′−2γ(t′)}L dt′ ≤ C x (1+t)² e^{(1−2γ̄)₊t}. Divided by x^α at fixed s_*, this has exponent −γ̄ + α(1−γ̄) if γ̄ < 1/2, and −(1−α)(1−γ̄) if γ̄ ≥ 1/2. Both are negative. So |ψ(t,x′)| ≥ c|λ|x^α on [x/2, x], and 5.2.6–5.2.7 finish. ∎
H2 implies ψ(0,x) = O(x^{γ̄/(1−γ̄)}) up to a logarithmic loss and a term O(x log(1/x)), so 2.4.2 contains Theorem A for α < 1. For the threshold solution α < 0.629, so 2.4.2 applies and H2 is not needed. For α ≥ 1 the comparison with the background, and H2, are necessary in this proof.

### 2.5 Restatement, extension, or wrong?

An extension. The ψ equation, the formula for J, the trapped-sphere criterion, and the argument by contradiction are Christodoulou's. The new part relative to him is the use of linear growth of γ to obtain the sharp exponent. Relative to Li (arXiv:2508.07655) the extension is smaller; see 5.1.

## 3. Lemma B

3.1 The proof in FEEDBACK is CORRECT. For σ = −s > 0, dσ/dt = exp(∫₀^σ(2−κ)dσ′) − 1, so the linear rate is 2 − κ₀ = 1 − μ/(1−μ). If γ̄ > 1, rays near the cone stay near it for all t.

3.2 **Corrected Lemma B [D].** Assume H1, and that every ingoing ray inside the cone reaches a regular center before O. Then ∫₀^∞ e^{F}(1+|F|)dt = ∞. In particular liminf γ(t)/t ≤ 1, and γ̄ ≤ 1 under H3. The hypothesis |κ − κ₀| ≤ C|s|^δ is redundant.
Proof. Apply Theorem* to the annulus between the ray at s = −σ and the past cone of O. The inner ray reaches the center. The past cone meets no apparent horizon. So μ₀ − μ(−σ)e^{−σ} ≤ CσL(σ) for all t and σ ≤ c₀. Hence κ(−σ) ≥ κ₀ − CK²σL(σ), which is the only direction needed. Then d log σ/dt ≤ 2 − κ₀ + CσL(σ). If the integral is finite, F is bounded above (F′ ≥ 2 − K and F′ ≤ 1), and the bootstrap σ ≤ 2σ₀e^F closes for small σ₀, because ∫σL dt ≤ Cσ₀L(σ₀). So σ stays small for all t and the ray never reaches the center. ∎
With 2.3.1, this holds for every first singular point of the center.

3.3 Attempts at a counterexample.
- 3.3.1 A thin layer of mass just inside the cone could keep κ small inside while κ₀ is large. Theorem* forbids it (3.2).
- 3.3.2 A cone with μ/(1−μ) > 1 is easy to prescribe: take constant ζ² > 1. The lemma says that no regular interior fits it. The k-family agrees.
- 3.3.3 k-family [N]: μ/(1−μ) = k² on the cone. I integrated the background system from the regular center (cone_table.py). The orbit reaches the cone for the tested k² = 0.1, 0.3, 1/3, 0.45, 0.576, 0.7, and 0.9. It does not reach it for k² = 1.1 and 1.5. So within this family the bound 1 is approached and not exceeded. The values k² > 1/3 are not naked singularities of Christodoulou's type, but they are valid tests of Lemma B.
- 3.3.4 The smooth self-similar solution, k² = 0.576132: γ̄ = 0.576 < 1. Consistent. Here γ̄ > 1/2, so Theorem A gives exponents up to 1.359. If H1–H3 hold for it (H2 follows from smoothness across the cone), exterior perturbations with θ in C¹ trap. This is a smooth example with γ̄ > 1/2 that FEEDBACK 5.5 does not mention.
- 3.3.5 2+1 dimensions (arXiv:2605.19143) [RV, D]: r = |u|/2, ∂_v r = e^{−b}/2, and b ≥ 2 log(u₀/u). The rate of b per e-fold is 2|Λ|r²/(1−μ), with 1−μ the corresponding factor. The mass gap gives 1−μ ≤ |Λ|r² on the cone, so 1−μ → 0 there. H1 fails, and Lemma B does not apply. No contradiction. The rate is not unbounded for the known examples: the paper quotes b = (3 − 1/(2q)) log(u₀/u) + o(1).

## 4. The conflict with gr-qc/0304070

4.1 Definitions [RV]. Ric = 8πG dφ dφ, ∇_u r = −r, U = √(2πG) ∇_uφ. In units Ric = 2dφdφ this gives ζ² = 2U². Also a² = κ. Their periodic identity on a cone is ⟨a₀²⟩ = 1 + 2⟨U₀²⟩. So γ̄ = 2⟨U₀²⟩ exactly, and ε = γ̄/(1−γ̄). The definitions do not differ.

4.2 The remark [RV]: "ǫ<0 there (because the null data U₀ on the past lightcone are large, \overline{U₀²} > 1/2)". It is a side remark. The paper gives no number for it.

4.3 Their own Table of Fourier modes of U(x_p) contradicts it. By Parseval, with the modes 0.2962634507 + 0.0905094329i, −0.00901909 − 0.02200157i, and the next ones:
- ⟨U₀²⟩ = 0.19307, so **γ̄ = 0.38614**, and ε = **+0.62905** on the past cone.
- max U₀² = 0.334. So U₀² is below 1/2 at every point, not only on average.
- I solved their equation for a₀ with this U₀: μ ranges from 0.2089 to 0.3323, and ⟨μ/(1−μ)⟩ = 0.386145.

4.4 Control of the normalization. The same formula with their Table for the Cauchy horizon gives ε = 1.471043·10⁻⁶. They publish 1.4710439·10⁻⁶.

4.5 The remark also contradicts the structure of the solution. ε < 0 means that ingoing rays near the past cone approach it in the rescaled coordinate. Then they would not reach the regular center (Lemma B).

4.6 Decision. The remark is wrong. Lemma B and the measurement are right. The error does not affect the results of that paper: the coefficient of the singular term vanishes by analyticity for either sign of ε. I found no erratum, and I do not know the cause of the error.

4.7 Rerun of the measurement [N], w = 0.35, start factor 0.7:

| N | ⟨μ/(1−μ)⟩ in three windows | ⟨ζ²⟩ | exponent |
|---|---|---|---|
| 128 | 0.3867, 0.3878, 0.3914 | 0.3877, 0.3894, 0.3919 | 0.3752 |
| 160 | 0.3870, 0.3880, 0.3915 | 0.3875, 0.3898, 0.3924 | 0.3752 |
| 200 (FEEDBACK) | 0.387, 0.388, 0.392 | 0.388, 0.389, 0.392 | 0.3750 |

The result does not depend on N. The drift is upward and comes from the start of the tracing, not from the resolution. The other start factors give 0.29 to 0.38, as FEEDBACK 6.8 discloses. The selection of one start was a weak point. The Table removes it.

4.8 Changes to FEEDBACK: γ̄ = 0.38614, 1 − γ̄ = 0.61386 (measured ray separation 0.604 to 0.612), exponent limit 0.629, 2γ̄ = 0.7723, ratio 2.667/0.7723 = 3.45. No conclusion changes.

## 5. Novelty

5.1 **Li, arXiv:2508.07655 [RV], already has a statement for general cones.** Its Theorems "fots" and "fots2" do not assume self-similarity. They assume Ω₀² ≤ |u|^p on the incoming cone, |ψ_Li| ≤ 1 (this is |ζ| ≤ 1), |θ₀| ≤ K, and a datum t·v^{p/(1−p)}, and they give a trapped sphere. Under H1 and H3, Ω₀² is comparable to |u|^{γ̄}. So Theorem A for γ̄-type cones follows from Li up to constants, in his range p < 1/3. A footnote says that his estimates extend to p < 1/2, without proof. The remark after his proof covers every t ≠ 0, so both signs.
- 5.1.1 The threshold solution has max|ζ| = 0.817 and γ̄ = 0.386. So Li's theorem gives α < 1/2 for it directly, and α < 0.629 if the footnote is correct.
- 5.1.2 What Theorem A adds: 1/2 ≤ γ̄ < 1 in full, p between 1/3 and 1/2 with a proof, no bound |ζ| ≤ 1, any background profile, and the formulation with γ̄. FEEDBACK 2.3 cites only Li's Theorem 1.2 and must also cite these.

5.2 I found no paper that states γ̄/(1−γ̄) as the threshold for non-self-similar singular points. The exponent is known as ε in gr-qc/0304070, for light cones of echoing solutions, not as an instability threshold.

5.3 Other papers.
- 5.3.1 [arXiv:2610.20469](https://arxiv.org/abs/2610.20469) (An–Chen–He): extension principle with bounded blueshift on the whole triangle. No regularity threshold.
- 5.3.2 [arXiv:2612.33501](https://arxiv.org/abs/2612.33501) (An–Chen–He, 20 Dec 2026): Theorem 1.1 needs a finite blueshift on the past cone only. So γ is unbounded at every first singular point, with data that are absolutely continuous. FEEDBACK 2.5 and 5.8.2 must be updated. No regularity threshold.
- 5.3.3 [arXiv:2605.19143](https://arxiv.org/abs/2605.19143) (Cicortas): C^k instability in 2+1 for every k. No finite threshold, because the blueshift is stronger there.
- 5.3.4 [arXiv:2605.16235](https://arxiv.org/abs/2605.16235) (Zheng): stability at and above C^{1,k²/(1−k²)} for small k. Its introduction describes the threshold for the k-family only.
- 5.3.5 [arXiv:2609.15107](https://arxiv.org/abs/2609.15107) (interior gravitational perturbations): k-family only.
- 5.3.6 [arXiv:2402.16250](https://arxiv.org/abs/2402.16250) (An–Tan): I read the abstract only and searched the text for "threshold". No regularity threshold found.

5.4 Searches: arXiv API, 11 queries; web, 2; Zenodo, 5 (one failed to parse); hexagonmath.org API, 4 (naked: 1 hit, Christodoulou: 3, blueshift: 1, scalar field: 28; no title on this question). The search is short and does not prove novelty.

5.5 Assessment. Theorem A is a modest extension of Li's Theorem "fots2" and is not a headline by itself. Lemma B in the form 3.2, and the correction 4.3, are not in the sources that I read. Both are short.

## 6. Small corrections to FEEDBACK

- 6.1 Section 2.4: "In 3+1 this needs γ̄ ≥ 1, which Lemma B excludes". Lemma B excludes γ̄ > 1, not γ̄ = 1.
- 6.2 Section 5.5: "smoother exterior perturbations decay in the linear analysis on the cone" is CORRECT as a linear statement. No nonlinear stability is proved.
- 6.3 Section 5.6: the source term for j ≥ 1 is absent only if γ̄ < 1/2. For the smooth solution at k² = 0.576, 2γ̄ − 1 = 0.152 > 0, and the first transversal derivative does have a growing mode on the cone.
- 6.4 Section 7.6: H1 is no longer open for first singular points (2.3.1). H3 is open.

## 7. Not checked

- 7.1 The proof of Theorem* (Christodoulou 1991). I used the statement in the Annals paper.
- 7.2 The full proof of arXiv:2612.33501. I read only the gap proposition.
- 7.3 The full proofs in Li's paper. I read the statements and the proof of "fots", not every step of his main a priori estimate.
- 7.4 An–Zhang, and Liu–Li (CMP 2018).
- 7.5 H2 for the threshold solution. By 2.4.2 it is not needed; periodicity of θ₀ is enough, given that ψ(0,x) = o(x^α), which holds for a background with θ in C¹ across the cone.
- 7.6 FEEDBACK Section 3 (k-family growing mode), 4.4 to 4.7, and Conjecture S. They are outside this task.
- 7.7 2.4 and 3.2 have one author and no second reader.

## 8. Files

review_a/cone_table.py and cone_table.log (published Table, k-family orbits); crit128.log, crit160.log, an*.log, cone*.log (reruns).
