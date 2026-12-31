# Naked singular data whose rescaled interior converges to an echoing solution (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, smooth characteristic data, regular center. One author, one session, no second reader. Scripts and logs: `exit_echo/`.
Labels: PROVED (argument here, from the named inputs), PROOF OUTLINED, CONDITIONAL, FORMAL, NUMERICAL (no error bounds), CITED. PROVED does not mean refereed.
P_R, X, V(f), b(t), Theorems A to F: SYNTHESIS.md. a = μ/(1−μ), μ = 2m/r, C = past cone of the first singular point O, r_C = radius on C, t = −log r_C, θ = r∂_rφ, ζ = −r∂_uφ/ν, λ = ∂_vr, ν = −∂_ur.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem 1 (no concentration at the center).** At late times, if the solution is small and smooth at scales comparable to r_C near the center, it is small at all smaller scales. No small dense core can persist | PROVED from the field equations and NOLIMIT.md 3.1 (Section 3) |
| 1.2 | **Theorem 2.** At a first singular point of smooth data, the mass ratio on the past cone does **not** tend to 0. There is a universal a_* > 0 with limsup a_C ≥ a_*. **So case (II) of SYNTHESIS.md 5.7 is empty** | PROVED from 1.1, LIMITS.md Theorem 1 (input: the 1991 criterion), and Christodoulou's 1993 small variation theorem (Section 4) |
| 1.3 | **Theorem 3 (stable set).** Spherical, any smooth echoing background 𝔅 with mean blueshift κ < 1. The data whose solution stays near 𝔅 satisfy a Lipschitz condition defined by the growing modes. Threshold: k > κ/(1−κ)+2 | PROVED (Section 2) |
| 1.4 | **Theorem 4 (entry).** If all rescaled limits at O are phases of 𝔅, in the weak sense of NOLIMIT.md 3.4, then the solution is close to 𝔅 in C^k at **all** late times, on a ball slightly larger than the past cone, center included | PROVED from 1.1 and LIMITS.md Theorems 1, 2 (Section 5) |
| 1.5 | **Theorem 5.** The smooth data whose rescaled interior converges to *some* smooth echoing solution with at least one physical growing mode form a **meager** set in C^∞. No amplitude ordering, no blueshift drop, no list of echoing solutions | PROVED from 1.3, 1.4 (Section 6) |
| 1.6 | This is "meager", not "nowhere dense". "Nowhere dense inside P_R", and the exit lemma for these data one by one, need one more fact: one side of the unstable direction of 𝔅 leads to a trapped sphere | CONDITIONAL on (U₊) (Theorem 6) |
| 1.7 | **Task 3 did not close.** "Every naked smooth echoing solution has a growing mode" is not proved. The proposed argument fails because the topologies do not match, and they fail to match exactly at k = κ/(1−κ) | Section 7 |
| 1.8 | Under the amplitude ordering (E_c), every smooth echoing solution with non-monotone central blueshift has a physical multiplier with abs(z) ≥ 1 | PROVED UNDER (X), (E_c) (7.5) |
| 1.9 | A growing mode is also *necessary*: a linearly stable naked echoing solution would disprove smooth weak censorship | CONDITIONAL on stability of the exterior (7.4) |

1.10 **Plain meaning.** Smooth naked singularities that look more and more like a known type of repeating solution are exceptional, if that repeating solution is unstable. We also show that a smooth singularity cannot be "weak": the mass ratio on its past cone must return to a fixed positive size. What remains is a singularity with no repeating limit, or with a repeating limit that is stable.

1.11 **Coordination.** EXIT_SMALL.md (another author, same day) appeared after Sections 3 and 4 were written. It proves the same result as 1.2 by the same mechanism (selection of a core, no incoming radiation, second limit backward in time, static, trivial). Neither text used the other. Differences: EXIT_SMALL.md controls L² norms of j along rays that avoid all earlier cores, works for C¹ and Hölder data, and uses Theorem 27 for recurrence. Here the derivative bound w outside the core replaces this, the proof is shorter, and only smooth data are covered. Theorem 1 here is also needed for a_C not small (Theorem 4). The authors are the same kind of model, so the agreement is only moderate evidence. For 1.2, cite EXIT_SMALL.md as the main text.

## 2. Task 1: the stable-set theorem in spherical symmetry

### 2.1 Formulation without gauge and without constraints
Use Bondi coordinates (Christodoulou): u = proper time at the center, h = ∂_r(rφ), a bar = mean over [0,r]. So φ = h̄, θ = h−h̄, g = exp∫₀^r θ²dr′/r′, 1−μ = ḡ/g, and
 (2.1) (∂_u − ½ḡ∂_r)h = (g−ḡ)θ/(2r).
Let u_* be the time of the singular point, T = −log(u_*−u), x = r/(u_*−u), H(T,x) = h. Then
 (2.2) H_T = −(x−½ḡ)H_x + βθ, β = (g−ḡ)/(2x).
This is an **autonomous flow for one free function**. Its symmetries are H → H+c, H → −H, translation of T (this is the scaling), and the choice of u_*.

**Background 𝔅.** A solution of (2.2) for all T, smooth on 0 ≤ x ≤ x_C(T)+δ₀, with 𝔅(T+P) = 𝔅(T)+c₀ (P is the full period; φ → −φ after P/2 is permitted). x_C(T) is the past cone. Assume
- (B1) κ := mean of a on C is < 1;
- (B2) every ray inside C reaches the center before O (this is the definition of C as the *first* singular ray).

Put e = κ/(1−κ). Let 𝓜 = {±𝔅(τ)+c} be the family of all phases.

### 2.2 What changes against INTERIOR_PROOF_V2.md

