# Einstein–massless scalar field with Λ > 0: stability, collapse, and an open set without symmetry (version 2, 2026-12-30)

Replaces the Λ > 0 part of BH_SCALAR.md (that file is unchanged). It contains all repairs of REVIEW_BH_SCALAR.md and one new theorem (Section 4). Same author, one session. **The referee has not seen Sections 3.2, 4, and 5.**
Checks: `bh_scalar_v2/check_v2.py` (identities, all pass), `bh_scalar_v2/collapse.py` (numerical illustration, 42 seconds), `bh_scalar/check.py` (version 1).

**Marks.** PROVED (from X): the argument is written here and uses the cited statements X. PROOF OUTLINED: steps are missing, and I name them. CONDITIONAL: needs a named statement that is not accepted yet. "Read" = I read the statement at the source.

## 0. Final statements

System: Ric(g) = Λg+2dφ⊗dφ, □_gφ = 0, signature (−,+,+,+), Λ > 0. (Hintz–Vasy use (+,−,−,−). There the first equation is Ric(g)+Λg = 2dφ⊗dφ.) r₀ := Λ^{−1/2}. r₋(M) < r₀ < r₊(M) are the horizon radii of Schwarzschild–de Sitter space of mass M, 9ΛM² < 1.

| no. | statement | status |
|---|---|---|
| 0.1 | **Theorem 1.** Stability of slowly rotating Kerr–de Sitter black holes with a scalar field, no symmetry | PROVED (from Hintz–Vasy). A written proof of a remark that Hintz published in 2016 |
| 0.2 | **Theorem 2.** The same near every subextremal Kerr–de Sitter black hole | **CONDITIONAL** on mode stability of linearized gravity (Zenodo 24146364, unchecked) |
| 0.3 | **Theorem 3.** Near each smooth spherical datum on a ball: constrained data exist for each nearby choice of the scalar field, and data without any Killing field exist | PROVED (from elliptic theory and Aronszajn's unique continuation theorem) |
| 0.4 | **Theorem 4 (new).** Each spherical collapse solution in the class of 4.1 that contains one trapped sphere converges, in all derivatives, to a subextremal Schwarzschild–de Sitter black hole between the horizons and slightly beyond. No smallness | PROVED (from the extension principle of Kommemi in the form of arXiv 2611.34542) |
| 0.5 | **Theorem 5.** Each datum of Theorem 4 has a neighborhood, in all data without symmetry, in which each datum forms a black hole with a complete exterior region that converges to Kerr–de Sitter space | PROVED (from Theorems 1, 3, 4, and Cauchy stability) |
| 0.6 | The class contains data that are far from trapped at the start | PROVED (from Christodoulou 1991, not read today, and Cauchy stability) |

- 0.7 **What changed most.** Version 1 needed a special glued datum with an almost trapped sphere. Theorem 5 does not. It covers a neighborhood of *every* spherical datum with exact Schwarzschild–de Sitter exterior that forms a trapped sphere. The gluing construction is now only one example.
- 0.8 **Plain meaning.** With Λ > 0: whenever a round pulse of scalar field makes a trapped sphere, the outside settles down. All small non-round disturbances of this pulse do the same.

---

# 1. Theorem 1

Notation of Hintz–Vasy 1606.04014 (HV). Y = [r₋−ε_M,r₊+ε_M]×S², Ω° = [0,∞)_{t\*}×Y, Σ₀ = {t\* = 0}, (h_{b₀},k_{b₀}) = data of the Schwarzschild–de Sitter metric of mass M on Σ₀, H̄_b^{s,α} = functions that are e^{−αt\*} times s-times (t\*,x)-differentiable L² functions.

**Theorem 1 [PROVED (from HV)].** *Let Λ > 0, 9ΛM² < 1. There are ε, α > 0 such that the following holds for each c₀ ∈ ℝ. Let (h,k,φ₀,φ₁) be smooth on Σ₀, satisfy the Einstein–scalar constraints, and*
*‖h−h_{b₀}‖_{H²¹}+‖k−k_{b₀}‖_{H²⁰}+‖φ₀−c₀‖_{H²¹}+‖φ₁‖_{H²⁰} < ε. No symmetry is assumed.*
*Then there are Kerr–de Sitter parameters b near b₀, a constant c, and (g̃,φ̃) ∈ H̄_b^{∞,α}(Ω;S²T\*M⊕ℝ), such that g = g_{b₀,b}+g̃, φ = c+φ̃ solve the system on Ω° with these data. So abs(g−g_b)+abs(φ−c) = O(e^{−αt\*}) with all derivatives.*

*Proof.* BH_SCALAR.md, Sections 1–3. The referee confirmed each step. Two additions:
1. *Real solutions.* The linear theorem (HV Theorem 5.14) is stated over ℂ. The operators and data are real. Take real parts, as Hintz does in 1612.04489.
2. *Precedent.* Hintz 1612.04489 (proof of his main theorem, label `ThmNLKNdS`) applies the same linear theorem to the direct sum S²T\*M ⊕ T\*M for the Einstein–Maxwell system, with the same numbers. So a direct sum with decaying coupling terms is already in print. Our case S²T\*M ⊕ ℝ is easier, because the coupling is zero at the background. ∎

- 1.1 Hintz 1612.04489, Remark 1.2: "Using the techniques developed in this paper, one can couple a massless neutral scalar field into the Einstein–Maxwell system and prove the global non-linear stability of the slowly rotating KNdS family with constant scalar field." **Theorem 1 is a proof of this remark for zero charge. It is not a new claim.**
- 1.2 For the field equation with mass m² > 0 the same holds with limit φ = 0 and without c.

**Theorem 2 [CONDITIONAL].** *Let b₀ be any subextremal Kerr–de Sitter parameter. Assume mode stability of linearized gravity (Assumption 1.2 of Hintz–Petersen–Vasy 2508.06620). Then Theorem 1 holds near b₀, with "a sufficiently high Sobolev norm" in place of H²¹×H²⁰.*
- 1.3 The assumption is claimed only in Zenodo 24146364, which no human expert has checked.
- 1.4 The scalar input is Hintz 2608.25868, Theorem 1.1 (label `ThmI`), for the frequency of ∂_{t\*}. Hintz–Petersen–Vasy use T = ∂_{t\*}+c∂_{φ\*}. For azimuthal number m the frequencies differ by a real shift. The theorem excludes all real nonzero frequencies, so it transfers. For a massive field one needs 0 < m² ≤ √2Λ.
- 1.5 Theorem 2 is not used below.

# 2. Data on a ball: spaces and topology

K = closed ball with smooth boundary. For an integer N ≥ 4 let
- 𝒞^N(K) = {(h,k,φ₀,φ₁) ∈ H^N×H^{N−1}×H^N×H^{N−1}(K) : h Riemannian, constraints hold}, with the norm topology,
- 𝒞^∞(K) = the smooth elements, **with the topology of 𝒞^N(K), N = 22**.

Constraints (k = ½𝓛_Nh, τ = tr k, φ₁ = Nφ):
- (2.1) R_h−abs(k)²+τ²−2Λ = 2φ₁²+2abs(dφ₀)²,
- (2.2) div_h k−dτ = 2φ₁dφ₀.

**"Open" below always means: open in 𝒞^∞(K) in the topology of H²²×H²¹×H²²×H²¹.** The extension of the data outside K is arbitrary, by domain of dependence.

# 3. Existence of data

## 3.1 Smooth spherical data [PROVED]
**Lemma 3.1.** *In spherical symmetry with area radius r as coordinate on K, let y = N(r) = r k_T. The solutions of the constraints with regular center are given by three free functions φ₀(r), φ₁(r), k_T(r), even in r. Then*
- *m solves the linear equation m′ = r²[½(1−2m/r−Λr²/3+y²)φ₀′²+½φ₁²−yφ₀′φ₁], m(0) = 0,*
- *h = x^{−2}dr²+r²dσ², x² = 1−2m/r−Λr²/3+y², and k = k_s ds²+k_T r²dσ², k_s = k_T+rk_T′+rφ₁φ₀′, ds = dr/x.*

*The data are smooth on K if the three functions are smooth and x² > 0. They depend continuously on the three functions, from C^{N+2} to 𝒞^N(K).*
*Proof.* `check_v2.py` verifies that both constraints hold identically. m is r³ times an even function, x²−1 and k_s−k_T are r² times even functions. So h and k are smooth at the center. ∎

**Consequence (repair of non-emptiness).** Let x₀ be a spherical datum of class C^k on K, k ≥ N+3, for example a glued datum. Approximate the three functions by smooth even functions, equal to a constant, zero, and the old k_T where φ₀ is constant and φ₁ = 0. This gives smooth constrained data arbitrarily close to x₀ in 𝒞^N(K). In the outer part they are exact Schwarzschild–de Sitter data with a slightly different mass (Birkhoff).

**Center (referee's Repair 1).** The gluing of version 1, Lemma 4.1, must be done to order k+1. The spherical wave equation loses one derivative at the center (Kehle–Unger, footnote in the proof of their Corollary 1). Then the solution is C^k. The choice is: first N = 22, then k = 30.

## 3.2 Data without symmetry and with prescribed scalar field [PROVED]

**Theorem 3.** *Let x₁ = (h₁,k₁,φ₀^{(1)},φ₁^{(1)}) ∈ 𝒞^∞(K). Let N ≥ 4.*
- *(a) There are neighborhoods such that for each smooth (φ₀,φ₁) close to (φ₀^{(1)},φ₁^{(1)}) in H^N×H^{N−1}(K) there is (h,k) with (h,k,φ₀,φ₁) ∈ 𝒞^∞(K), and (h,k) → (h₁,k₁) in H^N×H^{N−1} as (φ₀,φ₁) → (φ₀^{(1)},φ₁^{(1)}). So the scalar field is free.*
- *(b) In addition the conformal metric, the free part of k, and the mean curvature τ can be prescribed near those of x₁. All elements of 𝒞^∞(K) near x₁ arise in this way.*
- *(c) Let x₁ be spherical, and exactly Schwarzschild–de Sitter with constant φ and mass M ≠ 0 on an annulus A ⊂ K. Then each neighborhood of x₁ contains data whose development has no Killing vector field near A, not even a local one.*

*Proof of (a), (b).*
1. *Closed manifold.* Put K in N³ = S³. Extend x₁ smoothly and arbitrarily to N³, with a Riemannian metric h₁.
2. *Unknowns.* Free data ζ = (ĥ,Â,τ,φ₀,φ₁) on N³, Â trace-free. Look for a function u > 0 and a vector field W with
 h = u⁴ĥ, σ = Â+LW, k = u^{−2}σ+(τ/3)h, (LW)_{ij} = ∇_iW_j+∇_jW_i−(2/3)div W ĥ_{ij}.
 The constraints become 𝒫_ζ(u,W) = 0 with
 - (3.1) 𝒫¹ = −8Δu+R̂u−abs(σ)²u^{−7}+((2/3)τ²−2Λ−2φ₁²)u⁵−2abs(dφ₀)²_ĥ u,
 - (3.2) 𝒫² = div_ĥσ−(2/3)u⁶dτ−2u⁶φ₁dφ₀.
 
 φ₀ and φ₁ are the *physical* values. They are not rescaled. τ is not assumed constant.
3. *Base point.* For ζ₁ = the data of x₁ (Â = trace-free part of k₁), f := 𝒫_{ζ₁}(1,0) is smooth and vanishes on K.
4. *Linearization at (1,0).* A(u′,W′) = ( −8Δu′+c₁u′−2⟨Â,LW′⟩, div LW′+u′θ ), θ = −4dτ−12φ₁dφ₀. The principal part is (−8Δ, div L), which is elliptic, and all coupling terms have lower order. So A: H^{s+2} → H^s(N³) is Fredholm with index 0 (deform the lower order terms to a self-adjoint operator). Its cokernel is spanned by smooth (ν_i,X_i), i ≤ n, in the kernel of
 - (3.3) A\*(ν,X) = ( −8Δν+c₁ν+⟨θ,X⟩, div LX+4div(νÂ) ).
5. *Unique continuation for (3.3).* Put p = ∇ν, q = div X. Use div LX = ΔX+(1/3)∇q+Ric·X.
 - Δν = O(ν,X). Differentiate: Δp = O(ν,p,X,∇X).
 - ΔX = O(∇q,X,ν,p).
 - Take the divergence of the second equation: (4/3)Δq = O(X,∇X,ν,p,∇p), since div div(νÂ) contains ∇p and no higher derivative.
 
 So U = (ν,p,X,q) satisfies abs(ΔU) ≤ C(abs(U)+abs(∇U)), with a diagonal principal part. By Aronszajn's theorem, U = 0 on N³ if U = 0 on a nonempty open set.
6. *Finite-dimensional correction.* By 5 the (ν_i,X_i) are linearly independent on the open set N³∖K. So there are z₁,…,z_n ∈ C_c^∞(N³∖K) with det⟨(ν_i,X_i),z_j⟩ ≠ 0. Let Z be their span. Let V be a complement of ker A in H^{s+2}. Then (u′,W′,z) ↦ A(u′,W′)−z is an isomorphism V⊕Z → H^s.
7. *Implicit function theorem.* s = N−2 ≥ 2 > 3/2. The map (ζ;u,W,z) ↦ 𝒫_ζ(u,W)−f−z is smooth from (ĥ,Â,τ,φ₀,φ₁) ∈ H^N×H^{N−1}×H^{N−1}×H^N×H^{N−1} and (u,W,z) ∈ H^N×H^N×Z to H^{N−2}. So for ζ near ζ₁ there is a unique small solution (u−1,W,z) ∈ V⊕Z, and it depends smoothly on ζ.
8. *On K* we have f = z = 0, so the constraints hold on K. Also h ∈ H^N, k ∈ H^{N−1}, close to x₁. For smooth ζ, elliptic regularity for (3.1), (3.2) gives smooth u, W.
9. For (a) extend (φ₀,φ₁)−(φ₀^{(1)},φ₁^{(1)}) from K to N³ by a bounded extension operator that preserves smoothness, and keep the other free data. For the last sentence of (b): an element of 𝒞^∞(K) near x₁ satisfies (3.1), (3.2) on K with u = 1, W = 0, when it is used as its own free datum. ∎

*Proof of (c).* Let A′ ⊂ A be a smaller annulus. Choose Y ∈ C^∞(S²) that is not invariant under any one-parameter group of rotations (for example a generic harmonic of degree 2 plus one of degree 3). Choose a function m(r) on A′ below. Take φ₀^ε = φ₀^{(1)}+εψ, φ₁^ε = φ₁^{(1)}+εψ₁ with ψ = Y(ω), ψ₁ = m(r) on A′, and solve by (a).
1. Suppose that for a sequence ε → 0 the development has a nonzero Killing field Z_ε near A′. Then 𝓛_Z(dφ⊗dφ) = 0, so Z_ε(φ) is locally constant. On the slice Z_ε = ν_εN+X_ε. The pair (ν_ε,X_ε) solves the linear Killing initial data equations. They determine it by its 1-jet at one point p ∈ A′. Normalize the 1-jet to 1.
2. The coefficients converge. So a subsequence converges to a nonzero solution (ν,X) for x₁ on A′. There x₁ is Schwarzschild–de Sitter with M ≠ 0, so (ν,X) = a·∂_t+Ω, with Ω a rotation.
3. On A′ we have φ^ε = const+εψ and Nφ^ε = εψ₁. So ν_εψ₁+X_εψ is constant on A′ for each ε. In the limit: aν₀(r)m(r)+Ω(Y) = const, where ∂_t = ν₀N+(radial part), and the radial part gives zero on Y(ω).
4. The mean of Ω(Y) over each sphere is zero. So aν₀(r)m(r) is constant. ν₀ ≠ 0 on an open part of A′. Choose m such that ν₀m is not constant there. Then a = 0, so Ω(Y) = 0, so Ω = 0. This contradicts (ν,X) ≠ 0. ∎

- 3.2.1 Hintz–Vasy use steps 1 and 6 in the time-symmetric vacuum case (their Proposition 11.4). There the operator is scalar.
- 3.2.2 *What the referee's outline needed:* "unique continuation for the coupled elliptic system". This is step 5. The only idea is to add ∇ν and div X to the unknowns.

# 4. Large spherical data: convergence to Schwarzschild–de Sitter

## 4.0 What was known
- Costa 1309.6982 (read): "Given the existence of a non-empty black hole region within the maximal development, one should try to establish a Price law providing exponential decay of a spherically symmetric self-gravitating scalar field with positive cosmological constant. From this, an extraordinary realization of the cosmic 'no-hair' conjecture, with Schwarzschild–de Sitter as attractor, would follow."
- Costa–Girão–Natário–Silva 1707.08975 (read in part): exponential decay on the event horizon is assumed ("it is widely expected").
- Costa–Natário–Oliveira 1801.06549, main theorem (read): convergence along the cosmological horizon is a hypothesis.
- I found no proof for large data (2 web searches today, both extended, and the searches of version 1). I make no claim of novelty.

## 4.1 The class of data and Theorem 4
Metric g = −Ω²du dv+r²dσ². 1−μ := −4r_ur_v/Ω² =: 1−2ϖ/r−Λr²/3.

**Class 𝒮.** Smooth spherical data on a ball K with regular center such that
1. r increases on K from 0 to r_K > √(3/Λ), and r_v > 0 on K (no trapped or marginally trapped sphere);
2. for some R₁: φ₀ is constant and φ₁ = 0 for r ≥ R₁, and the data are Schwarzschild–de Sitter there, with mass M₀, 0 < M₀ < 1/(3√Λ), R₁ < r₊(M₀);
3. r_u < 0 on K∩{r ≤ max(R₁,r₀)} (no anti-trapped sphere there);
4. **the development of K contains a sphere p_t with r_v ≤ 0** (trapped or marginally trapped).

**Theorem 4 [PROVED (from the extension principle, 4.2)].** *Let x₁ ∈ 𝒮. There are M ∈ (0,M₀] and u_H, v_C such that the outgoing cone u = u_H is the event horizon and the ingoing cone v = v_C is the cosmological horizon, both of infinite affine length, r → r₋(M) along the first, and r → r₊(M) along the second. Fix ε_M > 0 small. As t\* → ∞ the solution on {r₋(M)−ε_M ≤ r ≤ r₊(M)+ε_M} converges to Schwarzschild–de Sitter space of mass M with constant φ, uniformly in C^j for each j. So for each j and ε there is a space-like hypersurface in the development of K with data ε-close in C^j to the data of Σ₀ (for mass M).*

Note: 9ΛM² < 1 is a conclusion. The degenerate (Nariai) limit cannot occur, because ϖ ≤ M₀.

## 4.2 Equations and the one external input
κ := Ω²/(−4r_u), γ := Ω²/(4r_v), a(r) := (1−Λr²)/r, ζ := φ_u/r_u, ξ := φ_v/r_v. All of these are verified in `check_v2.py`:
- (4.1) r_v = κ(1−μ), r_u = −γ(1−μ);
- (4.2) ϖ_v = r²φ_v²/(2κ), ϖ_u = −r²φ_u²/(2γ) = ½r²(1−μ)ζ²r_u;
- (4.3) κ_u/κ = rζ²r_u, γ_v/γ = rξ²r_v;
- (4.4) **ζ_v = −φ_v/r−κaζ, ξ_u = −φ_u/r+γaξ**;
- (4.5) (r r_v)_u = κ(1−Λr²)r_u = −(Ω²/4)(1−Λr²), (r r_u)_v = −(Ω²/4)(1−Λr²);
- (4.6) (rφ_v)_u = −r_vφ_u, (rφ_u)_v = −r_uφ_v;
- (4.7) (r_v/Ω²)_v ≤ 0, (r_u/Ω²)_u ≤ 0.

**The key fact is the sign of a in (4.4).** a > 0 for r < r₀, so ζ is damped along outgoing rays. a < 0 for r > r₀, so ξ is damped along ingoing rays. The two damped regions meet exactly at r = r₀, and r₀ lies between the horizons of every subextremal black hole.

**Extension principle (E)** (2611.34542, "Generalised C^k extension principle with Λ > 0", read; the authors refer to Kommemi's Theorem 1.8 for Λ = 0 and say that the proof carries over): *if [U,U′]×[V,V′] without the corner (U′,V′) is in the development 𝒬, r is bounded above and below by positive constants there, and the volume ∫∫Ω²du dv is finite, then (U′,V′) ∈ 𝒬.*

**Volume identity.** By (4.5), for a set 𝓡 of points of a rectangle with r ≤ ρ < r₀ that is bounded by such rays, ∫∫_𝓡Ω²(1−Λr²)/4 du dv = −∫∫(r r_u)_v dv du, and ∫abs(r r_u)du ≤ ½max r². So **Vol(𝓡) ≤ C(ρ)**, for all time. By the first part of (4.5), the same holds for {r ≥ ρ′ > r₀}.

## 4.3 Step 1: the region between the horizons
Below all points are in the development of K.
1. *Mass on K.* On K∩{r ≤ R₁}, r_v > 0 > r_u, so ϖ increases outward, from 0 to M₀. So 0 ≤ ϖ ≤ M₀ on K.
2. *Mass bound.* If r_v ≥ 0 on a segment v = const that starts on K, then ϖ ≤ M₀ on it, by (4.2). At such points with r = r₀, 1−μ ≥ 1−2M₀/r₀−1/3 =: c₀ > 0.
3. *The curve r = r₀.* Let u₀ be the value of u at the sphere r = r₀ of K. For u ≥ u₀ consider the outgoing ray from the center, or from K. If it reaches r = r₀, let v_\*(u) be the first such v. By (4.7), r_v > 0 before v_\*. By 2, r_v ≠ 0 at v_\*, so r_v > 0 > r_u there. So the set of such u is open, and the curve v = v_\*(u) is increasing. Let [u₀,u_H) be the component of u₀, and v_C := lim v_\*(u) as u → u_H.
4. *E := the points with u < u_H on or after the curve (r = r₀ or r > r₀ side).* On E: r ≥ r₀ and r_v > 0. Otherwise take a first point q of E with r_v = 0. On the segment v = v_q back to K all points are in E, since v_\* is increasing. There r ≥ r₀, so r r_v does not decrease in u, by (4.5). It is positive on K. Contradiction.
5. *u_H is finite.* The sphere p_t has r_v ≤ 0. By 3 and 4 it has u ≥ u_H. **In particular the center is regular up to u_H**, since p_t ∈ 𝒬 and J⁻(p_t)∩J⁺(K) is compact. No assumption on naked singularities is needed.
6. *Points with u < u_H, v < v_C are in 𝒬*: they are in the past of the curve r = r₀. On r ≤ r₀ there, r_u < 0: at the center r r_u = 0, on K r_u < 0, and (r r_u)_v < 0. So ϖ ≥ 0 for r ≤ r₀, by (4.2). For points of E go forward in u to the curve: ϖ decreases, so ϖ ≥ 0. So **0 ≤ ϖ ≤ M₀ for u < u_H, v < v_C**.
7. *Upper bound for r.* On v = const < v_C take the maximum of r between K and the curve r = r₀. There 1−μ ≥ 0 (r_u = 0, or r_u ≤ 0 on K). Since ϖ ≥ 0, r ≤ √(3/Λ). So on K the cone v = v_C has r ≤ √(3/Λ) < r_K. So v_C is inside the domain of dependence of K.
8. *The cone u = u_H, v < v_C, is in 𝒬.* Let v₁ < v_C be the first missing value. Choose U < u_H with v_\*(U) > v₁. On [U,u_H]×[V,v₁], r ≤ r(U,v₁) < r₀, and r ≥ r(u_H,V) > 0, since r_v ≥ 0 on u = u_H by continuity. The volume is finite by the volume identity. (E) gives a contradiction.
9. *The cone v = v_C, u < u_H, is in 𝒬.* On [U,u]×[V,v_C] with V > v_\*(u): r is larger than some ρ′ > r₀, because r along v = const first increases and then decreases, by (4.7), and r > r₀ at both ends. The volume is finite. Use (E). Also r_v > 0 on this cone, by 4.
10. *i := (u_H,v_C) ∉ 𝒬.* Otherwise r(i) = r₀, and by 2 r_v > 0 > r_u at i. So the curve r = r₀ continues beyond u_H. Contradiction.

## 4.4 Step 2: bounds without smallness, and infinite time
Choose v with κ = 1 on u = u_H, and u with γ = 1 on v = v_C. Fix numbers ρ₁ < r₀ < ρ₂ close to r₀, or more generally ρ₂ < r₊(M₀), such that 1−2M₀/r−Λr²/3 ≥ c > 0 on [ρ₁,ρ₂]. So 1−μ ≥ c there. Fix a corner rectangle [U₁,u_H]×[V₁,v_C] with r < r₀ on v = V₁ and r > r₀ on u = U₁ near v_C.

**Lemma 4.1.** *abs(ζ) ≤ C and 1 ≤ κ ≤ C for r ≤ ρ₂ (u ≤ u_H, v ≥ V₁). abs(ξ) ≤ C and 1/C ≤ γ ≤ 1 for r ≥ ρ₁ (v ≤ v_C, u ≥ U₁).*
*Proof.* Let r(u,v) ≤ ρ₁. Along the ray back to V₁, r is smaller, so a ≥ a₀ > 0. By (4.4) and Cauchy–Schwarz,
- (4.8) abs(ζ(u,v)) ≤ sup abs(ζ(·,V₁))+C(∫φ_v²κ^{−1}dv′)^{1/2}(∫κe^{−2a₀∫_{v′}^vκ}dv′)^{1/2}.

The first integral is bounded by the change of ϖ, so by M₀. **The second is at most 1/(2a₀), for every function κ > 0.** So ζ is bounded. By (4.3), log κ = ∫rζ²dr from the horizon, which is bounded and ≥ 0. For ρ₁ ≤ r ≤ ρ₂ the time is finite in the sense ∫κdv = ∫dr/(1−μ) ≤ C, by (4.1). The same estimate holds without damping. For ξ interchange u and v. Here γ = exp(−∫rξ²dr) from r to the cosmological horizon. The estimate (4.8) again does not depend on γ. ∎

**Lemma 4.2.** *κ-time is infinite on u = u_H: v → ∞. γ-time is infinite on v = v_C: u → ∞. Both cones have infinite affine length.*
*Proof.* If the v-range is finite, then Vol{r ≤ ρ₂} = ∫dv∫4κ dr ≤ C, and Vol{r ≥ ρ₂} ≤ C by the volume identity. Then (E) gives i ∈ 𝒬, a contradiction. The same for u with ρ₁. The affine length on u = u_H is ∫Ω²dv = ∫4abs(r_u)dv. By (4.5), abs(r_u) grows exponentially once r → r₋ < r₀ (next lemma). The same on the other cone. ∎

**Lemma 4.3 (limits).** *On u = u_H: ϖ ↑ M ≤ M₀ and r ↑ r₋(M). On v = v_C: ϖ ↓ M′ and r → r₊(M′).*
*Proof.* On u = u_H, r_v = 1−μ ≥ 0, r and ϖ are monotone and bounded. So 1−μ has a limit. Its integral over an infinite range is finite, so the limit is 0. The limit radius R ≤ r₀ solves 1−2M/R−ΛR²/3 = 0. R = r₀ is impossible by 4.3 no. 2. So R = r₋(M). On v = v_C, r_u = −(1−μ), ϖ decreases and is ≥ 0, and r is monotone after some u, by (4.7). The same argument gives a root ≥ r₀, so r₊(M′). ∎

## 4.5 Step 3: decay
**Proposition 4.4.** *ζ → 0, κ → 1, ϖ → M uniformly on {r ≤ ρ₂, u ≤ u_H} as v → ∞. ξ → 0, γ → 1, ϖ → M′ uniformly on {r ≥ ρ₁, v ≤ v_C} as u → ∞. So M = M′.*
*Proof.*
1. Let H(v) = abs(φ_v(u_H,v)). By (4.2), ∫H²dv < ∞. By (4.6), at fixed v,
 - (4.9) rφ_v = (rφ_v)(u_H,v)−∫_{r(u_H,v)}^{r}r_vζ dr′, with abs(r_v) ≤ C.
2. For s ≥ 0 let g(s) = limsup_{v→∞} sup{abs(ζ(u,v)) : r(u,v)−r(u_H,v) ≤ s, r ≤ ρ₂}. It is bounded (Lemma 4.1) and nondecreasing.
3. Follow the ray u = const back for a time L. r decreases along it, and r(u_H,·) converges. So r(u,v−t)−r(u_H,v−t) ≤ s+o(1) for t ≤ L. The damping factor over a time t is at most Ce^{−a₀t}, because the ray spends only bounded time in r ≥ ρ₁. By (4.4) and (4.9),
 abs(ζ(u,v)) ≤ Ce^{−a₀L}+C∫₀^Le^{−a₀t}[H(v−t)+∫₀^{s+o(1)}sup_{y≤y′}abs(ζ(·,v−t))dy′]dt.
4. The term with H tends to 0, since H ∈ L². Take the limsup (all terms are bounded), then L → ∞:
 - (4.10) **g(s) ≤ C∫₀^s g(y)dy.** So g = 0, by Gronwall's lemma.
5. κ and ϖ: (4.3), (4.2), integrated in r from the horizon.
6. For ξ interchange u and v. One point is different: along v = const, r is not monotone. But for r ≥ r₀, r r_u increases in v, so r r_u ≤ (r r_u)(u,v_C), which has a finite integral in u. So r(u−t,v) ≥ r(u,v)−o(1), and step 3 holds.
7. Both statements apply for ρ₁ ≤ r ≤ ρ₂, near i. So M = M′. ∎

*Remark.* The proof does not use a decay rate, an energy decay statement, or smallness. It uses only that the flux of φ through the event horizon is finite. In 1+1 dimensions one can solve the wave equation "sideways", in the direction of increasing r. (4.10) is this statement.

**Lemma 4.5 (beyond the horizons).** *For small ε_M the solution exists for u slightly larger than u_H, v ≥ V, r ≥ r₋(M)−ε_M, and ζ → 0, κ → 1, ϖ → M there. The same with ξ, γ for v slightly larger than v_C, r ≤ r₊(M)+ε_M.*
*Proof.* Start at a late v = V, where the cone u = u_H has r close to r₋(M). For u > u_H, r_u < 0, and r along u = const first increases and then decreases, by (4.7). So earlier points of a ray are also in the region. a ≥ a₀. κ ≤ 1. ϖ solves ∂_rϖ = ½r²ζ²(1−2ϖ/r−Λr²/3) at fixed v. So if B = sup abs(ζ) up to time v, then abs(ϖ) ≤ C(1+ε_MB²), and (4.8) gives B ≤ C+C√ε_M·B. So B ≤ 2C for small ε_M. The solution exists by (E) and the volume identity. By (4.5), r r_v ≤ (r r_v)(u_H,v) → 0 with finite integral, so r(u,v−t) ≥ r(u,v)−o(1). Now repeat the proof of 4.4. The other side is the same with γ ≥ 1. ∎

**Lemma 4.6 (derivatives).** *In coordinates (v,r) on [r₋(M)−ε_M,ρ₂] and (u,r) on [ρ₁,r₊(M)+ε_M], all derivatives of κ−1, γ−1, ϖ−M, and dφ tend to 0 uniformly.*
*Proof.*
1. *r-derivatives at fixed v.* Let ζ_j = ∂_r^jζ, T = ∂_v at fixed u = ∂_v|_r+β∂_r, β = r_v = κ(1−μ), ω = φ_v at fixed u. At fixed v: ∂_rκ = rκζ², ∂_rϖ = ½r²(1−μ)ζ², ∂_r(rω) = −βζ. So r-derivatives of κ, ϖ, ω are polynomials in lower ones. (4.4) gives Tζ_j = −(κa+j∂_rβ)ζ_j+F_j, where each term of F_j contains ω or some ζ_i, i < j, as a factor. Near r₋(M), ∂_rβ → 2/(r₋)·(M/r₋−Λr₋²/3) > 0, so the damping is stronger. Away from r₋(M) the time is bounded. ω is o(1) plus CH(v), and ∫H² over unit intervals tends to 0. So ζ_j → 0 by induction. For ξ_j = ∂_r^jξ at fixed u the same holds.
2. *Overlap* ρ₁ ≤ r ≤ ρ₂. There ∂_r|_uζ = −ξ/r−aζ/(1−μ) and ∂_r|_vξ = −ζ/r−aξ/(1−μ), with 1−μ ≥ c. So all mixed derivatives are polynomials in ζ_j, ξ_j without constant term, and tend to 0. ω = βξ → 0 there.
3. *Derivatives in v at fixed r, for r ≤ ρ₁.* By (4.9), based at r = ρ₂ and not at the horizon, rω(v,r) = (rω)(v,ρ₂)+∫_r^{ρ₂}βζdr′. So ω → 0 uniformly, also on the horizon. Then ∂_v|_rζ = −βζ₁−ω/r−κaζ → 0. Repeat: ∂_v^i at fixed r of ω uses the values at ρ₂ (step 2) and lower derivatives of βζ. For ϖ: ∂_v|_rϖ = r²ω²/(2κ)−β∂_rϖ. For κ: differentiate log κ = ∫rζ²dr. ∎

*End of the proof of Theorem 4.* The metric is −4κ²(1−μ)dv²+4κdv dr+r²dσ² in (v,r), and similarly in (u,r). In the overlap ∂_vu|_r = κ/γ → 1 and ∂_ru|_v = −1/(γ(1−μ)), with all derivatives. So a level set of t\* of Schwarzschild–de Sitter space, written in v for r ≤ r₀ and in u for r ≥ r₀, is, after a smooth small change in the overlap, a space-like hypersurface with data as close as desired. Here φ is close to a constant that can depend on the slice. This is sufficient for Theorem 1, because ε there does not depend on c₀. ∎

## 4.6 Numerical illustration (`collapse.py`)
Λ = 1, a Gaussian pulse of large amplitude, Bondi coordinates, 8000 points. In units of static time at r = r₀: abs(ξ) at r₀ decreases from 1.9·10⁻² (t = 3) to 1.4·10⁻⁴ (t = 8). ϖ at r = 1 and r = 1.3 agree to 10⁻⁵. min(1−μ) for r < r₀ decreases to 10⁻³. After t ≈ 8 the values stop decreasing at about 10⁻³. This level appears later on the finer grid, so it is a grid effect near the horizon. This is no proof and is not used.

## 4.7 First failing line for more general data
- **Condition 4 (a trapped sphere) cannot be removed.** Without it u_H can be infinite (dispersal), or the center can become singular before a trapped sphere forms (a naked singularity). The first failing line is 4.3 no. 5.
- **Condition 2.** The exact exterior is used only for ϖ ≤ M₀ < 1/(3√Λ) and for the existence of v_C. For φ that extends beyond the cosmological horizon, a sufficient replacement is 0 < sup_Kϖ < 1/(3√Λ) and r_u > 0 at r_K. If ϖ exceeds 1/(3√Λ) on K, step 2 fails: the limit r = r₀ (Nariai) is then not excluded.
- **No rate** comes from Section 4. The exponential rate follows afterward from Theorem 1.

# 5. The open set of collapse data

**Black hole (repaired definition).** Let M_K be the maximal development of data on K, and Ω°_T ⊂ M_K the region that Theorem 1 gives on a late slice, with its functions r and t\*. Let r_c be a radius between the horizons. On K use the area radius of x₁. Put W = K∪Ω°_T and A = W∩{r ≥ r_c}. Define
- (5.1) **𝓑 := {p ∈ W : r(p) < r_c and J⁺(p)∩A = ∅}.**

So 𝓑 is the set of points of W on the inner side of the exterior that cannot send a signal to it. This is the referee's Repair 4 with one restriction: p ∈ W and r(p) < r_c. Without the restriction, points of M_K in the future of {r = r₊+ε_M} would satisfy the condition, because they are neither in K nor in Ω°_T. With it, no point near or beyond the cosmological horizon counts.

**Theorem 5 [PROVED (from Theorems 1, 3, 4, and Cauchy stability)].** *Let x₁ ∈ 𝒮 be a datum on K as in Theorem 4. There is an open set 𝒰 ⊂ 𝒞^∞(K) (topology of H²²×H²¹×H²²×H²¹, Section 2) with x₁ ∈ 𝒰, such that for each datum in 𝒰, and each extension beyond K:*
1. *the development contains a region [T,∞)_{t\*}×Y on which g → g_b exponentially, with g_b a slowly rotating Kerr–de Sitter metric, and φ → constant exponentially. The curves r = r_c have infinite proper time;*
2. *𝓑 is not empty and contains closed trapped surfaces;*
3. *if the event horizon of x₁ does not meet K (that is, u_H is larger than the value of u at the center of K), then no point of K is in the black hole. So the black hole forms in the evolution;*
4. *if the data extend to a complete noncompact Cauchy surface, the development is future null geodesically incomplete.*

*𝒰 contains, for each scalar data (φ₀,φ₁) close to those of x₁ in H²²×H²¹, data with exactly this scalar field. 𝒰 contains data whose development has no Killing vector field.*

*Proof.*
1. Theorem 4 gives a slice Σ_T in the development of K with data ε/2-close to Schwarzschild–de Sitter data of mass M, in C²² say, with ε from Theorem 1 for M. J⁻(Σ_T)∩J⁺(K) is compact. By Cauchy stability in wave gauge relative to x₁ (smooth), data close to x₁ in H²²×H²¹ induce data ε-close in H²¹×H²⁰ on Σ_T. They are smooth. Apply Theorem 1.
2. For late t\*, g is close to g_b, which is close to the metric of mass M. For r₋−ε_M ≤ r ≤ r₋−ε_M/2, r decreases along each future causal curve. Such a curve leaves Ω°_T through {r = r₋−ε_M}. The outward direction there is the future direction, so it does not return to Ω°_T. It does not return to K either, since K is achronal. So these points are in 𝓑. The round spheres there have two negative expansions, since this holds for the metric of mass M and is an open condition.
3. For x₁, each point of K with r ≤ r_c has u < u_H, so it is in the past of {r = r_c} in Ω°_T, by 4.3. K∩{r ≤ r_c} is compact, so t\* ≤ T₁ is sufficient for one T₁. By Cauchy stability this holds for near data. Points of K with r ≥ r_c are not in 𝓑 by definition.
4. Penrose's theorem, with Ric(L,L) = 2(Lφ)² ≥ 0.
5. The last paragraph is Theorem 3, with the annulus in {R₁ < r < r_K}. ∎

- 5.1 The set 𝓑 does not depend on r_c in an essential way: points of Ω°_T at late time with r between two such radii can reach both radii.
- 5.2 **Which spherical data are covered?** All smooth data in 𝒮. So: every regular spherical pulse with exact exterior that produces a trapped sphere, for every size, and arbitrarily close to the threshold of black hole formation, as long as a trapped sphere forms. The size of the neighborhood is not uniform. It tends to zero at the threshold.
- 5.3 **Data far from trapped [PROVED (from Christodoulou 1991 and Cauchy stability)].** *For each δ > 0 there is x₁ ∈ 𝒮 with 2ϖ/r ≤ δ on K∩{r ≤ R₁} and with event horizon not meeting K.* Take Λ = 0 and data on an outgoing cone, flat inside r₁, with the field in a thin shell r₁ < r < r₂. Christodoulou's criterion gives a trapped sphere if 2(m₂−m₁)/r₂ exceeds a function of r₂/r₁−1 that tends to 0 with r₂/r₁ → 1. So 2m/r can be as small as desired at the start. Smooth the data, solve backward in a thin strip, and choose K there. All this happens in a compact region. Replace Λ = 0 by Λ > 0 with Λr₂² small, using Lemma 3.1. By Cauchy stability the trapped sphere persists. The exterior mass satisfies 9ΛM₀² ≪ 1. (I took the criterion from memory of its standard statement. Not read today.)
- 5.4 **The glued datum** of version 1 (Lemma 4.1 there, to order k+1, then smoothed by 3.1) is also in 𝒮. It is no longer needed.

# 6. Inputs

| input | where used | read at the source? |
|---|---|---|
| Hintz–Vasy 1606.04014: Theorem 5.4 (resonance theory), Theorem 5.14 (linear theorem for bundles), Proposition 3.10 (gauge data), Theorems 4.1, 4.2, 4.4 (mode stability, constraint damping, spectral gap), Theorem 11.1 (Nash–Moser, from Saint-Raymond), Theorem 11.2 (vacuum stability) | Theorem 1 | statements yes; Section 5 and Section 11 with proofs; Sections 7, 8, 9.1 (proofs of 4.1, 4.2, 4.4) no |
| Hintz 1612.04489, Remark 1.2 and the proof of the main theorem | precedent only | yes |
| Dyatlov 1010.5201, Theorem 1: for slow rotation, u−Π₀f decays exponentially up to and beyond both horizons, Π₀f = constant | scalar resonances. (Also proved directly in BH_SCALAR.md, Lemma 2.2, so not needed) | yes |
| Extension principle with Λ > 0: 2611.34542, Section on the maximal development; origin: Kommemi 1107.0949, Theorem 1.8 (Λ = 0) | Theorem 4 | first yes (statement), second no |
| Aronszajn 1957, unique continuation for abs(ΔU) ≤ C(abs(U)+abs(∇U)) | Theorem 3 | no (standard) |
| Cauchy stability for the Einstein–scalar system in Sobolev spaces | Theorem 5 | no (standard) |
| Penrose's incompleteness theorem | Theorem 5, item 4 | no (standard) |
| Christodoulou 1991, formation of trapped surfaces | 5.3 only | no |
| Kehle–Unger 2211.15742, Theorem 2A, proof of Corollary 1; 2304.08455, Corollary 2 with its sketch of proof ("contain the full event horizon, for ε sufficiently small") | 5.4 only (example) | yes |
| 2611.34542, Theorems C1 and 2 (gluing with Λ > 0) | independent support for 5.4 | statements yes |
| Hintz–Petersen–Vasy 2508.06620, Hintz 2608.25868, Zenodo 24146364 | Theorem 2 only | statements yes; Zenodo: summary only |

# 7. What kind of weak-cosmic-censorship statement this is, and is not

**It is:** for Λ > 0, with matter and without symmetry, a stable family of examples of the behavior that cosmic censorship predicts. Each datum in an open set forms a black hole. Observers who stay between the horizons live forever, and see no singularity in the development of K. The open set now contains a neighborhood of each spherical datum of the class 𝒮, so also of data that start far from trapped.

**It is not:**
1. a result for Λ = 0. There is no statement on future null infinity.
2. a result for generic data. The open set is a union of neighborhoods of spherical data. Their size is not controlled.
3. a result at the threshold of black hole formation, where naked singularities are expected. Data on the threshold are not covered, and the neighborhoods shrink there.
4. a statement on data that do not form a trapped sphere.
5. a statement on the region far beyond the cosmological horizon, or on the black hole interior.
6. a new mechanism for stability. Theorem 1 was announced as a remark in 2016. The parts written here are the proof of that remark, the constraint argument, and the convergence theorem for spherical collapse.

In version 1 the initial ball contained an almost trapped sphere. For the glued example this is still true. For Theorem 5 it is not required.

# 8. Λ = 0: corrected list of checks
The proof itself is the subject of BH_SCALAR_FLAT.md (another author). Here only the list is corrected. H1 = Hintz 2606.28253.

| no. | check | state in version 1 |
|---|---|---|
| 1 | structure at null infinity, constraint propagation | done |
| 2 | admissibility and tame estimates of the coupled linear operator | done at the level of the definitions of Hintz 2606.28008 |
| 3 | exterior region (`ThmEx0`, `ThmExPhg`) with φ | open, routine |
| **4** | **boosted exterior problem (`ThmExBoStab`): φ must be pulled back with g by the boost with unknown parameter, in the changed gauge near null infinity, and must depend smoothly on the parameter** | **missing in version 1** |
| 5 | model operators for the scalar block, with growing zero energy solutions r^lY_l | open |
| 6 | the six steps of late-time decay for the coupled system | open |
| **7** | **parameter and gauge changes act on φ: the terms (D_g□)(𝓛_ωg)φ with *growing* gauge potentials ω (translations, boosts, center-of-mass motion) must be estimated in the required spaces** | **only implicit in version 1** |
| **8** | **efficient parametrization for the direct sum: φ needs its own index set, and the term t\*^{−λ}·1 is a zero energy solution without decay in r** | **incomplete in version 1** |
| 9 | Nash–Moser for the coupled system | open, routine |
| **10** | **completeness of future null infinity: not part of the main theorem of H1. It needs a separate argument from the decay of g** | **missing in version 1** |

So the Λ = 0 statement is a program, not a reduction to a finished list. Status: PROOF OUTLINED.

# 9. Table of review points

| review point | where handled | result |
|---|---|---|
| gap 1: smooth constrained data near the C^k datum | 3.1 | closed, PROVED |
| gap 2: data without symmetry, φ prescribed (outline in the review) | 3.2, Theorem 3 | closed, PROVED, with unique continuation written |
| gap 3: definition of the black hole, line 0.3 | (5.1); summary 0.5 | closed. One restriction added to the referee's form |
| gap 4: one derivative at the center; order of N and k | 3.1 (last paragraph), 2 | closed: N = 22 first, then k = 30 |
| topology of the open set | 2 | stated |
| gap 5: Theorem 2 | 0.2, 1.3, 1.4 | CONDITIONAL; frequency shift, norm, and mass range added |
| gap 6: Λ = 0 list | 8 | four items added |
| gap 7: real parts; precedent of the direct sum | 1, proof of Theorem 1 | added |
| review 8.5: convergence of spherical collapse only outlined | 4 | proved for the class 𝒮 |
| review 13: character of the result | 7 | adopted |

# 10. What a referee should check first
1. **4.3 no. 4 and no. 6** (sign of r_v beyond r = r₀; ϖ ≥ 0). They give v_C and the bound for r.
2. **(4.8)**: the bound of ζ that does not depend on κ. It replaces smallness.
3. **(4.10)** and the passage to the limsup.
4. The use of (E) for Λ > 0. The source states it with reference to Kommemi's proof for Λ = 0.
5. Theorem 3, step 5.
6. The definition (5.1).

Relative confidence, from high to low: Theorem 1; Theorem 3; Proposition 4.4; Theorem 5 given Theorem 4; the details of 4.3 and Lemma 4.6; 5.3.
