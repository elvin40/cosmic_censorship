# Referee report: late slab near Kerr interiors, and the meagreness statement near rotating Kerr

31 December 2026. One referee (AI). No Lean check, no human reader.
Files refereed: SLAB_FULL ([F]), SLAB_INPUTS ([I]), SLAB ([Slab]), KERR_INTERIOR ([Int]), SCC_DENSITY ([Den]), SCC_WEAKFORM ([Weak]).
Sources: [DL] = 1710.01722, [Luk] = 1107.0898, [CD] = gr-qc/0301073, [MOT] = 2308.13031, [H] = 2606.28253, [LS] = 2604.04877. I opened the arXiv source of each and compared the statements that the files use. Of 1512.08259, 2201.12295, 1311.4970, 2104.11857, and 2609.40068 I read the abstracts only.
Scripts: `review_slab/check_eqs.py`, `check_cones.py`, `check_pulse.py`.

Verdict words: **holds** / **holds after repair** / **fails** / **not checked**.

## 0. Result

1. **The interior part holds.** [F] Theorem 1, Theorem A, Lemma 5, and Theorems B, C are correct in my reading. The repairs are small. I found no circular step.
2. **The meagreness statement for data given inside the hole holds** (Section 6.1). It uses published theorems and proofs in these files. It uses no 2026 preprint, no smallness, and no tail. One construction that the files cite as an outline is missing in it. I supply it (Section 3.2).
3. **The meagreness statement for asymptotically flat data near Kerr is not yet proved.** It is a correct reduction to [H], Theorem 13.1, and to three written outlines ([I] Lemmas 2, 3, 4). One of them, Lemma 4, fails as written at its error estimate. A standard repair exists.
4. **Both remaining conditions named by the authors can be removed.** [LS] Proposition 6.56 is not needed, because [F] Theorem 1 replaces it. The uniformity of the constants of [H] near a datum is not needed for the meagreness statement, because (P) can be applied at each datum directly (Section 3.4). It is still needed for the almost-every-pulse statement, [I] Theorem 3(c).
5. **The headline in the task is too strong in two places.** The proved form concerns extensions that a *positive-measure set of timelike geodesics* reaches, and the space of data is 𝒟_w (decay r^{−s}, all s < 3+ε₀), not the space of FULL_SCC_REDUCTION.

---

## 1. Table of links

| no. | link | verdict | reason or repair |
|---|---|---|---|
| 1 | [F] Lemma 1 (frame) | **holds** | derived again by another method, Section 2.1 |
| 2 | [F] Lemma 2 (Ω-weights) | **holds** | compared with [DL] (3.2)–(3.6); (T) checked on random metrics, Section 2.2 |
| 3 | [F] Lemma 3 (growth rate independent of k) | **holds** | Section 2.3 |
| 4 | [F] Lemma 4 (transport, gain e^{−κs}) | **holds** | Section 2.4 |
| 5 | [F] Section 4, steps 1–5; Theorem 1 | **holds** | Section 2.5. Existence from [DL] Theorem 4.24 is used correctly |
| 6 | [F] Proposition 2 (from the horizon) | plausible, **not checked** line by line | not used in the chain. [H] reaches r = 𝔪₀ inside the hole |
| 7 | [F] Theorem A | **holds after repair** (one line) | absorption in Lemma 3 needs C_Jϵ₁ ≤ 1, ϵ₁ ≥ Cv_n^{−1−δ}. Add "n ≥ n₀" or "\|u_f\| ≥ U(m)". The statement lists only ε ≤ ε₀ |
| 8 | [F] Lemma 5, Theorem B (cone pulse) | **holds** | Section 3.1 |
| 9 | [F] Proposition 6, Theorem B′ (Cauchy pulse) | **holds** | but (6.3) is a hypothesis |
| 10 | [I] Theorem 1 gives data with (6.3) | **holds after repair** | [I] 1.4 cites the outline [Slab] Lemma 3. Section 3.2 gives a construction |
| 11 | [I] Theorem 1 (C), steps 3, 4 (Kerr after the pulse) | **holds**, with cited input | The removal theorem of [CD] and its Brouwer lemma say what is quoted. I did not find the quoted sentence of their Corollary 5.11 by text search, so smooth extension by zero is not checked. Uniformity is clear: one fixed Kerr annulus after translation. The weighted theory at the annulus boundary was not checked again |
| 12 | [F] Lemmas 7, 8, Theorem C | **holds** | Section 3.3. For n-dependent patterns q_n see the repair there |
| 13 | [Int] Proposition 1, lemma of 4.2, Theorem 2 | **holds** | Section 4 |
| 14 | [Den] Section 2 (extension ⇒ finite tidal integral) | **holds** in the steps that I derived again (Section 4.4); the covering step was read only | |
| 15 | [I] (S′) from [H] Theorem 13.1 | **holds** | Section 3.5 |
| 16 | [I] Lemma 2 (cones to Σ) | **holds after repair** (outline) | the range r₊ ≤ r ≤ R is not treated. I checked it, Section 3.6 |
| 17 | [I] Lemma 3 (upper bound, exterior) | **holds** as an outline | Section 3.7. Exponents are right |
| 18 | [I] Lemma 4 (lower bound, exterior) | **fails as written** at "gives an error O(1/λ)"; holds after a standard repair, not written | Section 3.8 |
| 19 | [I] Theorem 2, step 2 ([MOT]) | **holds** | statement, Lipschitz bound, and persistence of regularity are as quoted. Charge change is quadratic plus the input difference |
| 20 | [I] Theorem 2, step 3 (arrival in the form (6.3)) | **gap** | passage from wave gauge to the [DL] gauge data on Σ₀ is one sentence. Section 3.8 |
| 21 | [I] Proposition 1 (reduction to a dense set) | logic holds; **not needed** | Section 3.4 |
| 22 | [I] Theorem 3(b) | reduction **holds after repair**; conditional | Section 6.2 |
| 23 | [I] Theorem 3(c) | **gap** without uniform constants of [H] | Section 4.5 |