| there | here |
|---|---|
| Theorem 1 (nontrapping, computer-assisted, special to solution 1) | One space dimension. The only characteristics are the rays x′ = x−½ḡ. Backward in T, every ray from 0 ≤ x ≤ X tends to C, exponentially and uniformly, by (B1) and (B2). **No computer, no property of solution 1.** |
| Theorem 2 by defect measures | Duhamel's formula (2.4) |
| constraints, wave gauge, chart Ψ, residual gauge modes | none. The chart is the identity |
| RT region beyond the cone; analyticity | only smoothness on x ≤ x_C+δ₀. Near C, y = q(T)(x−x_C) with q periodic satisfies y′ = (1−κ)y+O(y²). So {y ≤ y_b} is an outflow domain for small y_b, also for perturbed solutions. X(T) := x_C+y_b/q |
| φ → −φ after half a period | shift by c₀ after P: work modulo constants |
| rate 3κ−(k−3/2)(1−κ) in H^k (tensor components of the wave gauge) | s_j = κ−j(1−κ) in C^j. This is the scalar rate |
| phases 𝖲, 𝖢 must stay near a fixed value | removed by a section (2.4.1) |

Write X^j = C^j([0,X])/ℝ in a T-periodic coordinate that fixes the outer end.

### 2.3 Linear statement [PROVED]
Let S be the linearization of the period map at 𝔅.
**Lemma 2.1.** *On X^j the essential spectral radius of S is at most e^{P s_j}, s_j = κ−j(1−κ). For j > e it is below 1. The eigenvectors with abs(z) ≥ ρ > e^{Ps_j} are the same in X^j and X^{j+1}, and they are smooth.*
*Proof.* The linearized equation is ψ_T = −(x−½ḡ)ψ_x + βψ + Nψ. N contains only integrals of ψ: −βψ̄, ½δḡ·𝔅_x, (δg−δḡ)θ/(2x), with δg = g∫₀^x 2θ(ψ−ψ̄)dx′/x′. Since β = O(x) and θ = O(x), N maps C^j to C^{j+1}. So N is compact on C^j. Let W be the evolution without N. Then
 (2.4) S = W_P + ∫₀^P W_{P,s}N S_s ds = W_P + compact, and the same for Sⁿ.
W_Tψ = exp(∫β)·ψ∘Ξ, Ξ = the backward ray map. Modulo terms with fewer derivatives, ∂^jW_Tψ has the factor exp(∫β)(∂_xΞ)^j. Along a ray, log ∂_xΞ = −∫(1−½ḡ_x), and ½ḡ_x = (g−ḡ)/(2x) = β. On C, βdT = a·½ḡdT/x = a dt, with mean κ per unit of T. So the factor is e^{(κ−j(1−κ))T} up to constants on C, and up to e^{δT} on [0,X], since all rays tend to C. For the last statement see IP Theorem 2 (two levels). ∎

- 2.3.1 *Exact modes.* Constants have been divided out. The phase mode is ∂_T𝔅, z = 1. The choice of u_* gives **E_tr = ∂_T𝔅+x∂_x𝔅, z = e^P**. A *physical growing mode* is a generalized eigenvector with abs(z) > 1 that is not a multiple of E_tr.
- 2.3.2 The threshold j > e is the number of LIMITS.md and of Theorem 14 of the other body. See 7.3.
- 2.3.3 For solution 1, Lemma 2.1 and the count are in Kuang (C^k, k ≥ 2, unrefereed). I claim no novelty for 2.3.

### 2.4 Theorem 3 [PROVED]
Let k−2 > e, k ≥ 3. Let 𝒯_ε = set of H with C^k distance ≤ ε from 𝓜, at the matching phase. E_u = span of all modes with abs(z) > 1 (E_tr included), P_u = its spectral projection, transported to every phase.

**Theorem 3.** *There are ε₀, L as follows. Let H, H′ have orbits under (2.2) that stay in 𝒯_ε for all T ≥ 0, ε ≤ ε₀, and ‖H−H′‖_{k−1} ≤ ε₀. Then*
 (2.5) abs(P_u(H−H′)) ≤ Lε‖H−H′‖_{X^{k−1}}.
*No convergence, no rate, and no bound on the drift of phase or constant is assumed.*

*Proof.*
1. *Section.* If 𝔅 is not stationary, choose a functional ℓ₀ on X¹ with ℓ₀(∂_T𝔅(0)) = 1. Flow to the first time where ℓ₀(H) = ℓ₀(𝔅(0)). Let 𝒫 be the return map after n₀ periods. An orbit in 𝒯_ε gives an orbit of 𝒫 that stays Cε-close to the fixed point. The two flow times differ by O(‖H−H′‖_{k−2}), and ∂_TH is in C^{k−1}. So the section changes H−H′ by the linear flow, a multiple of ∂_T𝔅, and O(ε)‖H−H′‖_{k−1} in X^{k−2}. P_u annihilates ∂_T𝔅. (If 𝔅 is stationary modulo constants, no section is needed.)
2. *Two estimates.* For D = H−H′: D_T = −(x−½ḡ)D_x+βD+(integral terms)+½(ḡ−ḡ′)H′_x. ḡ−ḡ′ has one derivative more than D. So
 - (a) ‖ΔΦ−SD‖_{k−2} ≤ Cε‖D‖_{k−1} (one derivative is lost, because the transport speeds differ by O(ε));
 - (b) ‖ΔΦ^{n₀}‖_{k−1} ≤ C₀(e^{(s_{k−1}+δ)Pn₀}+o(1))‖D‖_{k−1}+C_{n₀}‖D‖_{k−2}, o(1) for ε → 0 at fixed n₀. This is the factor of Lemma 2.1 along the perturbed rays. H′_x is in C^{k−1}, since H′ is in C^k.
