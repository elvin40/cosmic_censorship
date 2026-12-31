# Late slab near a Kerr interior: complete proofs of (H), of Theorem A, and of the lower bound

30 December 2026. One author (AI), no second reader. Script: `slab/check_full.py`, `slab/check_full.log`.

Evidence levels: **PROVED** (argument here, not refereed); **THEOREM (id, number)** (published); **PREPRINT (id, number)**; **ANNOUNCED** (cited as in preparation); **CONDITIONAL**; **OUTLINE**; **OPEN**.
[DL] = Dafermos–Luk, arXiv:1710.01722 (numbers from the arXiv source). [L] = Luk, arXiv:1107.0898. [LS] = Luk–Sbierski, arXiv:2604.04877. [G] = Gurriaran, arXiv:2603.17911. [Slab] = SLAB.md. [Int] = KERR_INTERIOR.md.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **(H) from a hypersurface inside the hole** (Theorem 1). Data on Σ₀ that approach Kerr at rate v^{−1−δ}, any δ > 0, with J derivatives, give bounds with m(J) angular derivatives up to the Cauchy horizon, for u < u_f(J). | PROVED, given existence from THEOREM ([DL], 4.24) |
| 0.2 | **(H) from the event horizon** (Proposition 2). A horizon that settles at rate v^{−1−δ} with derivatives gives the data of 0.1. | PROVED, with standard local existence and Cauchy stability as input |
| 0.3 | **Theorem A.** Two solutions that differ by ε in one window differ by ≤ Cε up to the Cauchy horizon. C does not depend on the window. No lower bound on ε is needed. | PROVED. No OUTLINE step |
| 0.4 | **Lower bound for a pulse on an outgoing null cone inside the hole** (Theorem B). The normalized shear differs by ≥ cε at every point of the window where the pulse is not zero, up to the Cauchy horizon. | PROVED. No transmission coefficient is needed |
| 0.5 | **Lower bound for a pulse in Cauchy data on Σ₀** (Theorem B′). Same conclusion for pulses with high, fixed frequency. | PROVED for data of the stated form; existence of the data is (C) |
| 0.6 | (P), items 2–4, for interior data (Theorem C) | PROVED for the pulses of 0.4. Item 1 (one fixed space of Cauchy data) is CONDITIONAL on (C) |

**Verdict on the two outlines of [Slab].** The conclusions are correct. Two proofs are replaced.
- [Slab] Lemma 1, steps 3–4 (wave gauge, then return to the double null gauge) is not needed and is not used. In a suitable frame the *undifferentiated* Einstein equations in double null gauge contain no derivative of a metric or connection difference (Section 1). So both solutions stay in their own double null gauge, and are identified by equal coordinates.
- [Slab] Lemma 2 (gain v_n^{−σ}, finite induction, ε ≥ v_n^{−m₀}) is replaced by a stronger argument: top-order energies grow at most like e^{λs} with **λ independent of the number of derivatives**, and each loss of two derivatives gains e^{−κs}. After N > λ/κ steps the growth is removed. The restriction on ε disappears.

**Implication:** the comparison estimate and the lower bound inside the black hole are no longer conditional on an unwritten step. **Verdict: good for the interior item.** The remaining inputs are (C) and (E).

---

## 1. Gauge, identification, and the weighted system

### 1.1 Coordinates
The metric has the form [DL] (2.1): g = −2Ω²(du⊗dv+dv⊗du)+γ_AB(dθ^A−b^Adv)⊗(dθ^B−b^Bdv), with v for their u-bar. Frame [DL] (2.6): e₃ = ∂_u, e₄ = Ω^{−2}L, L = ∂_v+b^A∂_A. So ω = 0, ω̲ = −∂_u log Ω, ζ = η, ∇log Ω = ½(η+η̲) ([DL], (2.27)), and ([DL], Proposition 2.4)
 ∂_uγ = 2χ̲, ∂_ub = 2Ω²(η−η̲)^♯, 𝓛_Lγ = 2Ω²χ. (1.1)
Put **s = u+v**, **κ = (r₊−r₋)/(r₋²+a²)**, Σ₀ = {s = C_R}, 𝓡 = {s ≥ C_R, u < u_f}×S². On Kerr Ω_K² ≈ e^{−κs} in 𝓡 ([DL], Proposition A.15).
*Co-rotating angle.* Replace φ_* by φ_*−b_∞v, b_∞ = 4Mar₋/(r₋²+a²)² ([DL], A.5.2). The form of the metric and the condition ∂_uθ^A = 0 do not change; b changes by the constant rotation. Then b_K and all its angular derivatives are O(e^{−κs}) ([DL], (A.47)). All Kerr quantities depend on (s,θ) only.

On Σ₀ the functions u = −v+C_R, v, θ^A are prescribed ([DL], (4.5)). They determine the double null gauge. All data on Σ₀ in this gauge are explicit in (ĝ,k̂) ([DL], Propositions 4.9 and 4.11).

**Identification.** Two solutions g, g′, each in its own gauge with the same values of (u,v,θ) on Σ₀, are identified by equal (u,v,θ). If their data agree for v ≤ v₁, then g = g′ in {v ≤ v₁}, because the past of (u,v,θ) in 𝓡 lies in {u′ ≤ u, v′ ≤ v}.

### 1.2 A frame without derivative loss
Let γ₀ be the round metric on S², ∇⁰ its connection, 𝖩 its rotation by π/2. For each (u,v) define a bundle isometry I(u,v): (TS²,γ₀) → (TS²,γ) by
 I = (γ^{−1}γ₀)^{1/2} on Σ₀, ∇₃I = 0, that is ∂_uI = −I∘χ̲ (χ̲ pulled back by I). (1.2)
Check: with A = (γ^{−1}γ₀)^{1/2}, which is γ₀-selfadjoint, γ(AX,AY) = γ₀(A^{−2}AX,AY) = γ₀(X,Y). ∇₃γ = 0 preserves the isometry.

Every S-tangent tensor is pulled back by I to a tensor on the **fixed** Riemannian bundle (TS²,γ₀). Traces, trace-free parts, and duals become fixed algebraic operations. The connection becomes
 ∇₃ → ∂_u, ∇_{IY} → ∇⁰_{IY}+g(Y)𝖩, Ω²∇₄ → 𝓛 := ∂_v+∇⁰_b+H𝖩, (1.3)
with a 1-form g and a function H, because a metric connection on an oriented plane bundle differs from another one by a multiple of 𝖩. g is an algebraic function of I and ∇⁰I (Levi-Civita connection of γ).

**Lemma 1 (curvature of the frame; PROVED).** *Let ĝ = g∘I^{−1} and Ĥ = H−ĝ(b). Then ∂_uĝ = c₁*β̲+c₂·χ̲·η and ∂_uH = Ω²(c₃σ+c₄η∧η̲)+2Ω²ĝ((η−η̲)^♯), with universal constants (c₂· denotes universal contractions with 𝖩). No derivative of a connection coefficient occurs.*
*Proof.* In the trivialization ∇₃ = ∂_u, so the curvature F of the connection of TS satisfies F(∂_u,∂_A) = ∂_uĝ_A𝖩 and F(∂_u,∂_v) = ∂_uĤ𝖩. By the Ricci equation for the splitting TM = TS⊕span(e₃,e₄), F(Y,Z) equals the TS-part of the curvature R(Y,Z) plus products of the off-diagonal connection coefficients: for V ∈ TS, the span(e₃,e₄)-part of D₃V is η(V)e₃, of D₄V it is η̲(V)e₄, of D_AV it is ½χ_A(V)e₃+½χ̲_A(V)e₄; and the TS-parts of D₃e₄, D₄e₃, D_Ae₃, D_Ae₄ are 2η, 2η̲, χ̲_A, χ_A, while D₃e₃ and D₄e₄ have none. So F(e₃,∂_A) contains the curvature component β̲ and χ̲·η, and F(e₃,e₄) contains σ and η∧η̲. Use F(∂_u,∂_v) = Ω²F(e₃,e₄)−b^AF(∂_u,∂_A) and ∂_u(ĝ(b)) = (∂_uĝ)(b)+ĝ(∂_ub), with (1.1). ∎

### 1.3 The weighted unknowns
Put X = Ω²χ, ϕ = log Ω, ϖ = Lϕ. The unknowns are

| class | quantities |
|---|---|
| **P** (have a ∂_u-equation) | I, b, ϕ, χ̲, Ωη̲, Ωg, H, ϖ; 𝐚 = Ω⁴α, 𝐛 = Ω³β, 𝐫 = Ω²(ρ,σ), 𝐛̲ = Ωβ̲ |
| **Q** (have an 𝓛-equation) | X, Ωη, ω̲; 𝐛, 𝐫, 𝐛̲, 𝐚̲ = α̲ |

W denotes the collection of all of them (ϕ occurs only through Ω and ∇ϕ).

**Lemma 2 (structure; PROVED; bookkeeping of weights by script).** *The vacuum equations imply*
 ∂_uI = −Iχ̲, ∂_ub = 2ΩI(Ωη−Ωη̲)^♯, ∂_uϕ = −ω̲, ∂_u(other P) = 𝓑(W,W)+ℓ(W)+Ω𝒟W_Q, 𝓛(Q) = 𝓑(W,W)+ℓ(W)+Ω𝒟W_P. (S)
*𝓑 is bilinear and ℓ linear, with universal constant coefficients. Ω𝒟 is a first-order angular operator Ω(∇⁰_{I·}+g𝖩). It occurs only in the equations for the curvature components 𝐚,𝐛,𝐫,𝐛̲,𝐚̲ and acts only on curvature components.*