**Implication:** the late-slab estimate is no longer the weak part of the program. The exterior crossing is. **Verdict: good.**

---

## 2. The decay input and Theorem A

### 2.1 Lemma 1, independent derivation
Let ∇₃ act on TS by ∂_u+χ̲^♯. The curvature of the connection of TS in the directions (u,A) is
 F_{uA} = ∂_uΓ_A−∇_Aχ̲^♯, and ∂_uΓ^B_{AC} = ∇_Aχ̲_C{}^B+∇_Cχ̲_A{}^B−∇^Bχ̲_{AC}.
So (F_{uA})_{BC} = ∇_Cχ̲_{AB}−∇_Bχ̲_{AC}. This is intrinsic and contains no χ. By the Codazzi equation it is β̲ plus χ̲·η. This is the statement for ĝ, with weight Ω. (Script: F_{uA} is exactly antisymmetric on random metrics.)
For (u,L): the antisymmetric part of ∇_A(Ω²(η−η̲))_B is Ω²(2 curl η+(η+η̲)∧(η−η̲)) up to the factor convention, plus the commutator [X^♯,χ̲^♯]. With curl η = σ+½χ̲̂∧χ̂ this is the statement for H. **Holds.**

### 2.2 Equations (T) and the weights
- `check_eqs.py`: random metrics of the form [DL] (2.1), **not vacuum**, exact rational arithmetic. The residuals of the equations for ∂_utr X, 𝓛tr χ̲, ∂_uX̂, and 𝓛η equal fixed constants (1, 1, 1, −1) times the components tr Ric_S, tr Ric_S, the trace-free part of Ric_S, and Ric(L,e_A). So these four equations hold in vacuum with all coefficients. This covers the terms with η and χ̂ that the authors did not test ([F] 8.1).
- [DL] (3.2)–(3.6) agree with [F]. ω̲ cancels in ∂_uX and in ∂_u𝐚. The four Bianchi pairs are adjoint with the weights 1:2, 1:1, 1:1, 2:1.
- *One difference equation derived again.* From ∂_utr X = −tr χ̲ tr X+Ω²S, S = 2(−K+div η+|η|²):
  ∂_uδtr X = −tr χ̲′δtr X−tr X δtr χ̲+Ω²(e^{2δϕ}S′−S).
  The coefficient of δtr χ̲ is the background X = O(e^{−κs}+v^{−1−δ}). All terms with more derivatives (δK: two of δI; ∇δη) have Ω². This is the form used in Lemma 4, Theorem A step 2, and Lemma 5.