3. These are (H16) and (H17) of IP 5.2, and Lemma 2.1 gives (H15). Take ρ_c > 1 with no multiplier in 1 < abs(z) ≤ ρ_c, r = ρ_c^{n₀}. The cone argument IP 5.5.3 applies word for word: if the E_u part of a difference exceeds the rest once, it grows at least like (3r)ⁿ, a contradiction. (The Lean files cover the version r < 1, not this one.) ∎

**Addendum (existence) [PROVED].** *Suppose that E_tr is the only mode, apart from ∂_T𝔅, with abs(z) ≥ 1. Then every H in 𝒯_ε, ε small, has a choice of u_* for which the orbit converges to 𝓜 exponentially in C^k.* So a neighborhood of 𝓜 converges.
*Proof.* E_u is one-dimensional, and the parameter u_* moves H along E_tr. This is IP 5.3, 5.4 with D = 1: the intermediate value theorem replaces the degree. The phase and the constant converge, because their changes are quadratic in the decaying part. ∎

## 3. No concentration at the center

This is the key technical point of task 2. Weak limits (NOLIMIT.md 3.4) say nothing at r/r_C → 0.

3.1 **The quantity w = r∂_rh.** From (2.1), along an ingoing ray, with ρ = log r,
 (3.1) dh/dρ = −aθ, dw/dρ = (1−2a)w − 𝒮, 𝒮 = θ((1+a)θ²−3a);
and on a cone θ_σ = w−θ, a_σ = (1+a)(θ²−a). *Proof of (3.1):* h_uv = ∂_v(aνθ/r) with ν_v = νaλ/r, λ_u = −aνλ/r. ∎ Check: the residual of (3.1) on smooth self-similar states falls to 2e−7 under refinement (`ss_spectrum.log`).
So w decreases toward the center if a is small, and its source is cubic or a·θ.

3.2 **Definition.** Fix a small universal ε. For a cone u and a radius R(u) (a small multiple of r_C, or r_C) let q = max(a, abs(θ), abs(w)) and ρ_*(u) = sup{r ≤ R(u) : q ≥ ε}, or 0 if q < ε on (0,R(u)].

**Theorem 1 [PROVED; input NOLIMIT.md 3.1].** *Let O be a first singular point, all statements on v ≤ V. Suppose that for each η > 0, q < ε on ηr_C ≤ r ≤ R(u) for all late u, R(u) = δr_C with δ fixed. Then ρ_*(u) = 0 for all late u. The same holds, uniformly, for sequences of solutions.*

*Proof.*
1. *Selection of a time.* The hypothesis says ρ_* = o(r_C). Suppose ρ_*(u₁) > 0 at arbitrarily late u₁. Let K be large. If ρ_*(u) ≤ 2ρ_*(y₀) on the window of length ℓ(y₀) = Kρ_*(y₀)^{1−ε}R^ε before y₀ = u₁, stop. If not, choose y₁ in the window with ρ_*(y₁) > 2ρ_*(y₀), and repeat. (Time is normalized by ν = 1 at r = R.) The radii double, so the total displacement is ≤ CK(max ρ_*)^{1−ε}R^ε = o(r_C). The process stops, because ρ_* = o(r_C). Result: late times y with ρ_*(u) ≤ 2ρ_*(y) on the window before y.
 On r ≥ 2ρ_*(y), a < ε, so ν ≥ (2ρ_*(y)/R)^ε there. So the window has length at least cKρ_*(y) in the time normalized at r = 2ρ_*(y).
2. *Limit.* Rescale to ρ_*(y) = 1 and let K → ∞. Every ray at r ≥ η, u ≤ 0, was at r > 2 earlier, in bounded time, since ν ≥ c(η) there (∂_σ log ν = a ≤ A). For r > 2, h is Lipschitz with abs(w) ≤ ε. For η ≤ r ≤ 2: a ≤ A (NOLIMIT.md 3.1), ∫θ²dσ ≤ log(1+A)+A·length, and (3.1) bound h, θ, w. So a subsequence converges, locally uniformly with (h, φ, a, log ν, log λ), on {u ≤ 0, r > 0}. The limit satisfies (3.1) and the cone equations, 0 ≤ a ≤ A, q ≤ ε for r > 2, and q = ε at (u,r) = (0,1). (w converges there by (3.1), once step 3 shows that w → 0 at the far end of the ray. If the limit is trivial, w_n(1) → 0.)
3. *Decay for r ≥ 2, uniform in u ≤ 0.* Integrate (3.1) from r′ = ∞. Since abs(w) ≤ ε, the end term vanishes, and abs(w(r)) ≤ Cε∫_r^∞(r/s)^{1−2ε}(abs(θ)+a)ds/s. Also abs(θ(r)) ≤ 2ε(2/r)+r^{−1}∫₂^r abs(w), and a_σ ≤ −a+(1+ε)θ². With the weight min(r,L)^{3/4} the supremum is finite, and it closes for small ε uniformly in L. So abs(θ)+a ≤ Cr^{−3/4}, then abs(w) ≤ Cr^{−3/2}, then
 (3.2) a, abs(θ) ≤ C/r, abs(w) ≤ C/r², abs(h−h_∞) ≤ C/r².
 So the total mass M(u) = lim_{r→∞}m is finite, ≤ C, m(u,r) ≥ M(u)−C/r, and M does not increase in u. No radiation comes in. (h_∞ is one constant: along a ray to the past h has a limit, and two rays differ by ∫w ds/s → 0.)