*Proof.* From [DL] (3.2), (3.3), (3.4), with ∂_uϕ = −ω̲, 𝓛ϕ = ϖ:
- 𝓛X̂ = 2ϖX̂−tr X X̂−𝐚, 𝓛tr X = 2ϖ tr X−½(tr X)²−|X̂|²; ∂_uχ̲̂ = −tr χ̲ χ̲̂−2ω̲χ̲̂−𝐚̲, ∂_utr χ̲ = −½(tr χ̲)²−2ω̲tr χ̲−|χ̲̂|².
- 𝓛(Ωη) = ϖΩη−X·(Ωη−Ωη̲)−𝐛; ∂_u(Ωη̲) = −ω̲Ωη̲−χ̲·(Ωη̲−Ωη)+𝐛̲; 𝓛ω̲ = Ωη·(Ωη−Ωη̲)−Ωη·Ωη̲+Ω²ρ.
- ∂_uϖ = [∂_u,L]ϕ+L∂_uϕ = (Ωη−Ωη̲)·(Ωη+Ωη̲)−𝓛ω̲. The equations for Ωg and H are Lemma 1 multiplied by Ω and 1.
- Bianchi equations [DL] (3.6), multiplied by the weight of the left side and, for ∇₄, by Ω². For example
 ∂_u𝐚 = −½tr χ̲ 𝐚+Ω∇⊗̂𝐛−3Ω∇ϕ⊗̂𝐛−3(X̂Ω²ρ+*X̂Ω²σ)+5Ωη⊗̂𝐛 (the terms ±4ω̲𝐚 cancel),
 𝓛𝐛 = 3ϖ𝐛−2tr X 𝐛+Ωdiv 𝐚−4Ω∇ϕ·𝐚+(2Ωη+Ωη̲)·𝐚,
 𝓛𝐚̲ = −½tr X 𝐚̲−Ω∇⊗̂𝐛̲+Ω∇ϕ⊗̂𝐛̲−3(χ̲̂Ω²ρ−*χ̲̂Ω²σ)+(Ωη−4Ωη̲)⊗̂𝐛̲, and Ω∇ϕ = ½(Ωη+Ωη̲).
 The other seven are identical in form. Each term of (3.2)–(3.6) has coefficient Ω⁰, or Ω¹ if it contains an angular derivative (script, part 1; it reflects the scaling e₃ → ce₃, e₄ → c^{−1}e₄). ∎

*Why this matters.* In the difference of two solutions of (S), a derivative can fall on a **difference** only through Ω𝒟 acting on curvature differences, where the system is symmetric hyperbolic. In all other terms the derivative falls on the background: ∇⁰_{δb}W, δ(ΩI)·∇⁰W. This is the exact place of the lost derivative.

**The equations used for transport.** The same equations with curvature eliminated by [DL] (3.5):
 ∂_uX̂ = −½tr χ̲ X̂−½tr X χ̲̂+Ω²(∇⊗̂η+η⊗̂η), ∂_utr X = −tr χ̲ tr X+2Ω²(−K+div η+|η|²),
 𝓛χ̲̂ = −½tr X χ̲̂−½tr χ̲ X̂+Ω²(∇⊗̂η̲+η̲⊗̂η̲), 𝓛tr χ̲ = −tr X tr χ̲+2Ω²(−K+div η̲+|η̲|²), (T)
 𝓛ω̲ = Ω²(|η|²−2η·η̲−K)+½X̂·χ̲̂−¼tr X tr χ̲, 𝓛η = −X·(η−η̲)−Ω²β, Ω²β = ½∇tr X−div X̂+(∇ϕ, η)·X,
 ∂_uH = Ω²(c₃curl η+c₄η∧η̲+2g(η−η̲))+c₅χ̲̂∧X̂, η̲ = 2∇ϕ−η, K = K[I,∇⁰I,∇⁰²I].
All terms with more derivatives than the left side have the factor Ω², except ∇X in the equation for η. η enters the other equations only with the factor Ω².

### 1.4 Notation for differences
δ = W′−W. ‖·‖_j is the C^j(S²) norm with ∇⁰, |·| the norm of γ₀. For products, δ(AB) = A′δB+δA B. The primed frame is used in the operators: 𝓛′ = ∂_v+∇⁰_{b′}+H′𝖩, and 𝓛′δq = δ(right side)−∇⁰_{δb}q−δH𝖩q.

---

## 2. Hypothesis (H)

### 2.1 What Dafermos–Luk prove
**Hypothesis** ([DL], (4.2), (4.3)), quoted: Σ_{i≤5}‖τ^{1/2+δ}∇̂^i(ĝ−ĝ_K)‖_{L²(Σ₀)}+Σ_{i≤4}‖τ^{1/2+δ}∇̂^i(k̂−k̂_K)‖_{L²(Σ₀)} ≤ ε, and the same weight in L^∞ with i ≤ 3 and i ≤ 2. "for some δ > 0". Theorem 4.2: "for every δ > 0 there exist ε_Cauchy > 0 and u_Cauchy ≤ C_R−1 [...] such that if ε < ε_Cauchy and u_f ≤ u_Cauchy", the development of the data restricted to τ > −u_f+C_R has a Cauchy horizon with continuous metric. C_R is an arbitrary real number.
**Conclusion** (Theorem 4.24, (4.26)): a global double null gauge in 𝓡 and 𝒩_int, 𝒩_hyp, 𝒩_sph ≤ Cε² ((4.22)–(4.24)): three angular derivatives of the differences, weights |u|^{1/2+δ}, v^{1/2+δ}.

| question | answer |
|---|---|
| Is rate v^{−1−δ′} with small δ′ allowed? | Yes. τ^{1/2+δ}·τ^{−1−δ′} ∈ L² for δ < δ′. No lower bound on δ |
| Large data that settle | Allowed. Only the part τ > −u_f+C_R of Σ₀ is used, and the norm of a settling solution on this part tends to 0 as u_f → −∞. Closeness is needed only for late v |
| Higher derivatives | Not covered uniformly: Section 14 there has constants "allowed to depend on" the final v. [LS], Proposition 6.56, and [G], Theorem 6.2.12, state higher-order versions (PREPRINT) at higher rates (q ≥ 7; v^{−3−δ}). For angular derivatives they refer to the proof of [DL] ("identical manner"; "we will omit the details") |
| α, α̲ | Never estimated in [DL] |
| Data on the event horizon | Not covered. ANNOUNCED: "Event horizon data and the stability of the red-shift region", Theorem 2 of the introduction of [DL]; used in [LS] as Theorem 6.7. [G], Theorem 4.6.1, starts on a spacelike hypersurface slightly inside the horizon, with v^{−3−δ}; a footnote there says that the proof works with 1+δ |

Theorem 1 below closes the row "higher derivatives" and Proposition 2 the row "event horizon". Neither uses the preprints.

### 2.2 Statement
> **Theorem 1 ((H); PROVED, given [DL], Theorem 4.24, for existence).** *Let 0 < |a| < M, C_R ∈ ℝ. There is N = N(a,M,C_R) such that for each J ≥ 4N+30, δ > 0, D₀ there are u_f ≤ −1 and C, depending only on (a,M,C_R,J,δ,D₀), with the following property. Let (ĝ,k̂) be smooth vacuum data on Σ₀ with*
> |∇̂^i(ĝ−ĝ_K)| ≤ D₀τ^{−1−δ} (i ≤ J+3), |∇̂^i(k̂−k̂_K)| ≤ D₀τ^{−1−δ} (i ≤ J+2), for τ ≥ −u_f+C_R. (2.1)
> *Then the development contains 𝓡 = {s ≥ C_R, u < u_f} in double null gauge, and with m = J−4−2N ≥ J/2+8:*
> ‖χ̲−χ̲_K, ω̲−ω̲_K‖_m ≤ C|u|^{−1−δ}, ‖X−X_K, b−b_K, H−H_K‖_m ≤ Cv^{−1−δ}, (2.2)
> ‖I−I_K, log Ω−log Ω_K‖_m+‖η−η_K, η̲−η̲_K‖_{m−1} ≤ C|u|^{−δ}, (2.3)
> *all of W−W_K, including α, α̲, is bounded by C|u|^{−δ} in C^{m−3}, and by C(s₁)|u|^{−1−δ} on {s ≤ s₁}.* (2.4)
> *The same holds with data given only for τ < v_f, in 𝓡∩{v < v_f}, with the same constants.*

"Data on Σ₀" can be read in any of the equivalent forms: (2.1) gives ‖W−W_K‖_{J} ≤ CD₀v^{−1−δ} on Σ₀ by [DL], Propositions 4.9, 4.11, by the Gauss and Codazzi equations, and by the formula H𝖩 = I^{−1}∂_vI+I^{−1}(∇⁰_bI)−I^{−1}(∇⁰b)I+X (from Ω²∇₄Y = [L,Y]+X^♯(Y) for S-tangent vector fields Y and (1.3)), where ∂_vI on Σ₀ is the tangential derivative (∂_v−∂_u)I plus ∂_uI = −Iχ̲. The same formula shows H_K = O(e^{−κs}), since b_K, X_K, χ̲_K are O(e^{−κs}) with all angular derivatives ([DL], A.19, (A.47)).

---

## 3. The two basic lemmas

