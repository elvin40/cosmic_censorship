# Cauchy horizons without net blueshift: what their past must contain (2027-01-02)

**Link to WCC/SCC:** (R) is the campaign's candidate for the true form of strong cosmic censorship (SCC) on closed 3-manifolds: generic vacuum data have no extension through a boundary chart whose past has bounded Kretschmann scalar 𝒦. SHORT_WAVE_SCC treats horizons with unbounded net blueshift. The missing lemma says that a horizon without net blueshift has unbounded curvature in its past. This report attacks that lemma. Weak censorship is not treated.

**Result:** does not close the missing lemma. Closes one of its two cases. (All claimed, no review.)
1. *Reduction.* Let p be a horizon point where the frequency ratio Ω stays bounded along one sequence of rays that converges to the generator. Then there is a null geodesic γ_∞ of M, from Σ, in the closure of the past of p, that is inextendible in M. It does not end at a point of any vacuum extension of M (Theorem 1). This holds for all three behaviors of the generator.
2. *Finite case, closed.* If γ_∞ has finite affine length, then the past of p contains unbounded curvature (or one of its first four derivatives), or unbounded net blueshift, in frames that are parallel from Σ over bounded affine length (Theorem 2).
3. *Infinite case, open.* If γ_∞ is future complete, nothing follows from geometry alone. An explicit Lorentzian metric, not vacuum, has Σ = S³, a smooth extension, Ω bounded, and all scalar curvature invariants bounded near the horizon (Section 5). So the field equations must be used.

**Implication:** for extensions of class C³, the one unexcluded type of horizon now has a precise description. The past of its points contains a future complete null geodesic along which light from Σ arrives without net blueshift. "Finite affine length" horizons, including the external ones, satisfy the lemma in the parallel-frame form. The conclusion is not a bound on 𝒦 itself. (R) for smooth or high-order generic data stays open.

**Verdict: neutral.** Good for the finite case and for the exact form of what remains. Bad for the route of item 2.3 of the task (area and Raychaudhuri), which cannot work.

One author (AI), one session, no second reader. Marks: **[PROVED]** = proved here, not reviewed, so "claimed"; **[CITED]** = source opened and compared with the use; **[PROJECT]** = campaign statement, used as given; **[READ]** = read in the external papers by an earlier report; **[STANDARD]** = textbook fact, no source opened; **[INFERENCE]**; **[OPEN]**.
[SW] = SHORT_WAVE_SCC.md, [H] = CLOSED_SCC_HORIZONS.md, [RS] = RESTRICTED_SCC.md, [RS2] = RESTRICTED_SCC_2.md. Script and log: `redshift_horizon/check.py`, `check.log`.

---

## 1. Precise statement

**Setting.** Σ is closed, Λ_cosm = 0 unless stated. M is the maximal globally hyperbolic vacuum development of smooth data on Σ, n the unit normal of Σ. M′ is a vacuum extension of M, and H is its boundary in M′ on the future side of Σ.

**Class of extensions.** The arguments on geodesics need only C^{1,1}. The argument on maximality needs uniqueness of the vacuum development in the class of M′. I use C³, so that the metric is in H³_loc and the classical theory applies [STANDARD]. For C² the same proof works if one adds: *each globally hyperbolic part of M′ with Cauchy surface Σ lies in M.*

> **Fact 0 [STANDARD, from maximality].** *Near a point q ∈ H, M is a past set, H is an achronal Lipschitz hypersurface, and q is an end point of a past directed null geodesic that stays in H near q. So generators have no past end point.*

*Proof.* Let O be a small ball at q that does not meet Σ. A past timelike curve in O from a point of M∩J⁺(Σ) cannot leave M, since it would be past inextendible in M without meeting Σ. So M∩O is a past set and H∩O is achronal. (If O also meets the part of M before Σ, use the extension obtained by gluing O only along M∩J⁺(Σ).) If points q_j ∈ I⁺(q), q_j → q, had only past inextendible curves that meet Σ, they would be in a larger globally hyperbolic vacuum development. So there are past inextendible curves from q_j that do not meet Σ. Hence they do not meet M∩O. Their limit curve starts at q, is in the closure of I⁻(q), and does not enter M. So it is in H. By achronality it is a null geodesic. ∎