### 2.3 Lemma 3, and where the derivative is lost
- In (S) the only derivatives are Ω𝒟 on curvature, and 𝓛 = ∂_v+∇⁰_b+H𝖩. Subtraction gives 𝓛′δq = (terms in δ)−∇⁰_{δb}q−δH𝖩q. The derivative ∇⁰ falls on q of the **unprimed** solution. The same holds for δ(ΩI)·∇⁰W. With k derivatives on δ one needs k+1 on W. **The claim that the lost derivative falls on the background is correct.** It is correct because α and α̲ are kept as unknowns. In (T) alone it is false (Ω²∇δη).
- k-dependent coefficients of V = ∇⁰^kδ come only from [∇⁰^k, Ω′I′·∇⁰] and [∇⁰^k, ∇⁰_{b′}]. The first has Ω′ ≤ Ce^{−κs/2}. The second has ∇⁰b′ = O(e^{−κs})+ϵ₁. [DL] (A.47) gives the decay of the *coordinate derivatives* of b_K for all orders, so the co-rotating angle is a convenience, not an extra hypothesis.
- −w′ = (λ+½μκe^{−κs/2})w is right. λ₀ = 2C(Λ)+4 does not depend on k. μ depends on k and costs a constant. Lower orders enter as sources with the same weight. **Holds.**
- The equation for ϖ contains 𝓛ω̲. After substitution it has Ω²ρ and products only. No hidden derivative.
- All Kerr bounds with every number of angular derivatives are in [DL], Appendix A (source labels r.th.higher.order, gamma.Kerr.bounds, b.Kerr.bounds, Om.der.Kerr.bounds, Kerr.der.Ricci.bound). α, α̲ of Kerr are not listed there; smoothness of Kerr up to the Cauchy horizon gives them.

### 2.4 Lemma 4
- In 𝓛′δ(χ̲,ω̲), δX has the coefficient χ̲ = O(e^{−κs}+|u|^{−1−δ/2}). The large constant κ/2 in ω̲ does not appear, since only ∇ω̲ and δω̲ occur. The equation for ω̲ has no ω̲ on the right side.
- e^{−κs}w_{ρ+κ} = w_ρ, and ∫w_ρ ≤ w_ρ/ρ. So two derivatives buy one factor e^{−κs}. The coefficient of 𝖭_j^ρ on the right is small by μ (Kerr part) and by |u_f| (decaying part). In step 4 the coefficient of δχ̲ is of order one, but step 2 has already made δχ̲ small. The order of the steps matters, and it is correct.
- 𝖣(u) = |u|^{−1−δ} increases in u, so it leaves the u-integral. Data at v ≥ |u|+C_R are ≤ CD₀𝖣(u). **Holds.**

### 2.5 Section 4, steps 1–5
- *Order count.* Lemma 3 needs J/2+3 ≤ m−3 = J−7−2N, that is J ≥ 4N+20. J ≥ 4N+30 suffices. The bound needs N > λ₂/κ and N does not depend on J. **Not circular.**
- *Step 2.* λ₂ → κ/4 by N applications of Lemma 4, each with two derivatives. Correct.
- *Step 3, decay of χ̲.* The Ω² terms are ≤ Ce^{−κs}e^{κs/4}𝖣(u), and δη is ≤ Ce^{κs/4}𝖣(u) in C^{m+1}. X′·δχ̲ has the v-integrable coefficient X′. δX·χ̲_K has e^{−κs}. So ‖δ(χ̲,ω̲)‖_m ≤ CD₀|u|^{−1−δ}, **with the full rate of the data**. The decay in u comes from v ≈ |u| on Σ₀. I agree. δ > 0 is used for ∫|u|^{−1−δ}du < ∞.
- *Step 3, δX.* (3.1) gives v^{−1−δ}. The product X′·δχ̲ is treated by Gronwall's inequality in u. Correct.
- *Existence.* [DL] Theorem 4.24: "for every δ > 0, C_R ∈ (−∞,+∞)", constants independent of the final v, u_f ≤ −1. The hypothesis is the L² and L^∞ norm with τ^{1/2+δ}, five derivatives. Rate v^{−1−δ′} satisfies it for δ < δ′. The use in [F] is correct.

