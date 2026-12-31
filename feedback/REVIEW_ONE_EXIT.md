# Referee report and completion: ONE_EXIT.md (2026-12-31)

One referee (AI), one session. The referee did not write ONE_EXIT.md. **The repairs in Part 1 and all of Part 2 are new and have no second reader.**
Read in full: ONE_EXIT with its script, ESTABLISHED, REVIEW_CLAIMED, CSIGMA_NEAR, CSIGMA_LINEAR, REVIEW_REVERSE, REVIEW_ENCLOSED, KASNER_MODE, FAMILY. In part: TOP_DOWN_4 (1, 2, 3.1 to 3.3), REVIEW_TOWERS (1, 2), FULL_WCC_REDUCTION (1, 2), MODULI (Proposition 3), EXACT_CATALOGUE (2).
Script: `review_one_exit/check.py`, `check.log`. The author's script was rerun; its output is identical to the log.
[OE] = ONE_EXIT, [Near], [Lin], [KM], [Fam], [RT], [RR], [T4] as in [OE]; [RC] = REVIEW_CLAIMED.
Levels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL**; **CITED**; **OUTLINE**; **FORMAL**; **OPEN**.

## 0. Verdict

**Theorem 1 of ONE_EXIT holds after repair. It may enter the ledger in the form 2.4 below.**

| no. | result | level |
|---|---|---|
| 0.1 | The proof (cone for differences of two ends, position ζ fixed once, dimension count) is correct. Eight repairs are needed. None changes the statement for m, N | Section 1 |
| 0.2 | **(H3) is false for g_ε = F(ε,0), ε ≠ 0**, against [OE] Section 1. There is an isometry that fixes O and P and does not commute with K. A weaker hypothesis (H3′) is true there and sufficient | SYMBOLIC, 1.2 |
| 0.3 | The gap "(K)" (local Killing data) is closed: for 𝒟 with an asymptotically flat end, and for X_R when the trace is in int B_R, no density theorem is needed | PROVED, 1.4 |
| 0.4 | The gap "(R)" (late-forming ends in X_R) is **real**. It is removed by a change of the data space: Kerr slice plus terms that decrease faster than every power | OUTLINE, 1.5 |
| 0.5 | N > m cannot be replaced by N ≥ 1 (Gowdy). It is a sufficient condition and **not a necessary one** | 1.6, 2.2 |
| 0.6 | **Echoing limits:** the theorem is written out, with multipliers in place of rates | PROVED, same inputs, 2.1 |
| 0.7 | **N = m without neutral modes, nondegenerate end: the conclusion of Theorem 1 is false** (all nearby data keep the end) | PROVED, same inputs, 2.2 |
| 0.8 | **Kasner (−1,2,2)/3: the conclusion is true at the level of a formal normal form.** N = m = 3, but the five neutral modes give at least one further condition. Nearby ends leave, for generic data | FORMAL reduction with exact coefficients; parts PROVED, 2.3 |

**Plain meaning.** The new instability theorem is correct after repairs. A collapse that settles to a self-repeating pattern is destroyed by typical small changes, if the pattern has more growing disturbances than directions in which it can slide. At the simplest example the two numbers are equal. There we found a slower effect that also destroys the pattern.
**Implication:** the first positive case of M4′ is sound. The hard part is unchanged: nobody can show that a visible pattern has enough growing disturbances. **Verdict: good for the method, neutral for the conjectures.**

---

# PART 1. Referee

## 1.1 Table of steps