### 3.1 Energy lemma: growth rate independent of the number of derivatives
Let g, g′ be solutions in 𝓡∩{v < v_f} with (S), and δ = W′−W. Assume with constants Λ_i:
- (a) ‖W‖_{J+1} ≤ Λ_{J+1} and ‖W‖₁ ≤ Λ (for ϕ: ∇⁰ϕ in place of ϕ);
- (b) ‖δ‖_{⌈J/2⌉+2} ≤ 1, |I^{±1}| ≤ Λ, Ω, Ω′ ≤ Λe^{−κs/2};
- (c) |∇⁰b′| ≤ Λe^{−κs}+ϵ₁ with C_Jϵ₁ ≤ 1 (C_J a combinatorial constant).

For (u,v) let 𝒯(u,v) = {u′ ≤ u, v′ ≤ v, s′ ≥ C_R}, and 𝔇_k(u,v)² = Σ_{i≤k}∫_{Σ₀∩𝒯(u,v)}|∇⁰^iδ|².

> **Lemma 3 (PROVED).** *There is λ₀ = λ₀(Λ,κ), independent of k and J, and C_k(Λ_{J+1}) with, for k ≤ J,*
> ∫_{C_R−u}^{v}‖∇⁰^kδP‖²_{L²(S²)}(u,v′)dv′+∫_{C_R−v}^{u}‖∇⁰^kδQ‖²_{L²(S²)}(u′,v)du′ ≤ C_ke^{λ₀s}𝔇_k(u,v)².
> *Also, for z in the transport part (I,b,ϕ,χ̲,η,η̲,X,ω̲,H,ϖ,Ωg) of W: ‖∇⁰^kδz‖_{L²(S²)}(u,v) ≤ C_ke^{λ₂s}(𝔇_k(u,v)+sup_{Σ₀∩𝒯(u,v)}Σ_{i≤k}‖∇⁰^iδ‖_{L²(S²)}), λ₂ = λ₂(Λ,κ) independent of k.*

*Proof.*
1. *Equations.* Subtract (S) for g from (S) for g′ and apply ∇⁰^k. With V = ∇⁰^kδ,
 ∂_uV_P = Ω′𝒟′V_Q+E_P, 𝓛′V_Q = Ω′𝒟′V_P+E_Q (Ω′𝒟′ only between curvature components).
2. *Bound for E.* |E| ≤ C(Λ)|V|+C_k(Ω′+|∇⁰b′|)|V|+C_kΣ_{i<k}|∇⁰^iδ|. Reasons:
 - 𝓑(W′,W′)−𝓑(W,W) = 𝓑(W′,δ)+𝓑(δ,W). If all k derivatives fall on one factor δ, the other factor is bounded by Λ+1. If all fall on W, one gets a lower-order term with constant Λ_J. In mixed products one factor δ has at most ⌈k/2⌉ derivatives and is bounded by (b).
 - Terms in which the operator difference acts on the background: ∇⁰_{δb}W, δ(ΩI)∇⁰W, δ(Ωg)𝖩W, δH𝖩W. They contain V with coefficient ‖W‖₁ ≤ Λ, and lower orders with coefficient Λ_{J+1}. **Here the background needs k+1 derivatives, and δ needs k.**
 - Commutator of ∇⁰^k with Ω′I′·∇⁰: k terms ∇⁰(Ω′I′)·∇⁰^kδ, of size C_kΩ′|V|; terms with all k derivatives on Ω′I′ = (Ω+δΩ)(I+δI) times ∇⁰δ, |∇⁰δ| ≤ 1, coefficient C(Λ); the rest is of lower order. Commuting ∇⁰^k with ∇⁰ gives the curvature of S², lower order.
 - Commutator with ∇⁰_{b′}: C_k|∇⁰b′||V|, a term |∇⁰^kδb||∇⁰δ| ≤ |V|, and lower orders. 𝖩 is parallel.
3. *Symmetric structure.* Weight the four pairs (𝐚;𝐛), (𝐛;𝐫), (𝐫;𝐛̲), (𝐛̲;𝐚̲) (P-member; Q-member) as follows: |𝐚|²+2|𝐛|², |𝐛|²+|𝐫|², |𝐫|²+|𝐛̲|², 2|𝐛̲|²+|𝐚̲|². In each pair the operators Ω𝒟 in (3.6) of [DL] are, up to the sign of the pair, formal adjoints: ⟨𝐚,∇⊗̂𝐛⟩+2⟨𝐛,div 𝐚⟩ = 2div(𝐚·𝐛), ⟨𝐛,∇ρ⟩+ρ div 𝐛 = div(ρ𝐛), ⟨𝐛,*∇σ⟩−σ div*𝐛 = −div(σ*𝐛), and the same with underlined quantities and opposite sign. With coefficients Ω′I′ these identities hold up to |∇⁰(Ω′I′)|+|Ω′g′| ≤ C(Λ) times |V|².
4. *Weight.* Let w(s) = exp(−λs+μe^{−κs/2}). Then −w′ = (λ+½μκe^{−κs/2})w. Multiply the equations by 2wV, integrate over 𝒯(u,v)×S² with du dv dμ_{γ₀}. ∇⁰_{b′} gives −div⁰b′|V_Q|², 𝖩-terms vanish by antisymmetry. The result is
 ∫w|V_P|²dv′ at u + ∫w|V_Q|²du′ at v + ∫∫(λ+½μκe^{−κs/2})w|V|² ≤ C∫_{Σ₀∩𝒯}w|V|²+∫∫w[C(Λ)+C_k(e^{−κs/2}+ϵ₁)]|V|²+C_k∫∫wΣ_{i<k}|∇⁰^iδ|².
 Choose λ = λ₀ := 2C(Λ)+4, which does not depend on k, and then μ = μ_J large, so that ½μκ ≥ 2C_kΛ for all k ≤ J. The second term on the right is absorbed. The last term is bounded by induction on k with the same weight w. Finally w(s′) ≥ w(s) for s′ ≤ s, and w(C_R)/w(s) ≤ C_Je^{λ₀s}.
5. *Transport part.* For z ∈ {I,b,ϕ,χ̲,Ωη̲,Ωg,H,ϖ} the ∂_u-equation has on the right only z-quantities of P, and quantities of Q (X, Ωη, ω̲, 𝐚̲, 𝐛̲, 𝐫). At fixed v these are controlled in L²_u by the first part. The Cauchy–Schwarz inequality costs s^{1/2}, Gronwall's inequality e^{C(Λ)s}. For X, Ωη, ω̲ the 𝓛′-equation has on the right transport quantities and 𝐚, 𝐛, 𝐫 ∈ P, controlled in L²_v at fixed u. Division by Ω′ for η, η̲ costs e^{κs/2}. Lower orders by induction. ∎

By Sobolev embedding on S², ‖δz‖_{k−2} ≤ C_ke^{λ₂s}(...) for k ≤ J.

### 3.2 Integrals
For ρ > 0 and u < u_f ≤ −1, s ≥ C_R:
 ∫_{C_R−v}^{u}e^{−ρ(u′+v)}|u′|^{−1−δ}du′ ≤ C_ρv^{−1−δ}, ∫_{C_R−v}^{u}|u′|^{−1−δ}du′ ≤ δ^{−1}|u|^{−δ}, ∫_{C_R−u}^{∞}v′^{−1−δ}dv′ ≤ C|u|^{−δ}. (3.1)
For the first one, split at |u′| = v/2. If |u′| < v/2, then u′+v > v/2.
Let w_ρ(s) = exp(ρs−μe^{−κs}), ρ ≥ κ/4, μ ≥ 0. Then
 ∫w_ρ ≤ w_ρ(s)/ρ, ∫e^{−κs′}w_ρ(s′)ds′ ≤ (μκ)^{−1}w_ρ(s). (3.2)

### 3.3 Transport lemma: two derivatives cost, e^{−κs} gains
Let g′ be a solution and g = g_K. Write 𝖣(u) = |u|^{−1−δ}, increasing in u. For j ≤ J−4 let
 𝖭_j^ρ = sup w_ρ(s)^{−1}𝖣(u)^{−1}‖δ(I,b,ϕ,X,H,χ̲,ω̲)‖_j.
Assume the bounds (B) of Section 4 on orders ≤ m.

> **Lemma 4 (PROVED).** *There are μ and, for |u_f| ≥ U(J,δ,D₀), a constant C_J with 𝖭_j^ρ ≤ C_J(D₀+𝖭_{j+2}^{ρ+κ}) for κ/4 ≤ ρ ≤ λ₂, j ≤ J−4.*

*Proof.* In products of two differences one factor has order ≤ ⌈j/2⌉+2 ≤ m and is estimated by (B). So low-order coefficients satisfy |χ̲|,|χ̲′|,|∇⁰ω̲′| ≤ C(e^{−κs}+|u|^{−1−δ/2}) and |X|,|X′|,|b′|,|H′| ≤ C(e^{−κs}+v^{−1−δ/2}).
1. *η.* From (T): 𝓛′δη = −∇⁰_{δb}η−δH𝖩η−X′·δ(η−η̲)−δX·(η−η̲)−δ(Ω²β), δη̲ = 2δ(∇ϕ)−δη. The terms with δη on the right have the coefficient X′, integrable in v. So by Gronwall's inequality along the flow of b′ (∇⁰b′ is integrable in v)
 ‖δ(η,η̲)‖_{j+1} ≤ C(D₀𝖣+∫‖δ(I,b,ϕ,X,H)‖_{j+2}dv′)+C‖δϕ‖_{j+2} ≤ C𝖣w_{ρ+κ}(D₀+𝖭_{j+2}^{ρ+κ}).
