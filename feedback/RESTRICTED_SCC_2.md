# The restricted form (R) of strong censorship: referee report on its reduction, a weaker sufficient statement, and the density problem (2027-01-01)

**Link to WCC/SCC:** if the external papers hold, strong cosmic censorship (SCC) is false for generic vacuum data on closed manifolds. (R) is the campaign's candidate for the true statement: generically, no extension with continuous metric and locally integrable connection passes through a boundary chart whose past has bounded Kretschmann scalar. This report checks the reduction of (R) to the density statement (D-loc), and attacks (D-loc). Weak censorship is not treated.

**Result:** does not close (R) or (D-loc) for data without symmetry.
1. *Referee report.* Theorem 2 of RESTRICTED_SCC.md holds after repair. The proof of part (a) has one real gap (the transferred curve need not be timelike); a shorter argument removes it. Part (d) and Corollary 2 need a corrected statement about the lapse. Theorem 3 holds with two added hypotheses.
2. *New reduction (claimed).* (D-loc) can be replaced by a weaker statement, (D-Φ), on one averaged quantity Φ. Exceptional curves of measure zero no longer matter. For (D-Φ) it is sufficient to lower Φ by a fixed fraction, by arbitrarily small perturbations of each datum (Theorem C).
3. *Density (claimed).* The density statement holds at every T³ Gowdy datum, at every polarized Gowdy datum on S²×S¹ and S³, and at every homogeneous class A datum on a left quotient. Relatively open sets of polarized U(1) data near nonflat Kasner data satisfy the criterion itself.
4. *General data.* No C^∞-small perturbation gains anything at a bounded time (Proposition F). So gluing and high-frequency waves cannot prove the density. The missing estimate is stated in Section 3.5.
5. *Counterexamples.* None was found to (R) or to (D-Φ). A noncompact null horizon with one isolated closed generator exists locally in vacuum with zero Kretschmann scalar (Ori's metric). A linear wave model indicates that it is not stable along this generator.

**Implication:** the one open statement is now weaker and has a precise one-step form. It is proved in the symmetric classes named above. The general case needs an instability estimate for long times, and no gluing theorem supplies it.

**Verdict: good** for the reduction and for the symmetric classes; **neutral** for (R) without symmetry, which stays open; **bad** for the proposal to prove the density by gluing at a fixed time.

One author (AI), one session, no second reader. Marks: **[PROVED]** = proved here, not reviewed, so "claimed"; **[CITED]** = source opened and compared with the use; **[READ]** = read in the external papers; **[PROJECT]** = statement of a campaign file; **[NUM]** = numerical, no error bounds; **[OUTLINE]**; **[INFERENCE]**; **[OPEN]**.
Scripts: `restricted_scc_2/check.py` (symbolic), `restricted_scc_2/phi.py` (numerical). [RS] = RESTRICTED_SCC.md. Notation as in [RS] Section 4.1: t is harmonic with t = 0 and lapse N₀ on Σ; 𝒫(q) = J⁻(q)∩J⁺(Σ); c(q) = max{sup|𝒦|, sup N} over 𝒫(q), and c(q) = ∞ if ∇t is not timelike on 𝒫(q); I(γ) = ∫N(tr K − K(v,v))dt, contraction positive, |v| < 1. Every chart condition "Γ ∈ L¹_loc" means "continuous metric and locally integrable connection".

---

## 1. Referee report

### 1.1 Theorem 2

| part, step | verdict |
|---|---|
| (a) S stays a compact Cauchy surface; g, t depend continuously on d on the slab | **holds**, by Cauchy stability and linear theory for □t = 0 |
| (a) step 1, c(q) ≤ Λ″ in the limit | **holds**. I⁻(q)∩I⁺(Σ) is dense in 𝒫(q). The condition N ≤ Λ″ reads −g(∇t,∇t) ≥ Λ″⁻², so the gradient stays uniformly timelike. This is the reason why N must be part of c |
| (a) step 2, transfer of the curve | **gap**, repaired in 1.2 |
| (a) step 3 | **holds** |
| (b) step 1, S_L does not meet the compact set C | **holds** |
| (b) step 2, each vertical curve meets S_L in W | **holds** |
| (b) step 3, flux | **holds**. The review's estimate ∫dz/(EN) ≤ Cμ₀ uses only ∇t on J⁻(W)∩J⁺(Σ). The curve from Σ to S_L is a concatenation, so "timelike curve" must mean piecewise smooth |
| (c) | **holds**; for the second set use S with c > Λ+1 and Λ′ = Λ+1 |
| (d) | **holds as stated, but it is weak**; see 1.3 |
| Corollary 2 | **correct only with the quantifier of 1.3** |

Inputs: the flux criterion [PROJECT, one review]; Galloway–Ling–Sbierski arXiv:1704.00353, Lemma `boundary nonempty` and the theorem on timelike geodesics [CITED: M globally hyperbolic and at least C², extension C⁰; both hold in the use]; the theorem of Kuratowski and Ulam, which needs second countable Baire spaces (the constraint set is closed in a separable Fréchet space, so this holds).

### 1.2 The gap in (a) and its repair

[RS] gives x̂ the velocity (1−δ)ẋ_j after parallel transport. By Gronwall's lemma the distance of the two curves is at most C₀δ + o(1). The lapse and the metric then change by a relative amount C₁C₀δ. The constant C₁C₀ can be larger than 1. Then the factor (1−δ) does not keep the curve timelike.

> **Lemma 1 (transfer) [PROVED].** *Let d_j → d, q_j → q ∈ I⁺(Σ), c_j(q_j) ≤ Λ, and let γ_j be timelike for g_j from Σ to q_j. Then c(q) ≤ Λ, and there are curves γ̂_j, timelike for g, from Σ to q, with |I(γ̂_j) − I_j(γ_j)| → 0. So lim inf m_j(q_j) ≥ m(q), where m(q) is the infimum of I over timelike curves from Σ to q.*

*Proof.* The bound on c(q) is step 1 of [RS]. Take U = J⁻(U₀)∩J⁺(Σ), U₀ a small neighborhood of q. It is closed to the past, and ∇t is timelike on it. So (t, x), with x the foot of the integral curve of ∇t on Σ, are coordinates on U. Let e_a be an orthonormal frame of the level sets of t, and e_a^j the frames that the Gram–Schmidt process gives for g_j from the same smooth frame. (If Σ is not orientable, use the double cover.) Write γ_j as x_j(t) with ẋ_j = N_j v^a e^j_a, |v| < 1 exactly. Solve backward from q: dx̂/dt = N(x̂) v^a(t−α_j) e_a(x̂), α_j = t(q) − t_j(q_j) → 0. Put v = 0 on an interval of length |α_j| at Σ if this is necessary. This curve is timelike for g, because its velocity has the same norm |v| < 1. So it stays in 𝒫(q). The right sides are Lipschitz in x and N_j e^j → N e uniformly. Gronwall's lemma gives |x̂ − x_j| → 0 uniformly. The integrand N(tr K − K_ab v^a v^b) is continuous on U × {|v| ≤ 1}. ∎

No factor 1−δ is needed. **So Theorem 2 (a) holds.**

### 1.3 The lapse in (d) and Corollary 2

(d) gives: for residual data d there is a residual set of lapses N₀ for which no chart has sup_W c < ∞. But c depends on N₀. For one datum, all lapses of the residual set can have N unbounded on the past of a given chart. Then the conclusion says nothing about that chart. The corrected form is:

> **Corollary 2′ [PROVED].** *(D-loc) implies: for residual data d and each boundary chart W with Γ ∈ L¹ and 𝒦 bounded on J⁻(W)∩J⁺(Σ), the set of lapses N₀ with sup_W c < ∞ is meager.*

So (D-loc) implies (R) if the following holds also:
> **(Lap) [OPEN].** *For generic d and each such W, there are a smaller chart W′ ⊂ W and a nonempty open set of lapses with sup_{W′} c < ∞.*

One can also remove the quantifier. Let 𝒩_k be the set of N₀ with ‖N₀‖_{H^{s+1}} ≤ k and N₀ ≥ 1/k, s large. It is compact in H^s, and each smooth lapse is in some 𝒩_k.
> **Theorem 2 (d′) [PROVED].** *The set of d with {d} × 𝒩_k ⊂ 𝒪_{L,Λ} is open. If it is dense for all k, L, Λ, then for residual data no chart W with Γ ∈ L¹ admits any smooth lapse with sup_W c < ∞.*

*Proof.* 𝒪_{L,Λ} is open in the product, with the H^s topology on lapses (t is then C² on compact sets). Use the tube lemma for the compact set 𝒩_k, then Baire's theorem and part (b). ∎

### 1.4 Theorem 3

| item | verdict |
|---|---|
| (i) homogeneous class A | **holds**, at the contracting end only, with the homogeneous lapse, from FLUX_FLAT Theorem A [PROJECT, no review] |
| (ii) Ringström's set 𝒢_c | **holds**. I opened the journal text, Ann. Math. 170 (2009) 1181. Definition 4: finitely many nondegenerate spikes, 0 < v_∞ < 1 outside the true spikes. Proposition 4: v_∞ ∈ (0,1)∪(1,2) at all angles near such data. Theorem 2: 𝒢_c is dense for the C^∞ topology under his constraint (16). Proposition 1: uniform limits on \|θ−θ₀\| ≤ e^{−τ}, for each solution and each angle [CITED] |
| (iii) neighborhoods without symmetry | **holds**, from (a) as repaired. The neighborhood is one of pairs (d,N₀) |
| (iv) Taub–NUT, NUT, and flat Kasner are not in 𝓡ˡᵒᶜ | **holds for the homogeneous lapse only**, since c depends on N₀. This hypothesis must be added |
| Lemma 1 of [RS] and "consistent with 𝒪" | **holds** given [VI, Lemma `hidden-test`]. I read its statement and proof again: pᵢ ≪ z for each ordinary point z of the graph and large i, \|𝒦(pᵢ)\| → ∞ [READ] |

---

## 2. A weaker sufficient statement

### 2.1 The averaged quantity

μ is the flux measure of ∇t on a spacelike surface, dμ = −g(∇t,ν)dσ. It is invariant along the normals of t, and μ(Σ) = ∫dσ/N₀ = μ₀ < ∞.

> **Definition.** *For a compact spacelike Cauchy surface S ⊂ I⁺(Σ) and Λ > 0 put*
> Φ_Λ(d,S) = ∫_{q∈S, c(q)≤Λ} e^{−m(q)} dμ(q), m(q) = inf I over timelike curves from Σ to q.
> *Let 𝒪^Φ_{ε,Λ} be the set of (d,N₀) with Φ_{Λ′}(d,S) < ε for some S and some Λ′ > Λ. Put 𝓡^Φ = ∩_{ε,Λ}𝒪^Φ_{ε,Λ}, and F_Λ(d) = inf{Φ_{Λ′}(d,S) : Λ′ > Λ, S}.*

> **Theorem A [PROVED, from the flux estimate].**
> *(a) 𝒪^Φ_{ε,Λ} is open, and 𝒪_{L,Λ} ⊂ 𝒪^Φ_{ε,Λ} for μ₀e^{−L} < ε. So 𝓡ˡᵒᶜ ⊂ 𝓡^Φ.*
> *(b) Let W be a boundary chart with sup_W c ≤ Λ and ∫_W|Γ| < ∞. Then there is ε₀(W) > 0 with Φ_{Λ′}(d,S) ≥ ε₀(W) for all S ⊂ I⁺(Σ) and all Λ′ ≥ Λ. So data in 𝓡^Φ have no such chart.*

*Proof of (a).* Let Λ″ be between Λ and Λ′, d_j → d. On S put f_j = e^{−m_j} on {c_j ≤ Λ″}, and 0 elsewhere. Lemma 1 gives lim sup f_j(q_j) ≤ f(q) for q_j → q, where f belongs to d and Λ″. So f is upper semicontinuous, and the f_j are uniformly bounded. The densities of μ_j converge. Fatou's lemma for upper limits gives lim sup Φ_{Λ″}(d_j,S) ≤ Φ_{Λ″}(d,S) ≤ Φ_{Λ′}(d,S) < ε. The second statement is clear, since m > L on {c ≤ Λ′}.

*Proof of (b).* Let b(z) be the point of the compact bottom of W over z ∈ D, and C the compact set ∪𝒫(b(z)). There ∇t is timelike, so |I| ≤ C₁ for curves in C. Divide D in two parts.
1. *b(z) ∈ J⁺(S).* The normal of t through b(z) meets S at a point q(z) ∈ C. So m(q(z)) ≤ C₁ and c(q(z)) ≤ Λ. The flux through these points equals the flux through the bottom over the same z, which is ≥ c₁·(measure of these z).
2. *b(z) ∉ J⁺(S).* The vertical curve is future inextendible in M, so it meets S at a point q(z) ∈ W. Let I_v be the integral from b(z) to q(z). Then m(q(z)) ≤ C₁+I_v. The identity for EN gives EN ≤ C(z)e^{−I_v}, with C(z) ≥ c₂ and C(z) < ∞ almost everywhere. By the review (Section 2.3 there), dμ ≥ c₃dz/(EN). So e^{−m}dμ ≥ c₃e^{−C₁}C(z)^{−1}dz. **The factor e^{I_v} cancels.**

One of the two parts contributes at least half, so Φ ≥ ε₀ = c₄∫_D min{1,C(z)^{−1}}dz > 0. ∎

*What changed.* (D-loc) asks that **every** curve that ends at a point with c ≤ Λ has a large integral. (D-Φ) asks it only on average in the flux measure.

> **(D-Φ) [OPEN].** *For each ε and Λ, 𝒪^Φ_{ε,Λ} is dense in the smooth vacuum data on Σ with lapse.*

(D-loc) implies (D-Φ). (D-Φ) has the consequences of 1.3, by the same proofs.

**Control on μ₀ < ∞ [PROVED, checked symbolically].** In the plane-wave quotient of Section 4.1 the function t = s^b, b < 0, is harmonic with timelike gradient. Also EN = s^{|b|}/|b| → 0 and I → ∞ along the coordinate lines, although the metric is smooth across s = 0. There is no contradiction, since the flux through the full slices is infinite.

### 2.2 The criterion along normals

> **Theorem B [PROVED].** *(a) If d ∉ 𝒪_{L,Λ}, there is a future inextendible causal curve γ from Σ with c ≤ Λ on 𝒫(q) for each q ∈ γ. So if each inextendible causal curve has unbounded c in its past, then d ∈ 𝓡ˡᵒᶜ.*
> *(b) Let Λ′ > Λ, and let S_j be Cauchy surfaces that leave each compact set to the future. Assume m ≥ −M on S_j∩{c ≤ Λ′} for all j. If for μ-almost every x ∈ Σ either c is unbounded by Λ′ on the normal ν_x of t, or m → ∞ on ν_x∩S_j, then Φ_{Λ′}(d,S_j) → 0. If this holds for a sequence Λ′ → ∞, then d ∈ 𝓡^Φ.*

*Proof.* (a) Take S_j as in (b). There are q_j ∈ S_j with c(q_j) ≤ Λ+1/j. Past curves from q_j to Σ have a limit curve γ, future inextendible because the q_j leave all compact sets and Σ is compact. Each point of I⁻(γ) is in I⁻(q_j) for infinitely many j. So c ≤ Λ on the past of γ. (b) c is nondecreasing along ν_x, since the pasts are nested. Write Φ as an integral over the labels x ∈ Σ. The integrand is ≤ e^M and tends to 0 almost everywhere. ∎

**Consequence.** With a lower bound for m, (R) in this gauge needs the behavior of *almost every* normal line, and not of all curves. Statements of the type "almost every label" are therefore sufficient. The selected set of OPEN_SET_BKL.md has relative volume 1−ε with ε fixed, so it does not suffice directly. [INFERENCE]

(R⁺) of [RS], for generic data, implies (D-loc) by (a), because c ≥ |𝒦|. So: (R⁺) generic ⇒ (D-loc) ⇒ (D-Φ) ⇒ the conclusion of Corollary 2′. [PROVED]

### 2.3 A fixed fractional decrease is sufficient

> **Theorem C [PROVED].** *(D-Φ) holds on an open set 𝒰 if and only if for each Λ and each (d,N₀) ∈ 𝒰 with F_Λ(d) > 0 there are (d_j,N_j) → (d,N₀) with*
> **lim inf F_Λ(d_j) < F_Λ(d).** (Drop)

*Proof.* {F_Λ < ε} = 𝒪^Φ_{ε,Λ} is open, so F_Λ is upper semicontinuous, with finite values ≥ 0. An upper semicontinuous real function on a Baire space is continuous on a residual set. At a point of continuity (Drop) fails, so F_Λ = 0 there. So {F_Λ = 0} is residual, hence dense. The converse is clear. ∎

**So no perturbation has to make the integral large in one step.** It is sufficient that each datum with F_Λ > 0 is a point of discontinuity of F_Λ. Taub–NUT data on left quotients are an example: F_Λ > 0 there for large Λ and the homogeneous lapse, and they are limits of data with F_Λ = 0 (FLUX_FLAT Corollary F).

---

## 3. The density statement in classes of data

"The density holds at (d,N₀)" means: (d,N₀) is in the closure of 𝓡^Φ. Data in the same symmetry class are used for the approximation, so the statement is true in the class and in the space of all vacuum data.

### 3.1 All Gowdy data on T³

> **Theorem D [PROVED, from Ringström 2009].** *Let d be any smooth T³ Gowdy datum in the areal form [Ann] (1) on a slice τ = τ₀, and N₀ > 0 any smooth T²-invariant lapse. Then (d,N₀) is in the closure of 𝓡ˡᵒᶜ at the contracting end. At the expanding end (d,N₀) ∈ 𝓡ˡᵒᶜ.*

*Proof, contracting end.*
1. T²-invariant harmonic functions solve t_ττ = e^{−2τ}t_θθ. So t = α(θ)τ+β(θ)+O(τe^{−2τ}), with all derivatives and smooth α, β. By Theorem 2 of Ringström approximate d by data in 𝒢_c. Replace t by t+ε(τ−τ₀). It is harmonic, it vanishes on the slice, and its lapse is close to N₀. So α → α+ε. By Sard's theorem all zeros of α are simple for almost every ε. All changes are as small as desired.
2. Suppose this datum is not in 𝒪_{L,Λ}. Take γ_j from Σ to q_j with c(q_j) ≤ Λ+1, I(γ_j) ≤ L+1, τ(q_j) → ∞, with a limit curve γ. Let θ₀ be its limit angle.
3. *α(θ₀) < 0:* t decreases along the line θ = θ₀ at late times, and ∇t is future directed for t at Σ. So ∇t is not timelike somewhere on this line. *α(θ₀) = 0:* there t_τ = O(τe^{−2τ}), but e^{−τ}|t_θ| ≥ cτe^{−τ}. So ∇t is spacelike at late times. Both cases contradict c ≤ Λ+1 on the past of γ.
4. *α(θ₀) > 0:* near θ₀ the normals of t and τ differ by a boost of rapidity β = O(τe^{−τ}). The derivatives of β along the normal and N·(unit θ-derivative) of β have the same order. So the integrands of I for t and for τ differ by an integrable amount O(τe^{−τ}), for all |v| < 1. For τ the integrand is ≥ q = min{((|𝒰|−1)²+|J|²)/4, 3/4} ≥ 0 (FLAT_KASNER Corollary 3). Along γ, q tends to min{(v_∞(θ₀)−1)²/4, 3/4} > 0. Fatou's lemma on compact times gives lim inf I(γ_j) ≥ ∫_γ q − C = ∞. Contradiction.

*Expanding end.* In areal time t_a ≥ 1, the metric factor e^{2B} equals t_a^{−1/2}e^{λ/2}, and λ is nondecreasing in t_a. So e^{2B} ≥ ct_a^{−1/2}. A harmonic T²-invariant t has |∂t|² ≤ C/t_a in the coordinates (t_a,θ) (Bessel functions; the mean contributes C/t_a²). So N² ≥ ct_a^{1/2} → ∞ uniformly where ∇t is timelike. Use [RS] Theorem 2 (c). ∎

> **Corollary [PROVED].** *Let d be a T³ Gowdy datum with areal lapse. If {v_∞ = 1} has measure zero, then d ∈ 𝓡^Φ at the contracting end.* (Here m ≥ 0. Use Theorem B (b); the lower limit of m is controlled as in step 4.)

- *Comparison.* The earlier (D) and 𝓡 fail at polarized data with v_∞ = 1 at isolated angles, because one curve has a finite integral. The averaged quantity tends to 0. [NUM, limit velocity 1.53cos θ]

| τ | 2 | 10 | 50 | 100 | 400 |
|---|---|---|---|---|---|
| inf I over all curves | 0.099 | 0.124 | 0.124 | 0.124 | 0.124 |
| upper bound of Φ/μ₀ | 0.864 | 0.619 | 0.270 | 0.180 | 0.087 |

 The decay is like τ^{−1/2}. This is the width of the set |v_∞−1|²τ ≤ 1. [NUM, INFERENCE]
- *Not necessary.* If {v_∞ = 1} has positive measure and no interior, Φ need not tend to 0, but there is no extension (FLAT_KASNER Corollary 3).

### 3.2 Polarized Gowdy data on S²×S¹ and S³

Here the flat Kasner state cannot be removed by perturbation: at an axis the coefficient p equals ±1, and p = 1 is flat (GOWDY_TOPOLOGIES 3.4). This is a stable failure of (D) inside the class, so it tests (D-Φ).

> **Theorem E [PROVED, from GOWDY_TOPOLOGIES Lemmas 1 to 4, PROJECT, one reader].** *Let d be a polarized datum of the form (2.1) there on S²×S¹ or S³, with the lapse of the harmonic time u = −ln tan(t/2). Then d is in the closure of 𝓡^Φ, at both ends.*

*Proof.* R = sin t sin θ, so (R u_t)_t = 0, and u is harmonic with timelike gradient. With ∂_u = −sin t ∂_t the tensor k is diagonal with entries
 k_θ = sin t(A−U)_t, k_x = sin t U_t, k_y = cos t − sin t U_t.
1. *Limits.* They tend to (p²−p, p, 1−p). So κ → p²−p+1 > 0, and the three sums of two entries tend to p², (1−p)², and 1.
2. *Lower bound of P.* In the wedge θ ≤ Kt, (3.3) of that file gives P ≥ −Ct²|ln t|. For 2t ≤ θ ≤ π−2t the two null equations for A give sin t A_t = p²+O(t²/θ²+t²ln²t). On a causal curve with limit angle θ_∞ the second region requires t ≤ θ_∞ and θ ≥ cθ_∞. So ∫P₋du ≤ C∫₀^{θ_∞}(t²/θ_∞²)dt/t + C ≤ M. Near θ = π the argument is the same. So m ≥ −M. (Numerically P > 0 at all tested points, for t = 10⁻¹ to 10⁻⁴. [NUM])
3. *Generic data.* By Lemma 4 there, an open dense set of data has only finitely many angles with p ∈ {−1,0,1}. At all other angles the integral diverges, locally uniformly, by step 2 and the argument of 3.1, step 4. Use Theorem B (b). Lemma 3 there treats the second end. ∎

**Curvature at the flat points.** (D-loc) also holds at these points for a different reason: the curvature in the past is unbounded, but only weakly.

| flat point | growth of \|𝒦\| on its vertical line | level |
|---|---|---|
| T³, v_∞ = 1, simple crossing | t^{−2} | computed from the expansion to order t² [NUM] |
| T³, v_∞−1 with a double zero | ln²t | the same [NUM] |
| T³, v_∞−1 with a triple zero | bounded | the same [NUM]; agrees with the exceptional set of Chruściel–Isenberg–Moncrief |
| axis of S²×S¹, p = 1, p″ ≠ 0 | ln²t | exact solution, 𝒦 = 12K_G² with K_G the curvature of the axis surface [NUM] |
| p ≡ 1 (Schwarzschild horizon end) | bounded | exact solution [NUM] |

### 3.3 T²-symmetric data with twist

The general class is open: numerical work indicates oscillation (quoted in Isenberg–Weaver gr-qc/0304019, Conclusion [CITED]). Four facts are available.

1. *Polarized, near Kasner.* Ames and coauthors arXiv:2108.02886, main theorem [CITED, in part]: open sets in the polarized T²-symmetric class with diverging Kretschmann scalar. Fournodavlos–Rodnianski–Speck arXiv:2012.05888, Section on polarized T² symmetry [CITED]: a special case of 3.4 below. These data are in 𝓡ˡᵒᶜ.
2. *Near untwisted data.* By openness, each 𝒪^Φ_{ε,Λ} contains a neighborhood, in the twisted class, of each Gowdy datum of 𝓡^Φ. [PROVED]
3. *All twisted data, smaller class of extensions.* Li, Zenodo 25267147, Theorem 1.1 [CITED, preprint, proof not checked]: for smooth T²-symmetric data on T³ with a nonzero twist constant, not flat Kasner, no extension with continuous metric in W^{1,4}_loc exists. So with W^{1,4}_loc in place of "Γ ∈ L¹_loc", (R) holds for **every** such datum. The range 1 ≤ exponent < 4 is open.
4. *An exact identity.* This part is new here, as far as I know.

> **Proposition 1 [PROVED].** *Let t be a T²-invariant harmonic function with timelike gradient, X a generator of the symmetry, c_X its twist constant, R the orbit area, q the orbit metric, and e_θ the unit normal of the orbits in the slice. Then, up to sign,*
> k(e_θ,X) = N c_X/(2R), *so the vector s = k(e_θ,·) on the orbit has norm |s| = N|c|_{q⁻¹}/(2R).*
> *With ĉ = s/|s|, along the normals of t,* **d ln|s|/dt = k(ĉ,ĉ) − k_θθ.**

*Proof.* c_X = ε(X₁,X₂,∇X) = ±2R g(∇_nX,e_θ), since ∇X is antisymmetric. Also g(∇_nX,e_θ) = −g(∇_{e_θ}X,n) = −K(e_θ,X) in the sign of this report. Along the normals: ∂ₜ ln N = −κ (harmonic time), ∂ₜ ln R = −tr_orbit k, ∂ₜ ln|c|_{q⁻¹} = k(ĉ,ĉ), and c is constant in vacuum. Add the terms. ∎

> **Corollary 1 [PROVED].** *Let κ have positive lower and upper bounds along a normal line ν toward the contracting end, and let k/κ converge to a flat state e₁⊗e₁, with N²Ric/κ² → 0. Then either ∫P dt = ∞ along ν, or the time average of ⟨ĉ,e₁⟩² tends to 0.*

*Proof.* With curvature terms neglected, ∂ₜk_θθ = 2|s|² ≥ 0. For a limit angle ψ between e₁ and e_θ this is 2κ²sin²ψcos²ψ. So ψ ∈ {0,π/2}.
- ψ = 0: k_θθ/κ → 1, so |s| decays exponentially. Then P ≥ tr_orbit k − C|s|²/κ. Also ∫tr_orbit k dt = −ln R → ∞, by the theorem of Isenberg–Weaver [CITED: R takes all positive values for nonzero twist unless the solution is flat Kasner].
- ψ = π/2: k_θθ/κ → 0 and |s|/κ → 0. But d ln|s|/dt = κ⟨ĉ,e₁⟩²+o(1). So the average of ⟨ĉ,e₁⟩² cannot stay positive. ∎

*Meaning.* The twist repels a solution from each flat state whose long axis lies in the orbit, unless the twist vanishes on this axis. This agrees with Li's proof, in which the null direction of a boundary graph is the kernel of the twist pair.
*Missing for all T² data:* the same statement along every causal curve, and not only along normals. Then the extra term N v^θ e_θ ln(N|c|_{q⁻¹}/R) occurs. It is needed that its integral is o(∫κdt). This is a decay estimate for spatial derivatives of ln N, ln R, and q on light cones. **[OPEN]**

### 3.4 Polarized U(1)-symmetric data

> **Theorem F [PROVED from CITED].** *Let d be polarized U(1)-symmetric vacuum data on T³, close in the norm of Fournodavlos–Rodnianski–Speck to a Kasner datum with max pᵢ < 1. Then (d,N₀) ∈ 𝓡ˡᵒᶜ at the contracting end, for **every** smooth lapse N₀. So the density holds on a relatively open set of this class. Each (d,N₀) has, for each ε and Λ, a neighborhood in all vacuum data, without symmetry, that lies in 𝒪^Φ_{ε,Λ}.*

*Proof.* arXiv:2012.05888, Theorem `thm:precise.U1` with the definition of the class in its Section `subsubsec:U1.data` [CITED]: "all Kasner solutions", here max pᵢ < 1, are stable in the class, with levels Σ_t of constant mean curvature and 𝒦 ~ t^{−4}. The theorem assumes initial data of constant mean curvature; its Remark `rem:CMC` removes this near Kasner data. The coefficient of t^{−4} is close to that of the nonflat Kasner solution, so it is positive. So c ≥ |𝒦| > Λ on Σ_t for small t. Use [RS] Theorem 2 (c), which does not see the lapse, and openness. ∎

- *Other surfaces.* Urban arXiv:2412.03396, corollary on polarized U(1) symmetry [CITED, statement]: the same on M²×S¹, M² closed and orientable with constant curvature, near the isotropic reference solutions, with uniform growth of 𝒦. This includes data near the Schwarzschild singularity on S²×S¹. The proof above applies.
- *Without symmetry, not open.* Fournodavlos–Luk arXiv:2003.13591, Theorems `mainthm` and `thm:smooth` [CITED]: smooth vacuum solutions on (0,T]×T³ with prescribed exponents p₁ < p₂ < p₃ < 1 and three free functions. The quoted rates give 𝒦 ~ t^{−4} uniformly [INFERENCE: the paper states the growth for Kasner space only]. So their slices are in 𝓡ˡᵒᶜ for all N₀. The authors call the class non-generic.
- *Large polarized U(1) data:* no asymptotics are known. **[OPEN]**

### 3.5 Homogeneous class A data and their neighborhoods

> **Proposition 2 [PROVED from PROJECT].** *Each homogeneous class A datum on a quotient by left translations, with homogeneous lapse, is in the closure of 𝓡 at a contracting end.* (FLUX_FLAT Theorem D (c) without rotational symmetry and horizon; Corollary F with them.)

*At nearby data without symmetry this gives no density.* The identity P(4κ−3P) = δ²−2N²R and Theorem B of FLUX_FLAT give only the following.
- For each ε there is a neighborhood with Φ < ε at one finite time.
- *Rate [OUTLINE].* Near a nonflat Kasner datum, in variables scaled by κ, all coefficients are bounded, because t^{1−pᵢ} → 0. So a perturbation of size η grows at most like ηe^{CT} in the time T = ∫κdt, and the comparison is valid for T ≤ c ln(1/η). In this time m ≥ c′T. This gives **Φ ≤ Cη^a with some a > 0**. It bounds F_Λ near the datum, and it does not make F_Λ zero.
- *Missing:* estimates (S1) to (S3) of FLUX_FLAT 6.1, now for almost every normal line with c ≤ Λ only.

### 3.6 General data: what a perturbation can and cannot do

> **Proposition F [PROVED]: no gain at a bounded time.** *Let Λ₁ < Λ, and let X ⊂ Σ be a compact set with μ(X) > 0 such that c ≤ Λ₁ and m ≤ L₁ on all normals ν_x, x ∈ X, up to a Cauchy surface S₀. Then for all data d′ close to d in C^∞ and all Cauchy surfaces S′ ⊂ I⁺(Σ)∩J⁻(S₀): Φ_Λ(d′,S′) ≥ ½e^{−L₁−1}μ(X).*

*Proof.* On the compact slab Lemma 1 applies also with d and d′ exchanged, uniformly in the end point. So c′ ≤ Λ and m′ ≤ L₁+1 at the points near ν_x, x ∈ X. The flux measures on labels are close. (Closeness at one finite order that controls g in C³ and t in C² is sufficient.) ∎

So if d has such a set X up to every S₀, and d_j → d in C^∞ with Φ(d_j,S_j) → 0, then the S_j leave each compact set. **The decrease must come from the long-time evolution.** The possible local tools are therefore decided as follows.

| tool | change at fixed time | C^∞-small? | decision |
|---|---|---|---|
| Hintz arXiv:2210.13960, `ThmGlT` [CITED]: a rescaled asymptotically flat piece of size ε | order 1 in scale-invariant norm | **no**: ε^{3/2−s} in H^s | small only for s < 3/2 ([RS] 3.1) |
| high-frequency waves: Touati arXiv:2206.12318, main theorem; Huneau–Luk arXiv:1706.09501 (polarized U(1)) [CITED] | g_λ = g₀+λg⁽¹⁾(u/λ)+…; derivatives of order 1 | **no**: size λ^{1−s} in H^s, small only for s < 1 | the limit solves the equations with null dust. So for a vacuum limit the amplitude must tend to 0, and then the change of I at fixed time tends to 0. Both theorems also assume nearly flat or small backgrounds and bounded time |
| compactly supported perturbation of the constraints (Corvino–Schoen, Beig–Chruściel–Schoen) | arbitrary and small | **yes** | allowed, but Proposition F applies. It is a seed, not a gain |
| the same piece inserted late and evolved back to Σ | order 1 at the late time | **no** if some exponent pᵢ < 1, by the linear count of [RS] 3.2 | open only where all pᵢ = 1 (Milne) |

**The missing estimate, exactly.**
> **(Drop) [OPEN].** *Let F_Λ(d) > 0. For each N and δ > 0 there are d′ with ‖d′−d‖_{H^N} < δ and a late Cauchy surface S with Φ_{Λ+}(d′,S) ≤ (1−η)F_Λ(d), where η > 0 depends on d and not on δ.* (Φ_{Λ+}: Φ_{Λ′} for some Λ′ > Λ.)

By Theorem C this is equivalent to (D-Φ). When m is bounded below, Theorem B (b) says what F_Λ(d) > 0 means: a set of normals of positive measure has bounded 𝒦 and N in the whole past, and m has a finite lower limit along surfaces S_j. So (Drop) is an instability statement for such ends. One needs that an arbitrarily small smooth perturbation, on a fixed part of these normals, either (i) makes 𝒦 or N larger than Λ, or (ii) increases the lower limit of m by a fixed amount. Two subestimates are missing:
1. *(Growth)* a lower bound for a linearized vacuum perturbation along almost every such normal that tends to infinity with time. Near a horizon this is the blueshift. Near a flat Kasner end it is the growth of the transverse shear in logarithmic time.
2. *(No compensation)* control of Φ on the remaining normals during the additional time. Φ is not monotone, since the integrand can be negative.

*No method is known for either without symmetry.*

---

## 4. Search for counterexamples

### 4.1 The noncompact horizon with a recurrent generator

DEGENERATE.md 4.5 reports no example of a noncompact null boundary piece with a trapped generator. A local vacuum example exists. It is Ori's metric, gr-qc/0503077 [CITED]:
 ds² = dx²+dy²−2dzdT+(f−T)dz², z periodic, f_xx+f_yy = 0.
Ori shows that the closed null geodesic 𝒩 = {x = y = T = 0} is on the boundary of D⁺(S₀) for a compact spacelike S₀ inside the vacuum region. In his spacetime matter surrounds this region.

> **Proposition 3 [PROVED, checked symbolically].** *Let f = ½xᵀAx, A = 2B²+B, B = diag(b_x,b_y), tr A = 0, h = ½xᵀBx, s = h−T, b = b_x+b_y. Then*
> *(a) the metric is vacuum and not flat for A ≠ 0. All scalar curvature invariants vanish, so 𝒦 ≡ 0;*
> *(b) g(∇s,∇s) = −s. So s is a time function for s > 0, and H = {s = 0} is a smooth noncompact null hypersurface. On s > 0 the z-circles are spacelike;*
> *(c) the generators of H satisfy x′ = b_x x, y′ = b_y y in z. For small a in A = diag(a,−a), b_x > 0 > b_y. So 𝒩 is the only closed generator, and all generators with y ≠ 0 leave each bounded region to the past;*
> *(d) b = −2tr B² < 0, and □s^p = p(b−p)s^{p−1}. So s^b is an exact solution of the wave equation that is unbounded at H.*

So every local property of the weak point occurs in vacuum: bounded curvature, smoothness, noncompactness, and a trapped incomplete generator. H is not totally geodesic, so the rigidity results for compact or totally geodesic horizons do not apply.

**Is it stable?** In the linear scalar model the transversal derivative ψ = ∂_sφ on H satisfies 2Dψ = (1−b)ψ − Δφ, with D the derivative along generators and Δ the Laplacian in (x,y). So ψ grows like e^{(1−b)z/2}. A generator with small y enters the region at z ≈ −ln(1/|y|)/|b_y|. So waves that enter from outside give, for generic values at the edge,
 **|ψ| ~ |y|^{−(1−b)/(2|b_y|)}**, and the exponent is > 2 for 0 < a ≤ 1/8. [PROVED for the transport equation without the source Δφ; INFERENCE for the wave equation]
This is not locally integrable across y = 0. For a = 0.1 the exponent is 3.8.

> **Proposition 4 [PROVED].** *Let 𝒩 be a closed, future incomplete generator of a smooth null hypersurface, Ric(n,n) = 0. Choose the tangent n with ∇_n n = κ_𝒩 n, κ_𝒩 < 0 constant. Then the mean expansion θ̄ of 𝒩 to the future is ≤ 0. So the homogeneous transport rate of a transversal derivative, −κ_𝒩−θ̄/2, is ≥ |κ_𝒩| > 0.*

*Proof.* Integrate θ′ = κ_𝒩θ−½θ²−|σ|² over one period: κ_𝒩θ̄ is the mean of ½θ²+|σ|² ≥ 0. ∎

*Meaning.* At the external tip, the increasing length scale gives decay that compensates the blueshift. At a closed generator no decay exists, and focusing makes the growth stronger. **So a closed generator cannot be the source of a stable smooth horizon in the linear model.** The points of H off the sheet {y = 0} remain regular. Their generators go to the past into another region, and the question returns there. This is a linear statement, not a proof of (R) for this class.

> **Proposition 5 [PROVED from CITED].** *Let Σ be closed, Λ = 0. For a residual set of the data that are limits of data without global Killing initial data, no smooth vacuum extension has a horizon patch that is a smooth null hypersurface ruled by closed, future incomplete generators. The patch need not be compact.*

*Proof.* On a smaller open patch the period is continuous, and the generators form a circle bundle over a disc. The return map is the identity, so θ̄ = 0, and Proposition 4's identity gives θ = σ = 0. Friedrich–Rácz–Wald gr-qc/9811021 [CITED] state Theorem 4.1 for compact 𝒩. Their construction (Theorem `theor-mi`, Proposition `theor-ext`, and the proof of the main theorem) works in one fibered neighborhood at a time, and compactness is used only to cover 𝒩. So there is a Killing field on an open subset of M next to the patch. But for residual data M has no Killing field on any nonempty open subset. To see this, take a countable family of late slices and balls. "No Killing initial data on this ball" is open. It is dense by Beig–Chruściel–Schoen gr-qc/0403042, Theorem `Tmain` [CITED: a compact manifold with boundary without Killing initial data; C^{ℓ,α} data, ℓ ≥ 6], and evolution between slices is a homeomorphism. Smooth approximation needs the same extra step as in [RS] Corollary 1. ∎

This excludes, for generic data, the patches of polarized Gowdy type (v_∞ ≡ 1 on an interval) in the smooth class, without a symmetry assumption on the perturbation.

**Still open at the weak point:** isolated closed generators (nonlinear), recurrent generators that are not closed, and future complete trapped generators. For the last type DEGENERATE Theorem B requires infinite volume in the past of a boundary point.

### 4.2 Other tests

| test | (R) | (D-Φ) |
|---|---|---|
| Taub–NUT on S³ | extends with bounded 𝒦; nongeneric | the datum is in the closure of 𝓡 (Proposition 2) |
| Gowdy-symmetric generalized Taub–NUT on S³ (Beyer–Hennig, two polarizations) | compact horizon, so nongeneric for smooth extensions (CLOSED_SCC_HORIZONS Theorem A, PROJECT) | **not decided**: asymptotics at the axes are unknown. With Φ the axes have measure zero. Needed: m ≥ −M near the axes, and v_∞ ≠ 1 at almost every angle for a dense set |
| Schwarzschild interior, quotient S²×S¹, horizon end | nongeneric | in the closure of 𝓡^Φ (Theorem E), although the flat state at the axes persists |
| Kerr between the horizons, quotient S²×S¹ | compact horizons, nongeneric in the smooth class | not decided, same reason as for Beyer–Hennig |
| contracting Milne | no extension in the class; consistent | in 𝓡 with homogeneous lapse. Under statement (G) of [RS] it is also a limit of 𝒪, where 𝒦 is unbounded in the past. No conflict |
| static flat T³ | complete; consistent | I = 0 and c bounded for all time. So F_Λ > 0 for large Λ. But it is a limit of contracting nonflat Kasner data, which are in 𝓡. Consistent |
| external set 𝒪 | consistent ([RS] Lemma 1) | its horizon patches give no lower bound for Φ, since c = ∞ there. The density on 𝒪 is not proved |

**Kerr interior in a closed universe.** Expected for Λ = 0 (Dafermos–Luk and blueshift results, quoted through CLOSED_SCC_HORIZONS Section 4): a continuous extension, whose connection is not locally square-integrable. Three cases: [INFERENCE]
1. Γ ∉ L¹_loc: (R) makes no statement, since its class does not contain the extension.
2. Γ ∈ L¹_loc, as in the spherical weak null singularities (REVIEW_FLAT_KASNER 2.5): (R) allows the chart if 𝒦 is unbounded in its past. This is expected, because 𝒦 contains a product of the growing component and a component that is generically not zero.
3. Γ ∈ L¹_loc and 𝒦 bounded for an open set of data: this would refute (R). It needs at least a decay rate of twice the surface gravity of the inner horizon ([RS] Section 5). That contradicts the expected polynomial decay for Λ = 0, and the known slow modes of Kerr–de Sitter for Λ > 0.

So (R) handles the class: **a weak null singularity does not violate (R), and (R) does not exclude it.** (R) is not a statement about the absence of weak null singularities.

### 4.3 A limit of the invariant 𝒦
Proposition 3 has 𝒦 ≡ 0 at nonzero curvature. So "bounded 𝒦" does not imply bounded curvature, and curvature can grow in a parallel frame while 𝒦 stays 0. (R) forbids generic extensions of this type too, so it is stronger than the form with bounded curvature. I found no open set of data that uses this difference. If one is found, replace 𝒦 by a finite list of curvature invariants, and exclude metrics whose invariants all vanish.

---

## 5. Final statement

| statement | status |
|---|---|
| [RS] Theorem 2 (a), (b), (c) | proved after the repair of Section 1.2; (b) depends on the flux criterion (one review) |
| [RS] Theorem 2 (d), Corollary 2 | correct with the lapse quantifier of 1.3; (d′) is the version for all lapses |
| [RS] Theorem 3 | holds, with the lapse added in (iii) and (iv) |
| Theorem A (averaged criterion), Theorem B (almost every normal), Theorem C (fractional decrease) | claimed |
| density at all T³ Gowdy data; at polarized Gowdy data on S²×S¹ and S³ | claimed; inputs Ringström 2009 and GOWDY_TOPOLOGIES |
| polarized U(1) data near nonflat Kasner data are in 𝓡ˡᵒᶜ for all lapses | claimed, from arXiv:2012.05888 |
| (R) with W^{1,4}_loc extensions for all T²-symmetric data on T³ with twist | conditional on the preprint of Li |
| general T²-symmetric data, connection only L¹_loc | open; missing: spatial derivative estimate on light cones (3.3) |
| large polarized U(1) data; neighborhoods of class A data without symmetry | open |
| (D-Φ) for all data | open; equivalent to (Drop) |
| (R) for all data | conditional on (D-Φ) and (Lap), or on the all-lapse form of (D-Φ) for the charts that admit one suitable lapse |
| generic absence of smooth horizon patches ruled by closed incomplete generators | claimed (Proposition 5) |
| isolated or nonclosed recurrent generators in noncompact horizons | open; linear instability at closed generators (Proposition 4) |

**Next concrete step.** Prove the density for T²-symmetric data with twist on T³. This is the smallest class in which it is open. Proposition 1 gives one exact growth law: the twist against the long axis of a flat state grows exponentially along normals. What must be shown is the same law along causal curves, that is, the bound on ∫N e_θ ln(N|c|_{q⁻¹}/R)dt named in 3.3. Then a flat limit is possible only at labels where the twist vanishes on the long axis, and a Gowdy-type perturbation must remove a positive measure of such labels. A second reading of Lemma 1 and Theorem A should come first.

**Supported wording:** "In harmonic time, the restricted conjecture follows, for charts with bounded lapse, from a density statement on an averaged flux integral. This statement is equivalent to a fixed fractional decrease under small perturbations. It holds at all T³ Gowdy data. It is open without symmetry. (One report, no review.)"
**Not supported:** "(R) is proved", "(D-loc) is proved near homogeneous data", and "recurrent generators are excluded".

## 6. Weak points and record
1. Theorem A (b) uses the flux estimate for a surface S that is a graph over part of D only. The division in two parts needs a second reader.
2. Theorem D, step 4, compares the integrals of two harmonic times by orders of magnitude. The constants near spikes depend on the solution. This is permitted, since the datum is fixed.
3. Theorem E, step 2, in the region 2t ≤ θ, was derived by hand from the null equations and tested at one exact solution.
4. Proposition 5 uses the local form of a theorem that is stated for compact horizons. I read the statements and the proof of the main theorem, and not each lemma.
5. In Section 4.1 the singular power is derived from transport along generators. No solution of the wave equation with data on a closed slice was computed.
6. The table of curvature growth on T³ uses a truncated expansion. The error is of higher order in t, without a proof of uniformity.
7. *Opened now:* Ringström 2009 (Section 1); 2012.05888 (class, rough and precise U(1) theorems, T² section); 2003.13591 (main theorems); 2412.03396 (corollary); 2108.02886 (main theorem in part); gr-qc/0304019 (theorem, conclusion); Li, Zenodo 25267147 (theorem, start of Section 2); gr-qc/9811021 (Sections 3 and 4 in part); gr-qc/0403042 (`Tmain`); 2210.13960 (`ThmGlT`); 1706.09501 and 2206.12318 (main theorems); 1704.00353; gr-qc/0503077; [VI] (Lemma `hidden-test` with proof). *Not opened:* Dafermos–Luk, Chruściel–Isenberg–Moncrief, Beyer–Hennig, and Cacciatori–Ursino. They are quoted through project files.
8. *Search:* two web queries (T² and U(1) censorship; noncompact horizons with recurrent generators). No statement like Theorems A to C was returned. This is not a claim of priority. All downloads are deleted.
