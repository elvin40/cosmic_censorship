# Inputs (C) and (E) of SLAB.md: localized pulses inside the hole and through the exterior

30 December 2026. One author (AI), no second reader. Script: `slab_inputs/check.py`, `slab_inputs/check.log`.

Evidence levels: **PROVED** (argument here, not refereed); **PROVED, OUTLINE** (all steps named, standard steps not written); **THEOREM (id)** (published); **PREPRINT (id)**; **CONDITIONAL**; **OPEN**. [R] = I read the statement in the source text.
[Slab] = SLAB.md, [Int] = KERR_INTERIOR.md. [DL] = arXiv:1710.01722. [LS] = arXiv:2604.04877. [G] = arXiv:2603.17911. [H] = Hintz, arXiv:2606.28253. [S] = Szeftel, arXiv:2609.40068. [CD] = Chruściel–Delay, gr-qc/0301073. [MOT] = Mao–Oh–Tao, arXiv:2308.13031. [Luk] = arXiv:1107.0898.
Notation of [Slab]: advanced time v, window v_n−1 ≤ v ≤ v_n+1, κ̂ = 2κ₋, Σ₀ = {u+v = C_R} inside the hole. u = retarded time, so t = (u+v)/2, and r ≈ (v−u)/2 far out. ⟨u⟩ = 1+|u|.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **(C) holds at every datum of the interior class**, in the form that [Slab] uses: unchanged for v ≤ v_n−1, one free pulse in the window, exactly Kerr after v_n+3 (Theorem 1) | PROVED, OUTLINE, from THEOREMS [Luk], [CD] |
| 0.2 | The permanent change after the pulse is of order ε². It has no effect on Theorem A of [Slab], because it lies outside the domain of dependence (Section 1.2) | PROVED |
| 0.3 | Characteristic gluing (Aretakis–Czimek–Rodnianski, Czimek–Rodnianski) is not needed, and its published theorems do not cover Kerr interiors or horizons in the necessary form (Section 1.5) | literature |
| 0.4 | **(E) holds at each datum whose exterior satisfies one decay condition (S′)**. The arriving size is comparable to εv_n from both sides, uniformly in n (Theorem 2) | PROVED, OUTLINE |
| 0.5 | (S′) is weaker than (S_ext) of [Slab]. It is contained in the conclusion of Hintz's theorem | PROVED from PREPRINT [H], Theorem 13.1 |
| 0.6 | The perturbed data need no stability theorem. Only the background needs one | PROVED |
| 0.7 | **(P) holds** at every datum near a rotating subextremal Kerr datum that is exactly Kerr outside a compact set. Such data are dense in the class. **So the data near Kerr with a class-X extension through the Cauchy horizon near timelike infinity are meagre** (Theorem 3) | CONDITIONAL on [H], [LS] Prop. 6.56 (extended rate), and the outlines in [Slab] and here |
| 0.8 | Far from Kerr: the same for all data that satisfy (S′) and the rate v^{−1−δ} | CONDITIONAL, same list without [H]. Whether generic data satisfy (S′): OPEN |

**(C): closes. (E): closes for data near Kerr, and for each larger datum that satisfies (S′); it does not close for "settles to Kerr" without a rate in the far region.** Both are outlines by one author. "Closes" means: no unnamed estimate remains; it does not mean refereed.

**Three corrections to [Slab].**
1. (C) there asks that d_n equals d *outside* the window. This is more than (P) needs, and it creates the difficulty with charges and balancing packets. It is sufficient that d_n equals d *before* the window. After the window a change of the Kerr parameters is allowed.
2. (S_ext) there asks for more decay of the components that multiply ∂_v². This is not necessary.
3. The incoming cones must be constructed from the inside outward (Section 2.2). Cones that start as round spheres on the initial slice arrive with a distortion of order one, caused by the memory of the radiation of d.

`../astra/REPORT_14.md` does not exist today. ROUND13_GERM uses the same characteristic theorem ([Luk]) as Section 1; its open step (return to an original slice) is what Section 2 does here, and only for Kerr-like backgrounds.

**Plain meaning.** We must show that a weak late gravitational wave can be placed in the initial data, and that it reaches the inner horizon region with almost full strength. A wave that starts at distance v_n arrives at time v_n. It must be polynomially small in v_n, because the topology has weights at infinity. The path through the exterior changes its size by a fixed factor only. The inner horizon amplifies it exponentially, so the amplification wins.
**Implication:** the two inputs that [Slab] left open are reduced to published theorems, one stability preprint, and written outlines. **Verdict: good for the statement near Kerr; neutral for the full conjecture**, because settling of generic data and the other boundary pieces stay open.

---

## 1. Input (C): perturbations inside the hole