**Frequency ratio** ([SW] 4.2). For w ∈ M near p ∈ H and a past null direction ℓ at w, Ω(w,ℓ) = ω(w)/ω(Σ). Here ω(w) is measured with a fixed continuous timelike field near p, and ω(Σ) with n at the point of Σ that the null geodesic reaches. Let η be the past direction of the generator at p.

- *No net blueshift at p:* there are w_n → p, w_n ∈ I⁻(p)∩M, and ℓ_n → η with Ω(w_n,ℓ_n) ≤ C. This is weaker than "sup Ω < ∞ near (p,η)". Its negation is strong: Ω → ∞ uniformly as (w,ℓ) → (p,η), w ∈ I⁻(p).

**Past of p:** P = I⁻(p)∩J⁺(Σ).

**Frames from Σ.** Let c:[0,S] → M be a null geodesic from Σ with −g(ċ,n) = 1 at Σ and c(S) ∈ P. Start with an orthonormal frame at c(0) that contains n. Move it by parallel transport along c, and then along one past causal geodesic from c(S), of frame length ≤ 1, as long as it stays in J⁺(Σ). Call these the *Σ-frames of length ≤ S*.

- **(BC)** For each L there is K_L such that Rm and its covariant derivatives up to order 4 are bounded by K_L in all Σ-frames of length ≤ L, at points of P.
- **(NB₀)** For each L there is C_L such that, at all these points and for all past null directions, the frequency in the Σ-frame is at most C_L times the frequency at Σ measured with n.

> **Missing lemma, finite form [PROVED here as Theorems 1 and 2].** *If there is no net blueshift at p, and the limit ray γ_∞ has finite affine length, then (BC) or (NB₀) fails in P.*
> **Missing lemma, infinite form [OPEN].** *In vacuum with Λ_cosm = 0, the limit ray γ_∞ cannot be future complete if there is no net blueshift at p and (BC) holds.*