| step of [OE] | verdict | reason or repair |
|---|---|---|
| 1, (H3) | **fails for g_ε; repaired** | 1.2 |
| 1, orders σ ≥ k₁ | holds after repair | 2.1 item 1 claims closeness in C^{k₁+1}. The tower topology H^{2+σ′}, σ′ < σ = k₁, gives C^{k₁} only. Use C^{k₁}, or take σ ≥ k₁+2 |
| 1, 𝒦 compact, S-invariant | holds after one addition | Slices could be strongly boosted. By (T3) the proper time from q₀ to O is ≥ c s₀, so q₀ is in a compact part of int P/K, and so is q₁. The geodesic q₀q₁ has length ≥ c s₀ and bounded rapidity against U₀ ([RT] Lemma A (ii), step 1). So the boost is bounded. The limit tower ends at O, since q_j is within C s_j of O, uniformly |
| 2.1 Lemma 1 | holds | (N2): two pieces of g₀ with equal data and the same end differ by an isometry with f(P) ⊂ P. The homothety ratio is 1, since the data are not rescaled. T must be a multiple of log(1/θ) |
| 2.1, [Near] 2.6 at base order k₁ | **holds with the corrected range** | [RC] 1.1 reads "s ≥ s₁", s₁+1 ∈ (k\*,k₀). Base order k₁ is s = k₁−1 ≥ s₁. The rate c+(s−s₁)ϱ′ is better than at s₁. The drift repair [RC] 1.3 uses only order k₀+1 of Ψ, so it holds at order k₁ also. The stronger (N2) of [RC] costs nothing: closeness is available on each fixed range of τ |
| 2.2 spectral splitting | holds | L_X intertwines the semigroups and Riesz projections. ‖L_Xg₀‖ controls X modulo Killing fields ([RC] 2.3), so the projection of the closure is a finite-dimensional space of gauge solutions. M can contain modes that violate the constraints; see Lemma 3, item 2 |
| 2.2, Q with neutral modes | holds | only e^{3λ₁T/4} > e^{λ₁T/4} is used |
| 2.3 Lemma 2, item 1 | holds after repair | "𝒢 commutes with H" → "H normalizes 𝒢" (1.2). Choose 𝒴, m, β, w invariant under 𝒢 |
| 2.3 Lemma 2, item 2 | **holds after repair** | exp(Y), □Y = 0, keeps the wave gauge only to first order. Take the slice data of exp(Y) and restore the gauge by the choice of ∂_τg_{0a}, as in [Near] 2.5. This is algebraic, so no derivative is lost. Y is in a finite-dimensional space of smooth fields, so (2.5) of [Near] is unchanged |
| 2.3 Lemma 2, item 3 (the 𝔨₊ part) | **holds** | ζ ↦ Ad(H^{−1})ζ expands 𝔨₊, also with Jordan blocks and complex weights. If no start kept \|ζ_j\| ≤ Cε for j ≤ J, the exit map would retract a ball to its boundary. Y_j is continuous in the start, so the argument applies. Then J → ∞ by compactness |
| 2.3 Lemma 3, items 1, 4 (derivatives) | **holds, domains now stated** | 1.3 |
| 2.3 Lemma 3, item 2 | holds after rewording | Write w = v+O(ε)H, v in the space V_k of the linear constraints and gauge conditions. P and Q are read from v. Components on modes outside V_k are ≤ CεH at *each* stage. They are estimated again at each stage and not propagated |
| 2.3 Lemma 3, items 3, 5, 6 | hold | Y is a Lipschitz function of u in E_k. The term L_{Y−Y′}g₀ is in M^g, zero in W, and enters H with C\|w\|. Constants: T, then Λ ≥ 8C₁C and ≥ max‖φ_i‖ in E_{k+2}, then ε |
| **2.4, "no adjoint problem is needed"** | **holds** | Stage j₀ is fixed by x. The region between Σ and S₀ is compact, so Cauchy stability holds in both directions of time and in C^∞. x′ depends on 𝒪 and a₀ on x′, but neither j₀ nor V does |
| 2.4 Lemma 4, items 1, 3 (Killing data on A) | **conditional as written; repaired** | 1.4 |
| 2.4, (2.5) | **repair** | (2.5) fixes the data (h,k) only. Another choice of lapse and shift changes φ_i by a decaying gauge field of size \|a\|, which enters Q. Then Q ≤ P can fail at j₀. Repair: give y_a on Σ_{w₁} the lapse and shift of φ_i. This is a choice of coordinates |
| 2.5, item 1 | **repair** | The charts of (N) for y_a may depend on a in an uncontrolled way: their differences are not in the finite-dimensional group. Repair: use one chart Ψ of x′ for all y_a on the slab j₀. (N1) holds for y_a in Ψ with 2ε, and Ψ is within r₁ ≤ ε of the end's own chart. The scheme of [Near] can start from Ψ. So the first centered chart is Ψ∘R∘exp ζ∘exp X |
| 2.5, "rotate so that R = 1" | holds after repair | Different a have different R(a). Compose the whole sequence of charts with R^{−1}: Ψ∘exp(Ad_Rζ)∘exp(Ad_RX). This is again a centered sequence |
| 2.5, (2.6), (2.7) | **hold** | exp(ζ)\*u−exp(ζ′)\*u = O(ε)\|ζ−ζ′\|. At j₀: P ≥ c\|a−a′\|, Q ≤ O(ε)(…), H ≤ C\|a−a′\|. For each a one good end is chosen, no matter which |
| 2.5, item 4 | **holds** | a is a Lipschitz function on a subset of ℝ^m. The sizes of a₀ and r₁ do not matter, only the dimension |
| Order of constants | **holds** | g₀,𝐩,k → T → Λ → ε,r₁ → V → j₀,B → x′ → a₀. The large constant of x′ enters only through C_{x′}a₀ ≤ ε |
| **Corollary 1 (meagre)** | **holds** | rederived. For x ∈ Z in the interior of Z, each y near x has a tower in B̄_l ⊂ B(𝒯) that stays in V from j₀ on. This contradicts Theorem 1. Completeness of the data space is not used |
| 3.1, 3.3 | hold, one gap | 1.6 |
| 3.2 Proposition 1 | outline in the file; proved in 2.2 without neutral modes | the parenthesis "or tangent to a smooth family" stays OUTLINE |
| **3.4, Kasner u > 1: N ≥ 4 > 3** | **holds** | rates (2u−bu²−c)/D rederived; 1, x₃, x₃² and x₂ (u < 2) or x₃³ (u > 3/2). Gauge-invariant leading terms are independent. (H1), (H2) hold ([RC] 1.7), and (H3) holds |
| **3.4, F(ε,c): N ≥ 3 > 1** | **holds, for all 0 < c < c\*** | [Fam] has the second mode at three exact pairs. I checked its equation as an identity in (ε,k) for both signs (`check.py` 7). The rate (1−k)/3 is positive. The mode counts twice (real dimension). Still used from [Fam]: reconstruction of the metric from Φ, and the list of Killing fields |
| 3.4, Kasner (−1,2,2)/3: N = m = 3 | holds | given [KM] Theorem 1 |
| 3.5 | "stable if ∂₁n ≠ 0 and the Hessian is invertible" is **not correct** | the Hessian belongs to neutral modes, and their nonlinear dynamics decides (2.3) |
| 4 Theorem 2, (i) ⇒ (ii) ⇒ (iii) | holds | (iii) ⇒ (i) stays OUTLINE (return from charts to towers with fixed 𝐩) |
| 5.1 Proposition 2 | not refereed | not used |
| 5.3 | (K) closed; (R) real | 1.4, 1.5 |