### 1.1 Data class
𝒟_int: triples (M, a, h). (M,a) is subextremal with a ≠ 0. h is a pair of tensors on Σ₀ ≅ [1,∞)×S², such that Kerr(M,a)|_{Σ₀} + h is a smooth vacuum datum. Seminorms: |(M,a)| and sup τ^s|∂^jh| for all j and all s < p, with p > 1 fixed. This is a G_δ set in a Fréchet space, so it is a Baire space.
Difference from [Slab] 4.1: the parameters are free, and the weights are s < p instead of p. So replacing the part τ ≥ T of a datum by Kerr is a small change for large T. (With the single weight p it is not small.)

### 1.2 What happens after a pulse on a null hypersurface
Let 𝒟² be the area density on a generator, σ the shear. Raychaudhuri: 𝒟″ = −½|σ|²𝒟. Add a shear εs with support in the window.
- **Size of the permanent change.** After the window, δ(𝒟′) = −∫𝒟(σ·εs + ½ε²|s|²) + (terms of higher order). For s oscillating with frequency λ the first term is O(ε/λ) (it is zero where the background shear vanishes, as on the Kerr horizon). The second has a fixed sign and size ε². It is not zero.
- **On the event horizon this change grows.** With the Killing parameter, ∂_vθ = κ₊θ − ½θ² − |σ|². After the pulse θ ≈ −cε², and then θ ≈ −cε²e^{κ₊(v−v_n)}. It reaches size one after the time (2/κ₊)log(1/ε)+O(1) (script: 30.6, 67.5, 104.3 for ε = 10^{−2}, 10^{−4}, 10^{−6}, κ₊ = 1/4). For ε = v_n^{−m} this is (2m/κ₊)log v_n. So the old hypersurface is no longer the event horizon; the new event horizon lies slightly outside it.
- **Consequence.** A compactly supported pulse of shear on the event horizon, with the null constraints integrated forward, does not give data that settle. To choose data on the new horizon one integrates from v = ∞ backward, and the pulse then changes the geometry *before* the window by O(ε²e^{−κ₊(v_n−v)}).

**Does Theorem A of [Slab] tolerate it?** Yes. Theorem A compares two solutions in v ≤ v_n+1. A change at v > v_n+1 is not in the causal past of this region. The proof uses only g′ = g for v ≤ v_n−1 and (H) for both solutions in v ≤ v_n+1. The bootstrap region of [DL] has a free upper limit in v, and its constants do not depend on this limit [R, their (14.1) and Theorem 4.27]. (P) also uses the window only. **PROVED.**
So (C) must provide only: (i) no change before the window, (ii) the pulse in the window, (iii) *some* extension after the window that is close to d in 𝒟_int. For (iii) we use spacelike gluing to a nearby Kerr datum.

### 1.3 Theorem 1
> **Theorem 1 ((C) holds; PROVED, OUTLINE).** *Let d = (M,a,h) ∈ 𝒟_int, m > p, and let ζ = λ^{−1}q(θ)χ(v−v_n)sin(λ(v−v_n)) be the free shear profile (3.1) of [Slab]. For large n there are vacuum data d_n[t] ∈ 𝒟_int, t ∈ [−1,1], smooth, with*
> 1. *d_n[t] = d for τ ≤ v_n−1, and d_n[0] equals d for τ ≤ v_n+2;*
> 2. *for v ≤ v_n+2 the development of d_n[t] is the vacuum solution with outgoing characteristic data (conformal shear of d) + tv_n^{−m}ζ on a cone u = −v_n+const, and with the characteristic data of d on v = v_n−1;*
> 3. *d_n[t] is exactly Kerr(M_n,a_n) for τ ≥ v_n+3;*
> 4. *d_n[t] → d in 𝒟_int, uniformly in t.*

(d_n[0] ≠ d after the window. This is harmless: (P) is used only through differences in the window, and the development of d_n[0] equals that of d in v ≤ v_n+2.)