*Why not 𝒦.* 𝒦 can vanish at nonzero curvature (Ori's metric, [RS2] Proposition 3 [PROJECT]). A bound of 𝒦 controls no frame component. So every continuation argument needs a frame. The order 4 in (BC) is not optimized.

---

## 2. The limit ray

Assume no net blueshift at p. Let γ_n be the past null geodesic from w_n in direction ℓ_n. It reaches Σ at x_n. Parametrize it to the future from Σ, with frequency 1 at Σ. So γ_n:[0,S_n] → M, γ_n(S_n) = w_n. Σ and its unit null directions are compact. After passing to a subsequence, γ̇_n(0) converges. Let γ_∞:[0,b) → M be the maximal null geodesic of M with the limit data, 0 < b ≤ ∞, and S_n → S_* ∈ (0,∞].

> **Lemma 1 [PROVED].** *(a) γ_∞ is future inextendible in M and lies in the closure of P. (b) S_* > b if b < ∞, and S_* = ∞ if b = ∞.*

*Proof.* (a) Each γ_n is in J⁻(w_n). (b) If S_* < b, then w_n → γ_∞(S_*) ∈ M, but w_n → p ∉ M. Suppose that S_* = b < ∞. The generator exists in M′ to the past of p for some parameter length a₀ > 0, in units with frequency 1 at p. Take 0 < δ < min(b, a₀/C). The point γ_n(S_n−δ) has the parameter −δΩ_n from w_n in these units, and δΩ_n < a₀. So a subsequence converges in M′ to a point of the generator (to p if Ω_n → 0). This point is in H. But γ_n(S_n−δ) → γ_∞(b−δ) ∈ M. Contradiction. ∎

The hypothesis Ω_n ≤ C is used only here. It says that the part of γ_n close to the generator has a length, measured from Σ, that does not shrink to 0. At a blueshifted horizon this part shrinks.

> **Theorem 1 [PROVED].** *Assume no net blueshift at p, and b < ∞. Then γ_∞ has no end point in any vacuum extension M″ of M, of the class of Section 1. So γ_∞ is an incomplete null geodesic that ends at a singular boundary point, and it is visible from p in the sense P̄ ⊃ γ_∞.*

*Proof.* Suppose that γ_∞(s) → q ∈ M″ for s → b. Then q ∈ ∂M. Extend γ_∞ in M″ to [0,b+ε], b+ε < S_*. By Lemma 1 (b), γ_n is defined on [0,b+ε] in M, and it converges there to γ_∞.
1. The points γ_∞(b+ε′), 0 < ε′ ≤ ε, are in the closure of M. They are not in M: such a point is in J⁺(q), and if it were in M, M would contain points of I⁺(q) near q. Since M is a past set near q, it would contain q.
2. So γ_∞([b,b+ε]) ⊂ ∂M. By Fact 0 there is a null geodesic ν ⊂ ∂M that ends at q from the past. It is not a part of γ_∞, because γ_∞([0,b)) ⊂ M.
3. Go along ν to q and then along γ_∞ to γ_∞(b+ε′). This causal curve has a corner at q. So its end points, both in ∂M, are chronologically related. This contradicts achronality of ∂M near q. ∎

**Meaning.** A ray cannot pass through a regular horizon point from the inside and then run along the horizon. Only a singular point or an infinite end can bend M around the ray in this way.

**The three behaviors of the generator** ([H] Section 3). Theorem 1 does not ask whether the generator of p is trapped, has finite affine length, or has infinite affine length. The relevant alternative is b < ∞ or b = ∞ for γ_∞.

---

## 3. The finite case: Theorem 2

Theorem 1 assumes an extension at the end of γ_∞. Theorem 2 constructs it from bounds.

> **Theorem 2 [PROVED].** *Assume no net blueshift at p and b < ∞. Then (BC) fails or (NB₀) fails. In words: in P, and in Σ-frames of bounded length, the curvature or a derivative of order ≤ 4 is unbounded, or the net blueshift is unbounded.*

*Proof.* Assume (BC) and (NB₀). Fix small ε < S_*−b, and put y_n = γ_n(b+ε) ∈ M, with Σ-frames E_n along γ_n. After a subsequence, E_n converges along [0,b).

**Step 1 (cones have a uniform size).** For a small r, independent of n, no past causal geodesic from y_n of frame length ≤ r reaches Σ. Otherwise let it reach Σ at σ_n with frame length r_n → 0, and σ_n → σ. By (NB₀) at σ_n, each null vector of frame size 1 has n-frequency ≥ 1/C_L. So the frame is bounded with respect to n: an unbounded boost would give a null vector of frame size 1 with n-frequency → 0. So y_n → σ, and the frames stay in a compact set. The size ρ₀ of the ball at σ in M in which geodesics of frame size 1 are controlled depends only on C_L and Σ. For ε < ρ₀/2 the points γ_n(b) also converge in M. So γ_∞(b) ∈ M, a contradiction. (For lengths between 0 and r the same argument gives a lower bound that does not depend on ε, by taking r < ρ₀/4.)

**Step 2 (limit).** By (BC) the past cones at y_n of size r, pulled back by the exponential maps F_n, have metrics g_n bounded in C⁴ in normal coordinates. A subsequence converges in C^{3,α} to a vacuum metric g̃ on the cone at a point y_∞. Shrink r so that the cone is a normal neighborhood. Let U = I⁻(y_∞). Write γ̃ for the limit of γ_n. It is a generator of the boundary of the cone, and q̃ = γ̃(b) is on it.
Let U_M ⊂ U be the set of z for which F_n(z), with its frame, converges in M. It is open, and the limit defines a local isometry F:U_M → M. It is a past set in U, because past causal curves from a point of M continue to Σ, and Step 1 applies. It contains I⁻(q̃), because each point of I⁻(q̃) is in I⁻(γ̃(s)) for some s < b, and γ_n(s) → γ_∞(s) ∈ M.

**Step 3 (F is injective near q̃).** Suppose d_j ≠ d_j′ in U_M, both → q̃, with F(d_j) = F(d_j′). Let A_j be the Lorentz transformation that relates the two frames at this point. Then ψ_j(exp_{d_j}v) = exp_{d_j′}(A_jv) is a local isometry for small past causal v, and F∘ψ_j = F.
- *A_j unbounded.* Rays from d_j in directions near −γ̃′ reach Σ with n-frequency ≤ C, by continuity along γ_∞. For an open set of these directions |A_jv| ≥ cλ_j|v|, λ_j → ∞. The same rays start at d_j′ with frame size |A_jv|. So at F(d_j′) the ratio is at least cλ_j/C. (If needed, move d_j′ slightly down into U.) This contradicts (NB₀).
- *A_j bounded.* Take a subsequence with A_j convergent, and e₀ ∈ I⁻(q̃). Then ψ_i⁻¹ψ_j moves e₀ by an amount that tends to 0, and F is injective near e₀. So ψ_i = ψ_j near e₀ for large i, j. So there is one isometry ψ with ψ(q̃) = q̃, ψ ≠ id, F∘ψ = F. Let A be its differential at q̃. If the powers of A are bounded, A is a rotation. It fixes a timelike direction, so ψ fixes points of I⁻(q̃), where F is locally injective. So ψ = id, a contradiction. If the powers are unbounded, take u_i → 0 timelike so small that A^iu_i → 0. The pairs exp(u_i), exp(A^iu_i) give the first case.

The same argument shows that U_M is the natural overlap for gluing: if z_j ∈ U_M converges to z ∈ U∖U_M, then F(z_j) has no limit in M. For bounded frames F_n would converge at z. For unbounded frames (NB₀) fails as in Step 1.

**Step 4 (no regular horizon near q̃).** After shrinking U near q̃, M″ = M∪_F U is a Hausdorff vacuum extension of M. Suppose that U_M has a boundary point m̃ in U. Then I⁺(m̃,U) is open and does not meet the past set U_M. So its points are not in the closure of M in M″. On the other hand, let z ∈ U and let c be a curve in U from a point of U_M to z. The curves F_n∘c are in M, and they start close to F(c(0)) with close frames. In M″ they solve almost the same transport equation as c. So they converge to c in M″, and z is in the closure of M. Contradiction. So U_M = U near q̃.

**Step 5 (q̃ is not a singular point).** Now every point of J⁻(q̃)∖{q̃} near q̃ corresponds to a point of M: interior points and null directions other than γ̃ are in U, and γ̃ corresponds to γ_∞.
- For small h let B_h be the slice of J⁻(q̃) at depth h below q̃. It is a closed ball of radius about h. F is defined and injective on a neighborhood of B_h, by Step 3 and compactness. Rescale B_h to radius 1. By (BC) the data on it tend to flat data in C³×C² for h → 0.
- Use wave coordinates that start from normal coordinates at q̃. Extend the data for the reduced Einstein equations from a ball of radius 1+κ, κ small, to ℝ³, close to flat in H³×H². The extension need not satisfy the constraints outside the ball. For small h the solution exists for time 2. In the domain of dependence of the ball it is vacuum, and it agrees with g̃ on J⁻(q̃). So q̃ is an interior point of this domain.
- So a neighborhood N of q̃ is glued to M along F. F is injective there, and the gluing is Hausdorff: all past null rays from q̃ enter M, so they reach Σ with frequency ratios in a compact set, and this holds for points near q̃ too. This replaces (NB₀) in Step 3.
- Past inextendible causal curves from points near q̃ pass through the ball in M. So they meet Σ. So M∪N is a larger globally hyperbolic vacuum development. This contradicts maximality. ∎

**Comparison with known continuation results.**

| source | hypotheses | comparison |
|---|---|---|
| Rácz arXiv:0803.0648, Theorem `le` [CITED] | M globally hyperbolic; γ incomplete null geodesic; no tidal force singularity; no "topological singularity" (Definition `DefTop`: a tube around γ is not simply connected); Rm and derivatives up to order k−1 bounded on a tube around γ, line integrals of order k finite | gives a C^{k−} extension of the tube, with no field equations outside. Closest known result. It assumes bounds on a full tube of γ_∞, not only in the past of p, and it does not say what the end point is relative to M. Theorem 2 needs bounds only in P, and replaces the topological hypothesis by (NB₀). Not used in the proof |
| Klainerman–Rodnianski arXiv:0801.1709, Theorem `thm:main` [CITED] | foliation of M by compact slices of constant mean curvature; ‖k‖_∞+‖∇ln n‖_∞ bounded | continuation of the whole slab. Here only a local past is controlled, and no foliation is given. Not applicable |
| Chen–LeFloch arXiv:0812.2671, Theorem `deuxieme` [CITED] | curvature ≤ r⁻² in frames parallel along radial geodesics, exponential map defined on a full ball, volume lower bound | injectivity radius bound at one observer. The form of (BC) is the same. It needs a full ball inside M, which does not exist at y_n. Step 3 replaces it |

---

## 4. Consequence: an alternative for every horizon point

> **Corollary 1 [PROVED].** *Let M′ be a vacuum extension of class C³ and p ∈ H. At least one of the following holds.*
> - ***(A) Blueshift.*** *Ω → ∞ uniformly as (w,ℓ) → (p,η) with w ∈ I⁻(p); or (NB₀) fails in P.*
> - ***(B) Singular past.*** *Rm or a covariant derivative of order ≤ 4 is unbounded in P, in Σ-frames of bounded length.*
> - ***(C) Infinite past.*** *There is no net blueshift at p, and the closure of P contains a null geodesic of M from Σ that is future complete.*

No genericity, no symmetry, and no smallness is assumed.

- *External horizons* ([H] Section 4): the limit ray ends at the tip after finite affine length, and curvature peaks lie in P ([RS] Lemma 1 [PROJECT, READ]). This is (B). Net redshift, Ω → 0, is included in Theorem 1.
- (B) does not say that 𝒦 is unbounded. If 𝒦 is bounded in P, then (B) is a singularity in a parallel frame with bounded 𝒦. No generic example is known ([RS2] 4.3).

---

## 5. The infinite case: geometry alone is not sufficient

### 5.1 An example without the field equations

> **Proposition 1 [PROVED; curvature checked by script].** *There are a smooth globally hyperbolic spacetime M with Cauchy surface S³ and a smooth extension with a noncompact future Cauchy horizon H, such that, near the past end of H: 𝒦 and all other scalar curvature invariants, with their derivatives in a scale-invariant frame, are bounded; every generator is past complete; and Ω ≤ C for all rays from Σ.*

*Construction.* Let ĝ be the product metric on ℝ×S³ and q a point. Let M′ = (ℝ×S³)∖{q} with g = ψ²ĝ, ψ > 0 smooth, and ψ = 1/r near q, r² = t²+|x|² in normal coordinates. Let M = (ℝ×S³)∖J⁺(q), Σ = {t = −1}.
- M is a past set of a globally hyperbolic conformal metric, and it contains Σ. So Σ is a Cauchy surface of M.
- To leading order at q, g = (−dt²+dx²)/r². This metric is invariant under dilations. So its scalar invariants and frame derivatives are functions of the direction only, and they are bounded. The curvature of S³ adds terms that tend to 0. Script: 𝒦 is homogeneous of degree 0, and the dilation is a Killing field.
- The affine parameter of g along null geodesics is ∫ψ²ds. At q it is ∫ds/(2s²) = ∞. So generators of H = ∂J⁺(q)∖{q} are past complete, and rays from Σ to q are future complete.
- Null geodesics are conformally invariant, and ω_g = ω_ĝ/ψ. On ℝ×S³ the ratio of ω_ĝ is 1 for the static observers. ψ is bounded above and below near Σ and near each p ∈ H. So Ω ≤ C. ∎

So "no net blueshift ⇒ unbounded curvature in the past" is **false for Lorentzian metrics in general**. Near q the script also gives Ric(k,k) = 2((t−x)²+2y²+2z²)/r⁴ ≥ 0 for k = ∂_t+∂_x, hence for all null vectors by rotation. So the null energy condition alone does not exclude this end. I did not check it on all of M.

### 5.2 The proposed argument with Raychaudhuri's equation

Task item 2.3 proposes: past complete generators give θ ≤ 0, hence θ = 0 and no shear. **The second step is false.**
- Past completeness gives θ ≤ 0 and nothing more. [PROVED: a positive θ gives a focal point to the past after finite affine length.] Past light cones in Minkowski space are past complete and have θ < 0.
- A bounded area in the past does not help. √A satisfies (√A)″ = −½|σ|²√A. So shear that decays to the past with finite area is allowed. [PROVED]
- In the example of 5.1, θ → 0 and σ = 0 near q, and H is asymptotic to a Killing horizon of the dilation. So a rigid piece exists, and it is no contradiction.

The compact rigidity theorems ([H] 2.2) use recurrence of the generators to go from θ ≤ 0 to θ = 0. Generators that leave every compact set have no recurrence. I found no Killing field theorem for the noncompact case.

### 5.3 What vacuum adds

The end of 5.1 is a region of infinite duration with a limit that has a Killing field (time translation in −ln r), bounded by one horizon with a regular center.

> **Proposition 2 [PROVED].** *Let (N,g) be vacuum, Λ_cosm = 0, with a Killing field S. There is no compact spacelike hypersurface B ⊂ N whose boundary is one connected cross-section of a nondegenerate Killing horizon of S.*

*Proof.* ∇_a∇^aS^b = −R^b_aS^a = 0. So the flux of ∇^aS^b through ∂B is 0. At the horizon S is the null normal, and the flux density is ±κ. So κ·Area(∂B) = 0. ∎

So an end of the type of 5.1, with a stationary limit, does not exist in vacuum with Λ_cosm = 0. With Λ_cosm > 0 the flux identity has a volume term, and the static region of de Sitter space satisfies it. So the sign of Λ_cosm matters at this point.
*What is not covered:* limits without a Killing field, rotating horizons with other inner boundaries, and ends that expand. [OPEN]

**Black holes.** If B has an inner boundary at a second horizon, the flux identity can hold. Then trapped light rays exist. A ray from Σ that stays near the trapped set for a time v and then falls in has bounded energy, and it arrives at the inner horizon with Ω ~ e^{κ₋v}. So (A) holds. [INFERENCE]

**The supremum over rays matters.** In Reissner–Nordström–de Sitter space near extremality κ₋ < κ_c (script: κ₋ = 0.043, κ_c = 0.348 for radii 0.29, 0.3, and 1). Then radial rays that cross near the cosmological horizon have the ratio e^{(κ₋−κ_c)v} → 0, a net redshift. This is the stability condition of Chambers arXiv:gr-qc/9709025 [CITED, search summary of the abstract only]. The same is expected for near-extremal Kerr–de Sitter space, which is vacuum with Λ_cosm > 0 and has closed slices S²×S¹. There the limit ray is complete, and the curvature is bounded. So, for Λ_cosm > 0, **the lemma is false if "no net blueshift" is read along one family of rays.** It is not refuted for the supremum, because of the trapped rays. [INFERENCE]

> **Exact remaining statement (I) [OPEN].** *Λ_cosm = 0, M vacuum with closed Σ, and (BC) holds in P. If the closure of P contains a future complete null geodesic that is a limit of rays from Σ to p, then sup Ω = ∞ near (p,η).*

It asks for one ray with slow redshift in an infinite region, as in a photon sphere. The sequence form (Ω bounded along one sequence) is probably not contradictory, by the example with Λ_cosm > 0. So a proof must choose the rays.

---

## 6. Tests and search for a counterexample

| example | Ω at the generator | limit ray | decision |
|---|---|---|---|
| Misner space, flat Kasner quotient, Taub–NUT | ∞ ([SW] 4.2 [PROJECT]) | not defined with bounded Ω | (A). Consistent, not covered by Theorem 2 |
| polarized T³ Gowdy, velocity 1 on an interval | ∞: the generators close, and the local model is the flat Kasner horizon | – | (A) [INFERENCE from the model] |
| Ori's metric, closed generator 𝒩 | ∞: factor e^{\|κ\|ℓ} in each turn ([SW] example 3) | – | (A) at 𝒩. At other generators the answer depends on the region that they enter. 𝒦 ≡ 0 in any case |
| external horizon | → 0 ([SW] example 4) | ends at the tip, b < ∞ | (B). Consistent |
| inner horizon of Kerr in a closed universe, Λ_cosm = 0 | ∞ expected | – | (A) |
| near-extremal Kerr–de Sitter, closed slices | 0 for one family, ∞ for trapped rays | complete | (A) through trapped rays [INFERENCE] |
| example 5.1 | bounded | complete | (C), not vacuum |
| contracting Milne space | no extension in the class ([RS] 2.1) | – | no statement |

**Waves with a parallel null field** (plane waves and their quotients).

> **Proposition 3 [PROVED].** *Let M be vacuum, Λ_cosm = 0, with a global parallel null vector field Z ≠ 0, and let Σ be a closed slice of constant mean curvature. Then M is flat with a static slice: k = 0 and Σ is flat.*

*Proof.* Write Z = Nn+Y, N > 0 on Σ. ∇Z = 0 gives dN = −k(Y,·) and DY = −Nk. So ΔN = −(div k)(Y)+N|k|². The momentum constraint gives div k = d(tr k) = 0. Integrate: ∫N|k|² = 0. So k = 0 and N is constant. Then the vacuum equations give Ric(h) = 0. ∎
Such M is complete and has no horizon. So no horizon of plane wave type appears in this way.

*Not excluded:* solutions in which the parallel field, or a null hypersurface with θ = σ = 0, exists only near H (general Kundt metrics). By Corollary 1 such a horizon with past complete generators, no net blueshift, and bounded geometry in P must be of type (C). I found no development of closed data that contains one, and no proof that none exists. **[OPEN]**

---

## 7. What follows toward (R)

Let (R_f) be (R) with "bounded 𝒦" replaced by (BC) in the past of the chart.

> **Theorem 3 [conditional; from Corollary 1 and [SW] Theorem D].** *Let d be smooth vacuum data without Killing initial data on a closed Σ, Λ_cosm = 0. Let a C³ vacuum extension have a boundary chart such that (BC) and (NB₀) hold in the past of its points. Then one of the following holds.*
> 1. *Some horizon point p of the chart has Ω → ∞ at its generator. Then d is a limit, in H²×H¹, of smooth vacuum data outside the set 𝓑(O,L,Λ,ρ) of [SW] 5.2, for each such set that contains d and whose geodesics from O cross H at p.*
> 2. *Each horizon point of the chart is of type (C).*

*Proof.* If 2 fails at p, then Corollary 1 gives Ω → ∞ at p. Points w near p lie on geodesics from O, and the discs orthogonal to them contain w. So hypothesis (NB) of Theorem D holds. Apply Theorem D [PROJECT; its estimate (5.2) is a sketch]. ∎

**Exact scope.**

| item | status |
|---|---|
| class of extensions | vacuum, C³ (C² with the addition of Section 1). Not: extensions with continuous metric only |
| topology on the data | H²×H¹, in the density sense of [SW] Corollary 2. So instability is obtained at low order only |
| charts of type (B) | consistent with (R_f): the past is singular in Σ-frames |
| failure of (NB₀) without blueshift at p | **gap.** Unbounded blueshift then occurs in P, seen by observers moved from Σ along null geodesics of bounded length. I did not show that Theorem D applies to it |
| charts of type (C) | **open**, statement (I) |
| from (R_f) to (R) | open: frame curvature can be unbounded while 𝒦 is bounded |
| order s > 7/2, or C^∞ | **open.** Corollary 1 holds for each smooth datum, but the blueshift alternative (A) gives no nonlinear instability at these orders ([SW] Section 6) |

So (R) is not proved in any topology with physical content. What is new is that no horizon with bounded geometry and no blueshift can exist over a past of finite affine extent.

---

## 8. Weak points and record

1. Theorem 2, Steps 1 and 3, needs a second reader first. The order of constants is: C_L and K_L for L = b+1, then ρ₀ and r, then ε, then the neighborhood of q̃.
2. Theorem 2, Step 5, uses a standard local existence theorem near flat data, with data that violate the constraints outside a ball. I wrote no estimates.
3. (NB₀) is a hypothesis in P and not only at p. It excludes quotients such as the corner of Misner space, where curvature is 0 and no extension through the corner exists. Without it a third possibility remains: bounded curvature, and an injectivity radius that tends to 0.
4. Fact 0 is standard. I did not open a source.
5. Section 5.3 on black holes, and the table of Section 6, use known rates and no new computation, except the surface gravities in the script.
6. The external rates are taken from [H] and [SW]. I did not read the external papers again.
7. *Opened:* arXiv 0803.0648 (Theorem `le`, Definitions `DefTidSing` and `DefTop`), 0801.1709 (Theorem `thm:main`), 0812.2671 (Theorem `deuxieme`, in full statement). *Not opened:* Anderson's continuation criterion, Sbierski's and Minguzzi's inextendibility papers, and the full text of gr-qc/9709025. Downloads are deleted.
8. *Search:* six title and abstract queries on arXiv and two web queries. None returned Theorem 1, Theorem 2, or the alternative of Corollary 1. This is not a claim of novelty.

**Supported wording:** "If a Cauchy horizon point of a C³ vacuum extension has no net blueshift, then its past contains either a future complete null geodesic, or unbounded curvature or unbounded blueshift in frames moved from the initial surface. (One report, no review.)"
**Not supported:** "a horizon without blueshift has unbounded Kretschmann scalar in its past", and "(R) is proved for C² extensions".

**Next step.** Statement (I). A first case: assume that the metric along γ_∞ converges to a stationary vacuum limit. Then use Proposition 2 to produce a second horizon, and trapped rays between the two horizons.