4. *Backward translation.* M(u) increases to M_− ≤ C as u → −∞. Translate u → u+u_j, u_j → −∞. By the uniform bounds a subsequence converges to a solution on u ∈ ℝ, r > 0, with (3.2) and constant mass M_−.
5. *It is static.* On a ray v, m(u₁,v)−m(u₂,v) ≤ C/r → 0 as v → ∞. So ∫(rφ_u)²du → 0 as v → ∞ (and there is no outgoing dust). Since ∂_v(rφ_u) = νφ_v = O(λr^{−2}), rφ_u = O(1/r), so ζ = O(1/r). Let ψ = φ−h_∞. Then ∂_v(rψ) = λ(h−h_∞) = O(λr^{−2}), and (rψ)_u = −νψ+rφ_u → 0 as v → ∞. So rψ = Q+O(1/r) with a constant Q. So
 θ = −Q/r+O(r^{−2}), ζ = −Q/r+O(r^{−2}), a = 2M_−/r+O(r^{−2}), uniformly in u.
 Let (θ_s,a_s) be the static solution (θ = ζ, functions of r) with the same Q, M_−. It exists near r = ∞, since (0,0) is a node with equal rates of θ_ρ = −(1+a)θ, a_ρ = (1+a)(θ²−a). Let D(r) = sup over all points with radius r′ ≥ r of r′²·(differences of θ, ζ, a). Integrate from r = ∞: dθ/dρ = −(aθ+ζ) along the ray to the past, dζ/dσ = −(aζ+θ) along the cone to the future. This gives D ≤ (½+C/r)D for the first two, and ≤ CD/r for a (use r·a). So D = 0 for large r. The same two integrations, on short steps, give equality for all r > 0.
6. *A static solution with 0 ≤ a ≤ A for all r > 0 is trivial.* If θ ≠ 0, then abs(θ) ≥ c/r as r → 0. From ∂_ρ log(1+a) = θ²−a, log(1+a(r₀))−log(1+a(r)) = ∫(θ²−a)dρ → +∞. But the left side is ≤ log(1+A). If θ = 0, then m is constant and a is unbounded unless m = 0. (`extra.log` shows both cases.)
7. *Conclusion.* So M_− ≤ C/r for every r, M_− = 0, and M(u) ≤ 0 for all u. So m = 0, θ = 0, w = 0 in the limit of step 2. This contradicts q = ε at (0,1). ∎

- 3.2.1 *Mechanism.* A core that keeps its size for many crossing times has bounded mass and receives no radiation. It must stop radiating, so it is static. A static core with nonnegative mass and no horizon does not exist.
- 3.2.2 *Credit.* An–Chen–He 2612.33501, Section 4, uses a related argument (long triangles in units of the mass, selected windows, trivial limit), as described in NODUST.md 2. New here, as far as I know: the backward selection of the time and the application on the past cone. I claim no novelty.
- 3.2.3 *Where smoothness enters.* Only in the hypothesis at scale r_C. For rough data w is not small near C. The rough interiors of DRIFT.md 2.2 with k(U) → 0 and ∫k² = ∞ have a_C → 0. They do not satisfy the hypothesis, so there is no conflict.

## 4. The mass ratio on the past cone does not tend to zero

**Theorem 2 [PROVED; inputs: Theorem 1, LIMITS.md Theorem 1 (so the 1991 trapping criterion), Christodoulou 1993 small variation theorem].** *Let O be a first singular point of smooth data. Then limsup_{t→∞}a_C(t) ≥ a_* > 0, a_* universal.*

*Proof.* First let a_C → 0.
1. *Collar.* a_C ≤ ½ at late times, so (H2), (H3) hold with c = ½. LIMITS.md Theorem 1 bounds all ∂_σ^jθ on −d ≤ σ ≤ 0 by universal constants. Since m ≤ m_C, μ ≤ μ_Cr_C/r → 0 uniformly on r ≥ ηr_C. A limit of θ in the collar satisfies a_σ = (1+a)(θ²−a) with a = 0. So θ → 0, and w = θ_σ+θ → 0, uniformly in the collar.
2. *Scales r ≥ ηr_C.* These rays were in the collar a bounded time earlier. By (3.1) h and w change by o(1) and w stays o(1). θ = h−φ → 0, because φ_σ = θ and ∫θ²dσ → 0. So the hypothesis of Theorem 1 holds with R = r_C.
3. By Theorem 1, applied for every small ε, 𝓔(t) := sup_{r≤r_C}abs(w) → 0.
4. *Exponential decay.* abs(θ) ≤ 𝓔, a ≤ 2𝓔², abs(𝒮) ≤ 8𝓔³. Along a ray v ≤ V, dρ/dt = −W with W = exp∫_σ^0(1−a) ≥ 1. So log r has fallen by at least t−t₀ since t₀. By (3.1), with G(t) = sup_{t₀≤s≤t}e^{(s−t₀)/2}𝓔(s): G ≤ 𝓔(t₀)+CG³. So 𝓔 ≤ 2𝓔(t₀)e^{−(t−t₀)/2} for late t₀. The same argument for r^{−1/2}w, which is finite at t₀ because h is smooth, gives abs(w) ≤ C(data)·r^{1/2}.
5. So the variation ∫₀^{r_C}abs(∂_rh)dr = ∫abs(w)dr/r ≤ Cr_C^{1/2} → 0. On one late cone it is small on an interval slightly longer than [0,r_C], since h is smooth there. By the 1993 theorem the solution is regular in a neighborhood of O. Contradiction.
*Universal constant.* If there are solutions with limsup a_C → 0 along a sequence, take times after which a_C is at most twice this value and the collar constants are universal. Steps 1 to 3 hold for the sequence, and steps 4 and 5 for one member. ∎