2. *χ̲, ω̲.* From (T): ‖right side of 𝓛′δ(χ̲,ω̲)‖_j ≤ C(e^{−κs}+v^{−1−δ/2})‖δ(χ̲,ω̲)‖_j+C(e^{−κs}+|u|^{−1−δ/2})‖δ(b,H,X)‖_j+Ce^{−κs}(‖δ(I,ϕ)‖_{j+2}+‖δ(η,η̲)‖_{j+1}). Here δg is bounded by ‖δI‖_{j+1} and δK by ‖δI‖_{j+2}. Integrate in v from Σ₀ and use (3.2):
 ‖δ(χ̲,ω̲)‖_j ≤ 𝖣w_ρ[C D₀+(C/(μκ)+C|u_f|^{−1−δ/2}/ρ)𝖭_j^ρ+(C/ρ)(D₀+𝖭_{j+2}^{ρ+κ})].
3. *X, b, H.* The same in the direction u: the coefficients of δ(X) are O(e^{−κs}+|u|^{−1−δ/2}), those of δχ̲ are X = O(e^{−κs}+v^{−1−δ/2}), all other terms have Ω². 𝖣 is increasing in u and can be taken out of the integral.
4. *I, ϕ.* ∂_uδI = −I′δχ̲−δI χ̲ and ∂_uδϕ = −δω̲. The coefficient of δχ̲ is not small, but step 2 already bounds δ(χ̲,ω̲) by a small multiple of 𝖭_j^ρ plus admissible terms.
5. Take the supremum. Choose μ large, then |u_f| large. The terms with 𝖭_j^ρ on the right have total coefficient ≤ ½. 𝖭_j^ρ is finite, because the solution is smooth in {v ≤ v_f′}, v_f′ < v_f. ∎

---

## 4. Proof of Theorem 1

**Constants.** Λ in Lemma 3 is fixed as C¹-bound of W_K on 𝓡 plus 2. So λ₂ depends only on (a,M,C_R). Put N = ⌈λ₂/κ⌉+1. J ≥ 4N+30, m = J−4−2N.

**Bootstrap assumption (B)** in 𝓡∩{v < v_f}:
 ‖χ̲−χ̲_K, ω̲−ω̲_K‖_m ≤ |u|^{−1−δ/2}, ‖X−X_K, b−b_K, H−H_K‖_m ≤ v^{−1−δ/2}, ‖I−I_K, ϕ−ϕ_K‖_m+‖η−η_K, η̲−η̲_K‖_{m−1} ≤ |u|^{−δ/2}, ‖W−W_K‖_{m−3} ≤ 1.
The data satisfy (B) with factor ½ if |u_f| is large. By (2.1) the hypothesis of [DL], Theorem 4.24, holds with δ/2 in place of δ and arbitrarily small ε if u_f → −∞. So a smooth solution exists in 𝓡. (For data on τ < v_f: Propositions 15.1–15.5 there use only the data in the part of Σ₀ below the current v.) It is sufficient to show that (B) implies (B) with factor ½. Then the set of v_f with (B) is open and closed.

1. *Top order.* Lemma 3 with g the Kerr metric applies: ⌈J/2⌉+2 ≤ m−3, and ϵ₁ ≤ |u_f|^{−1−δ/2}. On Σ₀∩𝒯(u,v) one has v′ ≥ C_R−u, so the data are ≤ CD₀𝖣(u), and 𝔇 ≤ CD₀(1+s)^{1/2}𝖣(u). Hence 𝖭_{J−2}^{λ₂} ≤ CD₀ (with a slightly larger λ₂).
2. *Descent.* Apply Lemma 4 with ρ = λ₂−κ, λ₂−2κ, … until ρ = κ/4. After N steps 𝖭^{κ/4}_{J−2−2N} ≤ CD₀. In words: order m+2 grows at most like e^{κs/4}𝖣(u).
3. *Sharp bounds at order m.* Now e^{−κs}‖δ(I,b,ϕ,X,H,χ̲,ω̲)‖_{m+2} ≤ CD₀e^{−3κs/4}𝖣(u), and the same for e^{−κs}‖δ(η,η̲)‖_{m+1} with e^{−κs/2}. In the 𝓛′-equation for δ(χ̲,ω̲) every term has a factor e^{−κs} and is of this kind, except δX̂·δχ̲̂ and similar products. For these ‖δX‖_m ≤ v^{−1−δ/2} is integrable in v. So ‖δ(χ̲,ω̲)‖_m ≤ CD₀𝖣(u). In the ∂_u-equation for δ(X,b,H) every term has a factor e^{−κs}, except the same products, where ‖δχ̲‖_m ≤ |u|^{−1−δ/2} is integrable in u. By (3.1), ‖δ(X,b,H)‖_m ≤ CD₀v^{−1−δ}. Then ∂_uδI, ∂_uδϕ give ≤ C|u|^{−δ}, and 𝓛′δη with ∫‖δX‖_mdv′ ≤ C|u|^{−δ} gives the bound for η, η̲ in C^{m−1}.
4. *Curvature.* 𝐛, 𝐫, 𝐛̲ follow from [DL] (3.5) with one or two derivatives. ϖ, 𝐚 (∂_u-equations) and 𝐚̲ (𝓛-equation): all other terms on the right side are integrable, because they contain Ω², X·χ̲, or X·𝐚̲. Example: ∂_u𝐚 = −½tr χ̲ 𝐚+Ω²(...)−3X̂·Ω²ρ, and Ω²ρ = −Ω²K+½X̂·χ̲̂−¼tr X tr χ̲. The differences are ≤ C|u|^{−δ} in C^{m−3}. On {s ≤ s₁} all integrals have length ≤ s₁, which gives |u|^{−1−δ}.
5. *Closure.* All constants are independent of u_f. So C|u|^{−1−δ} ≤ ½|u|^{−1−δ/2}, Cv^{−1−δ} ≤ ½v^{−1−δ/2}, C|u|^{−δ} ≤ ½|u|^{−δ/2} ≤ ½ for |u_f| large. ∎

*Remark.* u_f depends on J. This is harmless: Sections 5–7 need one fixed J. **Not claimed:** bounds for all J on one fixed 𝓡, and ordinary ∂_v-derivatives of regular components.

### 4.1 From the event horizon to Σ₀
*Gauge.* v labels the ingoing null cones from sections S_v of H⁺; s̄ is the affine parameter along their generators e₃ = ∂_{s̄}, s̄ = 0 on H⁺; e₄ is the generator of H⁺ with e₄(v) = 1, normalized so that D₄e₄ = c₊e₄ on H⁺ with the constant c₊ > 0 of Kerr, g(e₃,e₄) = −2; e₁,e₂ (local orthonormal frames) are tangent to S_v; **all e_a are parallel along e₃**. W^♯ = (components e_a^μ in (s̄,v,θ); Γ_abc = g(D_{e_a}e_b,e_c); Weyl components Ψ).

> **Proposition 2 (PROVED, with standard local existence and Cauchy stability).** *Let J be large. Suppose that on H⁺, for v ≥ v₀, all derivatives ∂_{s̄}^i∂_v^l∂_θ^j(W^♯−W^♯_K), i+j+l ≤ J, are ≤ D₀v^{−1−δ}. Then for a later v₀ the development contains {0 ≤ s̄, before Σ₀, v ≥ v₀}, and there |∂^{≤J−J₂}(W^♯−W^♯_K)| ≤ Cv^{−1−δ}. So (2.1) holds on Σ₀ (with J−J₃).*

*Proof.*
1. *Equations.* D₃e_a = 0 gives e₃(e_a^μ) = −Γ_{a3}{}^de_d^μ and e₃(Γ_abc) = R(e₃,e_a,e_b,e_c)−Γ_{a3}{}^dΓ_dbc. No derivative of Γ occurs. The Bianchi equations are symmetric hyperbolic with the same four pairs as in Lemma 3. Since e₃(v) = 0 and D₃e_a = 0, e_a(v) is constant along e₃: e₄(v) = 1, e_A(v) = 0. Commute with ∂_{s̄}, ∂_v, ∂_θ.
2. *Near the horizon.* On Kerr e₄ = ∂_v+f∂_{s̄}+..., f = c₊s̄+O(s̄²), e_A^{s̄} = O(s̄). Let S(v) = min(S₁, s_*e^{c₊(v−v₀)/2}). The region {0 ≤ s̄ ≤ S(v)} is a domain of dependence, because S′ ≤ ½c₊S < f at s̄ = S(v). Let P^♯ = (e_a^μ,Γ,𝐚,𝐛,𝐫,𝐛̲ components) and 𝐚̲ be the differences from Kerr with ≤ J derivatives. Integrate the energy identity with weight e^{−N₁s̄} over 0 ≤ s̄ ≤ S(v) at fixed v:
 - P^♯ has equations in the direction ∂_{s̄}. This gives the bulk term N₁∫e^{−N₁s̄}|P^♯|², and at s̄ = 0 the horizon data at v.
 - 𝐚̲ has only an equation e₄𝐚̲ = 4ω𝐚̲+..., ω = −½c₊ ([DL], (3.6)). With the divergence ∂_{s̄}f = c₊ the coefficient of |𝐚̲|² is −4c₊+c₊ < 0. This is the red-shift. Each ∂_{s̄}-commutation adds −2c₊.
 - All other quadratic terms contain a factor P^♯, or a factor O(S₁)+small in front of |𝐚̲|² (from ∂_θf, ∂_vf and commutators of e₄). Use 2|P^♯||𝐚̲| ≤ ε₁|𝐚̲|²+ε₁^{−1}|P^♯|², first N₁ large, then S₁ small.
 - The boundary term at s̄ = S(v) has a sign: |P|²+(f−S′)|Q|²+2e_A^{s̄}PQ ≥ 0, since (e_A^{s̄})² = O(s̄²) ≤ f−S′ for S₁ small.
 Let 𝓕(v) be the energy of 𝐛,𝐫,𝐛̲,𝐚̲ on the cone. The result is 𝓕′ ≤ −c𝓕+Cv^{−2−2δ}, and the bulk controls P^♯ in L²_{s̄}. So 𝓕 ≤ C(v^{−2−2δ}+e^{−c(v−v₀)}𝓕(v₀)). Pointwise bounds follow from the horizon data and one integration in s̄. 𝓕(v₀) is small for s_* small, by continuity at s̄ = 0. This closes the nonlinear terms and, with [L], the existence.