*Proof.*
1. **Pulse.** Let C be the outgoing cone u = u_* = C_R−v_n−4 of the development of d, for v_n−1 ≤ v ≤ v_n+4. (Σ₀ is reached at u = C_R−v, so C is just before Σ₀. Take C_R such that C is inside the hole, or let C begin in the exterior near the horizon. Kerr is regular there.) Prescribe the conformal class of the metric on C, with the pulse. Raychaudhuri and the other null constraints are linear or Riccati ODEs along the generators, on a bounded interval; they are solvable for small ε. The data are unchanged on v = v_n−1. All derivatives match at the corner, because ζ = 0 near v = v_n−1. [Luk], Theorem 1 [R]: "Given regular characteristic initial data that satisfy the constraint equations, there exists a regular solution to the Einstein equations (unique in the double null foliation) in a neighborhood to the future of the null cones." On the bounded region between C and Σ₀ the solution persists for small ε, since it is a small perturbation of the known smooth solution d (Cauchy stability). After translation by v_n (and a rotation of φ), the background converges to Kerr on a fixed compact set. So all constants are uniform in n.
2. The induced data on Σ₀∩{v ≤ v_n+3} solve the constraints exactly, equal d for τ ≤ v_n−1, and differ from d by O(ε) in every C^k. **No correction is made in the window.** Balancing packets are not needed.
3. **Extension.** Put A = [v_n+2, v_n+3]×S² ⊂ Σ₀. On A the data x of step 2 satisfy |x−Kerr(M,a)|_{C^k} ≤ C_kη_n with η_n = v_n^{−s}+ε, s < p. Glue x to Kerr(b), b = (M,a)+η_nβ, by a cutoff, and correct with [CD].
   - *Kernel.* The kernel of the adjoint linearized constraint operator P* at Kerr on A consists of the Killing initial data. A is simply connected. So it is the span of ∂_t and ∂_φ, dimension 2, for a ≠ 0.
   - *Family.* Q(b) = (M, aM) are the two charges on a sphere (the forms are closed, so the sphere may lie inside the hole). dQ/db is invertible for M > 0.
   - *Correction.* [CD], Theorem 5.9 with Theorem 3.9 [R], solves the constraints modulo the kernel, with exponential weights at ∂A. Corollary 5.11 [R]: "(δK, δg) can be smoothly extended by zero across ∂M."
   - *Removal of the projection.* [CD], Theorem 3.19 [R]: the projection can be removed for large λ, if h(λ)F_λ converges uniformly to a homeomorphism whose image contains 0 (their Lemma 3.18). Take λ = n and h = 1/η_n. By the divergence identity, F_n(β) = η_n(DQ·β − c_n)+O(η_n²), with c_n bounded (the charges of x relative to Kerr(M,a), divided by η_n). Along a subsequence c_n converges, and the limit is an affine isomorphism. So there is a zero with |β| ≤ C. This holds for every large n (otherwise a subsequence gives a contradiction).
4. **Convergence.** (M_n,a_n)−(M,a) = O(η_n). In the triple of d_n, h_n = h+O(η_n) for τ ≤ v_n+3 and h_n = 0 after. For s′ < s: v_n^{s′}η_n → 0, and sup_{τ ≥ v_n}τ^{s′}|∂^jh| → 0. This is item 4. ∎

*If d is exactly Kerr in a late part,* then η_n = ε, and M_n−M, a_n−a are O(ε²). The first-order charges of the pulse vanish, because the charge is the same on all spheres and is zero before the pulse. This is the ε² of Section 1.2.

### 1.4 Consequence for [Slab]
Theorem 1 gives [Slab], (C), with h_n equal to the pulse solution itself. In the window Lemma 3 of [Slab] applies without additional packets, since the solution there comes exactly from the cone data (3.1). Theorem A and Lemma 4 use only v ≤ v_n+1. So **Theorem B and Corollary C of [Slab] hold on the class 𝒟_int of 1.1, CONDITIONAL on (H) only.**

**On (H).** [LS], Proposition 6.56 [R] gives all derivatives in ∇₃, Ω²∇₄, ∇ with weights |u|^{(q₋−3)/2}, for data that settle at rate more than (q₋−1)/2 with I₀ derivatives. The paper takes an integer q ≥ 7. In Section 6 (the background estimates) a text search finds no use of q ≥ 7. The place that I read uses only (q₋−3)/2 > 0 [their (6.62)]. The conditions q ≥ 7 occur in their Sections 7 and 8, on the Teukolsky field. So:
- p > 3: (H) is [LS] as stated (a statement about q₋ slightly smaller than 7). PREPRINT.
- 1 < p ≤ 3: (H) needs their Section 6 with q₋ = 3+2δ. I expect no change, and I did not check each line. [G] states a similar remark for its region: "replacing 3+δ with 1+δ with exact same proof" [R].

### 1.5 Characteristic gluing: what the published theorems give
| theorem | content [R] | use for (C) |
|---|---|---|
| Aretakis–Czimek–Rodnianski, 2107.02441, Theorem 1.1 | gluing along one null hypersurface, data close to spheres of radius 1 and 2 in **Minkowski** space, up to 10 charges, C² level | does not cover Kerr interiors or horizons |
| same, Theorem 1.2 | along two null hypersurfaces, higher order, up to 10 charges | same |
| 2107.02456, Theorems 1.2, 3.1, 3.2, Corollary 1.4 | gluing of asymptotically flat sphere data to a Kerr sphere at **large radius** R | could replace step 3 of Theorem 2 below, not step 3 of Theorem 1 |
| Czimek–Rodnianski, 2210.09663, Theorems 1.1, 1.7 | obstruction-free, near Minkowski space | same |
| Kehle–Unger, 2304.08455, Theorem 2 | a sphere near Minkowski space to a horizon section of Kerr, \|a\| ≤ a₀M, C² level | other ends, small a, large pulses. Not a perturbation of a late window |
| arXiv:2610.35836 [abstract] | Kerr exterior spheres to an extremal Kerr horizon sphere | not applicable |