### 2.6 Theorem A
The bound (5.3) with (5.2) and N > λ₂/κ closes. j ≥ 2N+20 is sufficient for (B′). [DL] Proposition 15.3 (from [Luk]) gives existence on the full length of 𝒲 for a short u-step, and so does its mirror image. In the Cone case the cone data are free: Ω, b, and the conformal class can be prescribed on H_{u_*}, because the angles are transported from it along ∂_u.

### 2.7 [LS] Proposition 6.56 at a slower rate (item 1 of the authors)
- The statement of [LS] has data weights q₋−2 on the horizon and conclusions with |u|^{−(q₋−3)/2}. In the parts of its proof that I read (statement, remarks, Step 1, start of Step 2) only (q₋−3)/2 > 0 is used. The places where q ≥ 7 enters by name are in Sections 7 and 8. Higher angular derivatives are treated by one sentence ("in an identical manner").
- **It is not needed.** [F] Theorem 1 gives what Sections 5–7 of [F] use. The files should delete it from the list of inputs.

---

## 3. Pulses

### 3.1 Lower bound, leading term
On the cone γ[t] = ψ²γ(e^{tεh}·,·) and 𝓛_Lγ = 2γX^♯ give X̂[t]−X̂[t′] = ½(t−t′)ε∂_vh₀+O(ε′(|X|+|H|+‖b‖₁+ε)). By Raychaudhuri δtr X is smaller by the same factor. For u > u_* the equation ∂_uδX̂ = −½tr χ̲′δX̂−½χ̲̂′δtr X+r is an ODE at fixed (v,θ) in the frame I. Its integrating factor lies in [e^{−C},e^{C}], because ∫|χ̲|du ≤ C. ∫|r| ≤ C(e^{−κR}+v_n^{−1−δ})ε by Theorem A. So **|δX̂| ≥ ε′(c|∂_vh₀|−o(1)) up to the Cauchy horizon, with no loss in v_n**. Correct. Consistent with ν_n = e^{κv_n}: ∫Ω^{−4}|X̂|²Ω²dv ≈ ε²e^{κv_n}.

### 3.2 Missing construction for Cauchy data on Σ₀ (repair of link 10)
Theorem B uses initial surfaces that change with n, so it does not enter the category argument. Theorem B′ does, but needs data with (6.3). [I] refers to an outline. The following construction closes this.
1. Let C be the cone u = u_* of [I] Theorem 1, just before Σ₀. Let w₂ solve the linearized equations on exact Kerr, zero for v ≤ v₁, with cone shear h₂ = λ^{−3}q(θ)χ(v−v_n)sin λ(v−v_n) and unchanged Ω, b on C. All components, also 𝐚 ~ ∂_v²h₂, are O(1/λ) on C. The linear form of Theorem A gives O(1/λ) in the whole region, in every C^k(S²).
2. Put w = 𝒦²w₂, 𝒦 = ∂_v−∂_u. Since 𝒦 is a symmetry of Kerr, w is a solution, zero for v ≤ v₁. Its second primitive is w₂. The first primitive 𝒦w₂ has X, ∂_vX₂ ~ 1/λ, and its other listed components are O(1/λ) by the equations. So **(6.3) holds by construction**.
3. On C: X̂_w = ½∂_v³h₂+O(1/λ) = −½qχcos λ(v−v_n)+O(1/λ), tr X_w = O(1/λ).
4. Prescribe on C for the nonlinear problem the conformal class, Ω, and b of g changed by tε times those of w. The null constraints give the rest, with error O(ε(v_n^{−1−δ}+ε)). Then [I] Theorem 1 applies, and Proposition 6 applies from C onward.
`check_pulse.py` tests this device on a scalar equation with a decaying potential: sup|w₂| = O(1/λ), and the arriving pulse differs from the initial one by 0.196, 0.075, 0.034 for λ = 4, 8, 16.
With this step [Slab] Lemmas 1–4 are not used anywhere for interior data.