3. *From s̄ = S₁ to Σ₀.* On Kerr the causal past of a point of Σ₀ with parameter v, restricted to {s̄ ≥ S₁}, is compact, and up to the Killing flow independent of v. The system of step 1 is symmetric hyperbolic, so standard Cauchy stability gives the bound Cv^{−1−δ} with C independent of v.
4. Σ₀ is the coordinate surface that corresponds to {u+v = C_R} on Kerr. Its (ĝ,k̂) are functions of W^♯ and one derivative. ∎

*Not used:* smallness on a Cauchy surface. *Not provided:* that an exterior theorem gives the hypothesis on H⁺ in this gauge with J derivatives (this is exterior stability; near Kerr PREPRINT, [Int] Section 2.1).

---

## 5. Theorem A

**Pulse.** v₁ = v_n−1, window 𝒲 = {v₁ ≤ v ≤ v₁+2}. Two positions are treated:
- *(Cauchy)* g and g′ have data on Σ₀, equal for v ≤ v₁.
- *(Cone)* g′ is given on {u ≥ u_*}, u_* = −v₁+R_*, R_* ≥ C_R, with g′ = g on the ingoing cone v = v₁, and a free outgoing shear on the outgoing cone H_{u_*}∩𝒲. This cone is a null hypersurface inside the hole.

> **Theorem A (PROVED).** *Let 0 < |a| < M, and let g satisfy the conclusions of Theorem 1 for one m ≥ 4N+32. Let 2N+20 ≤ j ≤ m−2N−8. There are ε₀, C > 0, depending only on (a,M,C_R,m) and the constants of Theorem 1 for g, with the following property. Let the differences of W on Σ₀∩𝒲 (Cauchy), or of P, X, Ωη, ω̲ on H_{u_*}∩𝒲 (Cone), be ≤ ε ≤ ε₀ in C^{j+2N+4}(S²), uniformly in v. Then g′ exists for all u < u_f, v ∈ 𝒲 (with the u_f of g), and there*
> ‖δ(γ,b,log Ω,X,H)‖_j+‖δ(η,η̲)‖_{j−1}+‖δ(other components of W, with α, α̲)‖_{j−3} ≤ Cε,
> ‖δ(χ̲,ω̲)‖_{j−2}(u,v) ≤ Cε(e^{−κs}+|u|^{−1−δ}+1_{u ≤ −v₁+C_R}). (5.1)
> *C does not depend on n, ε, R_*, or v_n. No lower bound on ε is needed. The same holds for two solutions g′, g″ of this kind, with the size of their data difference in place of ε.*

*Proof.*
0. *Bootstrap.* Put k = j+2N+4, so k+1 ≤ m−3. Assume on {u < u₁}∩𝒲:
 ‖δ(all of W)‖_{⌈k/2⌉+2} ≤ ε^{1/2}, ‖δ(χ̲,ω̲)‖_{⌈k/2⌉+2} ≤ ε^{1/2}(e^{−κs/2}+|u|^{−1−δ/2}+1_{u ≤ −v₁+C_R}). (B′)
 Steps 1–4 prove (5.1) from (B′). Since ⌈k/2⌉+2 ≤ j−3, (5.1) implies (B′) with factor ½ for ε ≤ ε₀. The solution can be continued in u: bounds for W in C^k(S²) on a region of finite size give bounds for all derivatives (the system is then linear in the top order, [DL], Section 14), and [L] ([DL], Proposition 15.3) solves the characteristic problem with data on H_{u₁}∩𝒲 and {v = v₁} in a full neighborhood of H_{u₁}∩𝒲. So u₁ = u_f. (Cauchy: start at the corner of Σ₀∩{v = v₁} and use [DL], Lemma 15.4.) For a pair g′, g″: both satisfy the bounds of W[g] up to Cε₀, in C^j. Lemma 3 needs the unprimed solution in C^{k+1}. This follows from the first part with j+2N+5 in place of j. So for pairs we assume j ≤ m−4N−13 and m ≥ 6N+33.
1. *No loss at top order.* Assumptions (a)–(c) of Lemma 3 hold with W = W[g], by Theorem 1 and (B′); ϵ₁ ≤ C(v_n^{−1−δ}+ε^{1/2}). δ = 0 on v = v₁, so 𝒯(u,v) can be replaced by its part in 𝒲. Lemma 3 gives
 ‖δz‖_{j+2N+2}(u,v) ≤ Cεe^{λ₂s} (Cone: Cεe^{λ₂(s−R_*)}). (5.2)
2. *One transport step.* Let E_i(u) = sup‖δ(I,b,ϕ,X,H)‖_i over u′ ≤ u, v ∈ 𝒲. Let f(u) = sup_{v∈𝒲}(‖χ̲,χ̲′‖_{i+1}+‖∇⁰ω̲‖_i)+e^{−κ(u+v₁)}. By (2.2), f ≤ C(e^{−κs}+|u|^{−1−δ}) and ∫f du ≤ C.
 In the 𝓛′-equations (T), integrated over a length ≤ 2 from v₁ (or from Σ₀, or H_{u_*}), where δ is ≤ ε or zero:
 ‖δ(η,η̲)‖_i ≤ C(ε+E_{i+1}); ‖δ(χ̲,ω̲)‖_i ≤ C(ε₀(u)+f(u)E_i+e^{−κ(u+v₁)}E_{i+2}),
 where ε₀(u) = ε if u ≤ −v₁+C_R (points above Σ₀∩𝒲) and 0 otherwise (δ = 0 at v = v₁). Every term of 𝓛′δχ̲ contains χ̲, δχ̲, or Ω². The term ∇⁰_{δb}χ̲ has the derivative on the background, with coefficient f.
 In the ∂_u-equations: ∂_uδ(I,ϕ) is bounded by ‖δ(χ̲,ω̲)‖+f‖δI‖, and ∂_uδ(X,b,H) by C(‖δχ̲‖_i+fE_i+e^{−κ(u+v₁)}E_{i+2}), because X, X′ are bounded. The interval where ε₀ ≠ 0 has length ≤ 2. So
 E_i(u) ≤ C_i(ε+∫^{u}f E_idu′+∫^{u}e^{−κ(u′+v₁)}E_{i+2}(u′)du′), and by Gronwall's inequality
 **E_i(u) ≤ C_iε+C_i∫^{u}e^{−κ(u′+v₁)}E_{i+2}(u′)du′.** (5.3)
3. *Iteration.* Put x = u+v₁. After N steps, with (5.2) at the end,
 E_j(u) ≤ Cε+C∫…∫_{x_N≤…≤x₁≤x}e^{−κ(x₁+…+x_N)}·εe^{λ₂x_N}dx.
 Since x_N ≤ x_i, e^{λ₂x_N} ≤ Πe^{λ₂x_i/N} (for x_i ≥ 0; the bounded range x_i ∈ [C_R−2,0] costs a constant). N > λ₂/κ, so each factor e^{−(κ−λ₂/N)x_i} is integrable. Thus E_j ≤ C_jε for all u < u_f. (Script, part 3: the integral grows with s for N < λ₂/κ and is bounded for N > λ₂/κ.)
4. γ^{−1} = Iγ₀^{−1}I^T gives δγ. Step 2 with i = j−2 gives the second line of (5.1). The remaining components follow as in Section 4, step 4: each term on the right side of the equations for 𝐚, ϖ (direction u) is integrable in u uniformly, and those for 𝐚̲ are integrated over v-length 2. For Cone, R_* enters only through e^{−κs} ≤ e^{−κ(s−R_*)}, so the constants are uniform in R_* ≥ C_R. ∎

**Answers to the points of the task.**
- *Treatment of the gauge difference:* there is no change of gauge. Each solution has its own double null gauge with the same normalization on the initial surface; I, b, ϕ, g, H carry the difference of the gauges and are part of the closed system (S).
- *Where the lost derivative lands:* ∇⁰_{δb}W and δ(ΩI)·∇⁰W, on the background, order k+1. Theorem 1 supplies m−3 orders.
- *Gain near the Cauchy horizon:* e^{−κs} per two derivatives, in place of v_n^{−σ}.
- *Which estimates of [DL] are reused:* equations (2.1), (2.27), (3.2)–(3.6), Propositions 2.4, 4.9, 4.11, the Kerr bounds of Appendix A, and Theorem 4.24 (existence). Their energy estimates (Sections 6–13) are not repeated.
- *OUTLINE flags in Theorem A:* none. *Dependence of constants:* on the Kerr parameters, C_R, the number of derivatives, and the constants D₀, δ of the background g.

**Not claimed:** uniformity for |a| → 0 or |a| → M (κ → 0 in the second case); windows of unbounded length; all j on one fixed 𝓡.

**Consequence.** g′ satisfies (2.2)–(2.4) up to an additional error Cε in 𝒲. So no separate hypothesis on g′ is needed, and u_f does not depend on g′, on ε, or on R_*.

---

## 6. The lower bound