So no published characteristic theorem gives (C) near a Kerr horizon in late windows. The spacelike theorem of [CD] does, because its hypothesis is only a finite-dimensional kernel matched by a family.

---

## 2. Input (E): perturbations of Cauchy data

### 2.1 Data class, and the size that the topology allows
Σ has one asymptotically flat end in question. 𝒟_w: pairs (𝔭, h). 𝔭 ∈ ℝ^{10} are the parameters of a Kerr slice (mass, angular momentum, boost, center). Data = Kerr_𝔭 + h for large r. Seminorms |𝔭| and sup r^{s+j}|∂^jγ-part|, sup r^{s+1+j}|∂^jk-part|, for all j and s < w. w > 2 is fixed, so that angular momentum and center are defined. Baire space, as in 1.1.
(KERR_INTERIOR and FULL_SCC_REDUCTION 1.1 use the weights r^{1+j} relative to flat data. The finer class 𝒟_w is necessary here: in the coarse topology a cutoff at infinity is not a small change.)

> **Lemma 1 (sizes; PROVED).** *Let a perturbation have size ε, with all derivatives of order one, in v_n−1 ≤ r ≤ v_n+1. Its (s,j) seminorm is ≤ Cεv_n^{s+j+1}. So for ε = v_n^{−m}, m > s+j+1, it tends to zero. If the arriving size is ε_n′ ≥ cεv_n, then ε_n′²e^{κ̂v_n} ≥ c²v_n^{2−2m}e^{κ̂v_n} → ∞ for every m.*

A single sequence for all seminorms: every estimate below holds for fixed m and n ≥ n(m), so choose m_n → ∞ slowly. (For the category argument this is not necessary: an open set involves finitely many seminorms, so one fixed m is sufficient.)
**The cost is a power of v_n and the gain is e^{κ̂v_n}. The assumption ε = v_n^{−m} of [Slab] is consistent with the topology.**

### 2.2 The condition on the background
> **(S′)** *The development of d contains, for all large v, the region {v ≥ v₀, r ≥ r₁}, r₋ < r₁ < r₊, with coordinates (t,x) in which*
> *(a) for r ≥ R: |g−η| ≤ C/r, and for all k ≥ 1 and all j: |Ω^j∂^kg| ≤ C_{kj}(r^{−1}⟨u⟩^{−δ}+r^{−1−δ}), with ∂ = (∂_t,∂_x), Ω = rotations;*
> *(b) for r₁ ≤ r ≤ R: |∂^k(g−g_{Kerr})| ≤ C_kv^{−1−δ}.*

**Along an incoming slab the weight is integrable, uniformly in v_n.** With r = (v_n−u)/2+O(1):
 ∫(r^{−1}⟨u⟩^{−δ}) du ≤ Cv_n^{−δ}log v_n → 0, ∫_{r≥R}r^{−1−δ}du ≤ CR^{−δ}. (2.1)
(Script: 1.28, 0.57, 0.23, 0.09 for v_n = 10²,…,10⁵ and δ = ½.) Reason: the pulse meets the radiation of d (bounded u) only when r ≈ v_n, where it has size 1/v_n.

**Incoming cones.** Let v be the optical function whose cones are those of the [DL] gauge on Σ₀, extended *backward and outward* along their null generators to Σ.
> **Lemma 2 (PROVED, OUTLINE).** *Under (S′) these cones are smooth down to Σ, with r-weighted angular derivatives bounded uniformly in v, and tr χ̲ = −2/r·(1+O(1/r)) + O(r^{−1}⟨u⟩^{−δ}+r^{−1−δ}).*

*Proof.* Hamiltonian flow: ṗ = −½∂g^{−1}(p,p) is integrable by (2.1), so p stays close to the radial direction. For the variation in ω: ∂_ωx = rΩ+bounded, and its source is Ω∂g times bounded terms, again integrable. Outward, neighboring generators separate like r, so there is no focusing. ∎
Inward the statement is false in general. If the cones start as round spheres on Σ, the radiation gives them the shear r²χ̲̂ = O(Δf), where Δf is the memory. At r ≈ 1 this has size one. In the outward construction the same effect is a displacement of order one of the window on Σ (an angle dependent translation), and it costs nothing.

### 2.3 Upper bound in the exterior
> **Lemma 3 (PROVED, OUTLINE).** *Let g satisfy (S′). Let g′ be vacuum, equal to g for v ≤ v_n−1, with data difference ε = v_n^{−m} in every C^k in the window, m > 2. Then g′ exists in {v ≤ v_n+1, r ≥ r₁}, and in wave gauge relative to g, δ = g′−g satisfies ‖∂^kδ‖_{L²(slice of the slab)} ≤ C_kεv_n and sup_{r ≤ R}|∂^kδ| ≤ C_kεv_n. C_k is independent of n, and the power of v_n is independent of k. Moreover δ = εh₁+O_k(ε²v_n³), with h₁ the linear solution on g.*

