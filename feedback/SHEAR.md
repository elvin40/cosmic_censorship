# Random gravitational shear outside a spherical singular cone (2026-12-30)

> **Prior-work note (2026-12-30, PRIOR_WORK_4.md E).** No erratum and no remark on the Li–Liu hypothesis were found. The journal version (101 pages) differs in length from arXiv v2 (88 pages) and was not read; compare the theorem there before any public statement about an error. Related: Zhou (Zenodo 24355964) and An–Wu arXiv:2609.04723.

> **Note (2026-12-30, LILIU_HIGHER.md, unrefereed).** The higher-derivative existence theorem holds only with a corrected hypothesis: shear, lapse derivative, and Lφ all in H^{n+3} (Li–Liu's H^{n+1} for the last two is insufficient; counterexample in LILIU_HIGHER.md 2.3). Exponents of Theorem B are unchanged. The one-leg case needs n = 8 and data in H^{11}. Theorem A must fix lapse and scalar field on C₀ in H^{10}, not H^8. Steps "lapse derivative" and "restart on later cones" were checked and found correct.

One author, no second reader. Script and log: `shear/checks.py`, `shear/checks.log`. No other file was changed.
Labels: PROVED (argument written here), PROVED GIVEN (HR) (see 1.3), CITED (read at the source, proof not checked), NUMERICAL, FORMAL, CONJECTURE, UNVERIFIED (not opened).
Main source: Li–Liu, arXiv:1710.02422v2, read in TeX: Sections 1 and 3, parts of Section 4 (lower-order estimates), Sections 5, 6, 7. Numbers such as "(5.4)" are not used, because I read the TeX labels and not the printed numbers.

## 0. Results

- 0.1 **Theorem A [PROVED, input: Li–Liu as printed].** Let N be **any** spherical singular past cone (2m/r < 1, 2m/r not → 0). In Li–Liu's own space of continuous shears, the set of exteriors without trapped surfaces that accumulate at O is contained in a shy set. The noise law depends on N. Li–Liu proved "first category". So this adds the probability version.
- 0.2 **Theorem B [PROVED GIVEN (HR)].** Let N have the mean blueshift rate κ, 0 < κ < 1, and e = κ/(1−κ). One universal Gaussian shear noise W of Hölder regularity p−, p < min(1,e), has this property: for **every** shear z in C^{0,β}, with β < p close to p, the exterior with shear z + W almost surely has closed trapped surfaces that accumulate at O. So the exteriors without them are shy in C^{0,β}, for each β < min(1,e).
- 0.3 For κ ≤ ½ the exponent e is the expected sharp one. This removes the restriction κ ≤ 1/3 of Li–Li (arXiv:2609.15107) for this statement. Solution 1 (κ = 0.386) is covered up to its full exponent 0.629.
- 0.4 For κ > ½ (solutions 2, 3) the proof stops at exponent 1 in place of e = 1.95, 3.30. The missing estimate is stated in 6.1.
- 0.5 With one leg in place of many, (HR) is needed only in the form that Li–Liu assert in their proof. Then the exponent is κ/(1+κ). For solutions 1, 2, 3: 0.279, 0.398, 0.434.
- 0.6 **What was not proved.** (i) The estimate (3.5) of WCC.md for the difference of two shears in a norm over angles. I prove a weaker one-sided statement with the infimum over angles (5.1). It is sufficient for the random theorem. (ii) Any statement with a perturbed interior. (iii) Weak cosmic censorship.
- 0.7 **The zeros of the shear are not an obstacle.** A trace-free tensor on the sphere has zeros. Rough noise moves them with v. So the integral over v is positive at every angle, almost surely (Lemma 1). The isotropic criterion of Li–Liu is therefore sufficient, and no anisotropic theorem is needed.

---

## 1. Setting and input

### 1.1 Equations and notation
Double null coordinates (v,u,ϑ), O at u = 0, N = {v = 0}, u = −r on N, t = −log(abs(u)), |u₀| = 1, t = 0 on the initial outgoing cone C₀. L = ∂_v. Ω = lapse, ω(t) := Ω² on N, h = 1−2m/r on N. The lapse derivative is called ω̂ := ∂_v log Ω.
On N (CITED, Li–Liu, checked by differentiation):
- (1.1) ∂_t log ω = −ψ², ψ = r∂_uφ on N; ∂_t log(ωh) = −a, a = μ/(1−μ). So γ(t) = ∫a = −log(ωh) + const.
- (1.2) φ_N := r∂_vφ on N satisfies abs(∂_tφ_N) = ωh·abs(ψ).

Off N, the equations that decide trapping are
- (1.3) ∂_v(trχ′) = −Ω^{−2}( ½(Ωtrχ)² + |Ωχ̂|² + 2(∂_vφ)² ), χ′ = Ω^{−2}·(Ωχ). The shear enters exactly like the scalar field.
- (1.4) D̲(Ωχ̂) − ½Ωtrχ̲·Ωχ̂ = Ω²(∇⊗η + η⊗η − ½trχ·χ̲̂ + ∇φ⊗∇φ). At leading order r|Ωχ̂| is carried unchanged along N.

So a shear of size v^p on C₀ has, on the cone t, the size L = v^p/ω(t) relative to the focusing r·trχ-type term. One scale-invariant unit is σ = vω(t)/r = v·e^{t}ω(t). This is the amplification by e^γ.

### 1.2 Assumption on N
- (N_κ): log ω(t) = −κt + o(t), 0 < κ < 1. For 2m/r bounded away from 1 this is γ(t) = κt + o(t). REVIEW_SIX.md 1.4 gives that bound at a first singular point. Self-similar and echoing cones satisfy (N_κ) with κ = ⟨a⟩.
- No bound on a, ζ, or θ is assumed.
- *Consequence.* φ_N has a limit φ_∞, since ∫ωh|ψ| ≤ (∫ω)^{1/2}(∫ωψ²)^{1/2} < ∞. By the same bound on [t,∞),
 (1.5) abs(φ_N(t) − φ_∞) ≤ ω(t)^{1/2}(∫_t^∞ω)^{1/2} = e^{−κt+o(t)}. PROVED (∫_t^∞ωψ² = ω(t) by (1.1)).
- If φ_∞ ≠ 0 and the scalar datum is continuous at N, trapped surfaces accumulate at O for every admissible shear (CITED: Li–Liu's corollary for bounded φ_N, since their function f tends to at least φ_∞² and Ω → 0). So assume φ_∞ = 0.

### 1.3 The three cited theorems
Norms: H^n(v,u) = scale-invariant Sobolev norm on the sphere. c = universal constants.
- **(E) Existence** (their Theorem "Existence"). Data on N spherical. On C_{u₀}, for 0 ≤ v ≤ δ, let 𝒜 ≥ 1 bound r‖Ωχ̂‖_{H⁷}, r‖ω̂‖_{H⁵}, r‖Lφ‖_{H⁵}, and sup|φ_N| on [u₀,u₁] (their ℱ = 1). Let Ω₀(u₀) ≤ 1, W = max(1,|log(Ω₀(u₁)/Ω₀(u₀))|). If
 Ω₀²(u₀)δ|u₁|^{−1}ℰ²W ≤ 1, C²δ|u₁|^{−1}W𝒜 ≤ 1, Ω₀²(u₀)Ω₀^{−2}(u₁)δ|u₁|^{−1}𝒜 ≤ 1,
 the solution exists up to u₁, with norms bounded by c𝒜 at the order H⁴. Here ℰ² ≤ 1 + log(|u₀|/|u₁|).
- **(T) Trapping** (their general theorem on trapped surfaces). Let 𝒜 ≤ a, Ω₀²(u₀)a ≥ C^{−2}Ω₀⁴(u₀)ℰ², Ω₀²(u₀)a ≥ 16C^{−2}(∫Ω₀²h|ψ||u|^{−1}du)², and let u₁ solve Ω₀²(u₁)|u₁| = C²Ω₀²(u₀)δa. If inf_ϑ∫₀^δ r²(|Ωχ̂|²+2|Lφ|²)dv ≥ 17C²Ω₀²(u₀)δa on C_{u₀}, the sphere (δ,u₁) is closed and trapped.
- **(I) Instability** (their theorem for non-smooth data). φ_N bounded, data bounded by A in H^{10}, H⁸, H⁸. Put f′(ũ) = δ̃^{−1}inf_ϑ∫₀^{δ̃}|Ωχ̂|². Here δ̃(ũ) → 0 is a function of N only. If limsup Ω₀^{−1}(ũ)f′(ũ) > 32, trapped surfaces accumulate at O. (This is their case with parameter 1.) If φ_N is unbounded, they accumulate for all data.
- **(HR) Higher order.** (E) holds with H^{n+3}, H^{n+1}, H^{n+1} for the data and H^n for the solution, for each n ≥ 4, with constants that depend on n. Li–Liu use the case n = 7 and write "We omit the details here". They also omit the proof of the bound for all quantities on the initial cone. The equations for higher derivatives are linear in the top order, so I expect no difficulty. **I did not prove (HR).**
- *Meaning for rough data.* As in Li–Liu: each approximation by smooth data with the same bounds has a uniformly strictly trapped sphere at the stated place, after finitely many terms. Existence of a rough solution (Luk–Rodnianski) is UNVERIFIED here.

### 1.4 Free data
The lapse and the scalar field on C₀ are fixed. The conformal metric is ĝ = round·exp(∫₀^vk dv′), with k a trace-free symmetric tensor on the round sphere, k(0) = 0. Then r|Ωχ̂| = ½|k|(1+O(v·sup|k|)). So the free data k form a **linear** space:
- 𝓘 = {k ∈ C⁰([0,1];H^{10}), k(0) = 0} (Li–Liu's space),
- X_β = {k ∈ C^{0,β}([0,1];H^{N₀}), k(0) = 0}, N₀ large.

---

## 2. Two lemmas on noise

**Lemma 1 [PROVED].** Let Ψ₁,…,Ψ₁₀ be the real tensor harmonics of order ℓ = 2 (both parities). Let G₁,…,G₁₀ be functions in L²(0,1), linearly independent. Then inf_ϑ∫₀¹|ΣG_j(v)Ψ_j(ϑ)|²dv > 0.
*Proof.* If the integral is zero at ϑ, then ΣG_jΨ_j(ϑ) = 0 for almost every v. Fix a basis of the fiber. Linear independence gives Ψ_j(ϑ) = 0 for all j. But the Ψ_j span the fiber at each point: Σ_m|₂Y_{2m}|² = 5/4π, and at the pole the span is a nonzero real subspace that is invariant under rotations of spin 2, so it is the whole plane. The integral is continuous in ϑ, and S² is compact. ∎

**Lemma 2 (small values, uniform in a shift) [PROVED].** Fix p > 0. Let W(v) = Σ_jΨ_j∫₀^v(v−s)^{p−1/2}dB_j(s), B_j independent Brownian motions. For δ < 1 and any z let Q_δ(ϑ) = δ^{−1}∫₀^δ|z+W|²dv. Then for each A, ε > 0:
 (2.1) P( inf_ϑQ_δ < δ^{2p+2ε} and sup_v‖z+W‖_{C¹(S²)} ≤ A ) → 0 as δ → 0, uniformly in z.
*Proof.*
1. *One angle.* W(δv) has the law of δ^pW(v). Take K orthonormal functions f_i in L²(0,1). In a fixed frame at ϑ, the components (y_i) = ∫(z(δv)+W(δv))f_idv ∈ (R²)^K form a Gaussian vector with covariance δ^{2p}M. M is positive definite: if a combination f of the f_i has ∫W·f = 0 almost surely, the adjoint fractional integral of f is zero, so f = 0. (The fiber components come from the 10 independent processes and, by the span property, have a definite covariance, uniformly in ϑ.) So the density is at most C_Kδ^{−2pK}. Since Q_δ ≥ Σ|y_i|², P(Q_δ(ϑ) ≤ 4x) ≤ C_K(x/δ^{2p})^K.
2. *All angles.* If ‖z+W‖_{C¹} ≤ A, then Q_δ^{1/2} is CA-Lipschitz on S². Take a net of spacing x^{1/2}/(CA). It has at most CA²/x points. If inf Q_δ < x, then Q_δ ≤ 4x at a net point. So the probability is at most C_KA²x^{−1}(x/δ^{2p})^K. With x = δ^{2p+2ε} this is C_KA²δ^{2εK−2p−2ε}. Take K > 1+p/ε. ∎

- 2.1 *No rotation invariance and no infinite number of angular modes is needed.* Ten Brownian motions are sufficient.
- 2.2 *Regularity.* W is in C^{0,p′}, p′ < p, for p ≤ 1 (classical), and smooth in ϑ.

---

## 3. Theorem A: every singular spherical cone

**Theorem A [PROVED, input (I)].** Let N be smooth away from the vertex, spherical, with 2m/r < 1 and 2m/r not → 0. Let the lapse and the scalar field on C₀ be fixed as in Li–Liu. There is a Gaussian measure P on 𝓘 such that for every z ∈ 𝓘, almost surely, the exterior with free data z + W has closed trapped surfaces that accumulate at O. So the set without them is contained in a Borel shy set of 𝓘.

*Proof.* If φ_N is unbounded, (I) gives trapping for all data. Let φ_N be bounded.
1. *Noise.* Ω₀(ũ) → 0. Choose ũ_n → 0 with δ_n = δ̃(ũ_n), δ_{n+1} < δ_n/2, and Σg_n < ∞, where g_n² = Ω₀(ũ_n)^{1/2}. Let χ_{n,1}, χ_{n,2}, χ_{n,3} be bumps of height 1 with disjoint supports in (δ_n/2,δ_n), each of width δ_n/6. Put W = Σ_ng_nΣ_{i≤3}Σ_{j≤10}ξ_{nij}χ_{n,i}(v)Ψ_j(ϑ), ξ independent standard normal. Since Σg_nE|ξ| < ∞, the sum converges uniformly in v, in every H^s, almost surely. So W ∈ 𝓘.
2. *Small values.* On (δ_n/2,δ_n) only block n is present. Condition on the other blocks. The three projections of z+W on χ_{n,i} at a fixed angle are independent and have densities ≤ C/g_n² on R². So P(δ_n^{−1}∫₀^{δ_n}|z+W|² ≤ 4x) ≤ C(x/g_n²)³. The net argument of Lemma 2 gives, with x = C′Ω₀(ũ_n),
 P(inf_ϑ < x, sup‖z+W‖_{C¹} ≤ A) ≤ CA²x^{−1}(x/g_n²)³ ≤ C″A²Ω₀(ũ_n)^{1/2} → 0.
3. *Conclusion.* So P(inf_ϑ ≥ C′Ω₀(ũ_n) for infinitely many n) ≥ limsup P(…) ≥ P(sup‖z+W‖_{C¹} ≤ A) for each A. Let A → ∞: probability 1. With C′ large and 1.4, limsup Ω₀^{−1}f′ > 32. Apply (I).
4. *Measurability.* The event in 3 is a countable combination of continuous functions of k. It is Borel, has full measure for every shift, and implies trapping. This is the definition of shy for the complement. P is a Radon measure on a separable Banach space, so it can be restricted to a compact set. ∎

- 3.1 This uses no rate of the blueshift. The noise law must then depend on N, because Ω₀ can decay arbitrarily slowly.

---

## 4. Theorem B: Hölder noise with the blueshift exponent

**Theorem B₀ (deterministic) [PROVED GIVEN (HR)].** Let N satisfy (N_κ), e = κ/(1−κ), and 0 < s < min(1,e). There are ρ > 0 and N₀, which depend on κ and s, with this property. Let the data on C₀ satisfy, for a sequence δ → 0,
- (4.1) sup_{v≤δ}( ‖Ωχ̂‖_{H^{N₀}} + ‖rLφ − φ_N(0)‖_{H^{N₀}} ) ≤ δ^{s}, ‖ω̂‖_{H^{N₀}} ≤ A,
- (4.2) inf_ϑ δ^{−1}∫₀^δ|Ωχ̂|²dv ≥ δ^{2s+2ρ}.

Then for all small δ in the sequence there is a closed trapped surface at v = δ, and these surfaces accumulate at O.
*With only one leg* (M = 1 below), (HR) is needed for n = 7 only, and the theorem holds for s < κ/(1+κ).

*Proof.* Put δ = e^{−D}, S = δ^s, and A(x) = max(−s,−κx).

**Step 1, exponents.** Choose τ with s/κ < τ < 1+s. This is possible since s < e means s/κ < 1+s. For 0 ≤ x ≤ τ:
- (a) −1+x+A(x) < 0. This function increases in x (κ < 1), and at τ it is −1+τ−s < 0.
- (b) −1+x+2A(x) < −s. It is piecewise linear. At x = 0: −1 < −s, **here s < 1 is used**. At x = s/κ: −1+s/κ−2s < −s. At τ: −1+τ−2s < −s.
- (c) κτ > s.

Let ρ be so small that (a), (b), (c) hold with margins 10ρ. Put T = τD, t_j = jT/M, with M fixed so large that e^{10T/M} ≤ e^{ρD}. Below, "loss" means a factor at most e^{2ρD} in total: powers of e^{T/M}, powers of D, constants c^M, and e^{o(T)}. M is fixed before D → ∞.

**Step 2, one leg.** On the cone t_j put, as suprema over v ≤ δ,
 Z_j = r‖Ωχ̂‖+‖rLφ−φ_N‖, Y_j = r‖ω̂‖, 𝔞_j = max(ω(t_j), Z_j, Y_j, sup_{t≥t_j}|φ_N|),
in H^{n_j}, with n_j decreasing by a fixed number per leg. Replace v by ω(t_j)v. Then Ω² = 1 at (0,t_j), δ becomes ω(t_j)δ, and r‖Ωχ̂‖ is divided by ω(t_j). So (E) applies with 𝒜 = 𝔞_j/ω(t_j) ≥ 1. All three smallness conditions follow from
 (4.3) cD²·(ω(t_j)/ω(t_{j+1}))·δe^{t_{j+1}}𝔞_j ≤ 1.
The solution then exists for t_j ≤ t ≤ t_{j+1}.

**Step 3, change of the shear and of Lφ on one leg.** Insert the bounds of (E) in (1.4). In the scaled units, δ′ = ω(t_j)δ and 𝒜 as above:
 ∫|u||∇η|du ≤ cδ′|u|^{−1}𝒜ℰ, ∫|u||η|²du ≤ cδ′²|u|^{−2}𝒜²ℰ², ∫|u||Ωtrχ||Ωχ̲̂|du ≤ cδ′|u|^{−1}𝒜²,
 and the term from Ωtrχ̲+2/|u| has the last size also. The equation for Lφ−φ_N/r has the same sizes times W (their estimate of ℰ, terms 1 to 6, read). In the original units
 (4.4) Z_{j+1} ≤ c(Z_j + E_j), E_j = cD²·δe^{t_{j+1}}𝔞_j².
 The norm estimate has a constant c in front of Z_j. For the lower bound I need the pointwise version: q(u) = r|Ωχ̂|(v,u,ϑ) at fixed (v,ϑ) satisfies
 (4.5) |q(t_{j+1}) − q(t_j)| ≤ E_j.
 This follows from (1.4) contracted with Ωχ̂ (their formula for ∂_u(|u|²|Ωχ̂|²)). The shift vector b gives the extra term |u||∇_bΩχ̂|, with |b| ≤ cδ′²|u|^{−2}𝒜W^{1/2}. Its integral is at most cδ′²|u|^{−2}𝒜²W^{1/2}, which is smaller.

**Step 4, the lapse.** ω̂ satisfies D̲ω̂ = Ω²(K+…) + ¼ΩtrχΩtrχ̲ − ½(Ωχ̂,Ωχ̲̂) + LφL̲φ. There is no zero-order term, so r‖ω̂‖ loses the factor θ = e^{−T/M} per leg, apart from sources. The sources are bounded by |u|^{−2}·loss·(Z_j + E_j + sup|φ_N| + ω(t_j) + (ω(t_j)𝔞_j)^{1/2} + δe^{t_{j+1}}𝔞_j²). By (4.3) with a margin, the last term is at most θ𝔞_j. The square root is at most θ^{−1}ω(t_j)+θ𝔞_j. So
 (4.6) Y_{j+1} ≤ D^c(θY_j + θ^{−1}(Z_j+E_j+ω(t_j)e^{o(T)})).

**Step 5, induction.** Claim: Z_j ≤ loss·S and 𝔞_j ≤ loss·(S+ω(t_j)), so 𝔞_j ≤ loss·δ^{−A(t_j/D)}.
- By (1.5), sup_{t≥t_j}|φ_N| ≤ loss·ω(t_j).
- If the claim holds at j, (a) gives (4.3), and (b) gives E_j ≤ e^{−5ρD}S. Then (4.4) gives Z_{j+1} ≤ loss·S.
- Iterate (4.6): Y_{j+1} ≤ loss·(e^{−t_{j+1}}A + S + max_{i≤j}θ^{j−i}ω(t_i)). Since κ < 1, θ^{j−i}ω(t_i) ≤ loss·ω(t_{j+1}), and e^{−t} ≤ loss·ω(t).
- There are M steps, and M is fixed. So the claim holds for j ≤ M.

**Step 6, the cone T.** Write ω̃ = ω(T). By (4.5), |q(T)−q(0)| ≤ ΣE_j ≤ Me^{−5ρD}S. So (4.2) gives inf_ϑδ^{−1}∫₀^δq(T)²dv ≥ ¼δ^{2s+2ρ}. Apply (T) from the cone T, in the scaled units, with a = loss·(S+ω̃)/ω̃.
- By (c), S/ω̃ ≥ e^{9ρD}. So a ≥ e^{9ρD}, larger than each power of D.
- u₁ is defined by ω(t₁)e^{−t₁} = C²ω̃δ𝔞_M. By (4.3), at t = T the left side is larger than the right side. The left side tends to 0. So t₁ > T exists. Since ω(t₁) ≤ ω̃, t₁−T ≤ cD.
- So ℰ² ≤ cD ≤ C²a. Also (∫ωhω̃^{−1}|ψ|dt)² ≤ ∫(ω/ω̃)dt·∫(ω/ω̃)ψ²dt ≤ cD ≤ C²a/16.
- The lower bound needed is, in original units, inf_ϑδ^{−1}∫q²dv ≥ 17C²ω̃𝔞_M. The right side is at most loss·ω̃S ≤ loss·e^{−9ρD}S². The left side is at least ¼e^{−2ρD}S². With loss ≤ e^{2ρD} this holds for large D.

So the sphere (δ,t₁) is trapped. δ → 0 and t₁ > T → ∞, so these spheres accumulate at O.

**One leg.** M = 1, 𝔞₀ = const, ω(0) = 1. (4.3) is δe^{(1+κ)T} ≪ 1, E₀ = cD²δe^T ≪ S, and κτ > s. These are satisfied for some τ if and only if s < κ/(1+κ). ∎

- 4.1 `checks.py` scans the conditions of Step 1 for seven values of κ. The largest s agrees with min(1,e), and with κ/(1+κ) for one leg, to 0.003. NUMERICAL.
- 4.2 *Generators.* In Step 3 the total angular motion of a generator is at most loss·δ²e^{2t}ω𝔞, which is ≪ 1. So steering (STEER.md) does not act near O. This confirms WCC.md 2.5.1 for this problem. PROVED GIVEN (HR).
- 4.3 *Relation to the 1/3 in Li–Li.* Their existence condition is δ|u|^{p−1}a ≤ ε, with the amplitude aδ^γ. The iteration over many legs replaces a sharp weight in one existence theorem. It costs angular derivatives, and it does not reach the end point s = e.

**Theorem B [PROVED GIVEN (HR)].** Let N satisfy (N_κ), and 0 < β < min(1,e). Let the scalar datum on C₀ be fixed, with ‖rLφ(v)−φ_N(0)‖_{H^{N₀}} ≤ Av^β, and let the lapse be smooth. There is p₀ > β, which depends on κ and β, such that for each p ∈ (β,p₀) and **every** z ∈ X_β, almost surely, the exterior with free data z+W has closed trapped surfaces that accumulate at O. So the exteriors without them are contained in a Borel shy set of X_β.
*Proof.* If φ_∞ ≠ 0, see 1.2. Let φ_∞ = 0. Take s < β, so close to β that the margin ρ of Theorem B₀ can be chosen uniformly near β, and then p with p−s < ρ/2. z+W is in C^{0,β} almost surely, so (4.1) holds for all small δ. The two sides of 1.4 differ by a factor 1+o(1). By Lemma 2 with ε = ρ/4, and as in step 3 of Theorem A, inf_ϑQ_δ ≥ δ^{2p+2ε} for infinitely many δ = 2^{−n}, almost surely. Since p+ε < s+ρ, (4.2) holds with room for the constant. Apply Theorem B₀. Borel: as in Theorem A. W is in a compact subset of X_β up to small probability. ∎

- 4.4 *One leg:* the same for β < κ/(1+κ), with (HR) at n = 7 only.
- 4.5 *Scalar noise at the same time* is permitted, if it has the regularity β in v and is smooth in ϑ. Only its size is used.
- 4.6 *Self-similar family:* κ = k². The result is shy for β < k²/(1−k²) if k² ≤ ½.

**Corollary C (random interior, spherical until the singular point) [PROVED GIVEN (HR)].** Let the spherical scalar data h be deterministic or random, in C^{0,β}, with first singular label V. Switch on the shear noise W(v−V) for v > V, independent of h. Then almost surely one of these holds: there is no first singular point at the center; or N does not satisfy (N_κ) with κ/(1−κ) > β for some κ < 1; or trapped surfaces accumulate at O.
*Proof.* Condition on h. The interior up to N depends only on h on [0,V]. Apply Theorem B, and then Fubini. The regularity of the scalar datum at N is transferred to C₀ by finite regular evolution. Li–Liu ask for smooth data on N away from the vertex; a rougher N needs their limiting argument. ∎

- 4.7 *The noise must start at V.* Shear noise before V makes the interior non-spherical. Then N is not spherical, and (E), (T) do not apply. So Corollary C is **not** the full hypothesis (I) of WCC.md Theorem 4. It is the replaced form 3.8.1 there, for spherical interiors.

---

## 5. What is proved on uniqueness of the exterior

- 5.1 **Corollary D [PROVED GIVEN (HR)].** Let N be as in Theorem B₀, φ_∞ = 0, s < min(1,e). Let an exterior satisfy (4.1) for all small δ and have no trapped surfaces near O. Then for all small δ
 inf_ϑ (δ^{−1}∫₀^δ|Ωχ̂|²dv)^{1/2} < δ^{s+ρ}.
 Suppose in addition that sup_{v≤δ}‖Ωχ̂‖_{H^{N₀}} is at most C_εδ^{−ε} times this infimum, for every ε > 0, and that the scalar part of (4.1) holds for every s < min(1,e). Then the shear is O(δ^{s}) in the norm of (4.1), for every s < min(1,e), if N₀ is infinite (all angular norms). *Proof of the second part:* let s* < min(1,e) be the supremum of the valid exponents. For s < s* close to s* the bound improves s by ρ, which is bounded below near s*. This is a contradiction. ∎ (The first exponent s > 0 must be assumed.)
- 5.2 This is the shear analog of (3.5) in WCC.md, in the form "one exterior is the one with zero shear". The norm is an infimum over angles. A bound for the supremum needs an anisotropic criterion with the sharp blueshift scale. An (2401.02003) and Li–Li have such criteria on self-similar cones with k² < 1/3. OPEN here.
- 5.3 A fixed pattern v^αψ(ϑ) is **not** covered, since ψ has zeros. So Theorem C of ROUTE_TRAP.md 4.6 stays open. With two patterns ψ, ψ̃ without common zeros, on alternating dyadic intervals, Theorem B₀ applies. That gives explicit examples for α < min(1,e).

## 6. Beyond exponent 1

- 6.1 *Why s < 1.* In (b) at x = 0 the error of the black box is δ, since (E) bounds the change of the shear by δ·(size of all fields)². In exact spherical symmetry this change is zero. The correct bound should be proportional to the non-spherical part:
 **(P)** On each leg, Z_{j+1} ≤ loss·Z_j and |q(t_{j+1})−q(t_j)| ≤ loss·δe^{t_{j+1}}𝔞_jZ_j, where Z_j now measures the shear and the distance of Lφ and ω̂ from a fixed spherical exterior background that is bounded for σ ≤ σ₀.
- 6.2 **Conditional statement [PROVED, given (HR), (P), and such a background].** Theorem B₀ and Theorem B hold for all s, β < e, 0 < κ < 1. For β ≥ 1 the space is C^{j,β′}, with the derivatives of the shear at N equal to zero. *Proof.* (b) is replaced by −1+x+A(x) < 0, which is (a). The rest is unchanged. Lemma 2 holds for each p > 0. The background scalar field stays in 𝔞_j, with size loss·ω(t). ∎
- 6.3 *Reasons to expect (P).* (i) Linear test, PROVED: let ψ_{uv} = −Pψ, abs(P) ≤ Cω/|u|², ψ = 0 on N. Then sup_{v≤δ}|ψ_v(u)−ψ_v(u₀)| ≤ loss·δe^tω(t)·sup|ψ_v|, because |ψ| ≤ δ·sup|ψ_v|. The factor is σ, and the change is proportional to the wave itself. Axial waves on the background have this form (ROUTE_NEAR.md; not rechecked). (ii) Li–Li state bounds with the factor (δ/|u|^{1−p})^γ for all non-spherical quantities and permit γ ≥ p/(1−p). Their setting has k² < 1/3. CITED.
- 6.4 For solution 2, (P) would give shear noise of class C^{1,0.95−}, that is, C²-type perturbations of the metric. CONJECTURE.

## 7. Numerical check of Lemma 1

ℓ = 2 noise, 300 samples per line, 7200 angles, 300 steps in v. Ratio of the smallest to the largest value over the sphere:

| p | mean over v of abs(W)²: median | 1 % quantile | at one fixed v: median |
|---|---|---|---|
| 0.25 | 0.115 | 0.045 | 4e−5 (grid value of a zero) |
| 0.60 | 0.027 | 0.008 | 4e−5 |
| 0.95 | 0.010 | 0.003 | 5e−5 |

At one v the shear has zeros. The mean over v has none. No Einstein evolution without symmetry was run. The transport law was tested only in spherical symmetry (WCC.md 3.9).

## 8. What "trapped surfaces accumulate at O" means

- 8.1 Each neighborhood of O contains a closed trapped surface that lies in the domain of dependence of data arbitrarily close to N. This excludes a naked O in the local sense of WCC.md 3.8.
- 8.2 It does not prove complete null infinity. Without symmetry this step is not known (ROUTE_TRAP.md 5.4). A second singular point elsewhere is not excluded.
- 8.3 The converse is not claimed: "no trapped surface near O" does not imply naked.
- 8.4 The result depends on roughness. In a class above the exponent e, a recent preprint claims nonlinear stability of the self-similar solutions in spherical symmetry (Singh–Zheng 2605.16235, abstract and introduction read). This agrees with the role of e here.

## 9. Relation to the literature

| source | statement | difference |
|---|---|---|
| Li–Liu 1710.02422 | same cones as Theorem A; first category, C⁰ shear | Theorem A: shy, for each shift. Theorem B: Hölder exponent |
| Li–Li 2609.15107 | self-similar, k² < 1/3; families of shears with trapping, all exponents below k²/(1−k²), exterior version in a remark | here: almost every rough shear, and κ up to ½ with the same exponent, also echoing cones |
| An 2401.02003 | self-similar, k² < 1/3; shear in a small disk; many directions | no measure statement |
| An–Wu 2609.04723 | nearly round N | needed for a non-spherical interior |
| Christodoulou 1999 | spherical; codimension | the model for the argument |

- 9.1 *Search:* arXiv (6 queries: prevalence, almost surely, random, Gaussian, probability, shear with instability), 2 web searches, Zenodo (2), GitHub (2). No random or prevalence statement for shear was found. This is not a complete search. I claim no novelty.
- 9.2 The estimates of Sections 3 to 5 are all from Li–Liu. New in this file: the noise lemmas, the many-leg iteration, and the exponent count.

## 10. Hostile pass: points that I checked

- 10.1 *Scaling of v.* The conditions of (E) do not change under v → λv if ℱ𝒜 ≥ Ω₀²(u₀). So 𝔞_j ≥ ω(t_j) is the only requirement. This is essential in Step 2.
- 10.2 *The lapse ω̂ is not small on C₀.* A direct use of (E) keeps it at size 1 and gives only κ/(1+κ). Step 4 is necessary.
- 10.3 *A shift z that is larger than the noise.* It is permitted, since (T) needs only (inf)² ≥ C·ω̃·(sup), and ω̃/S is a positive power of δ. The gap p−β must be small.
- 10.4 *A shift that cancels the noise.* Excluded by Lemma 2, which is uniform in z.
- 10.5 *Constants c^M.* M is fixed before δ → 0. So they are harmless. N₀ and M tend to infinity as β → min(1,e).

## 11. Results table

| statement | label | my probability that it survives a second reader |
|---|---|---|
| Lemmas 1, 2 | PROVED | 96 % |
| Theorem A | PROVED, input Li–Liu | 92 % (given Li–Liu) |
| Theorem B, one leg, β < κ/(1+κ) | PROVED GIVEN (HR), n = 7 | 88 % |
| Theorem B, β < min(1,e) | PROVED GIVEN (HR) | 80 % |
| (HR) is true | asserted for n = 7 by Li–Liu | 95 % |
| Corollary C, Corollary D | PROVED GIVEN (HR) | 80 % |
| Section 6.2, β < e | conditional on (P) | 75 % for the implication; 85 % that (P) is true |
| two-exterior bound (3.5) for the shear, all angles | OPEN | – |
| random data with a perturbed interior | OPEN | – |
| weak censorship | OPEN | – |

## 12. Open items

- 12.1 Write (HR). It is a repetition of Li–Liu Section 4 with n derivatives.
- 12.2 Prove (P). This is the best next step. It extends the result to solutions 2 and 3.
- 12.3 Anisotropic criterion on cones with (N_κ): then a fixed pattern ψ, and the supremum over angles in Corollary D.
- 12.4 Non-spherical interior. This needs scale-invariant bounds on N (link L2 of WCC.md) and an existence theorem such as An–Wu's.
- 12.5 Cones with (N_κ) replaced by a lower rate only (liminf). Theorem B₀ uses upper and lower bounds of ω.
- 12.6 Not checked: the parts of Li–Liu that I did not read (top-order energy estimates), and their omitted steps.

## 13. What to check first

1. Step 4 of Section 4: the equation for ω̂, and the claim that its sources are bounded by Z_j, ω(t_j), and small multiples of 𝔞_j.
2. Step 2: the scaling, and that (E) can be restarted on the cone t_j with non-smooth-in-v data bounds only.
3. Condition (b) at x = 0. It is the only reason for s < 1.
4. Lemma 2, step 1: definiteness of the covariance, uniform in ϑ.

**Plain meaning.** Suppose that a spherical collapse has reached a naked singularity, and that slightly rough random gravitational waves then arrive from outside. With probability one these waves form trapped surfaces next to the singular point, but this does not yet prove that the singularity is always hidden, and it assumes that the inside stays perfectly spherical.