> **Lemma 5 (propagation of the shear; PROVED).** *In the situation of Theorem A with j ≥ 2, for R ≥ R_* and u ≥ u_R := −v₁+R, at each (v,θ) ∈ 𝒲×S²*
> |δX̂(u,v,θ)| ≥ c₀|δX̂(u_R,v,θ)|−C|δtr X(u_R,v,θ)|−C(e^{−κR}+v_n^{−1−δ})ε. (6.1)
> *c₀ > 0 and C do not depend on n, R, u, ε.*

*Proof.* By (T), at fixed (v,θ),
 ∂_uδX̂ = −½tr χ̲′δX̂−½χ̲̂′δtr X+r₁, ∂_uδtr X = −tr χ̲′δtr X+r₂,
 |r| ≤ C|X||δχ̲|+CΩ²(E₂). By (2.2) and (5.1), |X| ≤ C(e^{−κs}+v^{−1−δ}) and ∫|δχ̲|du ≤ Cε, so ∫_{u_R}|r|du ≤ C(e^{−κR}+v_n^{−1−δ})ε. ∫|χ̲′|du ≤ C. Solve the second equation, then the first. The integrating factors lie between e^{−C} and e^{C}. ∎

No smallness of |u_f|^{−1} is used here.

### 6.1 Pulse on an outgoing cone
Let h₀(v,θ) = χ(v−v_n)q(θ), χ ∈ C_c^∞(−1,1) not zero, q a smooth γ₀-trace-free symmetric endomorphism of TS² with finitely many zeros. For t ∈ [0,1] prescribe on H_{u_*}∩𝒲, u_* = −v₁+R_*:
 Ω[t] = Ω, b[t] = b, γ[t](·,·) = ψ_t²γ(e^{tεh}·,·), h = Ih₀I^{−1}, I[t] = ψ_t^{−1}I e^{−tεh₀/2},
where ψ_t = 1 at v = v₁ and is determined by the Raychaudhuri equation. All other quantities on the cone follow from the 𝓛-equations with initial value on the sphere (u_*,v₁). On v = v₁ nothing changes. (The conformal class is free data; e^{tεh} has determinant 1.)

> **Theorem B (PROVED).** *Let g satisfy Theorem 1 and ε = ε_n → 0. There are c, C > 0 and n₀, depending on h₀ and the constants of Theorem 1, such that for n ≥ n₀ and every R_* ≥ C_R the solutions g[t] exist up to the Cauchy horizon, u_* ≤ u < u_f, v ≤ v₁+2, and for all t, t′, u, and (v,θ) ∈ 𝒲×S²*
> |X̂[t]−X̂[t′]| ≥ |t−t′|ε(c|∂_vh₀(v,θ)|−ϵ_n), |δ(all quantities of Theorem A)| ≤ C|t−t′|ε, (6.2)
> *where ϵ_n ≤ C(e^{−κR_*}+v_n^{−1−δ}+ε_n). c, C, n₀ do not depend on R_*.*

*Proof.*
1. *Data on the cone.* Put ε′ = |t−t′|ε. From 𝓛_Lγ = 2γX^♯: X[t]^♯ = (L log ψ_t)Id+e^{−tεh}X^♯e^{tεh}-type terms+½tε𝓛_Lh+O(ε²). In the trivialization 𝓛_Lh becomes ∂_vh₀+O(|X|+|H|+‖b‖₁), and these are O(e^{−κR_*}+v_n^{−1−δ}) on the cone. So δX̂ = ½(t−t′)ε∂_vh₀+O(ε′(e^{−κR_*}+v_n^{−1−δ}+ε)).
2. Raychaudhuri: 𝓛δtr X = 2ϖδtr X−½δ(tr X)²−δ|X̂|², and |δ|X̂|²| ≤ C(|X̂|+ε)|δX̂|. So |δtr X| ≤ Cε′(e^{−κR_*}+v_n^{−1−δ}+ε), and δψ satisfies the same bound.
3. The other differences on the cone solve 𝓛-equations with zero initial value and length 2: η by (T); χ̲, ω̲ by (T); H by its definition; ϖ, b, ϕ unchanged; 𝐚 = −𝓛X̂+(2ϖ−tr X)X̂; 𝐛, 𝐫 by [DL] (3.5); 𝐛̲, 𝐚̲ by the 𝓛-Bianchi equations. All are ≤ Cε′ in every C^k(S²), k ≤ J, with C independent of R_* and n, because W[g] is bounded in all of 𝓡.
4. Theorem A gives existence of g[t] and applies to the pairs (g[t],g[t′]). Lemma 5 with R = R_* and steps 1, 2 give (6.2). The bound is useful if R_* is so large that Ce^{−κR_*} is small compared with c max|∂_vh₀|. ∎

**The power of v_n.** The linear response is cε′ with exponent 0: it does not decay in v_n. The blue-shift enters only when X̂ is expressed in the frame that is regular at the Cauchy horizon (Section 7). The quadratic remainder is ≤ Cε·ε′. So ε = v_n^{−m} is admissible for each m > 0. Theorem A has no lower bound on ε, so every ε_n → 0 with ε_n²e^{κv_n} → ∞ is admissible in (P).

### 6.2 What the literature gives on transmission, and why it is not needed
| source | statement | use here |
|---|---|---|
| Dafermos–Shlapentokh-Rothman, arXiv:1512.08260, Theorem 7.1, Proposition 7.2 | scalar waves, Kerr 0 < \|a\| < M, *axisymmetric* data at past null infinity supported in v ≥ 1: "∂_vψ does not vanish identically along" the Cauchy horizon; the map is time-translation invariant | control only. No frequency range, no quantitative lower bound in one window, scalar field |
| Kehle–Shlapentokh-Rothman, arXiv:1804.05438 | scalar waves, Reissner–Nordström interior: scattering isomorphism, uniform boundedness of transmission and reflection coefficients | not Kerr |
| Sbierski, arXiv:2201.12295; Luk–Sbierski, arXiv:1512.08259 | singularity at the Kerr Cauchy horizon if integrated upper *and lower* bounds hold on the event horizon | hypotheses on an infinite interval; not applicable to one pulse |

I found no published statement that the transmission map for gravitational perturbations of Kerr is bounded below for pulses in one window, for all frequencies. (Script of [Slab]: the fixed-frequency coefficient can be small, 0.0035.) Theorem B avoids this question: if the pulse starts at s = R_* with R_* large and fixed, the map to the Cauchy horizon is an invertible transport up to O(e^{−κR_*}). Uniformity in the window is part of Theorem A.

### 6.3 Pulse in Cauchy data on Σ₀
Here R_* cannot be chosen, and the pulse must cross C_R ≤ s ≤ R. High frequency replaces the transmission coefficient. Let 𝒮 be the linearization of (S), (T) at Kerr, with I normalized by (1.2). Its coefficients depend on (s,θ) only. So 𝒦 := ∂_v−∂_u commutes with 𝒮 and is tangent to Σ₀.

> **Proposition 6 (PROVED).** *Let (d_λ), λ ≥ 1, be data on Σ₀ for solutions w = w_λ of 𝒮, zero for v ≤ v₁. Let d′, d″ be the first and second primitives in v along Σ₀ from v₁. Suppose that for v ≤ v₁+2, uniformly in λ, in C^k(S²) for a fixed large k:*
> *all components of d are ≤ Cλ; all components of d″ are ≤ C/λ; the components I, b, ϕ, X, H, χ̲, ω̲, η, ϖ, 𝐚̲ of d′ are ≤ C/λ.* (6.3)
> *Then for all s ≥ C_R, v ≤ v₁+2: |X̂_w(u,v,θ)| ≥ c₁|X̂_d(v,θ)|−C|tr X_d(v,θ)|−C/λ, with c₁, C independent of λ, u, v₁.*

*Proof.*
1. For a solution w that is zero for v ≤ v₁, put (𝒦^{−1}w)(u,v,θ) = ∫₀^∞w(u+τ,v−τ,θ)dτ. The integrand is zero for v−τ ≤ v₁. Then 𝒦𝒦^{−1}w = w, 𝒦^{−1}w solves 𝒮, vanishes for v ≤ v₁, and its data are d′. Put w₁ = 𝒦^{−1}w, w₂ = 𝒦^{−1}w₁, with data d″.
2. Theorem A for 𝒮 (same proof, both backgrounds Kerr) gives ‖w₂‖ ≤ C/λ for all transport quantities, with derivatives. The equations for 𝐚̲ and ϖ, integrated, give the same for them.
3. For r ∈ {I, ϕ, χ̲, η, η̲}: r_{w₁} = (∂_v−∂_u)r_{w₂}. Both derivatives are expressed through step 2 without further loss except angular derivatives: ∂_uI, ∂_uϕ from (S); ∂_vI from H, b, X; ∂_vϕ = ϖ−b·∇ϕ; ∂_vχ̲, ∂_vη from (T); ∂_uχ̲ from 𝐚̲; ∂_uη̲ from β̲ (Codazzi); η̲ = 2∇ϕ−η. So r_{w₁} = O(1/λ).
4. In the ∂_u-equation for X_{w₁} all terms other than those linear in X_{w₁} contain r_{w₁}, and X_{w₁} = O(1/λ) on Σ₀ by (6.3). The coefficients are integrable in u. So X_{w₁} = O(1/λ), and then also b, H, ω̲, 𝐚̲, ϖ of w₁ by their equations and (6.3).
5. Repeat step 3 for w = 𝒦w₁: r_w = O(1/λ) for the same r. So ∂_uX̂_w = −½tr χ̲_KX̂_w−½χ̲̂_Ktr X_w+(terms O(1/λ), integrable in u), and tr X_w satisfies its own equation of the same type. Integrate as in Lemma 5. ∎