- 4.1 *Relation to the literature.* Christodoulou's criterion of 1993, as he states it in 1999 (read now, math/9901147, introduction): if the mass ratio "tends to zero as we approach a point at the center of symmetry from its causal past, then the solution extends". That needs μ → 0 in the whole past, also at r ≪ r_C. This was the gap NOLIMIT.md 5.6. For smooth data, steps 1 to 3 show that μ_C → 0 *on the cone* implies it in the whole past. Steps 4 and 5 can then be replaced by the citation.
- 4.2 *Consequences.* SYNTHESIS.md 5.7 (II), and 9.3 there, are settled. DRIFT.md Theorem 6 holds without the assumption on the sign. Theorem 27 is not needed. In 5.5 there, "unless the cone mass ratio tends to 0" can be deleted.
- 4.3 It does not say that a_C stays away from 0. It returns to at least a_* again and again (minus any small number).
- 4.4 *Adversarial tests.* (i) Ordinary collapse has a_C → 1/3: consistent. (ii) Rough k-family with small k: a_C = k² small, but θ_C = 1/k is large, so the collar bound fails. Consistent. (iii) A thin shell of width ε_n sent into the center: excluded in the collar by the universal derivative bounds. This is the only place where thin structures could enter, because all interior rays come from the collar.

## 5. Task 2: from weak convergence to C^k closeness

5.1 **Definition.** The rescaled interior at O *converges to 𝔅* if every subsequence limit of NOLIMIT.md 3.4 (locally uniform in φ − const, a, log ν, log λ on r > 0, v ≤ V) is an element of the orbit 𝓜. This is a full limit up to phase. The phase and the constant can drift. Uniform convergence is sufficient at r > 0 and inside C.

5.2 **Theorem 4 [PROVED; inputs Theorem 1, LIMITS.md Theorems 1 and 2].** *Let the data be smooth and the rescaled interior converge to 𝔅 with (B1), (B2), smooth across C. For every k and ε there is T₀ such that the state H(T), rescaled about O, is in 𝒯_ε for all T ≥ T₀. The ball x ≤ X(T), slightly larger than the past cone, and the center are included.*
*Proof.*
1. *Blueshift gap.* All limits are phases of 𝔅. So ∫_t^{t+P}(1−a_C) → (1−κ)P uniformly. This is (H3) for each c < 1−κ at late times. (H2) always holds.
2. *Collar on both sides.* LIMITS.md Theorems 1 and 2 give uniform bounds of ∂_σ^jθ, j ≤ m−1, on [−d,s₂], for every m with (m−1)c > 1. **So the solution outside the cone is controlled, because data are smooth across C.** Limits are C^{m−2} across C. Inside they are 𝔅. So their jets on C are those of 𝔅, and δ = θ_lim−θ_𝔅 = O(σ^{m−1}) for σ > 0, uniformly in t ∈ ℝ. LIMITS.md 4.3 step 5 (with regions of type 3.4.5 for the periodic case) gives δ = 0. No non-resonance condition is needed, because the jets are already identified.
3. *Scales ηr_C ≤ r.* Each such ray was in the collar a bounded time earlier. h, h_v, h_vv, … solve linear equations along rays, with coefficients that converge uniformly. So the convergence is in C^{m−2} there.
4. *Center.* For 𝔅, q ≤ Cr/r_C near the center. Choose δ with q_𝔅 < ε/2 for r ≤ δr_C. By step 3, Theorem 1 applies with R = δr_C. So q < ε on (0,δr_C] at all late times. Every late ray at r < δr_C entered at r = δr_C, at a late time. Use the weight max(r/δr_C,1/L)^{−1/2} in (3.1) as in 3.2 step 3: abs(w) ≤ C(r/δr_C)^{1/2}, then the source is integrable, and abs(w) ≤ C_δ r/r_C. So r_C∂_rh is bounded up to r = 0. Higher derivatives solve linear equations along rays with bounded coefficients. So the states are precompact in C^{m−2}([0,X]), and their limits are in 𝓜.
5. *Normalization.* u_*−u = ∫₀^{r_C}2dr/ḡ_C. So r_C/(u_*−u) converges to x_C at the matching phase. ∎

- 5.3 The three concerns of the task are answered: the exterior by smoothness across C (step 2), the topology by the collar and domain of dependence (step 3), the center by Theorem 1 (step 4).
- 5.4 A limit along a *subsequence* of times is not sufficient. See Section 8.
- 5.5 Rough echoing limits do not occur for smooth data (LIMITS.md 4.8). Self-similar limits are trapped (LIMITS.md Theorem 4). So Theorem 5 below needs only smooth echoing 𝔅.

## 6. The category theorem and the exit lemma

6.1 **Lemma 6.1 (enough initial directions) [PROVED].** *Let h₀ be regular up to central time q on the cone portion [0,r_b]. The linearized evolution from the initial cone to this portion maps smooth data onto a dense subspace of C^j([0,r_b]), for every j.*
*Proof.* Let v₁ be the ray that is at the center at time q. (i) A smooth target that vanishes near r = 0 is attained: set ψ = 0 for v < v₁+η. For labels v ≥ v₁+η, r is bounded below, and the linearized equation at fixed v is a linear equation in u with a bounded integral operator over [v₁+η,v]. It can be solved backward. (ii) Let Q be the map and Ext a Stein extension from [v₁,v_b] to [0,v_b]. Q∘Ext = (multiplication and change of variable) + (operator that gains a derivative), so it is Fredholm on C^j. So the range is closed with finite codimension. A functional that vanishes on it is supported at r = 0 by (i), so it is Σ_{i≤j}c_i∂_r^i at r = 0. Test with ψ₀ = s^jχ((v−v₁)/s), s → 0: only the term i = j survives, so c_j = 0. Repeat for lower i. ∎