### 3.3 Theorem C, Lemmas 7 and 8
- I repeated the computation of Lemma 8: only e_A∧e₄ parts of E_i∧ξ meet α; Ω^{−2}𝐚 = −𝓛(Ω^{−2}X̂)−Ω^{−2}tr X X̂; the errors are o(1)ν_nε′. The rank argument with E = Z+(γ(Z,ξ̸)/2ξ⁴)e₃ is right.
- *Repair for Cauchy pulses.* The angular pattern that arrives, q_n, depends on n (rotation by b_∞v_n, transport from C or from Σ). One needs sup_n μ{z : |q_n(θ_∞(z))| < r} → 0. This holds if the zeros of q_n avoid the countably many atoms of the image measure of μ under θ_∞. Rotate q for each n; sup_pμ(θ_∞^{−1}(B(p,r))) → 0 away from atoms. One sentence is missing.

### 3.4 Uniformity of the constants of [H] (item 2 of the authors)
[H] Theorem 13.1 gives ε and d for a neighborhood, but it states no uniform bound of high norms of h. The authors are right that this is not a stated conclusion. **For Theorem 3(b) it is not needed:**
1. Let d ∈ 𝒱, *not* necessarily Kerr near infinity. The hypothesis (13.1a,b) allows a remainder in H_b^{∞,3+ε₀′}, so it covers h ∈ 𝒟_w with w = 3+ε₀ > 3+ε₀′. A boosted 𝔭 is removed by a change of the slice near spatial infinity (rescaled Cauchy stability in {|t| ≤ cr}), as in [I] Lemma 5. A shifted center has order r^{−2}, which the index set 𝓔₀ allows.
2. So (S′) holds at d with constants that depend on d. [I] Theorem 2 is stated for each d ∈ 𝒟_w with (S′). So (P) holds at each d ∈ 𝒱.
3. [Int] Theorem 2 asks for (P) at each bad datum and for no uniformity. The conclusion is Theorem 3(b).
The dense set 𝒴, Proposition 1, and condition (ii) can be deleted. This is also what [I] Corollary 4 says for large data.

### 3.5 (S′) from [H]
(13.2) and the list of rates in [H] are as quoted: t_*^{−2−ε} for bounded r ≥ 𝔪₀, r^{−1}(t_*/r)^{−2−ε} in the near cone, t_*^{−1}log t_* between, r^{−1} near null infinity, all with H_b^∞ regularity. The vector fields ⟨u⟩∂_u, r∂_r, and rotations give ∂h = O(r^{−1}⟨u⟩^{−1}log+r^{−2}). A term r^{−1}log r at null infinity would also be harmless: at bounded u one has r ≈ v_n, and its slab integral is O(v_n^{−1}log²v_n). Region r₁ ≤ r with r₋ < 𝔪₀ < r₁ < r₊ is included. **Holds.** [S] and Klainerman–Szeftel fix the number of derivatives first, so the remark of [I] on them is correct.

### 3.6 Lemma 2 of [I], the range r₊ ≤ r ≤ R
The proof there is for large r. The cones of [DL] are normalized at r = r₊ (θ_* = θ there), not at infinity as in Pretorius–Israel. Their outward extension could have caustics. It has none: on Kerr sin θ = sin θ_*·cd(aI(r)|sin²θ_*), and dθ/dθ_* ≥ r₊/(r₊²+a²)^{1/2} > 0.70 for all r > r₊ (`check_cones.py`, five values of a up to 0.999M; numerical, not a proof). Near Kerr this persists on the compact range. The cones arrive at large r with a fixed angular displacement of order one. This costs nothing, as [I] says for the memory.

### 3.7 Lemma 3 of [I]
E_k(0)^{1/2} ~ εv_n (area v_n²), ∫W dt ≤ C, ∫E^{1/2}dt ~ εv_n². So m > 2 closes the bootstrap, and the response at bounded r is ≤ Cεv_n, with an exponent that does not depend on k. The Poincaré inequality in the slab, the sign of the flux at v = v_n+1, and the wave gauge relative to g are standard. No contradiction found. Not written in detail: compatibility of the initial gauge with δ = 0 for v ≤ v_n−1, and the moved outer boundary.