> **Theorem B′ (PROVED).** *Let g satisfy Theorem 1. Let data d_n[t] on Σ₀ agree with those of g for v ≤ v₁, satisfy (2.1) uniformly, and let W[t]−W[t′] = (t−t′)ε_n(d_λ+o(1)) on Σ₀∩𝒲 in C^k(S²) as n → ∞, with d_λ as in (6.3) (translated in v). Then for λ ≥ λ₀ fixed and n ≥ n₀(λ): |X̂[t]−X̂[t′]| ≥ |t−t′|ε_n(c₂|X̂_{d_λ}(v,θ)|−C|tr X_{d_λ}|−C/λ−o(1)), uniformly for u < u_f.*

*Proof.* Fix R. On C_R ≤ s ≤ R the function δ−(t−t′)ε_nw_λ solves the linear system with sources (coefficients of g, g[t], g[t′] minus Kerr)·δ. By (2.4) these are ≤ C(R)(v_n^{−1−δ}+ε_n)|t−t′|ε_n, with one derivative on δ or on the background, bounded by Theorem A. Lemma 3 on a region of length R gives o(1)|t−t′|ε_n. Use Proposition 6 at s = R, then Lemma 5. Let R be large, then n. ∎

---

## 7. Hypothesis (P)

### 7.1 Geodesics that reach the Cauchy horizon
ξ is a future unit timelike geodesic, ξ = ξ³e₃+ξ⁴e₄+ξ̸, so |ξ̸|² = 4ξ³ξ⁴−1, du/dt = ξ³, dv/dt = Ω^{−2}ξ⁴ (t proper time).

> **Lemma 7 (PROVED).** *Let g satisfy Theorem 1 and let ξ enter 𝓡, with v → ∞ and u → u_∞ < u_f. Then ξ³, ξ⁴ ∈ [c,C], and a parallel orthonormal frame E_i ⊥ ξ has bounded components in (e₃,e₄,I). c, C depend only on the components at one point in 𝓡, on that point, and on u_f. The coordinates θ converge.*

*Proof.* From D₃e₃ = −2ω̲e₃, D₄e₃ = 2η̲, D_Ae₃ = χ̲_A+ζ_Ae₃ and the same for e₄:
 d(log ξ⁴)/dt = −2ω̲ξ³+(ζ−η̲)(ξ̸)−½χ̲(ξ̸,ξ̸)/ξ⁴, d(log ξ³)/dt = 2ω̲ξ³−(η+ζ)(ξ̸)−½χ(ξ̸,ξ̸)/ξ³ (up to signs that are not used).
 |ξ̸|²/ξ⁴ ≤ 4ξ³, |ξ̸|²/ξ³ ≤ 4ξ⁴, |ξ̸| ≤ ξ³+ξ⁴. ∫ξ³dt = Δu is bounded. ∫ξ⁴dt = ∫Ω²dv is bounded. ∫|χ|ξ⁴dt = ∫|X|dv ≤ C by (2.2). So both logarithms are bounded. The equation of the frame is linear with the same coefficients. dθ/dv = b+Ω²Iξ̸/ξ⁴ is integrable. ∎

So on 𝒲: dt/dv = Ω²/ξ⁴ ∈ [C^{−1},C]e^{−κv_n}, and **ν_n = e^{κv_n}**.

> **Lemma 8 (from the shear to the tidal integral; PROVED).** *Let g[t] be as in Theorem B or B′, and let the geodesic with fixed initial data before v₁ be as in Lemma 7 for g. Put P_ij = ∫R(E_i,ξ,E_j,ξ)dt from the initial point. Then on 𝒲, with ε′ = |t−t′|ε,*
> P^t−P^{t′} = −(ξ⁴)^{−1}Ω^{−2}(X̂[t]−X̂[t′])(Y_i,Y_j)+o(1)ν_nε′, Y_i = ξ⁴E̸_i−E_i⁴ξ̸, *and* |P^t−P^{t′}| ≥ ξ⁴Ω^{−2}|X̂[t]−X̂[t′]|−o(1)ν_nε′. (7.1)

*Proof.*
1. For v ≤ v₁ nothing changes, so P^t(v₁) = P^{t′}(v₁).
2. The coefficient of α in R(E_i,ξ,E_j,ξ) is α(Y_i,Y_j): only the components (A4) of the bivectors E_i∧ξ contribute. All other curvature terms are ≤ C(|β|+|ρ|+|σ|+|β̲|+|α̲|) ≤ CΩ^{−2}. With dt = Ω²dv/ξ⁴ they contribute bounded terms to dP/dv. So dP_ij/dv = (ξ⁴)^{−1}Ω^{−2}𝐚(Y_i,Y_j)+O(1).
3. 𝐚 = −𝓛X̂+(2ϖ−tr X)X̂ gives Ω^{−2}𝐚 = −𝓛(Ω^{−2}X̂)−Ω^{−2}tr X X̂. Along the geodesic d/dv = 𝓛+Ω²(ξ⁴)^{−1}(ξ³∂_u+∇_{ξ̸}), and Ω²∂_u(Ω^{−2}X̂), Ω²∇(Ω^{−2}X̂) are bounded. d(ξ,Y)/dv = O(|X|+Ω²) by Lemma 7. So
 P(v)−P(v₁) = −[(ξ⁴)^{−1}Ω^{−2}X̂(Y_i,Y_j)]_{v₁}^{v}+∫Ω^{−2}X̂·O(|X|+Ω²)dv+∫O(1)dv.
4. *Differences.* The equations for position, ξ, E in the variable v have length 2 and coefficients that differ by O(ε′) (Theorem A) and are Lipschitz in (u,θ). So these quantities differ by O(ε′). The O(1) terms are bounded polynomials in the components, 𝐛, 𝐫, β̲, 𝐚̲, X, Ω and derivatives; their differences are O(ε′) = o(ν_nε′). A term Ω^{−2}X̂·O(|X|+Ω²) has difference ≤ Cν_n(|X|+|X[t]|+Ω²)ε′, and |X|+|X[t]|+Ω² ≤ C(e^{−κ(u+v)}+v_n^{−1−δ}+ε) → 0 along the geodesic, since u is bounded. In the boundary term the difference of X̂ gives the main term. The differences of Ω, ξ⁴, Y, and of the position multiply |X|+|∇X|+|∂_uX| = o(1).
5. *Rank.* The Hilbert–Schmidt norm of (X̂(Y_i,Y_j))_{ij} does not depend on the orthonormal basis of ξ^⊥. For a unit vector Z ∈ TS put E = Z+(γ(Z,ξ̸)/(2ξ⁴))e₃. It is a unit vector, orthogonal to ξ, with E⁴ = 0 and Y = ξ⁴Z. Two such vectors, for orthonormal Z₁, Z₂, are orthonormal. So the norm is ≥ (ξ⁴)²|X̂|. ∎

### 7.2 Theorem for perturbations inside the hole
In (P) the constant C of item 2 is replaced by C_n with C_n = O(e^{κv_n/4}). The lemma of [Int] 4.2 and Theorems 2, 3 there use only dt/dv ≥ (C_nν_n)^{−1} and b_n²/(C_nν_n) → ∞, so their proofs do not change.

> **Theorem C (PROVED).** *Let g settle on Σ₀ to Kerr(M,a), 0 < |a| < M, in the sense of (2.1) with J ≥ J_*(a,M,C_R) derivatives, δ > 0. Let S be a set of seeds with compact closure whose geodesics end on CH = {v = ∞, u < u_f}. Let ε_n → 0 with ε_n²e^{κv_n/2} → ∞, for example ε_n = v_n^{−m}, m ≥ 2. Let g_n[t] be the solutions of Theorem B, or of Theorem B′ if data of that form are given. Then there are Z_n with μ(Z_n) → 0 such that for z ∈ S∖Z_n and all t, t′ ∈ [0,1]:*
> *(item 2) the geodesic crosses 𝒲 in g_n[t], with (C_nν_n)^{−1} ≤ dt/dv ≤ C_nν_n^{−1}, ν_n = e^{κv_n};*
> *(item 3) ‖P^t−P^{t′}‖_{L²(𝒲,dv)} ≥ |t−t′|b_n, b_n = c_nν_nε_n, with c_n → 0 as slowly as desired;*
> *(item 4) b_n²/(C_nν_n) → ∞.*

*Proof.* S is the union of increasing sets S_i on which the entry point into 𝓡 and the components there lie in a compact set and u_∞ ≤ u_f−1/i. On S_i Lemmas 7, 8 are uniform. Let i = i(n) → ∞ slowly. On 𝒲 the geodesic has θ(v) = θ_∞(z)+o(1). By (6.2) and (7.1), ‖P^t−P^{t′}‖_{L²} ≥ cν_nε′(|q(θ_∞)|‖χ′‖_{L²}−ϵ_n−o(1)); here ϵ_n contains the fixed number Ce^{−κR_*}. To make it small compared with |q(θ_∞)| outside a set of measure tending to 0, let R_* = R_*(n) → ∞ slowly. This is allowed: c, C, ε₀, and u_f do not depend on R_* (Theorem A). (For B′: λ = λ(n) → ∞ slowly.) q has finitely many zeros; among the rotated copies of q, for all but countably many rotation angles about a suitable axis, the set {z : θ_∞(z) is a zero of q} has measure 0, because disjoint sets of positive measure are countable. So μ{z ∈ S : |q(θ_∞(z))| < r} → 0 as r → 0. Remove r = r_n → 0 slowly. ∎


### 7.3 What closes and what does not