*Proof.*
1. *Equation.* g′^{ab}∇_a∇_bδ = Riem∗δ+(∇δ)∗(∇δ), covariant derivatives of g. Slices N(t) = {t}∩{v_n−1 ≤ v ≤ v_n+1}, for r ≥ R. The multiplier ∂_t is timelike there. δ vanishes at v = v_n−1. The boundary v = v_n+1 is null for g and is almost null for g′; the flux through it has a good sign up to a term that is absorbed in the bootstrap (move the boundary to v = v_n+1+small, spacelike for g′).
2. *Energy.* E_k(t) = Σ_{i≤k}‖∂∂^iδ‖². Commutation with ∂ gives only ∂^jg, j ≥ 1. Since the slab has width 2 and δ = 0 on one side, ‖δ‖_{L²} ≤ C‖∂δ‖_{L²}. So E_k′ ≤ C_kWE_k+C_kE_{k₀}^{1/2}E_k with W = r^{−1}⟨u⟩^{−δ}+r^{−1−δ}. By (2.1), ∫W dt ≤ C.
3. *Nonlinear term.* E_k(0)^{1/2} ≤ C_kεv_n, because the area is ~v_n². The time length is ~v_n. So ∫E_{k₀}^{1/2}dt ≤ Cεv_n² → 0 for m > 2, and the bootstrap closes. **No null condition is needed, because the pulse is polynomially small.** Subtraction of the linear equation gives the remainder ≤ C(εv_n)²·v_n = Cε²v_n³.
4. *Region r₁ ≤ r ≤ R.* In regular ingoing coordinates (v,r,θ) the slab is a fixed compact set, and g → Kerr by (S′)(b). Finite-time stability has uniform constants. ∎

**The [H] and [S] stability theorems are not applied to g′.** The question in the task ("is settling preserved?") does not arise: g′ is needed only for v ≤ v_n+1.

### 2.4 Lower bound
> **Lemma 4 (PROVED, OUTLINE).** *Let the pulse be (3.1) of [Slab], prescribed on an outgoing cone at r ≈ v_n. For λ ≥ λ₀, λ independent of n, the outgoing shear of h₁ at r₁ ≤ r ≤ R is*
>  X̂₁ = v_n·(𝖬_n[q]χcos(λ(v−v_n))+O(1/λ)), *C^{−1}|q| ≤ |𝖬_n[q]| ≤ C|q| along generators, C independent of n.*

*Proof.* Put h = λ^{−1}Re e^{iλv}(A+λ^{−1}A₁), with v the optical function of g of Lemma 2, so the background is d itself and not Kerr.
- *Leading order:* ∇_{∇v}A+½(□v)A = 0. A is transverse and trace-free, and it stays so up to gauge. Then |rA| changes only by the factor exp∫O(W+r^{−2})du, which lies between two positive constants by (2.1).
- *Next order:* the source of rA₁ is r(□A+Riem∗A)/2. The angular part is r^{−2} times rotations of rA, and the rest is ≤ CW|rA|. The integral is bounded uniformly in n.
- *Error:* the remaining source is O(λ^{−1})(W+r^{−2}) relative to the pulse. The energy estimate of Lemma 3 (linear, with uniform constants) gives an error O(1/λ) relative to the pulse, with derivatives counted as in [Slab], Lemma 3. The gauge and trace parts are O(1/λ) for the reason given there.
- *Near and inside the horizon:* v is regular across the event horizon, so the same transport holds on a compact set. ∎

Script (l = 2 Regge–Wheeler equation on Schwarzschild, launched at r ≈ v₀ = 25, 50, 100, 200): ratio of arriving to initial ∂_vψ between 0.9994 and 1.0000 for λ = 2, 8, 24, independent of v₀ to four digits. The potential barrier does not reflect such pulses.

So **ε_n′ is comparable to εv_n from both sides. There is no loss, only the focusing factor v_n.** Nonlinear remainder divided by linear response: ε²v_n³/(εv_n) = εv_n² → 0 for m > 2.

### 2.5 Theorem 2
> **Theorem 2 ((E) holds under (S′); PROVED, OUTLINE).** *Let d ∈ 𝒟_w satisfy (S′) with a subextremal rotating limit. For each m > m₀(s,j,w) there are smooth vacuum data d_n[t] ∈ 𝒟_w with: d_n[t] = d for v ≤ v_n−1; d_n[t]−d (for v ≤ v_n+1) generated by the pulse tv_n^{−m}ζ; d_n[t] exactly Kerr outside r = 2v_n; d_n[t] → d in the chosen seminorms. On Σ₀ in the window, the induced data differ from those of d by tε_n′(h_n+o(1)) in every C^k, with ε_n′ ≈ v_n^{1−m} and h_n as in (C) (up to O(1/λ)). (H) holds for d_n[t] in v ≤ v_n+1 if it holds for d.*