### 3.8 Lemma 4 of [I] and the arrival on Σ₀: the weakest part
- **Failing line.** "The energy estimate gives an error O(1/λ) relative to the pulse." With one corrector A₁ the source has relative size λ^{−1} in L², but its k-th derivatives have size λ^{k−1}. A pointwise bound of ∂h needs k ≥ 2 more derivatives. So the bound obtained is Cλ^{k−1}, not C/λ, and λ is large.
- **Repair 1.** Use M ≥ k+1 correctors A_1,…,A_M. The source of each contains r^{−2}×rotations and W-terms, integrable along the slab uniformly in n, with all derivatives by (S′).
- **Repair 2.** Use T²w₂ as in 3.2. On the slab [□_g,T] contains ∂_tg only. For r ≤ v_n/4 one has |u| ~ v_n and |∂_tg| ≤ Cr^{−1}v_n^{−1}log v_n; for r ≥ v_n/4 use (2.1). So the commutator tends to 0 in L¹ along the slab. This uses the conclusion of [H], and not only (S′).
- **Gap.** Theorem B′ needs the arriving difference in [DL] gauge on Σ₀ in the form (6.3) for w, w′, w″. [I] says only "the transport of Lemma 4 applies" and refers to [Slab] Lemma 1, which is an outline. One must write: the change from wave gauge to double null gauge on Σ₀ is an algebraic expression in h and first derivatives plus tangential primitives, and it commutes with 𝒦 up to o(1).
- I expect all of this to be true. The leading transport equation, the focusing factor v_n, and the ratio of the quadratic term (εv_n² → 0) are correct.

---

## 4. Logic of the genericity statement

### 4.1 Space and topology
- 𝒟_w: Kerr_𝔭+h, seminorms r^{s+j}|∂^jγ|, r^{s+1+j}|∂^jk| for all j and s < w; near Kerr w = 3+ε₀. It is a Baire space. The class contains the data for which [H] proves stability with all derivatives.
- FULL_SCC_REDUCTION 1.1 uses the weights r^{1+j}, r^{2+j}. Family 264 uses the same type of class (p₁₀, tails O(r^{−1})).
- **The inclusion 𝒟_w ⊂ 𝒟 is continuous, but 𝒟_w is not dense in 𝒟, and meagre sets do not pass between the two in either direction.** So Theorem 3(b) says nothing about generic data in 𝒟. It is a statement of the conjecture *for the smaller class 𝒟_w with its own topology*. The conjecture has no canonical topology, so this is a legitimate version, but the headline must name the space.
- *What is lost:* all data with a tail slower than r^{−3−ε₀} after subtraction of Kerr_𝔭. In 𝒟 the replacement of a far part by Kerr is not a small change, and settling with a rate is not known for generic data.
- For a class with o(r^{−σ−j}), ½ < σ < 1 ([Den] 1), exact-Kerr ends are dense, but the constants of [H] are then not uniform along the approximation. Proposition 1 of [I] does not apply there.

### 4.2 Openness
{μ(O∩{J > K}) > ημ(O)} is open: the certificate uses a compact set of seeds and s₀ < T, thus a compact part of the development. **No uniformity up to the Cauchy horizon is needed.** The hypersurfaces do approach the Cauchy horizon as K → ∞, but each K uses one compact region. For 𝒟_int, whose surface Σ₀ has a boundary, the same proof works inside the domain of dependence. The good set is a G_δ and is not claimed to be open. **Holds.**

### 4.3 Density for every datum
The set of bad data is E = ∪E(O,K). The argument is by contradiction: E(O,K) dense in U implies U ⊂ F(O,K); take d ∈ U∩E(O,K), then perturb d. (P) is a bound for *differences*, and the lemma of [Int] 4.2 bounds the diameter of {t : J ≤ K}. So the size of the tidal integral of d plays no role: a large J_d cannot cancel for more than a small set of t. Data outside E need no perturbation. d_n[0] ≠ d after the window ([I] Theorem 1) is harmless. Counting: J > K on ≥ (7/8−o(1))μ(O), and F(O,K) allows at most ¼μ(O). **Holds.** (P) is used only at data that settle; the perturbed data need not settle.