| item | status | reason |
|---|---|---|
| (a) comparison estimate ((F) of [Int] 6.1, Theorem A of [Slab]) inside the hole | **closes** | Theorem A, input Theorem 1. Loss: a constant. Linear in the size of the data difference |
| (H) from Σ₀ | **closes** | Theorem 1, with [DL], Theorem 4.24, for existence |
| (H) from the event horizon | **closes**, with standard input | Proposition 2. The hypothesis is settling *on* H⁺ in one gauge with J derivatives |
| (b) (P) for interior data, items 2, 3, 4 | **closes** | Theorem C, for pulses on an outgoing cone inside the hole; for Cauchy data of the form in Theorem B′ |
| (b) (P) for interior data, item 1 | **does not close** | the perturbed data must lie in one fixed space of Cauchy data on Σ₀ and tend to d there. This is (C) |

**Complete hypotheses of the strongest theorem without (C).** 0 < |a| < M; data on Σ₀ that satisfy (2.1) for one J ≥ J_*(a,M,C_R) and one δ > 0; seeds that end on {v = ∞, u < u_f}; ε_n → 0, ε_n²e^{κv_n/2} → ∞. Then the vacuum solutions g_n[t], which equal g for v ≤ v_n−1 and are changed by a free shear of size tε_n on one outgoing null cone in the window, satisfy items 2–4 of (P). Initial surface of g_n[t]: Σ₀∩{v ≤ v₁}, then the ingoing cone v = v₁ up to u = u_*, then H_{u_*}. It is achronal, but it changes with n.

**What exactly is needed from (C)** (not treated here):
> *For each n there are smooth vacuum data d_n[t], t ∈ [0,1], on Σ₀, equal to d for v ≤ v_n−1, which satisfy (2.1) uniformly for v ≤ v_n+1, tend to d in the topology of the data space, and satisfy W[t]−W[t′] = (t−t′)ε_n(d_λ+o(1)) on Σ₀∩𝒲, with (6.3), |X̂_{d_λ}(v,θ)| ≥ c|q(θ)| on a fixed v-interval, and |tr X_{d_λ}| ≤ C/λ.*

If the corrections that solve the constraints are smooth and of size O(ε/λ), they are allowed by (6.3). With (C), Theorem C and [Int], Theorem 2, give: data that settle in the sense of (2.1) and have an extension with continuous metric and L² connection, reached by a positive-measure set of geodesics ending on CH, form a meagre set. **CONDITIONAL on (C).**

**What exactly is needed from (E)** (not treated here): the same statement on Σ₀, or on H⁺ before Proposition 2, for a pulse that starts in asymptotically flat data. Since Theorem A has no lower bound on ε, a loss e^{−o(v_n)} in the exterior is admissible, and even e^{−cv_n} with 2c < κ/2 (with a sharper choice of C_n, 2c < κ).

**Pulse on the event horizon.** Not needed for (P) with interior data. The upper bound follows from step 3 of the proof of Proposition 2 applied to differences, then Theorem A: **OUTLINE**. A lower bound for the map from H⁺ to Σ₀ in a window: the argument of Proposition 6 applies in the gauge of Section 4.1, with the Killing field tangent to H⁺: **OUTLINE**, not used.

**Implication:** for interior perturbations the only open item is a statement about the constraint equations on one spacelike surface. **Verdict: good for the interior item; neutral for the full conjecture**, where (E) and the global statements stay open.

---

## 8. Independent check: the three most likely places for an error

**1. "No derivative falls on a difference outside the curvature pairs" (Lemma 1, Lemma 2).** If this were false, Lemma 3 would lose a derivative and Theorem A would fail.
- *Check by a second method.* The statement is the standard fact that, in a frame, the first Cartan equation, the second Cartan equation, and the Bianchi identity form a system without derivatives of the frame coefficients or of the connection on the right side, if one frame direction has a parallel frame. The dangerous equations of the double null system are ∇₃χ, ∇₄χ̲ (they contain ∇η, ∇η̲). They are *not* used in (S); instead ∇₄χ = −α+…, ∇₃χ̲ = −α̲+… are used. The price is that α, α̲ must be bounded for the background. This holds with the weights Ω⁴α and α̲ (Section 4, step 4).
- *Weights.* The script checks all 65 terms of the 15 equations of (S) that have a weight: the coefficient is Ω⁰, or Ω¹ with an angular derivative. A wrong weight would give a coefficient Ω^{−1}, which is not integrable.
- *Signs and factors.* The equations for tr X, ω̲, ϖ, Ω²ρ, and the Gauss equation are checked exactly on the Schwarzschild interior (script, part 2). This does not test the terms with η, χ̂, σ. For these only the structure is used, except in the adjointness of the pairs, which I checked from [DL] (3.6) in Lemma 3, step 3.
- *Coordinate derivatives of b.* The Lie derivative form of ∇₄ contains ∂b. With the trivialization I this term is contained in H, which has its own equation. With a coordinate-tensor formulation the step (5.3) would contain f·E_{i+1} without the factor Ω², and the iteration would fail.

**2. The rate λ does not depend on the number of derivatives (Lemma 3).** The iteration needs N > λ₂/κ with j+2N+4 derivatives, so a rate that grows with k would be circular.
- Coefficients that depend on k come only from commutators with the principal part: k∇⁰(ΩI) and k∇⁰b. The first has the factor Ω, the second is O(e^{−κs}+v^{−1−δ}) *only in co-rotating coordinates*. In the original angle φ_* the limit of b_K at the Cauchy horizon is a rotation; its commutator with ∇⁰^k is also harmless (it is antisymmetric), but the estimate would need an additional line.
- Both are absorbed by the bounded weight e^{μe^{−κs/2}}, not by λ.
- In mixed products the coefficient of the top-order term is a low-order norm, which is bounded by the bootstrap assumption by a number that does not depend on k. Lower-order terms are sources with the same exponential rate and do not change it.
- *Extremal control:* for κ = 0 the weight does not exist and N = ∞. Consistent with [Slab] 4.4.

**3. From sup bounds with growth to sharp decay (Section 4, steps 2–3), and u-integrability of χ̲.** Theorem A needs ∫sup_v|χ̲−χ̲_K|du < ∞, with derivatives.
- χ̲ has only a ∂_v-equation in (T). It is integrated from Σ₀ at fixed u. The data there are |u|^{−1−δ} because v ≈ |u| on Σ₀. All sources have the factor e^{−κs}, or are X·χ̲ with X integrable in v. So the decay in u is inherited from Σ₀. This is where δ > 0 is used; δ = 0 fails.
- The metric difference decays only like |u|^{−δ}. In the equation for χ̲ it appears as Ω²(K−K_K). Near Σ₀ it is (1+s)|u|^{−1−δ}. In the text this is covered because 𝖭^{κ/4} is measured with 𝖣 = |u|^{−1−δ} and a growing weight in s.
- The product X̂·χ̲̂ is used twice, once with X integrable in v (for χ̲), once with χ̲ integrable in u (for X). Both use the bootstrap assumption at the same order m, so no derivative is lost there.
- *Consistency with published bounds:* the result agrees with the weights of [DL] (4.24) and with [LS] (6.56), (6.34) for (q₋−3)/2 = δ. The pointwise rate |u|^{−1−δ} for χ̲ is stronger than theirs, because the hypothesis (2.1) is pointwise.

**Other points for a second reader.** (i) Proposition 2, step 2: signs in the energy identity for α̲ and the domain {s̄ ≤ S(v)}. This is the least detailed proof of this file. (ii) Theorem 1 replaces the energy estimates of [DL] by a shorter argument with loss of derivatives; only their existence theorem is used. A referee should check whether existence could also be taken from [L] and the continuation argument of Theorem A, step 0. (iii) Lemma 8, step 4: the O(1) terms.

---

## 9. Changes to earlier files (proposals; I did not edit them)
1. ESTABLISHED.md 6.3: "given decay bounds at rate v^{−1−δ}" can be replaced by "Theorem 1 of SLAB_FULL". The statement "the lost derivative falls on the background" is confirmed, with the exact terms ∇⁰_{δb}W and δ(ΩI)·∇⁰W. By the rule of that file a second independent source is still necessary.
2. [Slab] 1.2, (H): the bound for b−b_K is v^{−1−δ}, not only |u|^{−δ}. All ∂_u, ∂_v derivatives required there are not needed; angular derivatives are sufficient.
3. [Slab] 2.5: remove ε ≥ v_n^{−m₀} and |t−t′| ≥ 1/v_n. [Slab] 1.3: the restriction |t−t′| ≥ 1/v_n in (P) can be removed too.
4. [Slab] 3.2–3.3: fixed-frequency coefficients and the high-frequency expansion on the cone are not needed for Theorem B. For Cauchy data Proposition 6 replaces [Slab] Lemma 3.

---

## 10. Sources and what was read

| source | read |
|---|---|
| [DL] 1710.01722 | Sections 2, 3, 4, 13 (statements and proofs), 14 (first part), 15, Appendix A.4–A.8; the introduction on forthcoming work. Sections 5–12, 16: not read |
| [G] 2603.17911 | Sections 4.2–4.6, 6.1 (end), 6.2, 6.3 |
| [LS] 2604.04877 | Sections 4.1, 4.3, 6.2, 6.3 to Proposition 6.56 with proof |
| 1512.08260 | Theorem 7.1, Proposition 7.2 with proof |
| 1804.05438, 1512.08259, 2201.12295, 1311.4970, 1107.0898 | abstracts; 1107.0898 also through [DL], Proposition 15.3 |

No literature search for the method of Lemma 3 with descent (growth at top order, gain at low order) was made. Schemes of this type are common for quasilinear equations. **No priority claim.**