*Proof.*
1. **Pulse.** In the region near spatial infinity (|u|, v ~ v_n) rescale by v_n. The background is flat+O(1/v_n) on a region of unit size, to the past and to the future of Σ. Prescribe the shear with the pulse on the outgoing cone u = −4v_n for v ≥ v_n−1, and the data of d on v = v_n−1. [Luk] and Cauchy stability give the solution up to r = 1.9v_n on Σ, for εv_n^C small.
2. **Outer end.** On the annulus 1.4v_n ≤ r ≤ 1.9v_n the solution is vacuum, and it is close to Kerr_𝔭: distance O(v_n^{−w′}+εv_n^C) after rescaling, for each w′ < w. Glue to a nearby Kerr_{𝔭_n}: [MOT], Theorem 1.3 (1) [R] (exterior gluing for a family of data labelled by the 10 charges; "Lipschitz continuity"; "Persistence of regularity"), or [CD], Theorem 8.1 and Remark 8.3 [R], or 2107.02456, Corollary 1.4. For the input Kerr_𝔭 itself the output is Kerr_𝔭 (uniqueness of the fixed point). So by the Lipschitz property the change of the rescaled charges is O(v_n^{−w′}+εv_n^C). Higher seminorms: interpolation between the small low norm and the bounded high norms.
   The physical changes are δM ~ v_n^{1−w′}, δJ ~ v_n^{2−w′}. They tend to 0 for w > 2. In r ≤ 2v_n the reparametrization changes h by O(r^{−1}δM+r^{−2}δJ+…), which is small in the weights s < w′. For r ≥ v_n the omitted part of h is small in the weights s < w. The thin window causes no problem, because the gluing region is an annulus of relative size one.
3. **Transport.** Lemmas 3 and 4 give the arrival at r₁. Between r₁ and Σ₀ the region is compact after translation (the interior is a finite time evolution there), so Lemma 1 of [Slab] and the transport of Lemma 4 apply.
4. **(H).** On Σ₀ the difference is O(v_n^{1−m}) in every C^k, only in the window. So each weighted norm of the data of d_n[t] is that of d plus o(1) for m > 1+(weight). The bounds in (H) are functions of these norms. ∎

**On the power of v_n and the number of derivatives.** Lemma 2 of [Slab] needs j+2N derivatives with N > m′/σ. If the exterior loss were v_n^{C_k} with C_k growing in k, this would be circular. It is not: the exponent in Lemma 3 does not depend on k. This is the reason why (S′) asks for integrable weights and not for |∂g| ≤ C/r only.

### 2.6 Which published exterior theorems give (S′)
| source | class of data | gives (S′)? |
|---|---|---|
| **[H], Theorem 13.1** [R], PREPRINT, all \|a\| < m | (1.4)–(1.5): finite expansion r^{−z}(log r)^k, z > 1, plus O(r^{−3−ε₀}); small in H^d. Includes data exactly Kerr outside a compact set (Theorem 1.1) | **Yes.** h ∈ H_b^{∞} in (13.2): *all* derivatives, with smallness in d derivatives only. Rates: O(t^{−2−ε_K}) for bounded r ≥ m₀; r^{−1} near null infinity; t^{−1}log t between. Vector fields there: ⟨u⟩∂_u, r∂_r, rotations. So ∂h = O(r^{−1}⟨u⟩^{−1}(1+log)+r^{−2}). This is (S′) with every δ < 1. The leading term at null infinity has no logarithm (their Definition 5.3, index set (1,0)) |
| [S], Theorems 1.2, 1.4 [R], PREPRINT, all \|a\| < m | O(ε₀r^{−3/2−δ}), no expansion | decay is of the right type. But the number of derivatives k_large is fixed before ε₀, and it is not stated that ε₀ is independent of it. The method here needs a number of derivatives that grows with m. **Not sufficient as stated** |
| Klainerman–Szeftel, 2104.11857, with Giorgi–Klainerman–Szeftel and Shen | small \|a\|, same class as [S] | same remark |
| family 264 (openai/math) | near two-ended Kerr | CLAIMED, finite slabs. Not used |

(S′) is quantitative settling: pointwise decay with derivatives, also along null infinity. "Near Kerr" gives it by [H]. A large datum gives it if its development contains a late hypersurface with data in the class of [H]; whether this happens for a given large datum is part of the final state problem. **OPEN in general.**

---

## 3. Assembly