### 4.4 From a large tidal integral to "no extension"
- I derived the critical estimate of [Den] 2.2 again. Endpoint and density variations give the first-order term l(1−l)∂_μΓ^μ_{αβ}v^αv^β+(1−2l)γ·v. Ric = 0 turns it into γ·v ∂_l(l(1−l)F), whose integral is 0. The remainder is quadratic in Γ. So ∫Δ ≤ C∫|Γ|². With Raychaudhuri this gives the tidal primitive in L². I read the covering and all-scales steps, and I did not derive them again.
- What follows is: *if a positive-measure set of seeds in S(d) reaches ∂M in the extension (with bounded chart velocity), then J < ∞ on a positive-measure subset*. This is the definition of E in [Int] Theorem 2.
- **Missing for the simpler headline.** Suppose an extension has one boundary point that is the end of one timelike curve with v → ∞, u → u_∞ < u_f. The files do not prove that a positive-measure set of geodesics that end on {v = ∞, u < u_f} reaches the extension. Near the point the exit chart gives a positive-measure set of geodesics that reach ∂M, but their final values of u must be < u_f. C⁰ extensions are not unique, so continuity of u in the chart is not automatic. Either prove this lemma, or keep the words "reached by a positive-measure set of timelike geodesics".
- **Other parts of the Cauchy horizon.** Nothing is proved for u ≥ u_f(d), and u_f(d) can be very negative. The lower bound itself continues along the horizon wherever (H) persists. For small two-ended perturbations of Kerr, [DL] announce the full bifurcate horizon; this is not used and not published. The past direction near Kerr follows by time reversal, if the data at the other time end satisfy the same hypotheses.

### 4.5 Almost every pulse ([Int] Theorem 3)
- For 𝒟_int it holds: the choice of small pulses changes D₀ and the parameters by a summable small amount, so one u_f serves all partial sums.
- For [I] Theorem 3(c) it does not follow as written. After each pulse the constants in (S′) for the new datum come from a new application of [H], without a uniform bound. So u_f could tend to −∞ along the sequence, and the seeds of S(d′) could leave S(d′[t₁…t_n]). Here item 2 of the authors is necessary.

---

## 5. Consistency with known results

| result | relation |
|---|---|
| [DL], C⁰ extendibility | consistent, and necessary. The metric difference is O(ε); only Ω^{−2}X̂ is large. The claimed class (C⁰ metric with L² connection) is strictly smaller than the class of C⁰ extensions. The bad data and the generic data both have C⁰ extensions near timelike infinity |
| exact Kerr; symmetric solutions | they are bad data. A meagre exceptional set is consistent with them |
| linear theory (1512.08259, 2201.12295) | consistent. Those results need lower bounds of a tail on the horizon and conclude for one solution. Here no tail is assumed and the conclusion is generic only |
| 1311.4970 (weak null singularities) | consistent: continuous metric, Christoffel symbols not in L² near any point |
| Gurriaran; [LS] | they conclude for each datum with a tail, in the Lipschitz class. Neither contains the other |
| extremal limit, a = 0 | κ → 0 or no Cauchy horizon: N → ∞. No uniformity is claimed. Consistent |

**September 2026 manuscripts (family 264; I used LIT.md 2.2 and the notes in ../kerr_w1s, not the manuscripts).**
- Their Theorem 1.2: smooth *two-ended* data in a small ball p₁₀ < ε, *any* future extension with C⁰ metric in W^{1,2}_loc, meagre.
- In content, the near-Kerr statement here is **contained** in theirs for two-ended data: smaller class of data, only the horizon near timelike infinity, only extensions reached by many geodesics. In logic neither implies the other, because the topologies differ (4.1). The other end may be arbitrary here.
- **Not contained in theirs:** the interior theorem 6.1 (no closeness to Kerr on a Cauchy surface, every rate v^{−p}, p > 1), and the conditional statement for large data with (S′).
- No conflict found. The note in ../kerr_w1s claims all W^{1,s}, s > 1, which is a stronger exclusion than L² for s < 2. The present method uses ℐ, which is tied to L².
- Both routes are unrefereed. They share the idea "late pulse and category", and use different exterior inputs. So the agreement supports the statement, but not independently of the idea.

---

## 6. What I would sign