## 1.2 (H3) fails for g_ε
> **Fact [SYMBOLIC].** *On F(ε,0) the map f: (r,φ,σ) ↦ (r, −φ+ε log r, −σ−r²/2) (|x| fixed, orientation of φ as in `check.py`) is an isometry. It fixes O and P, exchanges the two poles of N, and f_\*K = K ± (2ε/3)∂_φ.*

So f does not commute with K if ε ≠ 0. [OE] considers only multiples of ∂_σ.
> **(H3′)** *The isometries f of g₀ near the end with f(P) ⊂ P form a compact group 𝒢, and the flow of K normalizes 𝒢.*

- True for g_ε: 𝒢 is generated by the rotations and f, 𝒢 ≅ O(2), and H_T^{−1}fH_T = (rotation)∘f. True for F(ε,c), c ≠ 0: f_\*K−K = a∂_σ, and a = 0, since K+a∂_σ preserves P only for a = 0. True for Kasner.
- *Sufficient.* An average over 𝒢 of a K-invariant function is K-invariant, because K normalizes 𝒢. So the weights of [Near] exist. The transitions have the form H∘R_j, and products of these stay in H^j𝒢. **[Near] (N2) must be read with this larger group too**, if it is applied to towers near g_ε.

## 1.3 Domains in Lemma 3
Lower orders in [Near] Lemma 2 live on larger domains, but the error of the low norm needs the high norm. This looks circular. It is not, by outflow. Let c′T > 0 be the gain of domain over one stage, and take a < b < a+c′T.
1. P, Q = norms on Σ_b in E_k. H = norm on Σ_a in E_{k+2}.
2. The solution on Σ_b at the end of the slab depends on data in Σ_{b−c′T} ⊂ Σ_a. So w(T) = S(T)w(0)+O(ε)H on Σ_b.
3. H_{j+1} ≤ ¼H_j+C₁‖w_j‖_{E_k(Σ_b)}, from the weights at s = k+1 ≥ s₁. Intermediate orders are interpolated on Σ_b∩(past domain).
4. The coefficients of the equation for w contain ∂²u′. They must be in H^{k+1}, so u′ in E_{k+3}. Available: E_{k₁−2} = E_{k+6}. ∎

## 1.4 The perturbation without the hypothesis on Killing data
Let ψ = Σa_iφ_i, corrected to solve the linear constraints of x on Σ_{w₂}, and cut off in A. The error e is supported in A. One must solve 𝒫h = −e with h = 0 on Σ_{w₁}.

> **Lemma 4′ [PROVED, given the weighted theory of Corvino–Schoen and Chruściel–Delay].**
> *(i) Let S₀ be connected with an asymptotically flat end, x ∈ 𝒟. Then h exists in the class of 𝒟 (h = O(r^{−1}), k = O(r^{−2})), for every x.*
> *(ii) Let x ∈ X_R, and let the closure of the trace of P lie in int B_R. Then h exists with h equal to the derivative of a change of the Kerr parameters outside B_R. So y_a ∈ X_R, for every x.*
> *In both cases the nonlinear correction is O_{x′}(|a|²) and vanishes on Σ_{w₁}. One may take x′ = x.*

*Proof.* Let E = S₀∖Σ_{w₁}. Tensors that vanish to infinite order at ∂E are used, with exponential weights. The range of 𝒫 is closed, and the cokernel consists of the elements of ker 𝒫\* on E in the dual class.
1. *(i)* Use h = O(r^{−1−η}), 0 < η < 1, plus χ·(linear solution with charges δE, δP). The dual class permits only bounded elements of ker 𝒫\*. They are asymptotic to translations, or they vanish. The pairing with 𝒫(χh_{E,P}) = O(r^{−4}) is the boundary term a·(δE,δP) at infinity, since the inner boundary gives nothing. It is not degenerate. So the sum is onto.
2. *(ii)* F = E∩B_R. Let α ∈ ker 𝒫\* on F. It is smooth up to ∂B_R. The data are smooth and Kerr outside. So at ∂B_R the jet of α satisfies all conditions 𝓛_α∇^iRm = 0 of the Kerr metric, which is analytic. So α extends to a Killing field of the Kerr exterior (Nomizu; the exterior is simply connected). For mass ≠ 0 it is a combination of ∂_t and rotations. The pairing with the derivative of the Kerr slices in (M,J), cut off inside ∂B_R, is a δM−b·δJ up to factors. This is not degenerate. Mass 0 means flat data (positive mass theorem) and no end.
3. The inverse function theorem applies in the same spaces. ∎