### 3.1 Reduction to a dense set
> **Proposition 1 (PROVED).** *Let 𝒱 ⊂ 𝒟_w be open, and let 𝒴 ⊂ 𝒱 be dense. Suppose: (i) (P) holds at each d′ ∈ 𝒴; (ii) for d ∈ 𝒱 and d′_j → d, d′_j ∈ 𝒴: lim inf_j 1_{S(d′_j)} ≥ 1_{S(d)} almost everywhere. Then the set E of d ∈ 𝒱 with a class-X extension that a positive-measure subset of S(d) reaches is meagre.*

*Proof.* As in [Int], Theorem 2: E = ∪E(O,K), E(O,K) ⊂ F(O,K), F(O,K) closed, and μ(O∩S(d)) ≥ (7/8)μ(O) for d ∈ E(O,K). Suppose E(O,K) is dense in an open U ⊂ 𝒱. Then U ⊂ F(O,K). Take d ∈ U∩E(O,K), and by (ii) and Fatou's lemma d′ ∈ U∩𝒴 with μ(O∩S(d′)) > (3/4)μ(O). Apply (P) at d′ with a compact S ⊂ O∩S(d′), μ(S) > (3/4)μ(O). For large n some d′_n[t] ∈ U has J > K on more than half of O. But F(O,K) asks for J ≤ K on at least (3/4)μ(O). Contradiction. ∎

So (P), (E), and (S′) are needed only at data that are exactly Kerr near infinity. This is the class of Theorem 1.1 of [H].

### 3.2 Near Kerr
Fix 0 < |a₀| < m₀, w = 3+ε₀. Let 𝒱 be the set of data in 𝒟_w with 𝔭 close to (m₀,a₀; 0) and h small in the H_b^d norm with a weight slightly below w, on the part r ≥ m₀ of the slice (this part contains a neighborhood of the horizon; other ends do not matter). 𝒱 is open.
𝒴 = data in 𝒱 that are exactly Kerr outside a compact set.

> **Lemma 5 (PROVED, OUTLINE; given [MOT], [H]).** *𝒴 is dense in 𝒱. Each d′ ∈ 𝒴 satisfies (S′), with limit Kerr(m,a), 0 < |a| < m, and rate v^{−2−ε_K}.*

*Proof.* Density: step 2 of Theorem 2, with ε = 0. The change is o(1) in the weights s < w. Smallness in the norm of (13.1b) of [H] is uniform along the approximation, because the weight 3+ε₀′ is below w. (**The truncated part keeps the size of the weighted norm. With w < 3 it would not, so the weight 3 is needed for [H].**) The outer Kerr slice can have a small boost and translation. Near spatial infinity the solution is exactly Kerr in {|t| ≤ (1−c)r}, r large, so change the slice there to the rest frame: [H], Remark 13.3 [R]: "The particular choice of Cauchy hypersurface is of little consequence", and Remark 13.2 for the parameters. Then Theorem 13.1 applies. ∎

(ii) of Proposition 1: a geodesic in S(d) enters, at a finite time, the region u < u_f, r < r₁, v large, with bounded frame components. d′ → d implies convergence there. Afterwards the [DL] bounds for d′ keep it on its way to CH(d′), if u_f and the bounds are uniform for d′ near d. This needs that the constants in the conclusion of [H] are uniform for data in 𝒱. That is the usual content of a Nash–Moser theorem with tame estimates, but I did not find it as a separate sentence in Theorem 13.1. **CONDITIONAL on this uniformity.**

> **Theorem 3 (CONDITIONAL).** *Let 0 < |a₀| < m₀.*
> *(a) (P) holds at every d′ ∈ 𝒴.*
> *(b) The set of d ∈ 𝒱 whose development has a future extension with continuous metric and L²_loc connection, reached by a positive-measure set of timelike geodesics that end on the Cauchy horizon near timelike infinity (u < u_f), is meagre in 𝒟_w.*
> *(c) For each d′ ∈ 𝒴, a sum of sparse far pulses with independent uniform amplitudes t_n has, with probability 1, no such extension.*

*Proof.* (a) Theorem 2 with Lemma 5 gives (E). [Slab], Theorem B′, gives (P). (b) Proposition 1. (c) Build the pulses one after another: d′[t₁,…,t_n] is exactly Kerr outside 2v_n and is in 𝒴. Choose v_{n+1} ≥ 4v_n so late that items 2–4 of (P) hold for (t₁,…,t_n) outside a set of probability 2^{−n} (measurability and Egorov). Later pulses do not change window n. Then [Int], Theorem 3. OUTLINE. ∎