6.2 **Theorem 5 [PROVED; inputs: Theorems 3 and 4, continuous dependence on regular triangles (20.4 of ROUND2_AC.md, or the C^k version)].** *Let 𝓝 be the set of data h in Y_∞ (smooth, SYNTHESIS.md 4.5) whose first singular point has a rescaled interior that converges, in the sense of 5.1, to some smooth echoing 𝔅 with (B1), (B2) and at least one physical growing mode. 𝔅 may depend on h. Then 𝓝 is meager. More precisely, it is contained in a countable union of closed nowhere dense subsets of open sets.*
*The same holds in the C^k class for those 𝔅 with κ/(1−κ) < k−2, for data that enter 𝒯_ε in C^k.*

*Proof.*
1. *Pieces.* Fix 𝔅, k, ε, a rational central time q, and j. Let O_q = data that are regular up to central time q on the needed portion (open). Let A = set of h in O_q for which there is u_* in [q+1/j,j] such that the state rescaled about u_* is in the closed tube 𝒯_ε for all u in [q,u_*).
2. *A is closed in O_q.* Let h_i → h, u_{*,i} → u_*. At each u < u_* the states converge in C^{k−1}, and they stay regular, because they are close to 𝔅. For the smooth limit state the C^k bound passes to the limit. (u_* is unique for each h: it is the first central time at which the solution is singular.)
3. *A has empty interior.* Let h₀ be interior to A. E_u contains Y outside ℝE_tr. By Lemma 6.1 choose a smooth W, with compact support, such that the normalized linearized state V̂ at time q satisfies ‖V̂−Y‖_{X^{k−1}} ≤ ε. For small p, h_p = h₀+pW is in A, with u_{*,p} → u_{*,0} by step 2. Let s = (u_{*,p}−u_{*,0})/(u_{*,0}−q). The difference of the two states, each rescaled about its own singular time, is
 pV̂ + s·x∂_x𝔅 + O(ε)(abs(p)+abs(s)) + o(p) in X^{k−1}, x∂_x𝔅 = E_tr−∂_T𝔅.
 P_u annihilates ∂_T𝔅. So the left side of (2.5) is at least c(abs(p)+abs(s))−Cε(abs(p)+abs(s))−o(p), and the right side is ≤ CLε(abs(p)+abs(s)). c depends on Y and 𝔅 only. For small ε = ε(𝔅) and p ≠ 0 this is a contradiction. So A is closed in O_q with empty interior, so it is nowhere dense.
4. *Countably many 𝔅.* The pairs (initial state of 𝔅, P) form a subset of a separable metric space (C^{k+1} × ℝ). If (𝔅′,P′) is close to (𝔅,P), the whole orbit of 𝔅′ is in 𝒯_{ε/2}(𝔅), because one period takes bounded time. So a solution that converges to 𝔅′ enters 𝒯_ε(𝔅). By Lindelöf's theorem countably many tubes are sufficient for each k. Take all integers k.
5. By Theorem 4 every h in 𝓝 is in one of these countably many sets. ∎

- 6.2.1 **Not used:** (E_c), (X), a drop of K_c, a mode count, simplicity or reality of a mode, isolation of 𝔅, nakedness, and a rate of convergence.
- 6.2.2 *Lines.* In each piece, near h₀, each line parallel to W meets A at most once. So A is also locally shy. I do not state a global shy statement.
- 6.2.3 *Why not "nowhere dense" in the title of the theorem.* A countable union of nowhere dense sets can be dense. For the use in SYNTHESIS.md Theorem F, meager is sufficient.

6.3 **What Theorem 5 does not give.** It does not show that each h₀ in 𝓝 ∩ P_R is a limit of data *outside* P_R. A nearby datum leaves 𝔅, but it could form another naked singularity. For this one needs the fate of the unstable direction.
- **(U₊)** 𝔅 has a real simple physical multiplier z₁ that is larger in modulus than all others (so abs(z₁) > e^P), and at least one of the two solutions that leave 𝔅 along ±Y₁ has a trapped sphere in the development of its data on [0,X].

**Theorem 6 [CONDITIONAL on (U₊)].** *If the rescaled interior of a smooth h₀ ∈ P_R converges to 𝔅, then every C^∞ neighborhood of h₀ contains data with a trapped sphere on a cone before their first singular label. So h₀ ∈ ∂P_R. So 𝓝_𝔅 ∩ P_R ⊂ ∂P_R is nowhere dense.*
*Proof.* Take W as in 6.2 with Y = Y₁. Rescale h_p about the fixed time u_{*,0}. The difference d_n from the orbit of h₀ satisfies estimates (a), (b) of 2.4, as long as it is small. The component a_n along Y₁ grows by abs(z₁)(1+O(ε+abs(a_n))) per period. The other parts have growth at most (abs(z₁)−g), so their ratio to a_n decreases to O(ε+δ₀). The orbit leaves at abs(a_N) ~ δ₀, N → ∞ as p → 0. h₀ enters every tube, so its own distance from 𝓜 tends to 0. By compactness (one derivative is lost) the exit states accumulate, for each sign of p, on the states that have a backward orbit to 𝔅 with d_n/a_n → Y₁. For each size and sign this state is unique (NEXT_INTERIOR.md, Lemma 3; here there is no gauge part). By (U₊) and continuous dependence, one sign gives a trapped sphere, on a cone with a regular center. So h_p is not in P. ∂P_R is nowhere dense because P_R is closed. ∎
- 6.3.1 **Converse form, no hypothesis on the fate [PROVED, given a simple dominant z₁].** If h₀ is *interior* to P_R, then neither of the two solutions that leave 𝔅 along ±Y₁ has a trapped sphere in this region. This is a finite numerical test for each 𝔅.

6.4 **Which echoing solutions are covered.**