- The support of y_a−x is then not compact in 𝒟. If compact support is wanted, the original Lemma 4 and Beig–Chruściel–Schoen are needed.
- **Closed Σ:** cokernel elements on S₀∖Σ_{w₁} have no charge at infinity to cancel them. Theorem 1 holds at each x that is a limit of data without Killing data on A. For compact manifolds without boundary their theorem on the absence of global Killing data treats constant tr K, and gives only an open collection near such data otherwise ("the general case remains open"). *So the condition remains for closed Σ.*
- *Quotation check.* Theorem "Tmain" of [gr-qc/0403042](https://arxiv.org/abs/gr-qc/0403042) reads as quoted in [OE], with ℓ₀(3) = 6 and the hypothesis 𝒦(M) = {0}. The asymptotically flat theorem uses weights r^{−β}, β ∈ (0,1]. Smoothness up to and across the boundary is Corollary C6.11 of [gr-qc/0301073](https://arxiv.org/abs/gr-qc/0301073): *"(δK,δg) can be smoothly extended by zero across ∂M"*. The author cited only its abstract.

## 1.5 Late-forming ends in X_R
**The gap is real.** If the trace of P has points outside B_R, a perturbation in X_R must be supported in B_R (up to Kerr parameters). One needs more than m independent restrictions of the N coefficient functionals to B_R. They solve the dual equation. Zero data in B_R give zero in the double cone D(B_R) only, and unique continuation from there is not available. I have no argument, and gluing does not help: the exterior is exactly Kerr.

**Repair by a change of space [OUTLINE].** Let X_∞ = smooth vacuum data on ℝ³ that differ from a member of a fixed finite-dimensional family of Kerr slices by a tensor that is O(r^{−p}) with all derivatives, for every p. Topology: Kerr parameters and all weighted seminorms. It is a closed subset of a Fréchet manifold, so it is a Baire space.
1. *Density.* ∪_{R′}X_{R′} is dense in X_∞ for its topology. The Kerr gluing theorem of Chruściel–Delay (label Tkerrio in the TeX source of gr-qc/0301073, read) gives data that agree with x for r ≤ R′ and with a Kerr slice for r ≥ 4R′, smooth if x is smooth, under parity and a timelike momentum (true here). The error at R′ is O(R′^{−p}) for all p, and so are the correction and the change of parameters. *The last sentence is read from their method and is not quoted.*
2. *Theorem 1 in X_∞.* In the scheme of 2.5 every y ∈ 𝒪 is good. Choose x′ ∈ 𝒪∩X_{R′} with R′ so large that the trace is in int B_{R′}. Apply Lemma 4′ (ii). So **no condition (R) is needed**.
3. *Chain.* W1 ({Λ_R > A} open) uses (X1) to (X3) of FULL_WCC_REDUCTION only. (X3) for decaying data is quoted there from Christodoulou–Klainerman and Klainerman–Nicolò. M1′, (C_σ), M4′ must then be *stated* in X_∞.
- **Price:** X_R is a thin subset of X_∞. A generic statement in X_∞ says nothing on generic data of X_R for fixed R. For X_R itself, Theorem 1 covers only ends with trace in int B_R.

## 1.6 The counterexample to "one growing mode ⇒ exit"
Source read: Ringström, [Ann. of Math. 170 (2009) 1181](https://annals.math.princeton.edu/2009/170-3/p04), text of the journal PDF.
- Definition 3: *"Assume 1 < v_∞(θ₀) < 2 for some θ₀ … If ∂_θq₂(θ₀) ≠ 0, then θ₀ is called a nondegenerate true spike."* Lemma 22: equivalent to q_{θθ}(θ₀) ≠ 0, where Q → q and q_θ(θ₀) = 0.
- Proposition 3: *"𝒢_{l,m} is open in the C²×C¹-topology on initial data"*. Theorem 2: 𝒢 is dense in the C^∞ topology. Proposition 4: near such data v_∞(θ) ∈ (0,1)∪(1,2) for all θ.

*Correspondence, rederived.* In the class the growing twist modes are e^PQ with Q ~ (θ−θ₀)^i, i ≥ 1 (i = 0 is a linear change of the torus coordinates). The rate in log t is 4(v−i)/(v²+3). So **N(v) = number of integers i ≥ 1 with i < v, and m = 1** (∂_θ; the two torus Killing fields act trivially in the class).

| v | N | m | prediction | Ringström |
|---|---|---|---|---|
| (0,1) | 0 | 1 | no exit | open set |
| (1,2) | 1 | 1 | end persists if ∂_θ of the mode coefficient (∝ q_{θθ}) is ≠ 0 | nondegenerate true spikes: open set |
| (2,3) | 2 | 1 | exit, nongeneric | excluded on the open dense set 𝒢 |

- **So the criterion agrees with the published theorem on both sides of v = 2.** The use of the coefficient q_{θθ}(θ₀) as Λ_x is exact by Lemma 22. The refutation of "one growing mode ⇒ exit" holds.
- *Small gap:* Proposition 3 does not say that v_∞ at the spike depends continuously on the data. This is needed for "stays in the same small V". With V = neighborhood of the compact Kasner arc v ∈ [1+δ,2−δ] it is not needed for the limit, but uniformity from a fixed stage is still not quoted. 2.2 gives it with the family version (OUTLINE).
- *Scope:* T³, inside the symmetry class. The author states this.

---

# PART 2. Completion

## 2.1 Echoing limits
**Setting.** g₀ = e^{−2τ}ĝ(τ,y), vacuum, not homothetic, regular center, ĝ smooth on ℝ×Σ_{2w₀}. H₁ = the generator of the homotheties that preserve P, modulo isometries: H₁\*g₀ = e^{−2Δ}g₀, H₁(τ,y) = (τ+Δ,f₁(y)), Δ > 0. The set of ratios of homotheties is a closed subgroup of ℝ. It is not ℝ, since g₀ is not homothetic. So the minimal Δ exists. An echo with a reflection is included through f₁. Λ = the circle of phases.
- **(H1_Λ), (H2_Λ)** of [Near] 2A. **(H3′)** with H₁ in place of the flow of K.
- 𝔨 = Killing fields of g₀ on the end. A = Ad(H₁^{−1}) acts on 𝔨. **m = real dimension of 𝔨₊ = the generalized eigenspace of A with |eigenvalue| > 1.** Under (H3′) no eigenvalue has modulus < 1, and modulus 1 occurs only in Lie 𝒢.
- S₁ = linear evolution over one period in wave gauge, pulled back by H₁ and rescaled, on E_k. **N = real dimension of the generalized eigenspace of S₁ with |multiplier| > 1, in the solutions of the constraints, modulo gauge.**

**Which symmetries of the orbit are counted.** Shift of the phase, g₀ → e^{2r}g₀, has multiplier 1. It is physical but only a choice of the unit of length. It does not enter N or m. It is removed as follows.

> **Theorem E [PROVED, inputs as Theorem 1].** *Let g₀ be echoing with (H1_Λ), (H2_Λ), (H3′), and N > m. For each 𝐩 with σ ≥ k₁+2 there is an open V ⊃ 𝒦 = {𝐩-towers realized in g₀, all phases, end O}, such that the conclusions of Theorem 1 and Corollary 1 hold.*

*Proof.* Only the changes are given.
1. *Compactness.* 𝒦 is a bundle over the circle of phases of the sets in Theorem 1. It is compact and S-invariant. In Lemma 1 two pieces with equal data differ by an isometry of (g₀,e^{2r}g₀), that is a homothety of ratio e^r that maps P into P. By minimality of Δ it is H₁^i∘R, R ∈ 𝒢. So the phase of the limit piece is determined modulo Δ, and (N2) holds on each fixed range of τ. This includes the range [0,T₁+1] that [RC] 1.1 requires.
2. *Essential radius.* The weights of [Near] Theorem 2 are functions on Λ×T\*Σ. Over one slab they give ‖S₁^ih‖_{E_k} ≤ C₀e^{(γ_k+δ)iΔ}‖h‖_{E_k}+C_i‖h‖_{E_{k−½}}, γ_k = the supremum in [Lin] (2.1) over the invariant measures on 𝒯_Λ. By the argument of [RC] 2.2, r_ess(S₁) ≤ e^{γ_kΔ} < 1 for k > k\*(Λ). So M (multipliers of modulus ≥ e^{−δΔ}) has finite dimension, and its elements are smooth. T = iΔ, i large. The one flow direction in Λ×S\*Σ has no further effect.
3. *Rescaling mode.* 2g₀ is a solution of the linear equations. In wave gauge its class spans a line with multiplier 1. Put M^e = M^g+ℝ·[2g₀]. In Lemma 2 let the transitions be
 (E1) Θ_{j+1} = Θ_j∘H₁^i∘exp(Y_j), scale s_{j+1} = e^{−iΔ−r_j}s_j, (Y_j,r_j) ∈ 𝒴×ℝ,
 and demand that the M^e component of u_{j+1} is 0. The map (Y,r) ↦ L_Yg₀+2rg₀ is an isomorphism onto M^e: if 2rg₀ = −L_Yg₀ with r ≠ 0, then Y generates homotheties of every ratio, against the minimality of Δ. So the implicit function theorem applies, |r_j| ≤ C|u_j|.
4. **After (E1) every deviation u_j is taken against the same ĝ at the same phase.** So the difference of two ends sees one fixed operator S₁^i, also if the accumulated scales Σr_j and Σr′_j drift apart. The coefficients of the equation for w depend on τ periodically and are identical for both solutions.
5. *The 𝔨₊ part.* ζ ↦ A^iζ expands. A change of scale acts on ζ by the identity: the Killing fields of g₀ and e^{2r}g₀ are the same. Brouwer's theorem as before.
6. *Lemma 3.* W = E_k/M^e. The rescaling error (r_j−r′_j)·2g₀ is 0 in W, plus O(ε)H. λ₁ is replaced by log|μ₁|/Δ, μ₁ = the smallest multiplier with |μ| > 1. All other multipliers with |μ| = 1, also with Jordan blocks (for example a family of orbits with varying period, whose block over [2g₀] disappears in W), are in Q.
7. *End.* The first chart is Ψ∘exp ζ∘exp X with a factor e^{2r(a)} of the scale. (X,r) is a Lipschitz function of the data and ζ by the normalization. (2.7) is unchanged. So a depends only on ζ ∈ ℝ^m, and the good set has dimension ≤ m < N. ∎

- If a gauge shift of O has multiplier e^{Δ}, it is in M^g and not counted, as before.
- *Scope.* (H1_Λ), (H2_Λ) and N are not known for any echoing vacuum example. In the round scalar model the analog m = 0, N = 1 agrees with the published numerics of critical collapse. No claim is made for it here.
- *Not covered:* limit sets that are not one orbit. For a hyperbolic set there is no fixed M^e to normalize along the unstable directions inside Λ.

## 2.2 N ≤ m without neutral physical modes
Λ_x: 𝔨₊ → ℝ^N is defined by the linear evolution along x: Λ_xZ = lim of the P component of the solution that starts with L_Zu_{j₀}, divided by the growth cocycle on the first space of (2.1). It is onto if and only if for some j₁ the image of a subspace L ⊂ 𝔨₊, dim L = N, satisfies the cone condition (2.4) and P is injective on it.

> **Proposition 2 [PROVED, inputs as Theorem 1].** *Let all physical modes have Re λ ≠ 0. Let x have a good end, and let Λ_x be onto. Then every y near x has a good end near that of x. So the conclusion of Theorem 1 is false at x, and the data with an end that stays near g₀ contain an open set.*

*Proof.*
1. For y near x and ζ ∈ L small, start charts Ψ∘exp ζ∘exp X, normalized by (2.3). Over the finite time j₁−j₀ the differences u_j(y,ζ)−u_j(y,ζ′) solve linear equations whose coefficients are close to those along x. So for |ζ| ≤ ϱ₀ and y near x they satisfy (2.4) at j₁, and P_{j₁} ≥ c₁|ζ−ζ′|, c₁ = c₁(x) > 0.
2. By Lemma 3, item 5, (2.4) persists with factor ≥ 4 as long as both solutions stay in the region |u| ≤ C₂ε. So at each stage the set {u_j(y,ζ)} is a graph over an open set of the P-space.
3. For y = x, ζ = 0 is good. At stage j₁ the graph for y covers the ball |P(u)−P(u_{j₁}(x))| ≤ ½c₁ϱ₀, if y is near x. At later stages keep only the ζ with P-distance ≤ min(ε,½c₁ϱ₀) from the orbit of x. The next graph covers this ball again, because P expands by ≥ 4 and errors are ≤ CεΛP+(contracted part). So the sets of admissible ζ are nested, compact, and not empty.
4. For a ζ in the intersection, P stays ≤ Cε. Q contracts strictly, since there is no neutral mode, and H contracts up to Q+P. So the deviation stays ≤ C₂ε for all stages. The end is good. ∎
- *Return to towers.* The end has a tower with parameters slightly larger than 𝐩, and with 𝐩 itself if the tower of x satisfies the closed conditions strictly.
- With neutral modes, item 4 fails: Q can drift. If all neutral modes are tangent to a compact family of vertices with the same N, m, and hyperbolic transversally, the same proof should work with a moving reference vertex [OUTLINE]. This is the Gowdy case (neutral: v).
- **So for N ≤ m the answer is not decided by N and m alone.** Without neutral modes it is decided by Λ_x: onto gives persistence. With neutral modes their nonlinear dynamics decides. *If Λ_x is not onto at x, a perturbation can make it onto, so one cannot expect exit at generic data when N ≤ m and no neutral mode exists.*

### A version of Theorem 1 that counts neutral modes
> **Theorem 1′ [PROVED, inputs as Theorem 1].** *Let N₀ = real dimension of the generalized eigenspace with Re λ = 0 in the physical modes, and let 𝓕 be a smooth i-parameter family of vertices through g₀ with (H1), (H2), (H3′) and compatible 𝔨₊ (dimension m on 𝓕). If N+N₀ > m+i, the data with an end that converges to a member of 𝓕 near g₀ at an exponential rate in log scale are meagre.*

*Proof.*
1. Fix η > 0 rational, and consider ends with |u_j| ≤ Ce^{−ηTj} from stage j₀ on, u_j = deviation from the limit member g_e of the same end. For fixed C, η, j₀ this is a closed condition. Countably many sets suffice.
2. Let P′ = component of w̃_j = u_j−u′_j with Re λ ≥ 0 modulo M^g, and Q′ the rest. Use a norm in which S(T) contracts the neutral part by at most e^{−ηT/4}. The equations of two ends with limits g_e, g_{e′} differ by O(e^{−ηTj})|e−e′| beyond the terms of Lemma 3. So with P′ ≥ C|e−e′| at the start, Q′ ≤ P′, and H ≤ ΛP′, one has P′_{j+1} ≥ (e^{−ηT/4}−CΛεe^{−ηTj})P′_j, and the cone persists.
3. So P′_j ≥ ce^{−ηTj/3}P′_{j₀}, but P′_j ≤ 2Ce^{−ηTj}. Contradiction. So |a−a′| ≤ C(ε|ζ−ζ′|+|e−e′|) on good parameters.
4. The perturbations now span the space of dimension N+N₀. The good set is a Lipschitz image of a subset of ℝ^{m+i}. ∎

At Kasner (−1,2,2)/3: **N+N₀ = 3+5 = 8 > 3.** *So data with an end that converges to this vertex at an exponential rate are meagre.* Along g_ε, ε ≠ 0 (i = 1, m = 1): N ≥ 1, N₀ ≥ 5 near ε = 0, and 6 > 2.
(For g_ε near ε = 0: the eigenvalues continue those of Kasner. c and the exponent pair stay at rate 0, because F(ε,c) and its reflection are families of vertices, and (1−k)/3 = 0 at c = 0.)

## 2.3 Decision for Kasner (−1,2,2)/3
**The question.** N = m = 3. By Λ_x alone an end would persist: a good end is a point with n = ∂₂n = ∂₃n = 0, and Λ_x is onto if ∂₁n·det(∂_i∂_jn) ≠ 0. But the matrix (∂_i∂_jn) is a neutral mode, and 2.2 does not apply. Its nonlinear dynamics must be computed.

**Neutral modes** (rate 0, dimension 5, [MODULI] Proposition 3): n quadratic: matrix (ε+C), ε scalar, C trace-free symmetric; and d, a trace-free symmetric change of exponents in the (2,3) plane, with C, d ∈ ℝ² ≅ ℂ. Units: S = ε|x|²+c(x₂²−x₃²) of [Fam], ε and C divided by 3.

**Two families of vertices.** F(ε,c), and its image F⁻ under the reflection x₁ → −x₁. They are isometric, but they lie differently against Kasner.
> **Fact 1 [SYMBOLIC].** *The tangent of F(0,c) at c = 0 is not a pure twist mode. Its part even in x₁ is, modulo gauge, the rotated change of exponents δp₂₃ = c/3.* So **F: d = JC, F⁻: d = −JC** at first order (J = rotation by 90°).

*Remark.* The statement "the three twist modes are tangent to F" ([Cat] 0.6, [OE] 3.5) needs this correction for c ≠ 0.

**The equations to third order.** The equations are equivariant under rotations, x₁ → −x₁ ((ε,C) odd, d even), and x₂ → −x₂ (ε, J odd). So the only quadratic terms are ε′ ~ ⟨d,C⟩, C′ ~ εd, d′ ~ εC. The coefficients follow from exact solutions:
- *Kasner, u > 1:* rates of x₃², x₂x₃, x₂² are 2e−3e², −3e², −2e−3e² up to O(e³), e = |d| [SYMBOLIC]. This fixes all terms linear in (ε,C).
- *F and F⁻ are stationary up to rotation*, with relative frequency 4ε/3 on spin 2 ([Fam] 4.2 and Fact 1.2 above, in agreement). This fixes the coefficient of εC in d′, all terms on F, F⁻, and the freedom of coordinates (d → d+const·εC).
- One coefficient of third order remains, ⟨C,d⟩C in d′. It is fixed by the exact transversal rate (1−k)/3 = 2c²/3+… of [Fam]. The value is 6.

> **Normal form [FORMAL; coefficients SYMBOLIC].** With Δ = |d|²−|C|², up to terms of fourth order:
>  (K) ε′ = 2⟨d,C⟩−3εΔ, C′ = 2εd−3ΔC, d′ = −2εC+6⟨C,d⟩C.
> With A_± = C∓id (complex notation) and Z = A₊Ā₋:
>  (K′) A₊′ = 2iεA₊+(3/2)Z(A₊+A₋), A₋′ = −2iεA₋+(3/2)Z̄(A₊+A₋), ε′ = −Im Z+3ε Re Z.
> F is {A₋ = 0}, F⁻ is {A₊ = 0}, and the Kasner circle is {ε = C = 0}.

At second order all orbits are bounded: ε²−|C|², |d|²+ε², and ⟨d,JC⟩ are conserved. **So the decision is made at third order.**
> **Fact 2 [SYMBOLIC].** *Along (K)*
>  (K1) **d/dτ log|A₊A₋| = 6|C|² ≥ 0.**

*Consequence for (K).*
1. *A₊A₋ = 0:* the orbit is a member of F or F⁻. Codimension 2.
2. *A₊A₋ ≠ 0 and the orbit stays in a small ball:* |A₊A₋| increases to a positive limit, so ∫|C|² < ∞ and C → 0. The limit points have C ≡ 0, so εd = 0, d ≠ 0, ε = 0. The orbit tends to the Kasner circle, u > 1. There one neutral direction grows (rate 2e, x₃²). So these orbits form a set of codimension 1.
3. **All other orbits leave a fixed ball.** NUMERICAL: 60 of 60 random starts of size 0.1 leave the ball of radius 0.3; a start on F stays.

*Fourth order terms.* F, F⁻, and the Kasner circle are exact families and stay invariant. So the error in (K1) contains only terms with a factor |C|²R, εR|C||d|, or ε²|d|², R = size. Add 𝒩·ε⟨d,C⟩ with a large constant 𝒩: its derivative contains +2𝒩ε²|d|². So log|A₊A₋|+𝒩ε⟨d,C⟩ is still increasing for small R. This uses that g_ε has exactly rate 0 on (C,d).

**Count for the full problem.**

| ends that stay near Kasner (−1,2,2)/3 | independent conditions | free positions | removed by | level |
|---|---|---|---|---|
| limit Kasner, u > 1, near 1 | N ≥ 4 | m = 3 | Theorem 1 | PROVED |
| limit F(ε,c) or F⁻(ε,c), c ≠ 0 | N ≥ 3 | m = 1 | Theorem 1 | PROVED given [Fam] |
| limit g_ε, or Kasner (−1,2,2)/3 itself, at an exponential rate | 6 resp. 8 | 2 resp. 3 | Theorem 1′ | PROVED |
| any other behavior in a small V | – | – | none exists for (K) | **FORMAL** |

> **Decision.** *For Kasner (−1,2,2)/3 N = m, and the conclusion of Theorem 1 nevertheless holds, subject to one step: the reduction of the vacuum equations near this vertex to the five neutral amplitudes, with errors of fourth order. Given this step, the data with an end that finally stays in a small V are meagre. A stable open set does not exist there.*

- **Why the symmetry orbit does not absorb everything.** Three positions absorb the three growing modes. The slow growth of the neutral amplitudes gives a fourth condition, and no position is left for it.
- *The step that is not written:* after centering, project on the neutral space, and show that the stable and unstable parts are bounded by the square of the neutral amplitudes. The time scale is ~R^{−2} in log s, so errors of fourth order must be summed over this time. The differentiated terms are controlled by H as in Lemma 3. I expect no new idea, but it is not a proof.
- *Difference from Gowdy, 1 < v < 2.* There the neutral mode v moves along a family with constant N = m = 1, and nothing grows on it. At u = 1, N jumps from 3 to ≥ 4 along the Kasner circle and changes on F also.
- All these ends are hidden. **This decides a test case and nothing for censorship.**

## 2.4 Final theorem
> **Theorem (one exit) [PROVED after repair; inputs: [RC] Theorems A and B, [RT] Lemma A, Lemma 4′].**
> *Let g₀ be a nonflat vacuum vertex with regular center, homothetic with (H1), (H2), (H3′), or echoing with (H1_Λ), (H2_Λ), (H3′). Let N = the real dimension of the growing smooth modes (Re λ > 0, resp. |multiplier| > 1) modulo gauge, and m = the real dimension of the Killing fields that move the vertex (expanding weights). Let N > m, k > k\*, k₁ = k+8, σ ≥ k₁+2. Data space: 𝒟 with an asymptotically flat end, or X_∞; or X_R for ends with trace in int B_R; or closed Σ at limits of data without local Killing data.*
> *For each 𝐩 there is an open V ⊃ 𝒦, dependent on g₀ and 𝐩 only: if 𝒯 ∈ Γ(x) stays in V from stage j₀ on, there are a neighborhood B of 𝒯 and y_k → x such that each 𝒯′ ∈ Γ(y_k)∩B leaves V after stage j₀. The data with an end that finally stays in a smaller V′ are meagre.*
> *N ≥ 1 is not sufficient (Gowdy true spikes, N = m = 1). If no physical mode is neutral and Λ_x is onto (so N ≤ m), the conclusion is false at x. N > m is not necessary in general (2.3, formal).*
> *Examples: Kasner u > 1; F(ε,c), 0 < c < c\*. All are hidden.*

*Orders.* k₁ depends on g₀, and k\* → ∞ along the Kasner circle and for c → c\*. So one fixed σ does not serve all vertices. Use the form with bounds of all orders ([RR] 4.1), where the level may depend on x.

## 2.5 What remains of M4′
**M4′ (signed form of [RR] 3.3, with Definition 1 of [T4] as reworded in REVIEW_ENCLOSED 7; version A for weak censorship).** *Let x have a near unenclosed TIP with a tower. Then there are (𝐩,β), l, m₀, j₀, one tower 𝒯 ∈ Γ_{l,m₀}(x), an open V ⊃ ω(𝒯) with S^j𝒯 ∈ V for j ≥ j₀, a neighborhood B, and y_k → x such that each 𝒯′ ∈ Γ(y_k)∩B satisfies (a) S^j𝒯′ ∉ V for at least one j ≥ j₀, or (b) an enclosure (admissible of scale < 1/m₀; in version A any outer trapped region, with l alone) meets P_𝒯′∩I⁺(q′_l).*

The theorem gives (a) for every tower in B. After it, M4′ has to be proved only for x at which **every** unenclosed near end with a tower is of one of these types:

| no. | content | status |
|---|---|---|
| 1 | **ω(𝒯) consists of towers of one homothetic or echoing vertex, (H1), (H2), (H3′) hold, and N ≤ m.** For m = 0: a linearly stable or neutral unenclosed vertex | **OPEN. This is the instability statement proper.** To prove: *each unenclosed nonflat vacuum vertex or periodic orbit has N > m.* No method |
| 2 | One vertex, 0 < N ≤ m or N = 0, with neutral modes | the nonlinear dynamics of the neutral modes decides; 2.3 is a model computation. For an unenclosed vertex m ≥ 1 is not known to occur |
| 3 | ω(𝒯) is not one orbit (families, connecting orbits, chaotic sets) | OPEN. Needs a splitting of the linear cocycle over ω(𝒯) with an unstable part transversal to it and to gauge |
| 4 | (H1), (H2), or (H3′) fail for ω(𝒯): trapped null rays, mean blueshift ≥ 1, noncompact isometries | OPEN |
| 5 | the tower has bounds only at orders below k₁+2 | belongs to (C_σ) or (C_∞) |

- **The number of assumed statements does not change.** M4′ is a theorem on a class of limit sets in which no unenclosed member is known.
- For the stable naked vertex of the sigma model the theorem does not apply (N = 0). This is the required result.

---

## 3. Where this report is most likely wrong
1. **2.3, reduction to five amplitudes**, and the claim on fourth order terms. The coefficient 6 rests on [Fam] (2.2) and 4.3. *Support:* the unit c/3 follows from two independent computations (Fact 1, and the frequency 4ε/3), and with 6 the system takes the form (K′), which was not put in.
2. **Lemma 4′**: the weighted theory with infinite-order decay at an inner boundary and powers at infinity is a combination of two published settings. I did not find it as one printed statement. Item 2 uses extension of a jet through ∂B_R.
3. **1.5**: density of ∪X_{R′} in X_∞ is read from a method.
4. 2.1, item 3: the class of 2g₀ in wave gauge.

**Not checked:** [OE] Proposition 2, 4 (iii) ⇒ (i), Section 8 beyond the quotations named; the metric reconstruction in [Fam] 4.3; the continuity of v_∞ at spikes. *Prior work:* one web search for the criterion N > m; found only stability of finite codimension for profiles without symmetry. **No claim of novelty.**

## 4. Changes needed in ONE_EXIT.md

| place | change |
|---|---|
| 0.1, 0.8, 4 item 1 | "condition needed for the proof" is right; add that it is not necessary in general |
| 0.6, table 3.4 | delete "at the three pairs where [Fam] is symbolic; elsewhere NUMERICAL": the mode identity holds for all (ε,k) |
| 0.7, 3.5 | replace "OPEN" by "exit, given a formal reduction (REVIEW_ONE_EXIT 2.3)"; delete "stable if … invertible" |
| 0.10, 5.3 (K) | closed for 𝒟 (asymptotically flat) and X_R; open for closed Σ |
| 5.3 (R) | keep; state the chain in X_∞ |
| Section 1 | (H3) → (H3′); σ ≥ k₁+2 |
| 2.1 item 1, 2.3 items 1 to 3, (2.5), 2.5 item 1 | repairs of 1.1, 1.3 |
| Section 4, echoing | replace by Theorem E |

**One line: holds after repair. It may enter the ledger as "reviewed" in the form 2.4; Sections 1.4, 2.1, 2.2 are new and have one reader; 2.3 may enter only as a formal result.**