### 6.1 Interior data (in my reading complete, after repairs 3.2, 3.3, and "n ≥ n₀" in Theorem A)
> *Let 0 < |a| < M vary, p > 1 fixed, and let 𝒟_int be the space of smooth vacuum data on Σ₀ = [1,∞)×S² that approach the data of Kerr(M,a) on {u+v = C_R} with sup τ^s|∂^jh| < ∞ for all j and s < p. The set of d ∈ 𝒟_int whose development has a future extension with continuous metric and L²_loc connection, reached by a positive-measure set of timelike geodesics that end on the Cauchy horizon {v = ∞, u < u_f(d)}, is meagre in 𝒟_int.*

| input | type |
|---|---|
| [DL] Theorem 4.24, equations (3.2)–(3.6), Appendix A | published theorem |
| [Luk] Theorem 1 ([DL] Proposition 15.3); [CD] Section 3 and Section 5 | published theorems |
| [F] Theorem 1, Theorem A, Lemma 5, Proposition 6, Lemmas 7, 8 | proved in the files; checked here |
| construction of the pulse data | [I] Theorem 1 with Section 3.2 above |
| [Int] Theorem 2, [Weak] 4.1 | proved in the files; checked here |
| [Den] Section 2 (from a public repository) | proof checked by the authors; critical step checked here |

Weakest link in 6.1: [Den] Section 2, because its proof is in unrefereed notes, and the covering step was not derived again here.

### 6.2 Asymptotically flat data near Kerr (reduction only)
> *Assume [H], Theorem 13.1, and [I], Lemmas 2–4 with the arrival statement of Section 3.8. Then for 0 < |a₀| < m₀ there is an open set 𝒱 ⊂ 𝒟_w, w = 3+ε₀, of data close to Kerr(m₀,a₀) on r ≥ m₀, in which the data with an extension as in 6.1 (u < u_f(d)) form a meagre set.*

| input | type |
|---|---|
| everything in 6.1; [MOT] Theorem 1.3 | published, or proved in the files |
| [H] Theorem 13.1 | unrefereed preprint, 339 pages |
| [I] Lemmas 2, 3 | outline, correct in my reading |
| [I] Lemma 4 and Theorem 2, step 3 | outline, **needs repair** |
| [LS] 6.56; uniformity of [H]; density of 𝒴 | **not needed** |

**Single weakest link of the whole chain:** [I] Lemma 4 together with Theorem 2, step 3: the pulse must arrive on Σ₀ in the [DL] gauge in the form (6.3), with constants independent of n. After it, the dependence on [H].

I would not sign: the headline without "reached by a positive-measure set of timelike geodesics", without the name of the space 𝒟_w, or with the words "through the Cauchy horizon" in general.

## 7. Decision
- **(i) comparison estimate: closes** (upper and lower bound, inside the hole).
- **(ii) interior item near Kerr: closes for data given inside the hole; does not close yet for asymptotically flat data** (reduced to one preprint and one unwritten arrival estimate).

**Implication:** entry 6.3 of ESTABLISHED.md states "extendible data near timelike infinity are meagre near subextremal rotating Kerr". It should say: proved for interior data; for asymptotically flat data conditional on [H] and on the arrival estimate, in 𝒟_w. **Verdict: good for the interior item, neutral for the full conjecture.**

## 8. Smaller corrections
1. [F] Theorem A: add the condition on n (link 7).
2. [F] 7.3: the remark "with (C)" is met by [I] Theorem 1 with Section 3.2. The file asks for data equal to d only for v ≤ v_n−1; this agrees.
3. [I], table of inputs: replace "[Slab] Theorem A, Lemmas 1–4" by [F]; delete the [LS] row and the uniformity clause in (b); keep the clause in (c).
4. [I] Theorem 3: delete the use of 𝒴 in (b), or keep it as a second proof.
5. [Slab] 4.3 (S_ext) and Lemma 2 there are superseded.
6. [Int] 1, row K1′: rate v^{−1−δ} from Σ₀ is now [F] Theorem 1.

## 9. Not checked
[F] Proposition 2 line by line; [DL] Sections 5–13; the proof of [H]; the exponential-weight estimates and the extension by zero of [CD] on the annulus inside the hole; printed theorem numbers of [CD] and [MOT] (I read TeX sources, not the compiled papers); [Den] Section 2, covering and all-scales steps; the text of the three manuscripts of family 264; full texts of 1512.08259, 2201.12295, 1311.4970, 2104.11857, 2609.40068.