| solution | Theorem 5 | Theorem 6 (exit lemma for these data) |
|---|---|---|
| 1 | **covered**: existence RT (published); growing mode (Y), accepted on five unrefereed computer-assisted sources | given (U₊): claimed by Kuang (C^k data) and Matuzas (analytic data), unrefereed. z₁ = 100.15 against e^{P/2} = 5.6 per half period, so it is dominant |
| 2 (P = 7.696, κ = 0.661) | needs the pending existence proof and an enclosure of **one** growing mode. Not a mode count | also the numerical fate of its largest mode, rate 2.88 |
| 3, 4, and the solution with drift (P = 3.940) | conditional on existence and one growing mode (NUMERICAL) | the same |
| unknown ones | covered as soon as one growing mode exists | the same |

## 7. Task 3: must a naked smooth echoing solution have a growing mode? Not proved

7.1 **The proposed argument, and its first failing line.** If 𝔅 has no physical mode with abs(z) ≥ 1, the Addendum in 2.4 gives an open set of C^k data that converge to 𝔅, k > e. The next line is "an open set in C^k meets the open dense set of complete data of Theorem 20". **This line is false as logic.**
- Theorem 20 gives a set that is open and dense in X (norm ‖f′‖₁+…). A C^k ball has empty interior in X, so density in X does not imply that the set meets the C^k ball.
- The good data of Theorem 20 near f are f_h = f+τ(v/V)χ′((v−V)/h). Their distance in C^k is about abs(τ)h^{−k}, and h → 0 at fixed τ.
- The same failure occurs with Christodoulou's 1999 theorem in BV.

7.2 **No soft argument of this type can work.** The other steps apply also to objects that are stable:
- The smooth self-similar state k² = 1/3 has a smooth interior, a regular center, and is smooth across C. Its only multiplier exponent in the right half plane is the trivial one, 1 (choice of u_*). The next one is −1.33 (`ss_spectrum.py`, NUMERICAL). It is linearly stable, and it is the expected first central singularity in ordinary black holes (ANALYTIC.md 3.5). **So no index, parity, or variational argument that uses only the interior can produce a growing mode.** A proof must use the naked exterior, or a drop of K_c.
- The next two smooth self-similar states have 1 mode (1.064, k² = 0.5761) and 2 modes (1.242 and 0.669, k² = 0.6969). NUMERICAL. The count 0, 1, 2 again shows that parity does not help.
- "Threshold between dispersal and collapse" is a property of the known solutions. It is not known that every naked solution lies on such a boundary. That is the statement to be proved.

7.3 **The mismatch is sharp.**
- For k < e: 𝔅 is destroyed in C^k by exterior bumps. Theorem C (i) of SYNTHESIS.md gives b(t) ≥ t/(k+1)−C log t for interior points of P_R in C^k. Here b(t) = (1−κ)t+o(t). So **if k < κ/(1−κ), no datum with limit 𝔅 is interior to P_R ∩ C^k, with or without growing modes** [PROVED, given the inputs of Theorem C].
- For k > e: exterior bumps are harmless (SYNTHESIS.md 3.3), and the essential spectrum is inside the unit disk (Lemma 2.1).
- So the known instability theorems end exactly where the finite-dimensional spectrum begins. They have no common range.

7.4 **Necessity [CONDITIONAL].** *Let 𝔅 be a naked smooth echoing solution whose only mode with abs(z) ≥ 1, besides ∂_T𝔅, is E_tr. Assume (N): the untrapped exterior of 𝔅 persists, up to the future light cone of O, for smooth data whose interior converges to 𝔅 at an exponential rate. Then P has interior in C^k, k > e, so in C^∞ (Theorem B), and smooth weak censorship in the category sense fails, up to data in P with complete null infinity.* For bounded σ, (N) is SMOOTHNOISE.md Proposition 1. Near the future light cone it is not proved.
- So "every naked smooth echoing solution has a multiplier with abs(z) ≥ 1 besides the trivial ones" is, given (N), a *consequence* of smooth weak censorship. It cannot be easier than its echoing part.

7.5 **Proposition 7 [PROVED UNDER (X), (E_c)].** *Let 𝔅 be smooth, echoing, with non-monotone central blueshift. Then S has a multiplier with abs(z) ≥ 1 besides those of ∂_T𝔅 and E_tr.*
*Proof.* If not, an open set of smooth data converges to 𝔅 exponentially (Addendum; an open set of data reaches the tube by Lemma 6.1 and the evolution of one datum that contains 𝔅). It contains s·h for an interval of s. For these amplitudes K_c is asymptotic to the profile of 𝔅, constant and phase included. SHARP2.md Theorem 1 says that such amplitudes are countable. ∎
- It uses neither nakedness nor an exterior. It does not exclude abs(z) = 1. The state k² = 1/3 has monotone K_c, so there is no contradiction with 7.2.

7.6 **What must be true, and what it would imply.** Needed: a functional of the solution that is strictly monotone under one interior perturbation, uniformly in time. (E_c) is of this form. If (E_c) is proved, Theorem 5 covers all smooth echoing limits with non-monotone blueshift, except those with only neutral modes; those are already countable on amplitude lines by SHARP2.md.

## 8. Task 4: limits that are not echoing

8.1 **Hypothesis (NH).** Let 𝓚 be the set of all limits (modulo constants), smooth across C, with regular centers, compact in C^k, with a uniform blueshift gap c, k−2 > (1−c)/c. (NH): 𝓚 lies in a finite-dimensional C² manifold 𝓜, invariant under (2.2), and there is a splitting at 𝓜, T𝓜 ⊕ N_u ⊕ N_s, invariant and continuous, such that
- N_u contains E_tr and at least one more direction;
- N_u expands uniformly, faster than all of T𝓜 ⊕ N_s, and the rate is positive.