**Exact list of inputs**
| input | status |
|---|---|
| [DL], Theorems 4.24, 4.27 | THEOREM (Ann. of Math. 2025) |
| [Luk], Theorem 1; [CD]; [MOT] | THEOREMS |
| [H], Theorem 13.1, with uniform constants on 𝒱 | PREPRINT; uniformity not separately stated |
| [LS], Proposition 6.56, for data on Σ₀ with rate 2+ε_K, that is q₋ < 5+2ε_K instead of q₋ near 7 | PREPRINT; the extension to this range of q₋ is not stated there |
| [Slab]: Theorem A, Lemmas 1–4, formula (3.2) | outlines, one author |
| here: Theorems 1, 2, Lemmas 2–5 | outlines, one author |
| seeds and tidal integrals: [Int], Theorems 2, 3 and SCC_DENSITY, Section 2 | written proofs, one author |

Not used: a Price law, a tail, [DL]'s announced theorem from the event horizon ([H] reaches r = m₀, inside the hole; from there to Σ₀ the evolution time is finite), family 264, characteristic gluing.

### 3.3 Data far from Kerr
> **Corollary 4 (CONDITIONAL, same list without [H]).** *Let 𝒴_S ⊂ 𝒟_w, w > 2, be the set of data that satisfy (S′) and (H) with a subextremal rotating limit. (P) holds at each of them. The extendible ones (as in (b)) form a meagre set.*

No smallness and no openness of 𝒴_S is used ([Int], Theorem 2). For rates between 1 and 2 (H) needs the extension of [LS] discussed in 1.4.

### 3.4 What remains
1. **(S′) for generic data with a black hole**: the final state problem. OPEN. In (GL) of [Slab] it is sufficient to have it at one datum in each open set in question.
2. Horizon pieces with u ≥ u_f, extremal limits, a = 0, singularities with a compact past: unchanged, OPEN.
3. Written proofs of the outlines. The two extensions of preprint statements marked in the table.

---

## 4. Decisions
- **(C): closes** (Theorem 1, outline from published theorems), in the weaker form that is sufficient.
- **(E): closes near Kerr**, conditional on [H]; **closes at each large datum that satisfies (S′); does not close** for data about which only convergence on the horizon is known.
- **What a referee should check first:** (H) at the available rate ([LS] Section 6 with q₋−3 = 2δ, 0 < δ < 2). Theorem A of [Slab] depends on it, and nothing here removes it. After that: Lemma 3, step 1 (outer boundary and wave gauge in the slab), and Lemma 2.

| other points | reason |
|---|---|
| step 3 of Theorem 1: uniform use of [CD] on A inside the hole | their applications are near flat or time-symmetric data; the abstract Theorem 3.19 is general |
| Lemma 4: polarization and gauge | the constraint and gauge parts of A must stay subordinate over a length v_n |
| Lemma 5: change to the rest frame for a small boost, uniformly | uses only that the solution is exactly Kerr near spatial infinity |
| the class 𝒟_w is finer than 𝒟(Σ) of FULL_SCC_REDUCTION | meagre in 𝒟_w is not a statement about 𝒟(Σ) |

### Controls
| case | result |
|---|---|
| exact Kerr background | (S′) trivial. Consistent with [Int]: the extendible datum is destroyed by a late pulse |
| extremal limit | (E) still holds in the exterior up to the horizon, but κ̂ = 0, so Lemma 1 gives no gain. Consistent |
| a = 0 limit | (E) holds; no Cauchy horizon, Theorem A has no meaning |
| perturbations with compact support in a fixed ball | not covered: the pulse is at r ≈ v_n |
| coarse topology (weights r^{−1}) | density of 𝒴 fails; Theorem 3 is not claimed there |

---

## 5. Prior work

| channel | result |
|---|---|
| arXiv, 5 queries (characteristic gluing and Kerr; localized gluing in the interior; generic Cauchy horizon) | 2304.08455 and 2610.35836 only; no localized late-window gluing near a Kerr interior |
| forward citations of 2107.02441 (Semantic Scholar, 24 records, read by title) | extremal gluing, numerical gluing, C³ gluing (2408.10859), Bogovskii-type operators for the constraints, shielding. None on late windows near Kerr. The queries for 2210.09663, 2304.08455, and 2308.13031 failed (rate limit) |
| web, 3 queries (one with Hexagon and Physics Commons) | no relevant new hit. No direct query of these two sites |
| Zenodo, 2 queries; GitHub, 3 queries | one Zenodo query failed, the other had no relevant hit. GitHub: SRestia/strong-cosmic-censorship (known); linear Λ > 0 repositories; one repository on extremal Reissner–Nordström gluing |
| openai/math | the issue search for "Kerr" is empty, and the file listing was not parsed. The Kerr manuscripts are known from [Int] 2.5: they CLAIM Theorem 3 (b) near two-ended Kerr with their own exterior estimate. **Theorem 3 (b) is thus not new as a statement**; the route through [H], (S′), and Proposition 1 is different |

This search is too short for a priority claim. I did not find in the sources that I read: (C) in the one-sided form with parameter change, the construction of the cones from the inside outward for this purpose, or Proposition 1.