8.2 **Theorem 8 [PROOF OUTLINED].** *Under (NH), the smooth data whose rescaled limits all lie in 𝓚 form a meager set.* Quasi-periodic limits (invariant tori) are the main case.
*Outline.* Theorem 4 holds: steps 1 to 3 use the uniform gap, and step 4 uses compactness of 𝓚 at the center. For two orbits in the tube of 𝓜, the normal coordinates n_u, n_u′ are at most Cε. If the difference is once in the cone around N_u, it stays there, and abs(Δn_u) grows by a fixed factor. The *whole* difference is at most Cabs(Δn_u) ≤ Cε, so the estimates stay valid for all time. Contradiction. The rest is Section 6. *Not written:* cone estimates (a), (b) uniformly along 𝓜, and Lindelöf for such families.

8.3 **"A uniform growing direction" alone is not sufficient.** If the growing direction is tangent to the limit set, two orbits can separate and both stay near 𝓚. A chaotic attractor has a growing direction at every point, and it attracts an open set. The first failing line is "the difference is bounded by 2ε". This is the same obstruction as entropy ≥ β in NOLIMIT.md 4.6. So the growing direction must be *normal* to the set of limits.

8.4 **Subsequence limits.** If 𝔅 is only one of the limits, the solution leaves 𝔅 and returns (cycles). Then no time q exists after which the solution stays in the tube. Theorem 5 says nothing. Under (X), (E_c), (B), NOLIMIT.md 4.5 covers cycles.

8.5 **What is missing in general.** (i) Uniform gap at all late times; Theorem C gives it only at record times. (ii) A regular center of the limits. (iii) (NH) itself: finite dimension and a normal growing direction.

## 9. Task 5: the best theorem, and the remaining gap

**Theorem F′ [PROVED from the inputs of SYNTHESIS.md Theorem F and of Theorems 2, 4, 5].** *There is a meager set of smooth spherical data such that each smooth datum f outside it satisfies one of the following.*
- *(1) Future null infinity is complete.*
- *(2) f has an open C^k neighborhood, k finite, that consists only of untrapped singular data with first singular label at most R. For f:*
 - *limsup a_C ≥ a_*, a_* universal: the mass ratio on the past cone does not tend to 0 (also EXIT_SMALL.md 9.1);*
 - *there are t_n → ∞ with a uniform smooth collar and a_C(t_n) ≥ ε, where the rescaled interiors converge along a subsequence to an exact non-flat solution (SYNTHESIS.md 5.7 (I));*
 - *the rescaled interior does **not** converge to any smooth echoing solution with κ < 1 that has a physical growing mode, in particular not to solution 1 (given (Y)).*

*Proof.* Add 𝓝 to the meager set of Theorem F. Theorem 2 removes alternative (II). ∎

9.1 **Exact remaining gap.** Alternative (2) with one of:

| case | what would close it |
|---|---|
| 9.1.1 all limits are phases of one smooth echoing solution with **no** growing mode (stable, or only neutral modes) | (E_c) for the stable case with non-monotone K_c. If the solution is naked and stable, censorship is false (7.4) |
| 9.1.2 no single echoing limit: cycles, quasi-periodic, or irregular histories | (NH), or the entropy conditions of NOLIMIT.md |
| 9.1.3 the blueshift gap fails between record times, so no uniform collar at all late times | a gap at all late times |

 The case "mass ratio on the cone tends to zero" is **no longer in the list** (Theorem 2).

9.2 The exit lemma itself is still OPEN. Theorem 5 is not the exit lemma for echoing data. It proves that such data are not the generic points of an open ball in P_R. Theorem 6 is the exit lemma for data with limit 𝔅, given (U₊).

9.3 *Smooth weak cosmic censorship is not proved.*

## 10. What a second reader should check first
1. Theorem 1, step 1: the time normalization and the total displacement. Then step 5: uniqueness from r = ∞ (D ≤ (½+C/r)D), and the exchange of limits in step 4.
2. Theorem 2, step 1: use of LIMITS.md Theorem 1 with a_C → 0.
3. Theorem 4, step 4: that all late rays near the center entered at r = δr_C at late times.
4. Theorem 3, estimate (b) at the center, where N and the averages have only limited gain.
5. Theorem 5, step 2: C^k bound of the limit, and step 3: the change of u_*.

Not checked: the 1991 and 1993 theorems of Christodoulou (used as quoted), Theorem 20.4, LIMITS.md Theorems 1 and 2 beyond their statements and proofs as read today, and the claims of Kuang and Matuzas. Search: three web queries and four papers opened. This is not enough for a statement on novelty.

## 11. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 (no concentration) survives a careful referee, possibly with small repairs | 85 % |
| Theorem 2, with its inputs (EXIT_SMALL.md agrees) | 82 % |
| Theorem 3 and the Addendum | 90 % |
| Theorem 4, with its inputs | 79 % |
| Theorem 5, with its inputs, for solution 1 also given (Y) | 76 % |
| Theorem 6 as an implication from (U₊) | 82 % |
| Proposition 7 as an implication | 80 % |
| Theorem F′ in full, all inputs included | 52 % |
| every naked smooth echoing solution has a growing mode: true / proved within two years | 88 % / 5 % |
| the exit lemma is true / proved within two years | 80 % / 3 to 4 % |

## 12. Files (`exit_echo/`, a few KB; run inside with `../.venv/bin/python`)
`ss_spectrum.py`, `ss_spectrum.log`: spectrum of (2.2) at the smooth self-similar states, and the check of (3.1). The state k² = 0.5761 and 0.7656 did not converge from the starts in this file. `extra.py`, `extra.log`: 0.5761 with a better start (converged, three grids), 0.7656 (not converged), and the static profiles of 3.2 step 6.
